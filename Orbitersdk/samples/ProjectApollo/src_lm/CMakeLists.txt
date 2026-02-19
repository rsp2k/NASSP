# src_lm/CMakeLists.txt
# Builds: LEM, Sat5LMDSC

# =============================================================================
# LEM (LEM.vcxproj -> ProjectApollo/LEM.dll)
# Lunar Module — full systems simulation
# =============================================================================
nassp_add_module(LEM
  # src_lm
  ${CMAKE_CURRENT_SOURCE_DIR}/CWEA_FlipFlop.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/LEMcomputer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lemconnector.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/LEM.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lemmesh.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lempanel.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lemswitches.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lemsystems.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lemvc.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lm_aca.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lm_aeaa.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lm_ags.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lm_aps.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lm_cwea.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lm_dps.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lm_ecs.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lm_eds.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lm_eps.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lm_lr.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/LMMalfunctionSimulation.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lm_programer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lm_rcs.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lm_rr.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lm_scea.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lmscs.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lm_telecom.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/lm_ttca.cpp
  # yaAGS (Abort Guidance System) — C source files
  ${CMAKE_CURRENT_SOURCE_DIR}/yaAGS/aea_engine.c
  ${CMAKE_CURRENT_SOURCE_DIR}/yaAGS/aea_engine_init.c
  ${CMAKE_CURRENT_SOURCE_DIR}/yaAGS/OutputAPI_AGS.c
  # src_aux
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/animations.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/BasicExcelVC6.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/CDK.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/Mission.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/OrbiterMath.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/tracer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/vesim.cpp
  # src_mfd
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_mfd/MFDconnector.cpp
  # src_rtccmfd
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/OrbMech.cpp
  # src_sys
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/apolloguidance.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/cautionwarning.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/cdu.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/checklistController.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/checklistControllerHelpers.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/connector.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/DelayTimer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/dsky.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/dskyinterface.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/FDAI.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/imu.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/imulog.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/imumath.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/inertial.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/Malfunction.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/MalfunctionSimulation.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/MechanicalAccelerometer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/missiontimer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/ORDEAL.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/payload.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/powersource.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/pyro.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/soundevents.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/soundlib.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/thread.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/toggleswitch.cpp
)

target_include_directories(LEM PRIVATE
  "${CMAKE_CURRENT_SOURCE_DIR}/yaAGS"
)

target_link_libraries(LEM PRIVATE PanelSDK yaAGC OpenGL::GL OpenGL::GLU)

if(WIN32)
  target_sources(LEM PRIVATE ${CMAKE_CURRENT_SOURCE_DIR}/LEMResources.rc)
  target_link_libraries(LEM PRIVATE
    dsound winmm dinput8 dxguid WS2_32 User32 Gdi32)
endif()

if(XRSOUND_FOUND)
  target_link_libraries(LEM PRIVATE XRSound)
endif()

# =============================================================================
# Sat5LMDSC (Sat5LMDSC.vcxproj -> ProjectApollo/Sat5LMDSC.dll)
# LM descent stage (jettisoned on lunar surface)
# =============================================================================
nassp_add_module(Sat5LMDSC
  ${CMAKE_CURRENT_SOURCE_DIR}/Sat5LMDSC.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/Mission.cpp
)
