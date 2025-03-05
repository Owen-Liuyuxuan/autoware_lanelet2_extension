cmake_minimum_required(VERSION 3.5.1)
project(lanelet2_python VERSION 1.1.1)

# Specify C++ standard and ensure PIC is enabled
set(CMAKE_CXX_STANDARD 14)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_POSITION_INDEPENDENT_CODE ON)

# Find Boost with Python component
find_package(Boost REQUIRED COMPONENTS python system filesystem)
find_package(PythonLibs REQUIRED)

# Handle GeographicLib specially to avoid conflicts
if(NOT TARGET GeographicLib)
    find_package(GeographicLib REQUIRED)
endif()

# Define unique module names for each source file
set_source_files_properties(
    python_api/core.cpp
    PROPERTIES COMPILE_DEFINITIONS "PYTHON_API_MODULE_NAME=core"
)
set_source_files_properties(
    python_api/geometry.cpp
    PROPERTIES COMPILE_DEFINITIONS "PYTHON_API_MODULE_NAME=geometry"
)
set_source_files_properties(
    python_api/io.cpp
    PROPERTIES COMPILE_DEFINITIONS "PYTHON_API_MODULE_NAME=io"
)
set_source_files_properties(
    python_api/matching.cpp
    PROPERTIES COMPILE_DEFINITIONS "PYTHON_API_MODULE_NAME=matching"
)
set_source_files_properties(
    python_api/projection.cpp
    PROPERTIES COMPILE_DEFINITIONS "PYTHON_API_MODULE_NAME=projection"
)
set_source_files_properties(
    python_api/routing.cpp
    PROPERTIES COMPILE_DEFINITIONS "PYTHON_API_MODULE_NAME=routing"
)
set_source_files_properties(
    python_api/traffic_rules.cpp
    PROPERTIES COMPILE_DEFINITIONS "PYTHON_API_MODULE_NAME=traffic_rules"
)

# Collect source files
file(GLOB PYTHON_API_SOURCES
    "python_api/*.cpp"
)

# Create the Python module library
add_library(${PROJECT_NAME} SHARED
    ${PYTHON_API_SOURCES}
)

# Set the output name and properties
set_target_properties(${PROJECT_NAME} PROPERTIES
    PREFIX ""
    OUTPUT_NAME "lanelet2"
    LIBRARY_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/lib/python3/dist-packages/lanelet2
)

# Include directories with proper visibility
target_include_directories(${PROJECT_NAME} PRIVATE
    $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
    $<INSTALL_INTERFACE:include>
    ${Boost_INCLUDE_DIRS}
    ${PYTHON_INCLUDE_DIRS}
)

# Link against dependencies with PRIVATE visibility
target_link_libraries(${PROJECT_NAME} PRIVATE
    ${Boost_LIBRARIES}
    ${PYTHON_LIBRARIES}
    lanelet2_core
    lanelet2_io
    lanelet2_routing
    lanelet2_traffic_rules
    lanelet2_projection
    lanelet2_matching
)

# Installation rules
install(TARGETS ${PROJECT_NAME}
    LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}
)
