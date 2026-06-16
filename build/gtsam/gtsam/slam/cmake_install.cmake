# Install script for directory: /home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam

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
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/include/gtsam/slam" TYPE FILE FILES
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/AntiFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/BearingFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/BearingRangeFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/BetweenFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/BoundingConstraint.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/EssentialMatrixConstraint.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/EssentialMatrixFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/FrobeniusFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/GeneralSFMFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/InitializePose.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/InitializePose3.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/JacobianFactorQ.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/JacobianFactorQR.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/JacobianFactorSVD.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/KarcherMeanFactor-inl.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/KarcherMeanFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/OrientedPlane3Factor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/PoseRotationPrior.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/PoseTranslationPrior.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/PriorFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/ProjectionFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/RangeFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/ReferenceFrameFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/RegularImplicitSchurFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/RotateFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/SmartFactorBase.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/SmartFactorParams.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/SmartProjectionFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/SmartProjectionPoseFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/SmartProjectionRigFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/StereoFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/TriangulationFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/dataset.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/expressions.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/slam/lago.h"
    )
endif()

if(NOT CMAKE_INSTALL_LOCAL_ONLY)
  # Include the install script for each subdirectory.
  include("/home/yu/Desktop/workspace/ackerman_ws/build/gtsam/gtsam/slam/tests/cmake_install.cmake")

endif()

