# src_csm/CMakeLists.txt
# Builds: Saturn5, Saturn1b, sm, EVA

# Source files shared between Saturn5 and Saturn1b (from .vcxproj)
set(CSM_COMMON_SOURCES
  # src_csm
  ${CMAKE_CURRENT_SOURCE_DIR}/csmcautionwarning.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/CSMcomputer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/csmconnector.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/CSMMalfunctionSimulation.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/csmrcs.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/csmsensors.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/csm_telecom.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/dockingprobe.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/ecs.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/eps.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/rhc.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/satswitches.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/satsystems.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/saturn.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/saturnmesh.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/saturnpanel.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/saturnvc.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/sce.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/scs.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/secs.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/smjc.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/sps.cpp
  # src_aux
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/animations.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/BasicExcelVC6.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/CueCard.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/CueCardLocation.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/CueCardManager.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/Mission.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/tracer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/vesim.cpp
  # src_mfd
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_mfd/MFDconnector.cpp
  # src_rtccmfd
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_rtccmfd/OrbMech.cpp
  # src_saturn (shared IU/guidance)
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/canard.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/dcs.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/eds.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/FCC.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/IUAuxiliaryPowerDistributor.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/IUControlDistributor.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/IUControlSignalProcessor.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/iu.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/j2engine.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/LVDA.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/LVDC.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/lvimu.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/qball.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/siisystems.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/sivbsystems.cpp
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
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/powersource.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/pyro.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/soundevents.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/soundlib.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/thread.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/toggleswitch.cpp
)

# =============================================================================
# Saturn5 (Saturn5NASP.vcxproj -> ProjectApollo/Saturn5.dll)
# =============================================================================
nassp_add_module(Saturn5
  ${CSM_COMMON_SOURCES}
  # Saturn V-specific sources
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/s1csystems.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/sat5mesh.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/Saturn5.cpp
)

target_link_libraries(Saturn5 PRIVATE PanelSDK yaAGC OpenGL::GL OpenGL::GLU)

if(WIN32)
  target_sources(Saturn5 PRIVATE ${CMAKE_CURRENT_SOURCE_DIR}/Resources.rc)
  target_link_libraries(Saturn5 PRIVATE
    dsound winmm dinput8 dxguid WS2_32 User32 Gdi32)
  if(LUA_LIB)
    target_link_libraries(Saturn5 PRIVATE "${LUA_LIB}")
  endif()
endif()

if(XRSOUND_FOUND)
  target_link_libraries(Saturn5 PRIVATE XRSound)
endif()

if(LUA_INCLUDE_DIR)
  target_include_directories(Saturn5 PRIVATE "${LUA_INCLUDE_DIR}")
endif()

# =============================================================================
# Saturn1b (Saturn1b.vcxproj -> ProjectApollo/Saturn1b.dll)
# =============================================================================
nassp_add_module(Saturn1b
  ${CSM_COMMON_SOURCES}
  # Saturn 1B-specific sources
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/s1bsystems.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/sat1bmesh.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_saturn/Saturn1b.cpp
)

target_link_libraries(Saturn1b PRIVATE PanelSDK yaAGC OpenGL::GL OpenGL::GLU)

if(WIN32)
  target_sources(Saturn1b PRIVATE ${CMAKE_CURRENT_SOURCE_DIR}/Resources.rc)
  target_link_libraries(Saturn1b PRIVATE
    dsound winmm dinput8 dxguid WS2_32 User32 Gdi32)
  if(LUA_LIB)
    target_link_libraries(Saturn1b PRIVATE "${LUA_LIB}")
  endif()
endif()

if(XRSOUND_FOUND)
  target_link_libraries(Saturn1b PRIVATE XRSound)
endif()

if(LUA_INCLUDE_DIR)
  target_include_directories(Saturn1b PRIVATE "${LUA_INCLUDE_DIR}")
endif()

# =============================================================================
# sm (sm.vcxproj -> ProjectApollo/sm.dll)
# Service Module jettison vessel
# =============================================================================
nassp_add_module(sm
  ${CMAKE_CURRENT_SOURCE_DIR}/sm.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/smjc.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/DelayTimer.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_sys/soundlib.cpp
)

if(XRSOUND_FOUND)
  target_link_libraries(sm PRIVATE XRSound)
endif()

# =============================================================================
# EVA (EVA.vcxproj -> ProjectApollo/EVA.dll)
# Note: EVA.vcxproj compiles src_csm/eva.cpp, placed here with CSM sources
# =============================================================================
nassp_add_module(EVA
  ${CMAKE_CURRENT_SOURCE_DIR}/eva.cpp
  ${CMAKE_CURRENT_SOURCE_DIR}/../src_aux/tracer.cpp
)
