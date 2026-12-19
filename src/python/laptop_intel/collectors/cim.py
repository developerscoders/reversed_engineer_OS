import json, subprocess

def run_cim(script, timeout=25):
    try:
        p=subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',script],capture_output=True,text=True,timeout=timeout,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        if p.returncode: return {'available':False,'error':p.stderr.strip()}
        data=json.loads(p.stdout) if p.stdout.strip() else []
        return {'available':True,'data':data if isinstance(data,list) else [data]}
    except (OSError,subprocess.TimeoutExpired,json.JSONDecodeError) as e: return {'available':False,'error':str(e)}
