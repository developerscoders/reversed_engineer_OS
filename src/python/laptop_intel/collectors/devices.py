from laptop_intel.collectors.cim import run_cim

def collect_devices():
    return run_cim(r'''Get-CimInstance Win32_PnPEntity | Select Name,PNPClass,Manufacturer,Status,ConfigManagerErrorCode,PNPDeviceID,DeviceID | ConvertTo-Json -Depth 4 -Compress''',timeout=35)
