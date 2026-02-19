#!/usr/bin/env python3
"""
Migrate sprintf_s calls to snprintf in the NASSP codebase.

Handles three patterns:
  Pattern 1: sprintf_s(buf, "")  or  sprintf_s(buf, sizeof(buf), "")
             -> buf[0] = '\0';
  Pattern 2: sprintf_s(buf, size, fmt, args...)
             -> snprintf(buf, size, fmt, args...)
  Pattern 3: sprintf_s(buf, fmt, args...)  (two-arg MSVC template form)
             -> snprintf(buf, sizeof(buf), fmt, args...)

Flags calls where the buffer argument looks like a pointer (not an array)
for manual review.
"""

import os
import re
import sys
from pathlib import Path


# Heuristics for detecting pointer vs array buffer arguments.
# These patterns suggest the first arg is a pointer, not a stack array.
POINTER_INDICATORS = [
    re.compile(r"->"),       # member pointer dereference
    # Don't flag "." (struct member) - those are typically char arrays in structs
]

# If the buffer name itself looks like a pointer variable
POINTER_NAME_PATTERNS = [
    re.compile(r"^p[A-Z]"),   # pBuffer, pStr, etc.
    re.compile(r"[pP]tr$"),   # bufPtr
]


def find_block_comment_ranges(content):
    """
    Forward-scan to find all block comment ranges (start, end) in the file.
    Properly handles // comments and string literals to avoid false matches.
    Returns a sorted list of (start, end) tuples.
    """
    ranges = []
    i = 0
    length = len(content)
    while i < length:
        ch = content[i]
        if ch == '"':
            # Skip string literal
            i += 1
            while i < length:
                if content[i] == '\\' and i + 1 < length:
                    i += 2
                    continue
                if content[i] == '"':
                    i += 1
                    break
                i += 1
            continue
        elif ch == "'":
            # Skip char literal
            i += 1
            while i < length:
                if content[i] == '\\' and i + 1 < length:
                    i += 2
                    continue
                if content[i] == "'":
                    i += 1
                    break
                i += 1
            continue
        elif ch == '/' and i + 1 < length:
            if content[i + 1] == '/':
                # Line comment - skip to end of line
                i += 2
                while i < length and content[i] != '\n':
                    i += 1
                continue
            elif content[i + 1] == '*':
                # Block comment start
                start = i
                i += 2
                while i < length - 1:
                    if content[i] == '*' and content[i + 1] == '/':
                        i += 2
                        break
                    i += 1
                else:
                    i = length  # Unterminated block comment
                ranges.append((start, i))
                continue
        i += 1
    return ranges


def is_in_block_comment(offset, block_ranges):
    """Check if offset falls within any block comment range."""
    for start, end in block_ranges:
        if start <= offset < end:
            return True
        if start > offset:
            break
    return False


def find_source_files(root_dir):
    """Find all .cpp, .h, .c files recursively."""
    extensions = {".cpp", ".h", ".c"}
    files = []
    for dirpath, _, filenames in os.walk(root_dir):
        for fn in filenames:
            if os.path.splitext(fn)[1].lower() in extensions:
                files.append(os.path.join(dirpath, fn))
    files.sort()
    return files


def extract_call(text, start_pos):
    """
    Given text and the position of 'sprintf_s(', extract the full call
    including all content up to the matching ')' and the trailing ';'.

    Returns (full_match, end_pos) or (None, start_pos) if parsing fails.
    """
    # start_pos should point to 's' of 'sprintf_s('
    paren_start = text.index("(", start_pos)
    depth = 0
    i = paren_start
    while i < len(text):
        ch = text[i]
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                # Find the semicolon
                j = i + 1
                while j < len(text) and text[j] in " \t\r\n":
                    j += 1
                if j < len(text) and text[j] == ";":
                    return text[start_pos:j + 1], j + 1
                else:
                    # No semicolon found, return up to closing paren
                    return text[start_pos:i + 1], i + 1
        elif ch == '"':
            # Skip string literal
            i += 1
            while i < len(text):
                if text[i] == "\\" and i + 1 < len(text):
                    i += 2
                    continue
                if text[i] == '"':
                    break
                i += 1
        elif ch == "'":
            # Skip char literal
            i += 1
            while i < len(text):
                if text[i] == "\\" and i + 1 < len(text):
                    i += 2
                    continue
                if text[i] == "'":
                    break
                i += 1
        i += 1
    return None, start_pos


