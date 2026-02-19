# src_mfd/CMakeLists.txt
# Builds: ProjectApolloMFD

# =============================================================================
# ProjectApolloMFD (ProjectApolloMFD.vcxproj -> ProjectApollo/ProjectApolloMFD.dll)
# Primary MFD interface and checklist display
# =============================================================================
nassp_add_module(ProjectApolloMFD
  ${CMAKE_CURRENT_SOURCE_DIR}/MFDconnector.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/ProjectApolloChecklistMFD.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/ProjectApolloMFDButtons.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/ProjectApolloMFD.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/ProjectApolloPlugin.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/OrbMech.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/connector.cpp
)

if(WIN32)
  target_sources(ProjectApolloMFD PRIVATE ${CMAKE_CURRENT_SOURCE_DIR}/MFDResources.rc)
  target_link_libraries(ProjectApolloMFD PRIVATE User32 Gdi32 WS2_32)
endif()
