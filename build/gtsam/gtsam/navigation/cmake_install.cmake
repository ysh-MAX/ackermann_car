# Install script for directory: /home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation

# Set the install prefix
if(NOT DEFINED CMAKE_INSTALL_PREFIX)
  set(CMAKE_INSTALL_PREFIX "/home/yu/Desktop/workspace/ackerman_ws/install/gtsam")
endif()
string(REGEX REPLACE "/$" "" CMAKE_INSTALL_PREFIX "${CMAKE_INSTALL_PREFIX}")

# Set the install configuration name.
if(NOT DEFINED CMAKE_INSTALL_CONFIG_NAME)
  if(BUILD_TYPE)
    string(REGEX REPLACE "^[^A-Za-z0-9_]+" ""
           CMAKE_INSTALL_CONFIG_NAME "${BUILD_TYPE}")
  else()
    set(CMAKE_INSTALL_CONFIG_NAME "Release")
  endif()
  message(STATUS "Install configuration: \"${CMAKE_INSTALL_CONFIG_NAME}\"")
endif()

# Set the component getting installed.
if(NOT CMAKE_INSTALL_COMPONENT)
  if(COMPONENT)
    message(STATUS "Install component: \"${COMPONENT}\"")
    set(CMAKE_INSTALL_COMPONENT "${COMPONENT}")
  else()
    set(CMAKE_INSTALL_COMPONENT)
  endif()
endif()

# Install shared libraries without execute permission?
if(NOT DEFINED CMAKE_INSTALL_SO_NO_EXE)
  set(CMAKE_INSTALL_SO_NO_EXE "1")
endif()

# Is this installation the result of a crosscompile?
if(NOT DEFINED CMAKE_CROSSCOMPILING)
  set(CMAKE_CROSSCOMPILING "FALSE")
endif()

# Set default install directory permissions.
if(NOT DEFINED CMAKE_OBJDUMP)
  set(CMAKE_OBJDUMP "/usr/bin/objdump")
endif()

if("x${CMAKE_INSTALL_COMPONENT}x" STREQUAL "xUnspecifiedx" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/include/gtsam/navigation" TYPE FILE FILES
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/AHRSFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/AttitudeFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/BarometricFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/CombinedImuFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/ConstantVelocityFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/GPSFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/ImuBias.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/ImuFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/MagFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/MagPoseFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/ManifoldPreintegration.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/NavState.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/PreintegratedRotation.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/PreintegrationBase.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/PreintegrationParams.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/Scenario.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/ScenarioRunner.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/TangentPreintegration.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/navigation/expressions.h"
    )
endif()

if(NOT CMAKE_INSTALL_LOCAL_ONLY)
  # Include the install script for each subdirectory.
  include("/home/yu/Desktop/workspace/ackerman_ws/build/gtsam/gtsam/navigation/tests/cmake_install.cmake")

endif()

