import argparse,json
from pathlib import Path
def due(items):
 out=[]
 for i in items:
  left=int(i['next_service_km'])-int(i['odometer_km']); out.append({**i,'km_left':left,'state':'due' if left<=0 else 'soon' if left<=500 else 'ok'})
 return sorted(out,key=lambda r:r['km_left'])
def main():
 p=argparse.ArgumentParser();p.add_argument('due');p.add_argument('file',type=Path);x=p.parse_args();print(json.dumps(due(json.loads(x.file.read_text(encoding='utf-8'))),ensure_ascii=False,indent=2))
if __name__=='__main__':main()
