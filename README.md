# khwarizmipython

A Python interpreter for debugging scripts into the C++ of DateTime, Market and Instruments, in
the way `vtkpython` is used in VTK. It takes the same arguments as `python`, uses the installed
packages of the Python it was configured with, and imports `khwarizmi.datetime`,
`khwarizmi.market` and `khwarizmi.instruments` from this build tree.

The interpreter is XSigmaBind's (`xsigma_add_python_interpreter()`). This project builds the
three libraries and their bindings in one tree and points it at them.

## Requirements

- Sibling checkouts of `DateTime`, `Market`, `Instruments` and `XSigmaBind`.
- `pip install -e "../XSigmaBind[build]"`
- clang-cl, Ninja and `C:/LLVM/bin/libclang.dll`.
- A Numericals checkout at `../../work/Numericals`.

Paths and compiler are set in [CMakePresets.json](CMakePresets.json); change them there for
another machine. The presets are Windows only.

## Build

```powershell
cd PythonInterpreter
cmake --preset debug
cmake --build --preset debug --target khwarizmipython
ctest --preset debug
```

Use `relwithdebinfo` in place of `debug` for an optimized build with symbols.

## Use

```powershell
build\debug\khwarizmipython.exe script.py
build\debug\khwarizmipython.exe -m pytest ..\DateTime\Testing\Python
build\debug\khwarizmipython.exe -i        # REPL
```

## Debug

**VS Code** (with the C/C++ extension): open the `Lego` folder, set a breakpoint in a `.cpp`
file, open a Python script such as `examples/smoke.py`, and press F5 with
"khwarizmipython: current Python file".

**Visual Studio 2026**: run `vs2026.bat`. It generates the solution (preset `vs2026`, ClangCL),
builds it and opens it with `khwarizmipython` as the startup project. Set a breakpoint in a
library `.cpp` file and press F5: it runs [examples/debug_datetime.py](examples/debug_datetime.py).
For another script, change Project Properties > Debugging > Command Arguments. The preset
expects the Enterprise edition; change its `libclang` path for another one.

To debug a build made with the `debug` preset instead:
`devenv /debugexe build\debug\khwarizmipython.exe C:\path\script.py`

A breakpoint in a library stays unresolved until the script imports its module.

While stopped in C++, evaluate `python_stack()` in the Immediate window (Visual Studio) to
print the Python stack that led there. On a crash, the Python stack is printed by itself.

## Notes

- The libraries are linked statically, as in the wheels: each of the three modules has its own
  copy of the libraries it uses, including their global state.
- FpML support of DateTime is off in this build.
- After a change to a public header, the build regenerates the bindings.
