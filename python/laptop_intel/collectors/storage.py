import psutil
from laptop_intel.collectors.cim import run_cim

def collect_storage():
    disks=run_cim(r'''Get-CimInstance Win32_DiskDrive | Select Index,Model,Manufacturer,InterfaceType,MediaType,Size,FirmwareRevision,PNPDeviceID | ConvertTo-Json -Compress''')
    parts=run_cim(r'''Get-CimInstance Win32_DiskPartition | Select DiskIndex,Index,Name,Type,Size,BootPartition,PrimaryPartition | ConvertTo-Json -Compress''')
    volumes=[]
    for p in psutil.disk_partitions(all=False):
        try:
            u=psutil.disk_usage(p.mountpoint); volumes.append({'device':p.device,'mountpoint':p.mountpoint,'filesystem':p.fstype,'total_bytes':u.total,'used_bytes':u.used,'free_bytes':u.free,'percent_used':u.percent})
        except (OSError,PermissionError): pass
    return {'physical_disks':disks,'partitions':parts,'volumes':volumes}
