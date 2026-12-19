from datetime import datetime,timezone
from laptop_intel.collectors.platform_info import collect_platform
from laptop_intel.collectors.memory import collect_memory
from laptop_intel.collectors.storage import collect_storage
from laptop_intel.collectors.devices import collect_devices
from laptop_intel.collectors.processes import collect_processes
from laptop_intel.collectors.performance import collect_performance
from laptop_intel.collectors.native_bridge import collect_native

def collect_inventory():
    return {'schema_version':'1.0','collected_at_utc':datetime.now(timezone.utc).isoformat(),'platform':collect_platform(),'memory':collect_memory(),'storage':collect_storage(),'devices':collect_devices(),'processes':collect_processes(),'performance':collect_performance(),'native':collect_native()}
