# At LEAST 2.8 but newer is better
cmake_minimum_required(VERSION 3.2 FATAL_ERROR)
project(clean_lanelet2 VERSION 1.1.1 LANGUAGES CXX)

# Must use GNUInstallDirs to install libraries into correct
# locations on all platforms.
include(GNUInstallDirs)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED)

set(PYTHON_INSTALL_DIR "lib/python3/dist-packages")
# Targets that we develop here
add_subdirectory(Rosless-Lanelet2)
add_subdirectory(autoware_lanelet2_extension)
add_subdirectory(autoware_lanelet2_extension_python)
