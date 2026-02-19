# src_launch/CMakeLists.txt
# Builds: MCC, LC34, LC37, LCC, ML, MSS, Crawler, VAB, Floodlight

# Shared RTCC/orbital-mechanics sources used by both MCC and ApolloRTCCMFD.
# Collected here to avoid repeating the list.
set(RTCC_ORBITAL_SOURCES
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/AnalyticEphemerisGenerator.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/ApolloGeneralizedOpticsProgram.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/AscentRendezvousMonitor.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/CoastNumericalIntegrator.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/CSMLMGuidanceSim.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/EnckeIntegrator.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/EntryCalculations.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/GeneralizedIterator.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/GeneralPurposeManeuver.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/LDPP.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/LMGuidanceSim.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/LOITargeting.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/LunarTargetingProgram.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/LWP.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/OrbMech.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/ReentryNumericalIntegrator.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/RTCCDisplayFormatting.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/RTCC_EMSMISS.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/rtcc_intermediate_library_programs.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/rtcc_library_programs.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/RTCCModule.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/TLIGuidanceSim.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/TLIProcessor.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/TLMCC.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/TLTrajectoryComputers.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/TwoImpulseProcessor.cpp
)

# =============================================================================
# MCC (MCC.vcxproj -> ProjectApollo/MCC.dll)
# Mission Control Center vessel — RTCC trajectory computation
# =============================================================================
nassp_add_module(MCC
  ${CMAKE_CURRENT_SOURCE_DIR}/mcc.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/mccvc.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/mccvessel.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/MCC_Calculations.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/MCC_Mission_B.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/MCC_Mission_C.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/MCC_Mission_C_PRIME.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/MCC_Mission_D.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/MCC_Mission_F.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/MCC_Mission_G.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/MCC_Mission_H1.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/MCC_Mission_SL.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/rtcc.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/RTCC_Mission_B.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/RTCC_Mission_Calculations.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/RTCC_Mission_C.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/RTCC_Mission_C_PRIME.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/RTCC_Mission_D.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/RTCC_Mission_F.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/RTCC_Mission_G.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/RTCC_Mission_H1.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/RTCC_Mission_SL.cpp
  ${RTCC_ORBITAL_SOURCES}
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/Mission.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/thread.cpp
)

target_link_libraries(MCC PRIVATE PanelSDK OpenGL::GL OpenGL::GLU)

if(WIN32)
  target_link_libraries(MCC PRIVATE
    dsound winmm dinput8 dxguid WS2_32 User32 Gdi32)
  if(LUA_LIB)
    target_link_libraries(MCC PRIVATE "${LUA_LIB}")
  endif()
endif()

if(LUA_INCLUDE_DIR)
  target_include_directories(MCC PRIVATE "${LUA_INCLUDE_DIR}")
endif()

# Shared launch-pad umbilical/ESE sources used by LC34, LC37, ML
set(UMBILICAL_SOURCES
  ${CMAKE_CURRENT_SOURCE_DIR}/IU_ESE.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/IUUmbilical.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/IUUmbilicalInterface.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/RCA110A.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/SCMUmbilical.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/SI_ESE.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/SIB_ESE.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/TailUmbilical.cpp
)

# =============================================================================
# LC34 (LC34.vcxproj -> ProjectApollo/LC34.dll)
# Launch Complex 34 (Saturn 1B pad)
# =============================================================================
nassp_add_module(LC34
  ${CMAKE_CURRENT_SOURCE_DIR}/LC34.cpp
  ${UMBILICAL_SOURCES}
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/tracer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/soundlib.cpp
)

if(XRSOUND_FOUND)
  target_link_libraries(LC34 PRIVATE XRSound)
endif()

# =============================================================================
# LC37 (LC37.vcxproj -> ProjectApollo/LC37.dll)
# Launch Complex 37 (Saturn 1B pad)
# =============================================================================
nassp_add_module(LC37
  ${CMAKE_CURRENT_SOURCE_DIR}/LC37.cpp
  ${UMBILICAL_SOURCES}
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/soundlib.cpp
)

if(XRSOUND_FOUND)
  target_link_libraries(LC37 PRIVATE XRSound)
endif()

# =============================================================================
# ML (ML.vcxproj -> ProjectApollo/ML.dll)
# Mobile Launcher
# =============================================================================
nassp_add_module(ML
  ${CMAKE_CURRENT_SOURCE_DIR}/ML.cpp
  ${UMBILICAL_SOURCES}
  ${CMAKE_CURRENT_SOURCE_DIR}/SIC_ESE.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/TSMUmbilical.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/tracer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/soundlib.cpp
)

if(XRSOUND_FOUND)
  target_link_libraries(ML PRIVATE XRSound)
endif()

# =============================================================================
# LCC (LCC.vcxproj -> ProjectApollo/LCC.dll)
# Launch Control Center MFD
# =============================================================================
nassp_add_module(LCC
  ${CMAKE_CURRENT_SOURCE_DIR}/LCC.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/LCCMFDButtons.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/LCC_MFD.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/RCA110A.cpp
)

if(WIN32)
  target_link_libraries(LCC PRIVATE User32 Gdi32)
endif()

# =============================================================================
# MSS (MSS.vcxproj -> ProjectApollo/MSS.dll)
# Mobile Service Structure
# =============================================================================
nassp_add_module(MSS
  ${CMAKE_CURRENT_SOURCE_DIR}/MSS.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/tracer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/soundlib.cpp
)

if(XRSOUND_FOUND)
  target_link_libraries(MSS PRIVATE XRSound)
endif()

# =============================================================================
# Crawler (Crawler.vcxproj -> ProjectApollo/Crawler.dll)
# Crawler-transporter
# =============================================================================
nassp_add_module(Crawler
  ${CMAKE_CURRENT_SOURCE_DIR}/Crawler.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/tracer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/soundlib.cpp
)

if(XRSOUND_FOUND)
  target_link_libraries(Crawler PRIVATE XRSound)
endif()

# =============================================================================
# VAB (VAB.vcxproj -> ProjectApollo/VAB.dll)
# Vehicle Assembly Building
# =============================================================================
nassp_add_module(VAB
  ${CMAKE_CURRENT_SOURCE_DIR}/VAB.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/VABAnimations.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/tracer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/soundlib.cpp
)

if(XRSOUND_FOUND)
  target_link_libraries(VAB PRIVATE XRSound)
endif()

# =============================================================================
# Floodlight (Floodlight.vcxproj -> ProjectApollo/Floodlight.dll)
# Pad floodlights
# =============================================================================
nassp_add_module(Floodlight
  ${CMAKE_CURRENT_SOURCE_DIR}/Floodlight.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/tracer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/soundlib.cpp
)

if(XRSOUND_FOUND)
  target_link_libraries(Floodlight PRIVATE XRSound)
endif()
