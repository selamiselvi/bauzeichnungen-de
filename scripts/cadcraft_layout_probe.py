"""Isolated, repeatable CADCraft MCP probe. All CAD/PDF authoring uses tools/call."""
import argparse,json,subprocess,selectors
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('--cli',required=True);ap.add_argument('--font',required=True);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)

if (a.out/'probe-layout.dxf').exists():
 raise SystemExit('Probe output already exists; choose a new --out directory')

p=subprocess.Popen([a.cli,'mcp','--config-dir',''],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,bufsize=1)
sel=selectors.DefaultSelector();sel.register(p.stdout,selectors.EVENT_READ);log=[];seq=0

def rpc(method,params):
 global seq
 seq+=1;req={'jsonrpc':'2.0','id':seq,'method':method,'params':params};p.stdin.write(json.dumps(req)+'\n');p.stdin.flush()
 if not sel.select(30):raise TimeoutError(method)
 r=json.loads(p.stdout.readline());log.append({'request':req,'response':r})
 if r.get('id')!=seq or 'error' in r or r.get('result',{}).get('isError'):raise RuntimeError(r)
 return r['result']
def call(name,**kw):
 r=rpc('tools/call',{'name':name,'arguments':kw});texts=[c['text'] for c in r.get('content',[]) if c['type']=='text']
 if len(texts)==1:
  try:return json.loads(texts[0])
  except ValueError:return texts[0]
 return r
def ex(command,**kw):return call('execute',command=command,params=kw)
def snapshot(name):
 r=call('inspect_drawing',entities=True,limit=1000);(a.out/(name+'.json')).write_text(json.dumps(r,indent=2,ensure_ascii=False));return r
layers=set()
def layer(n,w=.18,col='#111111'):
 if n not in layers:ex('layer.new',name=n,color=col,lineweight=w,current=True);layers.add(n)
 else:ex('setvar',name='CLAYER',value=n)
def line(points):return ex('line',points=points)
def rect(x,y,w,h):return ex('pline',vertices=[[x,y],[x+w,y],[x+w,y+h],[x,y+h]],closed=True)
def txt(x,y,t,h=27):
 layer('TEXT',.18);return ex('text',at=[x,y],text=t,height=h)
def heading(x,y,t):txt(x,y,t,35)
def handle(r):
 assert isinstance(r,dict),r
 if 'handle' in r:return r['handle']
 assert len(r.get('handles',[]))==1,r
 return r['handles'][0]
def plot(name,scale):
 return ex('plot',path=str(a.out/name),device='CADCraft PDF',layout='Model',paper='A3',landscape=True,fit=False,scale='1:'+str(scale),center=True,lineweights=True,plotArea='window',window=[[0,0],[4200,2970]])
try:
 rpc('initialize',{'protocolVersion':'2024-11-05','capabilities':{},'clientInfo':{'name':'bauplanstandard-layout','version':'r6-01'}})
 p.stdin.write(json.dumps({'jsonrpc':'2.0','method':'notifications/initialized'})+'\n');p.stdin.flush()
 for f in ['layout','viewport','pagesetup']:call('list_commands',filter=f)
 call('new_drawing',metric=True);ex('setvar',name='INSUNITS',value=4)
 ex('style',name='Probe',font=a.font,current=True)
 layer('MODELL',.35);rect(0,0,1000,500)
 ex('layout.new',name='Pruefblatt',viewport=False);ex('layout.set',name='Pruefblatt')
 ex('pagesetup',device='CADCraft PDF',paper='A3',landscape=True,margins=[0,0,0,0],scaleToFit=False,scale='1:1',lineweights=True,plotStyleTable='monochrome.ctb')
 layer('VIEWPORT',.13)
 for x,scale in [(20,'1:10'),(225,'1:20')]:
  v=ex('mview',p1=[x,70],p2=[x+175,240]);print('mview',v)
  ex('viewport.set',handle=v['viewports'][0],scale=scale,center=[500,250],locked=True)
 txt(15,278,'CADCRAFT / MODELL UND PAPIER',5)

 txt(15,268,'Ein Modell, zwei gesperrte Viewports, Papierbeschriftung in mm',3)
 txt(20,250,'1:10 | Sollrechteck 100 x 50 mm',3.5)
 txt(225,250,'1:20 | Sollrechteck 50 x 25 mm',3.5)
 txt(15,40,'Modellrechteck: 1000 x 500 mm. Linienbreite in beiden Ansichten: 0,35 mm.',3)
 txt(15,30,'R6-01 | A3 quer | Plot 1:1 aus Layout | Drucken mit 100 %',3)
 snapshot('layout-before-save');call('save',path=str(a.out/'probe-layout.dxf'))
 call('new_drawing',metric=True);call('open',path=str(a.out/'probe-layout.dxf'));ex('layout.set',name='Pruefblatt');snapshot('layout-reopened')
 ex('plot',path=str(a.out/'probe-layout.pdf'),layout='Pruefblatt',device='CADCraft PDF',paper='A3',landscape=True,fit=False,scale='1:1',lineweights=True,plotArea='layout')
 print('Layout exported')
finally:
 (a.out/'layout-mcp-log.json').write_text(json.dumps(log,indent=2,ensure_ascii=False));p.terminate();p.wait(timeout=5)
