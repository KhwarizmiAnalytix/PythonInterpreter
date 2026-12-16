# SPDX-FileCopyrightText: Copyright (c) 2025-2026 XSigma
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0 OR LicenseRef-Commercial

# khwarizmipython: a Python interpreter for debugging scripts into the C++ of DateTime, Market
# and Instruments (the role vtkpython has in VTK). The interpreter itself is XsigmaBind's
# (xsigma_add_python_interpreter); this project builds the three libraries and their Python
# bindings in one tree and points that interpreter at them. See README.md.
cmake_minimum_required(VERSION 3.20)
project(KhwarizmiPythonInterpreter LANGUAGES C CXX)
include(CTest)

# Static, like the wheels: each module links its own copy of the libraries.
set(BUILD_SHARED_LIBS OFF)
set(CMAKE_POSITION_INDEPENDENT_CODE ON)

get_filename_component(_default_root "${CMAKE_CURRENT_SOURCE_DIR}/.." ABSOLUTE)
set(KHWARIZMI_ROOT "${_default_root}"
    CACHE PATH "Directory holding the DateTime, Market and Instruments checkouts"
)

# Found here, not only inside the libraries: imported targets are visible in the directory
# that finds them and below, and the interpreter is added in this directory.
find_package(Python3 REQUIRED COMPONENTS Interpreter Development.Module Development.Embed)

function(_python_cmake_dir out_var)
  execute_process(
    COMMAND "${Python3_EXECUTABLE}" -m ${ARGN}
    OUTPUT_VARIABLE _dir
    OUTPUT_STRIP_TRAILING_WHITESPACE
    RESULT_VARIABLE _rc
    ERROR_QUIET
  )
  if(NOT _rc EQUAL 0)
    message(FATAL_ERROR "'${Python3_EXECUTABLE} -m ${ARGN}' failed. Run: "
                        "pip install -e \"${KHWARIZMI_ROOT}/XSigmaBind[build]\""
    )
  endif()
  set(${out_var} "${_dir}" PARENT_SCOPE)
endfunction()

if(NOT XsigmaBind_DIR)
  _python_cmake_dir(XsigmaBind_DIR xsigma_bind cmake-dir)
endif()
find_package(XsigmaBind 0.1 REQUIRED)
if(NOT pybind11_DIR)
  _python_cmake_dir(pybind11_DIR pybind11 --cmakedir)
endif()
set(PYBIND11_FINDPYTHON ON)
find_package(pybind11 3.0 CONFIG REQUIRED)

# In dependency order: each library finds the targets of the ones before it, and imports their
# binding models, so that a date or a day count is the same Python type in all three.
set(_libraries DateTime Market Instruments)
set(DATETIME_ENABLE_FPML OFF)
foreach(_library IN LISTS _libraries)
  string(TOUPPER "${_library}" _prefix)
  set(${_prefix}_ENABLE_BINDINGS ON)
  # A cache entry, so that it wins over the library's default and -D still wins over it.
  set(${_prefix}_BINDINGS_LANGUAGES python CACHE STRING "Languages of ${_prefix} bindings")
  set(${_prefix}_ENABLE_CACHE OFF)
  add_subdirectory("${KHWARIZMI_ROOT}/${_library}" "${_library}")
endforeach()

# <library>_PYTHON_DIR is set in the library's own directory; read it from there.
foreach(_library IN LISTS _libraries)
  get_target_property(_source_dir ${_library} SOURCE_DIR)
  get_directory_property(
    ${_library}_PYTHON_DIR DIRECTORY "${_source_dir}" DEFINITION ${_library}_PYTHON_DIR
  )
endforeach()

xsigma_add_python_interpreter(khwarizmipython ${_libraries})
if(NOT TARGET khwarizmipython)
  message(FATAL_ERROR "khwarizmipython needs a Python with a shared libpython")
endif()

# F5 in the Visual Studio solution (preset vs2026) runs the interpreter on this script.
set(KHWARIZMI_DEBUG_SCRIPT "${CMAKE_CURRENT_SOURCE_DIR}/examples/debug_datetime.py"
    CACHE FILEPATH "Python script that F5 runs in Visual Studio"
)
set_property(DIRECTORY PROPERTY VS_STARTUP_PROJECT khwarizmipython)
set_target_properties(
  khwarizmipython
  PROPERTIES VS_DEBUGGER_COMMAND_ARGUMENTS "\"${KHWARIZMI_DEBUG_SCRIPT}\""
             VS_DEBUGGER_WORKING_DIRECTORY "${CMAKE_CURRENT_SOURCE_DIR}"
)

if(BUILD_TESTING)
  add_test(NAME khwarizmipython_smoke
           COMMAND khwarizmipython "${CMAKE_CURRENT_SOURCE_DIR}/examples/smoke.py"
  )
  add_test(NAME khwarizmipython_redirect
           COMMAND khwarizmipython "${CMAKE_CURRENT_SOURCE_DIR}/Testing/Python/redirect.py"
  )
endif()
