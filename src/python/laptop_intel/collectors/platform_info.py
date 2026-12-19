import platform, psutil
from laptop_intel.collectors.cim import run_cim

def collect_platform():
    fw=run_cim(r'''$cs=Get-CimInstance Win32_ComputerSystem | Select Manufacturer,Model,SystemType,SystemFamily,SystemSKUNumber,TotalPhysicalMemory
$bios=Get-CimInstance Win32_BIOS | Select Manufacturer,SMBIOSBIOSVersion,ReleaseDate,SerialNumber
$board=Get-CimInstance Win32_BaseBoard | Select Manufacturer,Product,Version
[pscustomobject]@{ComputerSystem=$cs;BIOS=$bios;BaseBoard=$board} | ConvertTo-Json -Depth 5 -Compress''')
    return {'os':platform.platform(),'architecture':platform.machine(),'processor_label':platform.processor(),'logical_processors':psutil.cpu_count(logical=True),'physical_cores':psutil.cpu_count(logical=False),'firmware_platform':fw}
