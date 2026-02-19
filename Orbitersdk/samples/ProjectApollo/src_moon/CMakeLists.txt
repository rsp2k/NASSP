# src_moon/CMakeLists.txt
# Builds: ALSEP experiments, EASEP experiments, Flag, LEVA, LRV

# =============================================================================
# ALSEP experiment modules (each is a single source file)
# =============================================================================

nassp_add_module(AlsepLSM
  ${CMAKE_CURRENT_SOURCE_DIR}/AlsepLSM.cpp
)

nassp_add_module(AlsepPSE
  ${CMAKE_CURRENT_SOURCE_DIR}/AlsepPSE.cpp
)

nassp_add_module(AlsepRTG
  ${CMAKE_CURRENT_SOURCE_DIR}/AlsepRTG.cpp
)

nassp_add_module(AlsepSBnd
  ${CMAKE_CURRENT_SOURCE_DIR}/AlsepSBnd.cpp
)

nassp_add_module(AlsepSIDE
  ${CMAKE_CURRENT_SOURCE_DIR}/AlsepSIDE.cpp
)

nassp_add_module(AlsepStation
  ${CMAKE_CURRENT_SOURCE_DIR}/AlsepStation.cpp
)

nassp_add_module(AlsepSWS
  ${CMAKE_CURRENT_SOURCE_DIR}/AlsepSWS.cpp
)

# All ALSEP modules link XRSound
foreach(_alsep AlsepLSM AlsepPSE AlsepRTG AlsepSBnd AlsepSIDE AlsepStation AlsepSWS)
  if(XRSOUND_FOUND)
    target_link_libraries(${_alsep} PRIVATE XRSound)
  endif()
endforeach()

# =============================================================================
# EASEP experiment modules
# =============================================================================

nassp_add_module(EasepLR3
  ${CMAKE_CURRENT_SOURCE_DIR}/EasepLR3.cpp
)

nassp_add_module(EasepPSEP
  ${CMAKE_CURRENT_SOURCE_DIR}/EasepPSEP.cpp
)

nassp_add_module(EasepSWC
  ${CMAKE_CURRENT_SOURCE_DIR}/EasepSWC.cpp
)

foreach(_easep EasepLR3 EasepPSEP EasepSWC)
  if(XRSOUND_FOUND)
    target_link_libraries(${_easep} PRIVATE XRSound)
  endif()
endforeach()

# =============================================================================
# Flag (Flag.vcxproj -> ProjectApollo/Flag.dll)
# Lunar surface flag
# =============================================================================
nassp_add_module(Flag
  ${CMAKE_CURRENT_SOURCE_DIR}/flag.cpp
)

if(XRSOUND_FOUND)
  target_link_libraries(Flag PRIVATE XRSound)
endif()

# =============================================================================
# LEVA (LEVA.vcxproj -> ProjectApollo/LEVA.dll)
# Lunar EVA astronaut
# =============================================================================
nassp_add_module(LEVA
  ${CMAKE_CURRENT_SOURCE_DIR}/leva.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/CDK.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/OrbiterMath.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/tracer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/soundlib.cpp
)

if(XRSOUND_FOUND)
  target_link_libraries(LEVA PRIVATE XRSound)
endif()

# =============================================================================
# LRV (LRV.vcxproj -> ProjectApollo/LRV.dll)
# Lunar Roving Vehicle
# =============================================================================
nassp_add_module(LRV
  ${CMAKE_CURRENT_SOURCE_DIR}/LRV.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/CDK.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/OrbiterMath.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/tracer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/soundlib.cpp
)

if(XRSOUND_FOUND)
  target_link_libraries(LRV PRIVATE XRSound)
endif()
