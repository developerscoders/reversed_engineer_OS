import json
from datetime import datetime
from laptop_intel.config import REPORT_DIR

def write_report(data):
    REPORT_DIR.mkdir(parents=True,exist_ok=True); path=REPORT_DIR/f'inventory_{datetime.now():%Y%m%d_%H%M%S}.json'
    path.write_text(json.dumps(data,indent=2,default=str),encoding='utf-8'); return str(path)
