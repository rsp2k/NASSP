# NasspPlatform.cmake
# Platform-specific compiler settings for NASSP

if(NOT MSVC)
  # GCC/Clang settings for Linux build
  add_compile_options(
    -fpermissive
    -Wno-write-strings
    -Wno-narrowing
    -Wno-unused-result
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
