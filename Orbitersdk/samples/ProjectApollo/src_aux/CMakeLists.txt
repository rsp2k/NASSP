# src_aux/CMakeLists.txt
# Builds: ProjectApolloConfigurator (Windows-only), Floodlight is in src_launch

# =============================================================================
# ProjectApolloConfigurator (Windows-only GUI tool)
# =============================================================================
if(WIN32)
  nassp_add_module(ProjectApolloConfigurator
    ${CMAKE_CURRENT_SOURCE_DIR}/ProjectApolloConfigurator/ProjectApolloConfigurator.cpp
    ${CMAKE_CURRENT_SOURCE_DIR}/vesim.cpp
  )

  target_sources(ProjectApolloConfigurator PRIVATE
    ${CMAKE_CURRENT_SOURCE_DIR}/ProjectApolloConfigurator/ProjectApolloConfigurator.rc
  )

  target_link_libraries(ProjectApolloConfigurator PRIVATE
    dinput8 dxguid User32 Gdi32 WS2_32)
endif()
