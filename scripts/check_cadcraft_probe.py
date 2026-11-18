"""Independent checks of exported PDF geometry and MCP readback; not a DIN validator."""
from pathlib import Path
import json,math,argparse
import pdfplumber
from pypdf import PdfReader
ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
R=args.out;MM=25.4/72;checks=[]
def check(name,ok,detail):
 checks.append({'name':name,'passed':bool(ok),'detail':detail})
def close(a,b,tol=.002):return abs(a-b)<=tol
for name,scale in [('probe-before-1-10.pdf',10),('probe-after-1-10.pdf',10),('probe-after-1-20.pdf',20)]:
 with pdfplumber.open(R/name) as d:
  p=d.pages[0];offx=(420-4200/scale)/2;offy=(297-2970/scale)/2
  check(name+': A3',len(d.pages)==1 and close(p.width*MM,420) and close(p.height*MM,297),[p.width*MM,p.height*MM])
  def model_line(x,y,length):
   return [l for l in p.lines if close(l['x0']*MM,offx+x/scale) and close(l['y0']*MM,offy+y/scale) and close(l['y1']*MM,offy+y/scale) and close((l['x1']-l['x0'])*MM,length/scale)]
  l=model_line(2850,1250,1000);check(name+': Kontrollstrecke',len(l)==1,[(x['x1']-x['x0'])*MM for x in l])
  widths=[]
  for i,w in enumerate([.13,.18,.25,.35,.5,.7]):
   l=model_line(150,2400-i*105,700);widths.append(l[0]['linewidth']*MM if len(l)==1 else None)
  check(name+': Strichbreiten',all(v is not None and close(v,w) for v,w in zip(widths,[.13,.18,.25,.35,.5,.7])),widths)
  text=p.extract_text() or '';check(name+': Sonderzeichen',all(c in text for c in 'ÄÖÜäöüß±Ø'),'ÄÖÜ äöü ß ± Ø')
  fonts=set(c['fontname'] for c in p.chars);check(name+': Arial',all('ArialMT' in f for f in fonts),sorted(fonts))
  target='600' if 'before' in name else '700';ys=(297-(offy+2016.8/scale))/MM
  words=[w for w in p.extract_words() if w['text']==target and abs(w['bottom']-ys)<20/scale+10]
  check(name+': Masszahl',bool(words),target)
  # Pattern segments must remain inside the outer boundary and outside the island.
  hs=[l for l in p.lines if l.get('stroking_color')==(.4,.4,.4)]
  inner=(offx+1880/scale,offy+2110/scale,offx+2080/scale,offy+2270/scale)
  inside=False;outside=False
  for l in hs:
   pts=[(pt[0]*MM,(p.height-pt[1])*MM) for pt in l['pts']]
   for k in range(101):
    t=k/100;x=pts[0][0]*(1-t)+pts[-1][0]*t;y=pts[0][1]*(1-t)+pts[-1][1]*t
    inside|=inner[0]+.002<x<inner[2]-.002 and inner[1]+.002<y<inner[3]-.002
    outside|=not(offx+1500/scale-.002<=x<=offx+2550/scale+.002 and offy+1990/scale-.002<=y<=offy+2390/scale+.002)
  intercepts=sorted(set(round((l['pts'][0][0]+l['pts'][0][1])*MM/math.sqrt(2),3) for l in hs))
  gaps=[b-a for a,b in zip(intercepts,intercepts[1:])]
  check(name+': PAT Papierabstand',bool(gaps) and all(close(g,35/scale) for g in gaps),sorted(set(round(g,3) for g in gaps)))
  check(name+': Schraffurgrenzen',bool(hs) and not inside and not outside,{'segments':len(hs),'sampling_per_segment':101,'inside_hole':inside,'outside_boundary':outside})
  expected=[(224/255,32/255,32/255),(32/255,92/255,221/255),(128/255,)*3]
  colors=[o.get('non_stroking_color') for o in p.curves+p.rects if o.get('fill')]
  check(name+': Farbwerte',all(any(isinstance(c,(tuple,list)) and len(c)==3 and all(close(v,z,.0001) for v,z in zip(c,e)) for c in colors) for e in expected),expected)
 reader=PdfReader(R/name);embedded=[]
 for ref in reader.pages[0]['/Resources']['/Font'].values():
  f=ref.get_object()
  resolved=[v.get_object() for v in f.get('/DescendantFonts',[])] or [f]
  for child in resolved:
   desc=child.get('/FontDescriptor');embedded.append(bool(desc and '/FontFile2' in desc.get_object()))
 check(name+': TrueType eingebettet',bool(embedded) and all(embedded),embedded)
 cap=desc.get_object()['/CapHeight']/1000
 heights=sorted(set(round(c['size']*MM*float(cap),4) for c in p.chars))
 expected_heights=[h*10/scale for h in [2.4,2.5,2.6,2.7,2.8,3,3.5]]
 check(name+': Schrift-Kapitalhoehe',len(heights)==len(expected_heights) and all(close(x,y) for x,y in zip(heights,expected_heights)),heights)
with pdfplumber.open(R/'probe-layout.pdf') as d:
 p=d.pages[0];rects=[(r['width']*MM,r['height']*MM,r['linewidth']*MM) for r in p.rects]
 check('Layout: zwei Massstaebe',all(any(close(r[0],w) and close(r[1],h) and close(r[2],.35) for r in rects) for w,h in [(100,50),(50,25)]),rects)
 docs={n:json.loads((R/(n+'.json')).read_text()) for n in ['before','after-stretch','after-regen','reopened']}
 check('DXF: Entitaetsanzahl',docs['before']['counts']==docs['reopened']['counts'],docs['reopened']['counts'])
 h=lambda n:next(e['geometry'] for e in docs[n]['entities'] if e['layer']=='MUSTER')
 check('DXF: PAT und Innenloch',h('before')==h('reopened'),{'pattern':h('reopened')['pattern'],'loops':len(h('reopened')['loops'])})
 dimensions={n:next(e['geometry'] for e in doc['entities'] if e['type']=='Dimension') for n,doc in docs.items()}
 check('DXF: Assoziatives Mass nach Wiederöffnung',dimensions['reopened']['measurement']==700 and dimensions['reopened']['text']=='' and len(dimensions['reopened']['assoc'])==2,dimensions['reopened']['measurement'])
 findings={'stale_measurement':{n:{'measurement':g['measurement'],'endpoint_distance':math.dist([g['p13']['x'],g['p13']['y']],[g['p14']['x'],g['p14']['y']])} for n,g in dimensions.items()},'scope':'Only this fixture/version. Visual review separately. No universal DIN conformity.'}
result={'checks':checks,'passed':sum(x['passed'] for x in checks),'total':len(checks),'findings':findings};(R/'validation.json').write_text(json.dumps(result,indent=2,ensure_ascii=False));print(json.dumps({'passed':result['passed'],'total':result['total'],'failed':[x for x in checks if not x['passed']],'findings':findings},ensure_ascii=False))
assert all(x['passed'] for x in checks),'See validation.json'
