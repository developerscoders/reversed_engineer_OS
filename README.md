# Laptop Reverse Engineering OS

Read-only Windows 11 hardware and runtime inspection using Python + C++.

Collects firmware-reported platform identity, CPU capabilities/topology, memory, storage, Plug-and-Play devices, processes and performance. It cannot infer a complete physical motherboard schematic. Missing telemetry is reported as unavailable. No process injection, arbitrary process-memory reads, driver changes, registry edits or security bypasses.

## Layout
- `src/python/laptop_intel/collectors`: acquisition modules
- `src/python/laptop_intel/analyzers`: process relationships
- `src/python/laptop_intel/reporting`: JSON reports
- `src/python/laptop_intel/api`: local API/dashboard
- `src/python/laptop_intel/cli`: CLI
- `src/native`: C++ CPUID and Windows topology collectors
- `docs`, `tests`: methodology and tests

## Windows 11 setup
```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cmake -S . -B build -A x64
cmake --build build --config Release
$env:PYTHONPATH = 'src/python'
python -m laptop_intel.cli.main collect
uvicorn laptop_intel.api.app:app --host 127.0.0.1 --port 8000
```
Dashboard: http://127.0.0.1:8000 · API docs: /docs
Requires Python 3.10+, CMake 3.20+ and Visual Studio 2022 C++ Build Tools. Start non-elevated. Review serials and device IDs before sharing reports.
