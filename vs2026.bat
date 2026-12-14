@echo off
rem Generates the Visual Studio 2026 solution, builds it and opens it: then press F5.
rem Uses the CMake that ships with Visual Studio, which marks the startup project.
setlocal
set "VS=%ProgramFiles%\Microsoft Visual Studio\18\Enterprise"
set "CMAKE=%VS%\Common7\IDE\CommonExtensions\Microsoft\CMake\CMake\bin\cmake.exe"
cd /d "%~dp0"
"%CMAKE%" --preset vs2026 || exit /b 1
"%CMAKE%" --build --preset vs2026 --target khwarizmipython || exit /b 1
start "" "%VS%\Common7\IDE\devenv.exe" "%~dp0build\vs2026\KhwarizmiPythonInterpreter.slnx"
