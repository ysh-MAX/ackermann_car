# Install script for directory: /home/yu/Desktop/workspace/ackerman_ws/gtsam/cmake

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
  list(APPEND CMAKE_ABSOLUTE_DESTINATION_FILES
   "/home/yu/Desktop/workspace/ackerman_ws/install/gtsam/lib/cmake/GTSAMCMakeTools/GTSAMCMakeToolsConfig.cmake;/home/yu/Desktop/workspace/ackerman_ws/install/gtsam/lib/cmake/GTSAMCMakeTools/Config.cmake.in;/home/yu/Desktop/workspace/ackerman_ws/install/gtsam/lib/cmake/GTSAMCMakeTools/dllexport.h.in;/home/yu/Desktop/workspace/ackerman_ws/install/gtsam/lib/cmake/GTSAMCMakeTools/GtsamBuildTypes.cmake;/home/yu/Desktop/workspace/ackerman_ws/install/gtsam/lib/cmake/GTSAMCMakeTools/GtsamMakeConfigFile.cmake;/home/yu/Desktop/workspace/ackerman_ws/install/gtsam/lib/cmake/GTSAMCMakeTools/GtsamTesting.cmake;/home/yu/Desktop/workspace/ackerman_ws/install/gtsam/lib/cmake/GTSAMCMakeTools/GtsamPrinting.cmake;/home/yu/Desktop/workspace/ackerman_ws/install/gtsam/lib/cmake/GTSAMCMakeTools/FindNumPy.cmake;/home/yu/Desktop/workspace/ackerman_ws/install/gtsam/lib/cmake/GTSAMCMakeTools/README.html")
  if(CMAKE_WARN_ON_ABSOLUTE_INSTALL_DESTINATION)
    message(WARNING "ABSOLUTE path INSTALL DESTINATION : ${CMAKE_ABSOLUTE_DESTINATION_FILES}")
  endif()
  if(CMAKE_ERROR_ON_ABSOLUTE_INSTALL_DESTINATION)
    message(FATAL_ERROR "ABSOLUTE path INSTALL DESTINATION forbidden (by caller): ${CMAKE_ABSOLUTE_DESTINATION_FILES}")
  endif()
  file(INSTALL DESTINATION "/home/yu/Desktop/workspace/ackerman_ws/install/gtsam/lib/cmake/GTSAMCMakeTools" TYPE FILE FILES
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/cmake/GTSAMCMakeToolsConfig.cmake"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/cmake/Config.cmake.in"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/cmake/dllexport.h.in"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/cmake/GtsamBuildTypes.cmake"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/cmake/GtsamMakeConfigFile.cmake"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/cmake/GtsamTesting.cmake"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/cmake/GtsamPrinting.cmake"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/cmake/FindNumPy.cmake"
    "/home/yu/Desktop/workspace/ackerman_ws/gtsam/cmake/README.html"
    )
endif()

