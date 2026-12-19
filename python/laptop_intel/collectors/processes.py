import time, psutil

def collect_processes(interval=0.4):
    for p in psutil.process_iter():
        try: p.cpu_percent(None)
        except psutil.Error: pass
    time.sleep(interval); logical=max(psutil.cpu_count(logical=True) or 1,1); rows=[]
    for p in psutil.process_iter():
        try:
            with p.oneshot():
                mi=p.memory_info(); cpu=p.cpu_percent(None)
                rows.append({'pid':p.pid,'ppid':p.ppid(),'name':p.name(),'status':p.status(),'threads':p.num_threads(),'cpu_percent_raw':round(cpu,2),'cpu_percent_machine':round(cpu/logical,2),'rss_bytes':mi.rss,'vms_bytes':mi.vms,'created_unix':p.create_time()})
        except (psutil.NoSuchProcess,psutil.AccessDenied,psutil.ZombieProcess): pass
    return sorted(rows,key=lambda x:x['cpu_percent_raw'],reverse=True)
