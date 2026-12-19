import psutil
from laptop_intel.collectors.cim import run_cim

def collect_memory():
    v,s=psutil.virtual_memory(),psutil.swap_memory()
    dimms=run_cim(r'''Get-CimInstance Win32_PhysicalMemory | Select BankLabel,DeviceLocator,Manufacturer,PartNumber,Capacity,Speed,ConfiguredClockSpeed,SMBIOSMemoryType,FormFactor | ConvertTo-Json -Compress''')
    return {'physical':{'total_bytes':v.total,'available_bytes':v.available,'used_bytes':v.used,'percent':v.percent},'virtual':{'total_bytes':s.total,'used_bytes':s.used,'percent':s.percent},'firmware_reported_modules':dimms}
