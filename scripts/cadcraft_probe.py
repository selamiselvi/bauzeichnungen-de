"""Isolated, repeatable CADCraft MCP probe. All CAD/PDF authoring uses tools/call."""
import argparse,json,subprocess,selectors
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('--cli',required=True);ap.add_argument('--font',required=True);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)

if any(a.out.glob('probe-*.dxf')):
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
 info=rpc('initialize',{'protocolVersion':'2024-11-05','capabilities':{},'clientInfo':{'name':'bauplanstandard-probe','version':'r6-01'}})
 p.stdin.write(json.dumps({'jsonrpc':'2.0','method':'notifications/initialized'})+'\n');p.stdin.flush()
 rpc('tools/list',{})
 for f in ['line','pline','hatch','dimlinear','dimstyle','style','plot','pagesetup','stretch']:call('list_commands',filter=f)
 call('new_drawing',metric=True)
 ex('setvar',name='INSUNITS',value=4);ex('setvar',name='DIMASSOC',value=2)
 font_result=ex('style',name='Probe',font=a.font,current=True)
 assert next(x for x in font_result['styles'] if x['name']=='Probe')['trueType'], 'Requested TrueType font not resolved'
 heading(150,2780,'CADCRAFT / DARSTELLUNGSPROBE 01')
 txt(150,2715,'Technischer Test - keine normativ freigegebene Musterzeichnung',28)
 layer('RAHMEN',.25);line([[150,2650],[4050,2650]])
 heading(150,2500,'01  Linienbreiten')
 for i,w in enumerate([.13,.18,.25,.35,.5,.7]):
  y=2400-i*105;layer('L_'+str(w),w);line([[150,y],[850,y]]);txt(920,y-10,str(w)+' mm')
 txt(150,1670,'Soll: Papierbreite, nicht Modellbreite',24)
 heading(1500,2500,'02  Schraffur und Innenloch')
 layer('UMRISS',.35)
 outer=rect(1500,1990,1050,400);inner=rect(1880,2110,200,160)
 layer('MUSTER',.13,col='#666666')
 pat='*PROBE45, Neutral test pattern - not a material symbol\n45,0,0,0,35\n'
 ex('hatch',handles=[handle(outer),handle(inner)],pattern='PROBE45',patternText=pat,scale=1,angle=0,style='normal',associative=True)
 txt(1500,1890,'Eigenes PAT, 45 Grad / 3,5 mm Abstand',24)
 txt(1500,1830,'Innenloch muss frei bleiben',24)
 txt(1500,1670,'Kein DIN-Materialzeichen',24)
 heading(2850,2500,'03  Assoziatives Mass')
 layer('BAUTEIL',.35);target=handle(line([[3000,2180],[3600,2180]]))
 layer('MASSE',.18)
 ex('dimstyle',name='PROBE',current=True,DIMTXSTY='Probe',DIMTXT=28,DIMASZ=20,DIMTSZ=9,DIMEXO=15,DIMEXE=15,DIMGAP=10,DIMDEC=0,DIMTAD=1,DIMCLRD=7,DIMCLRE=7,DIMCLRT=7)
 ex('dimlinear',object=target,at=[3300,1990],rotation=0)
 txt(2850,1840,'Vorher: 600 mm / nach Stretch: 700 mm',24)
 txt(2850,1780,'Masswert nicht manuell ersetzen',24)
 txt(2850,1670,'Pruefung nach DXF-Wiederoeffnung',24)
 layer('RAHMEN',.18);line([[150,1580],[4050,1580]])
 heading(150,1430,'04  Schrift und Zeichen')
 txt(150,1310,'ÄÖÜ äöü ß  /  ±0,00  /  Ø 20',30)
 txt(150,1200,'0123456789  abcdefghij',25)
 txt(150,1100,'0123456789  abcdefghij',35)
 txt(150,1000,'CAD-Hoehen: 2,5 / 3,5 mm am Papier',24)
 txt(150,920,'Glyphenhoehe separat kontrollieren',24)
 heading(1500,1430,'05  Farbe / Ausgabe')
 for i,(name,col) in enumerate([('Rot','#e02020'),('Blau','#205cdd'),('Grau','#808080')]):
  x=1500+i*350;layer('FARBE_'+name,.25,col);r=rect(x,1100,260,190);ex('hatch',handles=[handle(r)],pattern='SOLID');txt(x,1020,name,25)
 txt(1500,910,'Testfarben ohne Bauzustandsbedeutung',24)
 txt(1500,850,'Farbzuordnung im PDF nachlesen',24)
 heading(2850,1430,'06  Papiermass / duenne Schicht')
 layer('KONTROLLE',.18);line([[2850,1250],[3850,1250]])
 for x in [2850,3850]:line([[x,1225],[x,1275]])
 txt(2850,1140,'1000 mm = 100 mm bei 1:10',24)
 txt(2850,1080,'1000 mm = 50 mm bei 1:20',24)
 for x,gap in [(2850,2),(3400,10)]:
  layer('DUENN',.18);line([[x,850],[x+350,850]]);line([[x,850+gap],[x+350,850+gap]])
  txt(x,760,'Abstand '+str(gap)+' mm',24)
 layer('RAHMEN',.25);line([[150,440],[4050,440]])
 txt(150,330,'R6-01 | CADCraft 0.20.1 | MCP stdio | Modell: mm | A3 quer',26)
 txt(150,270,'Druck 100 %; Testwerte sind keine allgemeine DIN-Festlegung.',25)
 snapshot('before');call('save',path=str(a.out/'probe-before.dxf'));plot('probe-before-1-10.pdf',10)
 ex('stretch',window=[[3590,2170],[3610,2190]],delta=[100,0])
 snapshot('after-stretch');ex('regen');snapshot('after-regen');call('save',path=str(a.out/'probe-after.dxf'))
 call('new_drawing',metric=True);call('open',path=str(a.out/'probe-after.dxf'));snapshot('reopened')
 plot('probe-after-1-10.pdf',10);plot('probe-after-1-20.pdf',20)
 print(json.dumps({'server':info['serverInfo'],'calls':len(log),'output':str(a.out)},ensure_ascii=False))
finally:
 (a.out/'mcp-log.json').write_text(json.dumps(log,indent=2,ensure_ascii=False))
 p.terminate();p.wait(timeout=5)
