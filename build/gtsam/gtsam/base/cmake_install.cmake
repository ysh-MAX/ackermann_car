# Install script for directory: /home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base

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
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/include/gtsam/base" TYPE FILE FILES
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/ConcurrentMap.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/DSFMap.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/DSFVector.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/FastDefaultAllocator.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/FastList.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/FastMap.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/FastSet.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/FastVector.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/GenericValue.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/Group.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/Lie.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/Manifold.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/Matrix.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/MatrixSerialization.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/OptionalJacobian.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/ProductLieGroup.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/SymmetricBlockMatrix.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/Testable.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/TestableAssertions.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/ThreadsafeException.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/Value.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/Vector.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/VectorSerialization.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/VectorSpace.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/VerticalBlockMatrix.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/WeightedSampler.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/chartTesting.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/cholesky.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/concepts.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/debug.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/lieProxies.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/make_shared.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/numericalDerivative.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/serialization.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/serializationTestHelpers.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/testLie.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/timing.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/treeTraversal-inst.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/types.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/utilities.h"
    )
endif()

if("x${CMAKE_INSTALL_COMPONENT}x" STREQUAL "xUnspecifiedx" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/include/gtsam/base/treeTraversal" TYPE FILE FILES
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/treeTraversal/parallelTraversalTasks.h"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/gtsam/base/treeTraversal/statistics.h"
    )
endif()

if(NOT CMAKE_INSTALL_LOCAL_ONLY)
  # Include the install script for each subdirectory.
  include("/home/yu/Desktop/workspace/ackerman_ws/build/gtsam/gtsam/base/tests/cmake_install.cmake")

endif()

