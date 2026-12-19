import time
import psutil

def collect_processes(interval: float = 0.4):
    # Keep the same Process objects for both samples; new objects would return zero
    # on their first cpu_percent(None) call.
    tracked=[]
    for process in psutil.process_iter():
        try:
            process.cpu_percent(None)
            tracked.append(process)
        except (psutil.NoSuchProcess,psutil.AccessDenied):
            continue
    time.sleep(max(0.0,interval))
    logical=max(psutil.cpu_count(logical=True) or 1,1)
    rows=[]
    for process in tracked:
        try:
            with process.oneshot():
                mi=process.memory_info(); cpu=process.cpu_percent(None)
                rows.append({'pid':process.pid,'ppid':process.ppid(),'name':process.name(),
                    'status':process.status(),'threads':process.num_threads(),
                    'cpu_percent_raw':round(cpu,2),'cpu_percent_machine':round(cpu/logical,2),
                    'rss_bytes':mi.rss,'vms_bytes':mi.vms,'created_unix':process.create_time()})
        except (psutil.NoSuchProcess,psutil.AccessDenied,psutil.ZombieProcess):
            continue
    return sorted(rows,key=lambda item:item['cpu_percent_raw'],reverse=True)
