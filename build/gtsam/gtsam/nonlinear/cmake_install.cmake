# Install script for directory: /home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear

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
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/include/gtsam/nonlinear" TYPE FILE FILES
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/AdaptAutoDiff.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/CustomFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/DoglegOptimizer.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/DoglegOptimizerImpl.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/Expression-inl.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/Expression.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/ExpressionFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/ExpressionFactorGraph.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/ExtendedKalmanFilter-inl.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/ExtendedKalmanFilter.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/FunctorizedFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/GaussNewtonOptimizer.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/GncOptimizer.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/GncParams.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/GraphvizFormatting.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/ISAM2-impl.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/ISAM2.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/ISAM2Clique.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/ISAM2Params.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/ISAM2Result.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/ISAM2UpdateParams.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/LevenbergMarquardtOptimizer.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/LevenbergMarquardtParams.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/LinearContainerFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/Marginals.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/NonlinearConjugateGradientOptimizer.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/NonlinearEquality.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/NonlinearFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/NonlinearFactorGraph.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/NonlinearISAM.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/NonlinearOptimizer.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/NonlinearOptimizerParams.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/PriorFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/Symbol.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/Values-inl.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/Values.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/WhiteNoiseFactor.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/expressionTesting.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/expressions.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/factorTesting.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/nonlinearExceptions.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/utilities.h"
    )
endif()

if("x${CMAKE_INSTALL_COMPONENT}x" STREQUAL "xUnspecifiedx" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/include/gtsam/nonlinear/internal" TYPE FILE FILES
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/internal/CallRecord.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/internal/ExecutionTrace.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/internal/ExpressionNode.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/internal/JacobianMap.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/internal/LevenbergMarquardtState.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/nonlinear/internal/NonlinearOptimizerState.h"
    )
endif()

if(NOT CMAKE_INSTALL_LOCAL_ONLY)
  # Include the install script for each subdirectory.
  include("/home/yu/Desktop/workspace/ackerman_ws/build/gtsam/gtsam/nonlinear/tests/cmake_install.cmake")

endif()

