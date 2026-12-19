from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
REPORT_DIR=ROOT/'reports'
# CMake adds src/native as a subdirectory, so the executable is emitted here.
NATIVE_EXE=ROOT/'build'/'src'/'native'/'Release'/'laptop_native.exe'
