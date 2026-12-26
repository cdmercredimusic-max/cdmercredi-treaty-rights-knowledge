import concurrent.futures,json,urllib.request,datetime
from pathlib import Path
sources=json.loads(Path('sources.json').read_text())
def check(s):
 try:
  req=urllib.request.Request(s['url'],headers={'User-Agent':'CDMercredi educational source monitor/1.0'})
  with urllib.request.urlopen(req,timeout=5) as r: return 200<=r.status<400
 except Exception: return False
with concurrent.futures.ThreadPoolExecutor(max_workers=15) as pool:
 results=list(pool.map(check,sources))
Path('source-status.json').write_text(json.dumps({'date':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M'),'reachable':sum(results),'total':len(sources)}))
