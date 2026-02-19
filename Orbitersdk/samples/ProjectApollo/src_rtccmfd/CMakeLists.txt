# src_rtccmfd/CMakeLists.txt
# Builds: ApolloRTCCMFD

# =============================================================================
# ApolloRTCCMFD (ApolloRTCCMFD.vcxproj -> ProjectApollo/ApolloRTCCMFD.dll)
# RTCC MFD — orbital mechanics, targeting, and mission planning display
# =============================================================================
nassp_add_module(ApolloRTCCMFD
  ${CMAKE_CURRENT_SOURCE_DIR}/AnalyticEphemerisGenerator.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/ApolloGeneralizedOpticsProgram.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/ApollomfdButtons.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/ApolloRTCCMFD.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/ApolloRTCCMFD_Display.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/ARCore.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/ARoapiModule.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/AscentRendezvousMonitor.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/CoastNumericalIntegrator.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/CSMLMGuidanceSim.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/EnckeIntegrator.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/EntryCalculations.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/GeneralizedIterator.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/GeneralPurposeManeuver.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/LDPP.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/LMGuidanceSim.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/LOITargeting.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/LunarTargetingProgram.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/LWP.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/OrbMech.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/ReentryNumericalIntegrator.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/RTCCDisplayFormatting.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/RTCC_EMSMISS.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/rtcc_intermediate_library_programs.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/rtcc_library_programs.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/RTCCModule.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/TLIGuidanceSim.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/TLIProcessor.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/TLMCC.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/TLTrajectoryComputers.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/TwoImpulseProcessor.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_launch/rtcc.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/thread.cpp
)

if(WIN32)
  target_link_libraries(ApolloRTCCMFD PRIVATE User32 Gdi32 WS2_32)
endif()