def split_args(args_str):
    """
    Split a comma-separated argument list, respecting nested parens,
    string literals, and char literals.

    Returns list of argument strings (stripped of leading/trailing whitespace
    but preserving internal whitespace/newlines).
    """
    args = []
    depth = 0
    current = []
    i = 0
    while i < len(args_str):
        ch = args_str[i]
        if ch == '"':
            current.append(ch)
            i += 1
            while i < len(args_str):
                if args_str[i] == "\\" and i + 1 < len(args_str):
                    current.append(args_str[i])
                    current.append(args_str[i + 1])
                    i += 2
                    continue
                current.append(args_str[i])
                if args_str[i] == '"':
                    i += 1
                    break
                i += 1
            continue
        elif ch == "'":
            current.append(ch)
            i += 1
            while i < len(args_str):
                if args_str[i] == "\\" and i + 1 < len(args_str):
                    current.append(args_str[i])
                    current.append(args_str[i + 1])
                    i += 2
                    continue
                current.append(args_str[i])
                if args_str[i] == "'":
                    i += 1
                    break
                i += 1
            continue
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        elif ch == "," and depth == 0:
            args.append("".join(current).strip())
            current = []
            i += 1
            continue
        current.append(ch)
        i += 1
    if current:
        args.append("".join(current).strip())
    return args


def is_string_literal(s):
    """Check if an argument looks like a string literal (starts with ")."""
    s = s.strip()
    return s.startswith('"')


def is_empty_string_literal(s):
    """Check if an argument is the empty string literal ""."""
    s = s.strip()
    return s == '""'


def looks_like_size_arg(s):
    """
    Check if an argument looks like a size specification.
    This could be:
      - A numeric literal (e.g., 128, 255, 100)
      - sizeof(something)
      - A constant/macro name that suggests size (e.g., BUFFER_SIZE)
    """
    s = s.strip()
    # Numeric literal
    if re.match(r"^\d+$", s):
        return True
    # sizeof(...)
    if s.startswith("sizeof(") or s.startswith("sizeof ("):
        return True
    # Common size macros/constants
    if re.match(r"^[A-Z_]+SIZE[A-Z_]*$", s, re.IGNORECASE):
        return True
    if re.match(r"^[A-Z_]+LEN[A-Z_]*$", s, re.IGNORECASE):
        return True
    if re.match(r"^[A-Z_]+MAX[A-Z_]*$", s, re.IGNORECASE):
        return True
    return False


def is_format_string_or_cstr(s):
    """
    Check if an argument looks like a format string (starts with ") or
    a .c_str() call (which also serves as a format string).
    """
    s = s.strip()
    if s.startswith('"'):
        return True
    if s.endswith(".c_str()"):
        return True
    return False


def buf_might_be_pointer(buf_arg):
    """
    Heuristic: does the buffer argument look like it might be a pointer
    rather than a stack-allocated array?
    """
    buf = buf_arg.strip()
    # If it contains ->, it's accessed via pointer member
    if "->" in buf:
        return False  # These are typically char arrays in structs accessed via pointer
    # Pointer name patterns
    for pat in POINTER_NAME_PATTERNS:
        if pat.search(buf):
            return True
    return False


