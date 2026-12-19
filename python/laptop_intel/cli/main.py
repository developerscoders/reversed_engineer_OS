import argparse,json
from laptop_intel.service import collect_inventory
from laptop_intel.reporting.json_report import write_report

def main():
    p=argparse.ArgumentParser(description='Read-only Windows laptop inventory'); p.add_argument('command',choices=['collect']); p.parse_args()
    data=collect_inventory(); print(json.dumps({'sections':list(data),'process_count':len(data['processes'])},indent=2)); print('Report:',write_report(data))
if __name__=='__main__': main()
