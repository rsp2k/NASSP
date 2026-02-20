# NasspPlatform.cmake
# Platform-specific compiler settings for NASSP

if(NOT MSVC)
  # C++-only flags
  add_compile_options(
    $<$<COMPILE_LANGUAGE:CXX>:-fpermissive>
    $<$<COMPILE_LANGUAGE:CXX>:-Wno-write-strings>
    $<$<COMPILE_LANGUAGE:CXX>:-Wno-narrowing>
  )
  # Flags for both C and C++
  add_compile_options(-Wno-unused-result)

  # Force-include standard headers that GCC requires explicitly
  # but MSVC provides transitively via windows.h
  # (SHELL: prefix keeps -include and its argument together)
  # <iterator> is needed for std::size, used by Orbiter SDK's _countof macro
  add_compile_options(
    "$<$<COMPILE_LANGUAGE:CXX>:SHELL:-include cstring>"
    "$<$<COMPILE_LANGUAGE:CXX>:SHELL:-include iterator>"
    "$<$<COMPILE_LANGUAGE:C>:SHELL:-include string.h>"
    "SHELL:-include strings.h"
  )

  # -Wno-format-overflow and -Wno-format-zero-length are GCC-only
  if(CMAKE_CXX_COMPILER_ID STREQUAL "GNU")
    add_compile_options(
      -Wno-format-overflow
      -Wno-format-zero-length
    )
  endif()
  add_compile_definitions(
    _POSIX_C_SOURCE=200809L
  )
else()
  # MSVC settings (match existing .vcxproj)
  add_compile_definitions(
    _CRT_SECURE_NO_WARNINGS
    _CRT_NONSTDC_NO_DEPRECATE
  )
  add_compile_options(/MP)
endif()
