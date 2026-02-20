# FindOrbiterSDK.cmake
# Locates the Orbiter SDK, XRSound, and Lua 5.1 within the Orbiter installation tree.
#
# On Linux this targets TheGondos' Orbiter fork where libraries are .so files.
# On Windows it targets the original Orbiter 2016 with .lib files.
#
# Variables accepted:
#   ORBITER_ROOT      - Root of the Orbiter source/installation
#   ORBITER_BUILD_DIR - Orbiter out-of-tree build directory (Linux; contains .a/.so)
#
# Variables set:
#   ORBITER_ROOT       - Root of the Orbiter installation
#   ORBITER_SDK_DIR    - Orbiter SDK include directory
#   ORBITER_LIB_DIR    - Orbiter SDK library directory
#   ORBITER_MODULE_DIR - Where compiled modules are installed
#
# Imported targets created:
#   OrbiterSDK  - Interface library for Orbiter SDK headers + link libs
#   XRSound     - Interface library for XRSound (if found)

# --- Locate Orbiter root ---
if(NOT DEFINED ORBITER_ROOT)
  # NASSP is expected to live inside the Orbiter tree
  get_filename_component(_parent "${CMAKE_SOURCE_DIR}" DIRECTORY)
  if(EXISTS "${_parent}/Orbitersdk/include/Orbitersdk.h")
    set(ORBITER_ROOT "${_parent}" CACHE PATH "Orbiter installation root")
  elseif(EXISTS "${CMAKE_SOURCE_DIR}/Orbitersdk/include/Orbitersdk.h")
    set(ORBITER_ROOT "${CMAKE_SOURCE_DIR}" CACHE PATH "Orbiter installation root")
  else()
    message(FATAL_ERROR
      "Cannot find Orbiter SDK. Set ORBITER_ROOT to your Orbiter installation directory.")
  endif()
endif()

# --- Locate Orbiter build directory (Linux out-of-tree builds) ---
if(NOT DEFINED ORBITER_BUILD_DIR)
  if(EXISTS "${ORBITER_ROOT}/build/Src/Orbitersdk/libOrbitersdk.a")
    set(ORBITER_BUILD_DIR "${ORBITER_ROOT}/build" CACHE PATH "Orbiter build directory")
  endif()
endif()

set(ORBITER_SDK_DIR "${ORBITER_ROOT}/Orbitersdk/include" CACHE PATH "Orbiter SDK include directory")
set(ORBITER_MODULE_DIR "${ORBITER_ROOT}/Modules" CACHE PATH "Orbiter modules directory")
set(ORBITER_LIB_DIR "${ORBITER_ROOT}/Orbitersdk/lib" CACHE PATH "Orbiter SDK library directory")

# --- OrbiterSDK imported target ---
add_library(OrbiterSDK INTERFACE)
target_include_directories(OrbiterSDK INTERFACE "${ORBITER_SDK_DIR}")

if(WIN32)
  find_library(ORBITER_LIB orbiter PATHS "${ORBITER_LIB_DIR}" NO_DEFAULT_PATH)
  find_library(ORBITERSDK_LIB orbitersdk PATHS "${ORBITER_LIB_DIR}" NO_DEFAULT_PATH)
  target_link_libraries(OrbiterSDK INTERFACE "${ORBITER_LIB}" "${ORBITERSDK_LIB}")
else()
  # Linux (TheGondos' fork) — search build directory first, then source tree
  find_library(ORBITERSDK_LIB NAMES Orbitersdk OrbiterSDK orbitersdk
    PATHS
      "${ORBITER_BUILD_DIR}/Src/Orbitersdk"
      "${ORBITER_ROOT}"
      "${ORBITER_LIB_DIR}"
    NO_DEFAULT_PATH)
  if(ORBITERSDK_LIB)
    target_link_libraries(OrbiterSDK INTERFACE "${ORBITERSDK_LIB}")
  else()
    message(WARNING
      "Orbiter SDK library not found. Modules will resolve symbols at load time.")
  endif()
endif()

# --- XRSound ---
find_path(XRSOUND_INCLUDE_DIR "XRSound.h"
  PATHS
    "${ORBITER_ROOT}/Orbitersdk/include"
    "${ORBITER_SDK_DIR}"
    "${ORBITER_ROOT}/Sound/XRSound/XRSound/src"
    "${ORBITER_ROOT}/XRSound"
  NO_DEFAULT_PATH)
find_library(XRSOUND_LIB NAMES XRSound XRSound_dll
  PATHS
    "${ORBITER_BUILD_DIR}/Sound/XRSound/XRSound/src"
    "${ORBITER_LIB_DIR}"
    "${ORBITER_ROOT}"
    "${ORBITER_ROOT}/XRSound"
  NO_DEFAULT_PATH)

if(XRSOUND_INCLUDE_DIR)
  add_library(XRSound INTERFACE)
  target_include_directories(XRSound INTERFACE "${XRSOUND_INCLUDE_DIR}")
  if(XRSOUND_LIB)
    target_link_libraries(XRSound INTERFACE "${XRSOUND_LIB}")
  endif()
  set(XRSOUND_FOUND TRUE)
else()
  set(XRSOUND_FOUND FALSE)
endif()

# --- Lua 5.1 ---
find_library(LUA_LIB NAMES lua5.1 lua51 lua
  PATHS
    "${ORBITER_BUILD_DIR}/Extern/lua-5.1.5"
    "${ORBITER_LIB_DIR}"
    "${ORBITER_ROOT}/Orbitersdk/lib/Lua"
    "${ORBITER_ROOT}"
  NO_DEFAULT_PATH)
find_path(LUA_INCLUDE_DIR "lua.h"
  PATHS
    "${ORBITER_BUILD_DIR}/Extern/lua-5.1.5/include"
    "${ORBITER_ROOT}/Extern/Lua/include"
    "${ORBITER_SDK_DIR}"
  NO_DEFAULT_PATH)

# --- Status ---
message(STATUS "Orbiter root: ${ORBITER_ROOT}")
message(STATUS "Orbiter SDK include: ${ORBITER_SDK_DIR}")
if(ORBITER_BUILD_DIR)
  message(STATUS "Orbiter build dir: ${ORBITER_BUILD_DIR}")
endif()
message(STATUS "Orbiter modules: ${ORBITER_MODULE_DIR}")
if(ORBITERSDK_LIB)
  message(STATUS "Orbiter SDK lib: ${ORBITERSDK_LIB}")
else()
  message(STATUS "Orbiter SDK lib: not found (will resolve at load time)")
endif()
if(XRSOUND_FOUND)
  message(STATUS "XRSound include: ${XRSOUND_INCLUDE_DIR}")
  if(XRSOUND_LIB)
    message(STATUS "XRSound lib: ${XRSOUND_LIB}")
  endif()
else()
  message(STATUS "XRSound: not found")
endif()
if(LUA_LIB)
  message(STATUS "Lua library: ${LUA_LIB}")
  if(LUA_INCLUDE_DIR)
    message(STATUS "Lua include: ${LUA_INCLUDE_DIR}")
  endif()
else()
  message(STATUS "Lua: not found")
endif()