def classify_and_convert(full_call, args):
    """
    Classify the sprintf_s call and return the replacement string.

    Returns (replacement, pattern_number, is_pointer_warning)
    """
    if len(args) < 2:
        return None, 0, False

    buf = args[0]
    is_commented = False

    # Check if second arg is a size
    if len(args) >= 3 and looks_like_size_arg(args[1]):
        # Pattern 2 or Pattern 1 (three-arg empty string)
        size_arg = args[1]
        fmt_and_rest = args[2:]

        if len(fmt_and_rest) == 1 and is_empty_string_literal(fmt_and_rest[0]):
            # Pattern 1: sprintf_s(buf, size, "") -> buf[0] = '\0';
            return build_pattern1(full_call, buf), 1, False

        # Pattern 2: sprintf_s(buf, size, fmt, ...) -> snprintf(buf, size, fmt, ...)
        new_args = [buf, size_arg] + fmt_and_rest
        replacement = build_snprintf(full_call, new_args)
        pointer_warn = buf_might_be_pointer(buf)
        return replacement, 2, pointer_warn
    else:
        # Two-arg form: sprintf_s(buf, fmt, args...)
        fmt_and_rest = args[1:]

        if len(fmt_and_rest) == 1 and is_empty_string_literal(fmt_and_rest[0]):
            # Pattern 1: sprintf_s(buf, "") -> buf[0] = '\0';
            return build_pattern1(full_call, buf), 1, False

        # Pattern 3: sprintf_s(buf, fmt, ...) -> snprintf(buf, sizeof(buf), fmt, ...)
        new_args = [buf, f"sizeof({buf})"] + fmt_and_rest
        replacement = build_snprintf(full_call, new_args)
        pointer_warn = buf_might_be_pointer(buf)
        return replacement, 3, pointer_warn


def build_pattern1(full_call, buf):
    """Build replacement for empty string pattern: buf[0] = '\\0';"""
    # Preserve leading indentation from the original call
    leading = ""
    for ch in full_call:
        if ch in " \t":
            leading += ch
        else:
            break
    return f"{leading}{buf}[0] = '\\0';"


def build_snprintf(full_call, new_args):
    """
    Build snprintf call preserving the original formatting style.

    If the original was single-line, keep it single-line.
    If multi-line, try to preserve the structure.
    """
    # Get leading whitespace
    leading = ""
    for ch in full_call:
        if ch in " \t":
            leading += ch
        else:
            break

    # Check if the original call was multi-line
    # Find the content between sprintf_s( and );
    is_multiline = "\n" in full_call

    if not is_multiline:
        # Single line replacement
        args_str = ", ".join(new_args)
        return f"{leading}snprintf({args_str});"
    else:
        # Multi-line: reconstruct preserving the original line structure
        # Strategy: replace 'sprintf_s' with 'snprintf' and insert the size arg
        # We need to be more careful here.

        # Find where sprintf_s( starts (after leading whitespace)
        # Extract the original argument region
        orig_paren_start = full_call.index("(")
        orig_paren_end = full_call.rindex(")")
        orig_args_str = full_call[orig_paren_start + 1:orig_paren_end]

        # Parse original args to find where to insert sizeof
        orig_args = split_args(orig_args_str)
        orig_buf = orig_args[0]

        if len(new_args) > len(orig_args):
            # We inserted a sizeof() arg (Pattern 3)
            # Insert it after the buffer arg in the original text
            # Find the end of the first arg (after the comma)
            first_comma = find_first_comma(orig_args_str)
            if first_comma is not None:
                before = orig_args_str[:first_comma]
                after = orig_args_str[first_comma:]  # includes the comma
                new_args_str = f"{before}, sizeof({orig_buf.strip()}){after}"
            else:
                # Fallback: just join
                new_args_str = ", ".join(new_args)
        else:
            # Same number of args (Pattern 2), just replace function name
            new_args_str = orig_args_str

        # Find trailing semicolon
        trailing = ""
        after_paren = full_call[orig_paren_end + 1:]
        if ";" in after_paren:
            trailing = ";"

        result = f"{leading}snprintf({new_args_str}){trailing}"
        return result


