# src_saturn/CMakeLists.txt
# Builds: s1b, s1c, sii, SIVb, LES, ASTP, Sat1Abort1, Sat1Abort2,
#          Sat5Abort1, Sat5Abort2, Sat5Abort3

# =============================================================================
# SIVb (SIVb.vcxproj -> ProjectApollo/SIVb.dll)
# S-IVB third stage — largest target here, has IU + guidance
# =============================================================================
nassp_add_module(SIVb
  ${CMAKE_CURRENT_SOURCE_DIR}/sivb.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/sivbsystems.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/dcs.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/eds.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/FCC.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/IUAuxiliaryPowerDistributor.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/IUControlDistributor.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/IUControlSignalProcessor.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/iu.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/LVDA.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/LVDC.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lvimu.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/OrbMech.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/connector.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/DelayTimer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/inertial.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/powersource.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/pyro.cpp
)

target_link_libraries(SIVb PRIVATE PanelSDK OpenGL::GL OpenGL::GLU)

if(WIN32)
  target_link_libraries(SIVb PRIVATE User32 Gdi32)
endif()

if(XRSOUND_FOUND)
  target_link_libraries(SIVb PRIVATE XRSound)
endif()

if(LUA_LIB)
  target_link_libraries(SIVb PRIVATE "${LUA_LIB}")
endif()
if(LUA_INCLUDE_DIR)
  target_include_directories(SIVb PRIVATE "${LUA_INCLUDE_DIR}")
endif()

# =============================================================================
# s1b (s1b.vcxproj -> ProjectApollo/s1b.dll)
# Saturn 1B first stage
# =============================================================================
nassp_add_module(s1b
  ${CMAKE_CURRENT_SOURCE_DIR}/s1b.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/s1bsystems.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/connector.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/pyro.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/soundlib.cpp
)

target_link_libraries(s1b PRIVATE PanelSDK)

if(XRSOUND_FOUND)
  target_link_libraries(s1b PRIVATE XRSound)
endif()

# =============================================================================
# s1c (s1c.vcxproj -> ProjectApollo/s1c.dll)
# Saturn V S-IC first stage
# =============================================================================
nassp_add_module(s1c
  ${CMAKE_CURRENT_SOURCE_DIR}/s1c.cpp
)

# =============================================================================
# sii (sii.vcxproj -> ProjectApollo/sii.dll)
# Saturn V S-II second stage
# =============================================================================
nassp_add_module(sii
  ${CMAKE_CURRENT_SOURCE_DIR}/sii.cpp
)

# =============================================================================
# LES (LES.vcxproj -> ProjectApollo/LES.dll)
# Launch Escape System
# =============================================================================
nassp_add_module(LES
  ${CMAKE_CURRENT_SOURCE_DIR}/LES.cpp
)

# =============================================================================
# ASTP (ASTP.vcxproj -> ProjectApollo/ASTP.dll)
# Apollo-Soyuz Test Project docking module
# =============================================================================
nassp_add_module(ASTP
  ${CMAKE_CURRENT_SOURCE_DIR}/Astp.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/connector.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/payload.cpp
)

if(LUA_LIB)
  target_link_libraries(ASTP PRIVATE "${LUA_LIB}")
endif()
if(LUA_INCLUDE_DIR)
  target_include_directories(ASTP PRIVATE "${LUA_INCLUDE_DIR}")
endif()

# =============================================================================
# Abort modules
# =============================================================================

# Sat1Abort1 (Saturn 1B abort mode 1)
nassp_add_module(Sat1Abort1
  ${CMAKE_CURRENT_SOURCE_DIR}/Saturn1Abort.cpp
)

# Sat1Abort2 (Saturn 1B abort mode 2)
nassp_add_module(Sat1Abort2
  ${CMAKE_CURRENT_SOURCE_DIR}/Saturn1Abort2.cpp
)

# Sat5Abort1 (Saturn V abort mode 1)
nassp_add_module(Sat5Abort1
  ${CMAKE_CURRENT_SOURCE_DIR}/Sat5Abort1.cpp
)

# Sat5Abort2 (Saturn V abort mode 2)
nassp_add_module(Sat5Abort2
  ${CMAKE_CURRENT_SOURCE_DIR}/Sat5Abort2.cpp
)

# Sat5Abort3 (Saturn V abort mode 3 — includes SM jettison controller)
nassp_add_module(Sat5Abort3
  ${CMAKE_CURRENT_SOURCE_DIR}/Sat5Abort3.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_csm/smjc.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/DelayTimer.cpp
)
