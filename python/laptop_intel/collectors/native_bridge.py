import json,subprocess
from laptop_intel.config import NATIVE_EXE

def collect_native():
    if not NATIVE_EXE.exists(): return {'available':False,'reason':'Build native collector with CMake'}
    try:
        p=subprocess.run([str(NATIVE_EXE)],capture_output=True,text=True,timeout=10,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        if p.returncode: return {'available':False,'reason':p.stderr.strip() or f'exit {p.returncode}'}
        return {'available':True,'data':json.loads(p.stdout)}
    except (OSError,subprocess.TimeoutExpired,json.JSONDecodeError) as e: return {'available':False,'reason':str(e)}
