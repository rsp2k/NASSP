# NasspMacros.cmake
# Helper macros for building NASSP modules (shared libraries / DLLs).

# The common include directories used by virtually every NASSP module.
# Matches the AdditionalIncludeDirectories from the .vcxproj files.
set(NASSP_COMMON_INCLUDES
  "${CMAKE_CURRENT_SOURCE_DIR}/Orbitersdk/samples/ProjectApollo/src_aux"
  "${CMAKE_CURRENT_SOURCE_DIR}/Orbitersdk/samples/ProjectApollo/src_sys"
  "${CMAKE_CURRENT_SOURCE_DIR}/Orbitersdk/samples/ProjectApollo/src_sys/PanelSDK"
  "${CMAKE_CURRENT_SOURCE_DIR}/Orbitersdk/samples/ProjectApollo/src_sys/PanelSDK/Internals"
  "${CMAKE_CURRENT_SOURCE_DIR}/Orbitersdk/samples/ProjectApollo/src_sys/yaAGC"
  "${CMAKE_CURRENT_SOURCE_DIR}/Orbitersdk/samples/ProjectApollo/src_mfd"
  "${CMAKE_CURRENT_SOURCE_DIR}/Orbitersdk/samples/ProjectApollo/src_lm"
  "${CMAKE_CURRENT_SOURCE_DIR}/Orbitersdk/samples/ProjectApollo/src_moon"
  "${CMAKE_CURRENT_SOURCE_DIR}/Orbitersdk/samples/ProjectApollo/src_csm"
  "${CMAKE_CURRENT_SOURCE_DIR}/Orbitersdk/samples/ProjectApollo/src_launch"
  "${CMAKE_CURRENT_SOURCE_DIR}/Orbitersdk/samples/ProjectApollo/src_landing"
  "${CMAKE_CURRENT_SOURCE_DIR}/Orbitersdk/samples/ProjectApollo/src_saturn"
  "${CMAKE_CURRENT_SOURCE_DIR}/Orbitersdk/samples/ProjectApollo/src_rtccmfd"
)

# nassp_add_module(<name> <source files...>)
#
# Creates a shared library target for an Orbiter plugin module.
# Links against OrbiterSDK, sets common include paths, installs to
# the Orbiter Modules/ProjectApollo directory.
macro(nassp_add_module name)
  add_library(${name} SHARED ${ARGN})
  target_link_libraries(${name} PRIVATE OrbiterSDK)

  target_include_directories(${name} PRIVATE ${NASSP_COMMON_INCLUDES})

  if(WIN32)
    target_compile_definitions(${name} PRIVATE DIRECTSOUNDENABLED)
  endif()

  # Install to Orbiter Modules directory
  install(TARGETS ${name} DESTINATION "${ORBITER_MODULE_DIR}/ProjectApollo")

  # Output settings
  if(WIN32)
    set_target_properties(${name} PROPERTIES
      LIBRARY_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/Modules/ProjectApollo"
      RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/Modules/ProjectApollo"
      PREFIX ""  # No 'lib' prefix on Windows — Orbiter expects bare .dll names
    )
  else()
    set_target_properties(${name} PROPERTIES
      LIBRARY_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/Modules/ProjectApollo"
      RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/Modules/ProjectApollo"
      # Keep default 'lib' prefix on Linux — Orbiter loads "Modules/<dir>/lib<name>.so"
    )
  endif()
endmacro()
