# src_landing/CMakeLists.txt
# Builds: CMChute, FloatBag

# =============================================================================
# CMChute (CMChute.vcxproj -> ProjectApollo/CMChute.dll)
# Command Module parachute system
# =============================================================================
nassp_add_module(CMChute
  ${CMAKE_CURRENT_SOURCE_DIR}/CMChute.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/tracer.cpp
)

# =============================================================================
# FloatBag (FloatBag.vcxproj -> ProjectApollo/FloatBag.dll)
# CM flotation bags
# =============================================================================
nassp_add_module(FloatBag
  ${CMAKE_CURRENT_SOURCE_DIR}/FloatBag.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/tracer.cpp
)