def find_first_comma(args_str):
    """Find the position of the first top-level comma in args string."""
    depth = 0
    in_string = False
    escape_next = False
    i = 0
    while i < len(args_str):
        ch = args_str[i]
        if escape_next:
            escape_next = False
            i += 1
            continue
        if ch == '\\':
            escape_next = True
            i += 1
            continue
        if ch == '"' and not in_string:
            in_string = True
            i += 1
            continue
        if ch == '"' and in_string:
            in_string = False
            i += 1
            continue
        if not in_string:
            if ch == '(':
                depth += 1
            elif ch == ')':
                depth -= 1
            elif ch == ',' and depth == 0:
                return i
        i += 1
    return None


def process_file(filepath, dry_run=False):
    """
    Process a single file, replacing all sprintf_s calls.

    Returns dict with stats about changes made.
    """
    with open(filepath, "r", encoding="utf-8", errors="replace") as f:
        content = f.read()

    if "sprintf_s" not in content:
        return None

    # Precompute block comment ranges for accurate detection
    block_comment_ranges = find_block_comment_ranges(content)

    stats = {
        "file": filepath,
        "pattern1": 0,
        "pattern2": 0,
        "pattern3": 0,
        "commented": 0,
        "pointer_warnings": [],
        "errors": [],
    }

    new_content = []
    pos = 0

    while pos < len(content):
        # Find next sprintf_s
        idx = content.find("sprintf_s(", pos)
        if idx == -1:
            new_content.append(content[pos:])
            break

        # Check if this is in a comment (// style)
        line_start = content.rfind("\n", 0, idx) + 1
        line_prefix = content[line_start:idx].lstrip()
        if line_prefix.startswith("//"):
            # Commented out - still convert it but track separately
            # Find the // position
            comment_start = content.index("//", line_start)

            # Extract the full call
            full_call, end_pos = extract_call(content, idx)
            if full_call is None:
                new_content.append(content[pos:idx + 10])
                pos = idx + 10
                stats["errors"].append(f"Could not parse commented call at offset {idx}")
                continue

            # Parse args from the call
            paren_start = full_call.index("(")
            paren_end = full_call.rindex(")")
            args_str = full_call[paren_start + 1:paren_end]
            args = split_args(args_str)

            replacement, pattern, is_ptr = classify_and_convert(full_call, args)

            if replacement is not None:
                # Preserve everything before sprintf_s (including //)
                new_content.append(content[pos:idx])
                new_content.append(replacement.lstrip())
                pos = end_pos
                stats["commented"] += 1
            else:
                new_content.append(content[pos:end_pos])
                pos = end_pos
            continue

        # Check if inside a block comment /* ... */
        if is_in_block_comment(idx, block_comment_ranges):
            # We're inside a block comment, skip
            new_content.append(content[pos:idx + 10])
            pos = idx + 10
            continue

        # Extract the full call
        full_call, end_pos = extract_call(content, idx)
        if full_call is None:
            new_content.append(content[pos:idx + 10])
            pos = idx + 10
            stats["errors"].append(f"Could not parse call at offset {idx}")
            continue

        # Parse the arguments
        paren_start = full_call.index("(")
        paren_end = full_call.rindex(")")
        args_str = full_call[paren_start + 1:paren_end]
        args = split_args(args_str)

        replacement, pattern, is_ptr = classify_and_convert(full_call, args)

        if replacement is None:
            new_content.append(content[pos:end_pos])
            pos = end_pos
            stats["errors"].append(f"Could not classify call at offset {idx}: {full_call[:80]}")
            continue

        # Preserve everything before this call
        new_content.append(content[pos:idx])

        # Add the replacement (strip leading whitespace since we preserved it from content)
        # The replacement already includes leading whitespace from build_*
        # But we need to be careful: content[pos:idx] already includes the leading whitespace
        # So strip leading whitespace from the replacement
        replacement_stripped = replacement.lstrip(" \t")
        new_content.append(replacement_stripped)

        pos = end_pos

        if pattern == 1:
            stats["pattern1"] += 1
        elif pattern == 2:
            stats["pattern2"] += 1
        elif pattern == 3:
            stats["pattern3"] += 1

        if is_ptr:
            # Get line number
            line_num = content[:idx].count("\n") + 1
            stats["pointer_warnings"].append(
                f"  Line {line_num}: buffer '{args[0]}' may be a pointer"
            )

    result = "".join(new_content)

    if not dry_run and result != content:
        with open(filepath, "w", encoding="utf-8", newline="") as f:
            f.write(result)

    total = stats["pattern1"] + stats["pattern2"] + stats["pattern3"] + stats["commented"]
    if total == 0 and not stats["errors"]:
        return None

    return stats


