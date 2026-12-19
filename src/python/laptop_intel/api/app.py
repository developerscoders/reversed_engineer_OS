from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from laptop_intel.service import collect_inventory
from laptop_intel.collectors.processes import collect_processes
from laptop_intel.analyzers.process_tree import build_process_tree
app=FastAPI(title='Laptop Reverse Engineering API',version='0.1.0')
@app.get('/',response_class=HTMLResponse)
def dashboard():
    return '''<!doctype html><html><head><meta charset="utf-8"><title>Laptop Intelligence</title><style>body{font:15px system-ui;background:#0b1220;color:#e5edf7;margin:40px}main{max-width:1000px;margin:auto}.card{background:#172235;border:1px solid #2b3c55;border-radius:12px;padding:18px;margin:12px 0}button{padding:10px 15px;border:0;border-radius:8px;background:#38bdf8;color:#07111e;font-weight:700}pre{white-space:pre-wrap;overflow-wrap:anywhere}</style></head><body><main><h1>Laptop Intelligence</h1><p>Windows 11 · Read-only hardware and process inventory</p><button onclick="load()">Collect inventory</button><div class="card"><h2>Inventory JSON</h2><pre id="out">Click Collect inventory.</pre></div><script>async function load(){let o=document.getElementById('out');o.textContent='Collecting...';try{let r=await fetch('/api/inventory');o.textContent=JSON.stringify(await r.json(),null,2)}catch(e){o.textContent=String(e)}}</script></main></body></html>'''
@app.get('/api/health')
def health(): return {'status':'ok','mode':'read-only'}
@app.get('/api/inventory')
def inventory(): return collect_inventory()
@app.get('/api/processes')
def processes(): return {'processes':collect_processes()}
@app.get('/api/process-tree')
def process_tree(): return {'tree':build_process_tree(collect_processes())}
