cmake_minimum_required(VERSION 3.16)
project(ProjectApollo VERSION 8.0 LANGUAGES CXX C)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_POSITION_INDEPENDENT_CODE ON)

# Include our cmake modules
list(APPEND CMAKE_MODULE_PATH "${CMAKE_CURRENT_SOURCE_DIR}/cmake")
include(NasspPlatform)
include(NasspMacros)

# Find Orbiter SDK
include(FindOrbiterSDK)

add_subdirectory(Orbitersdk/samples/ProjectApollo)

# --- Install data files to the Orbiter tree ---
# Module .so/.dll install rules are in NasspMacros.cmake (per-target).
# Data files install to the Orbiter root alongside the modules.
install(DIRECTORY Config/ProjectApollo  DESTINATION "${ORBITER_ROOT}/Config")
install(DIRECTORY Meshes/ProjectApollo  DESTINATION "${ORBITER_ROOT}/Meshes")
install(DIRECTORY Textures/ProjectApollo DESTINATION "${ORBITER_ROOT}/Textures")
install(DIRECTORY Sound/ProjectApollo   DESTINATION "${ORBITER_ROOT}/Sound")
install(DIRECTORY Missions/ProjectApollo DESTINATION "${ORBITER_ROOT}/Missions")
install(DIRECTORY "Scenarios/Project Apollo - NASSP" DESTINATION "${ORBITER_ROOT}/Scenarios")
install(DIRECTORY Doc/ DESTINATION "${ORBITER_ROOT}/Doc/Project Apollo - NASSP")