def main():
    root_dir = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "Orbitersdk", "samples", "ProjectApollo"
    )

    if not os.path.isdir(root_dir):
        print(f"ERROR: Source directory not found: {root_dir}", file=sys.stderr)
        sys.exit(1)

    print(f"Scanning: {root_dir}")
    print("=" * 72)

    source_files = find_source_files(root_dir)
    print(f"Found {len(source_files)} source files to scan.\n")

    dry_run = "--dry-run" in sys.argv

    if dry_run:
        print("*** DRY RUN MODE - no files will be modified ***\n")

    total_p1 = 0
    total_p2 = 0
    total_p3 = 0
    total_commented = 0
    all_pointer_warnings = []
    all_errors = []

    for filepath in source_files:
        stats = process_file(filepath, dry_run=dry_run)
        if stats is None:
            continue

        rel_path = os.path.relpath(filepath, root_dir)
        total = stats["pattern1"] + stats["pattern2"] + stats["pattern3"] + stats["commented"]
        parts = []
        if stats["pattern1"]:
            parts.append(f"P1(empty)={stats['pattern1']}")
        if stats["pattern2"]:
            parts.append(f"P2(3-arg)={stats['pattern2']}")
        if stats["pattern3"]:
            parts.append(f"P3(2-arg)={stats['pattern3']}")
        if stats["commented"]:
            parts.append(f"commented={stats['commented']}")

        print(f"  {rel_path}: {total} changes [{', '.join(parts)}]")

        total_p1 += stats["pattern1"]
        total_p2 += stats["pattern2"]
        total_p3 += stats["pattern3"]
        total_commented += stats["commented"]

        if stats["pointer_warnings"]:
            for w in stats["pointer_warnings"]:
                all_pointer_warnings.append(f"  {rel_path}: {w}")

        if stats["errors"]:
            for e in stats["errors"]:
                all_errors.append(f"  {rel_path}: {e}")

    print()
    print("=" * 72)
    print("SUMMARY")
    print(f"  Pattern 1 (empty string -> buf[0] = '\\0'): {total_p1}")
    print(f"  Pattern 2 (3-arg -> snprintf):              {total_p2}")
    print(f"  Pattern 3 (2-arg -> snprintf+sizeof):       {total_p3}")
    print(f"  Commented-out calls converted:               {total_commented}")
    print(f"  Total conversions:                           {total_p1 + total_p2 + total_p3 + total_commented}")

    if all_pointer_warnings:
        print()
        print("WARNING: The following calls use a buffer that may be a pointer")
        print("(sizeof would give pointer size, not buffer size). Review manually:")
        for w in all_pointer_warnings:
            print(w)

    if all_errors:
        print()
        print("ERRORS (calls that could not be parsed/converted):")
        for e in all_errors:
            print(e)

    if dry_run:
        print("\n*** DRY RUN - no files were modified ***")


if __name__ == "__main__":
    main()
