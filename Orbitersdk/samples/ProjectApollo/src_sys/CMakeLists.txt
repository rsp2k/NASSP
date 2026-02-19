# src_sys/CMakeLists.txt
# Builds the PanelSDK static library and the yaAGC static library.
# Individual src_sys/*.cpp files are NOT built here — they are compiled
# directly into each module that needs them (matching the MSVC .vcxproj setup).

# =============================================================================
# PanelSDK — static library for electrical/hydraulic/thermal simulation
# =============================================================================
# Source list from Build/VC2017/PanelSDK.vcxproj
add_library(PanelSDK STATIC
  PanelSDK/BUILD.CPP
  PanelSDK/Internals/esysparse.cpp
  PanelSDK/Internals/Esystems.cpp
  PanelSDK/Internals/Hsysparse.cpp
  PanelSDK/Internals/Hsystems.cpp
  PanelSDK/Internals/Thermal.cpp
  PanelSDK/Matrix.cpp
  PanelSDK/PanelSDK.cpp
  PanelSDK/Vectors.cpp
  PanelSDK/VSMGMT.CPP
)

target_include_directories(PanelSDK PUBLIC
  "${CMAKE_CURRENT_SOURCE_DIR}"
  "${CMAKE_CURRENT_SOURCE_DIR}/PanelSDK"
  "${CMAKE_CURRENT_SOURCE_DIR}/PanelSDK/Internals"
)

target_include_directories(PanelSDK PRIVATE ${NASSP_COMMON_INCLUDES})
target_link_libraries(PanelSDK PRIVATE OrbiterSDK)

set_target_properties(PanelSDK PROPERTIES
  ARCHIVE_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/lib"
  POSITION_INDEPENDENT_CODE ON
)

# =============================================================================
# yaAGC — static library for Apollo Guidance Computer emulation
# =============================================================================
# Source list from the yaAGC entries in Saturn5NASP.vcxproj / LEM.vcxproj
add_library(yaAGC STATIC
  yaAGC/agc_engine.c
  yaAGC/agc_engine_init.c
  yaAGC/agc_utilities.c
  yaAGC/Backtrace.c
  yaAGC/random.c
  yaAGC/rfopen.c
)

target_include_directories(yaAGC PUBLIC
  "${CMAKE_CURRENT_SOURCE_DIR}/yaAGC"
)

target_include_directories(yaAGC PRIVATE ${NASSP_COMMON_INCLUDES})
target_link_libraries(yaAGC PRIVATE OrbiterSDK)

set_target_properties(yaAGC PROPERTIES
  ARCHIVE_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/lib"
  POSITION_INDEPENDENT_CODE ON
)

# Set C standard for the C-language yaAGC sources
set_target_properties(yaAGC PROPERTIES
  C_STANDARD 99
  C_STANDARD_REQUIRED ON
)
