cmake_minimum_required(VERSION 3.16)
project(ProjectApollo VERSION 8.0 LANGUAGES CXX C)

set(CMAKE_CXX_STANDARD 14)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_POSITION_INDEPENDENT_CODE ON)

# Include our cmake modules
list(APPEND CMAKE_MODULE_PATH "${CMAKE_CURRENT_SOURCE_DIR}/cmake")
include(NasspPlatform)
include(NasspMacros)

# Find Orbiter SDK
include(FindOrbiterSDK)

add_subdirectory(Orbitersdk/samples/ProjectApollo)
