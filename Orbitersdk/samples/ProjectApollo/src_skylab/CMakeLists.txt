# src_skylab/CMakeLists.txt
# Builds: Skylab

# =============================================================================
# Skylab (Skylab.vcxproj -> ProjectApollo/Skylab.dll)
# Skylab orbital workshop
# =============================================================================
nassp_add_module(Skylab
  ${CMAKE_CURRENT_SOURCE_DIR}/ATMDC.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/SkylabConnector.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/skylab.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/SkylabMesh.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/connector.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/powersource.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/soundlib.cpp
)

target_link_libraries(Skylab PRIVATE PanelSDK OpenGL::GL OpenGL::GLU)

if(WIN32)
  target_link_libraries(Skylab PRIVATE User32 Gdi32)
  if(LUA_LIB)
    target_link_libraries(Skylab PRIVATE "${LUA_LIB}")
  endif()
endif()

if(LUA_INCLUDE_DIR)
  target_include_directories(Skylab PRIVATE "${LUA_INCLUDE_DIR}")
endif()

if(XRSOUND_FOUND)
  target_link_libraries(Skylab PRIVATE XRSound)
endif()
