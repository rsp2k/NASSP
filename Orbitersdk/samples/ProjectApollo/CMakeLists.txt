# Project Apollo - NASSP CMake build
# Builds all 46 DLL modules that make up the NASSP add-on for Orbiter.

set(PA_SRC_DIR "${CMAKE_CURRENT_SOURCE_DIR}")

# OpenGL (used by several modules on all platforms)
find_package(OpenGL REQUIRED)

# PanelSDK static library (must be built first — many modules link it)
add_subdirectory(src_sys)

# Vessel and subsystem modules
add_subdirectory(src_csm)
add_subdirectory(src_lm)
add_subdirectory(src_saturn)
add_subdirectory(src_launch)
add_subdirectory(src_moon)
add_subdirectory(src_landing)
add_subdirectory(src_mfd)
add_subdirectory(src_rtccmfd)
add_subdirectory(src_skylab)
add_subdirectory(src_aux)
