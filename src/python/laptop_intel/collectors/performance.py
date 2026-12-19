import psutil
from datetime import datetime,timezone

def collect_performance():
    d,n=psutil.disk_io_counters(),psutil.net_io_counters()
    return {'timestamp_utc':datetime.now(timezone.utc).isoformat(),'cpu_percent':psutil.cpu_percent(interval=0.25),'per_cpu_percent':psutil.cpu_percent(interval=None,percpu=True),'disk_io':d._asdict() if d else None,'network_io':n._asdict() if n else None}
