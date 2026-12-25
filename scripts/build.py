import os
import sys,json,re,collections,warnings,pyarrow.parquet as pq,shapely
from shapely import wkb
from shapely.ops import transform,linemerge
from pyproj import Transformer
warnings.filterwarnings('ignore')
D,O=sys.argv[1:3]
F=Transformer.from_crs(4326,3006,always_xy=True).transform;B=Transformer.from_crs(3006,4326,always_xy=True).transform
rd=lambda n:pq.read_table(f'{D}/{n}.parquet').to_pylist()
box=transform(F,shapely.box(15.35,58.42,17.85,59.68))
def geo(g,tol,minarea=0):
    g=g.simplify(tol)
    if minarea and g.geom_type.endswith('Polygon'):
        ps=[p for p in getattr(g,'geoms',[g]) if p.area>minarea]
        ps=[shapely.Polygon(p.exterior,[r for r in p.interiors if shapely.Polygon(r).area>minarea]) for p in ps]
        g=shapely.MultiPolygon(ps) if len(ps)!=1 else ps[0]
    return json.loads(shapely.to_geojson(shapely.set_precision(transform(B,g),.00001)))
div=rd('div');dn=lambda x:x['names']['primary']
land=[(x,transform(F,wkb.loads(x['geometry']))) for x in div if x['class']=='land']
county=shapely.union_all([g for x,g in land if x['subtype']=='region' and x['region']=='SE-D']).buffer(0)
BIG=transform(F,shapely.box(15.0,58.0,18.9,60.0))
rest=shapely.union_all([g.buffer(0) for x,g in land if x['subtype']=='region' and x['region']!='SE-D']).intersection(BIG)
allland=shapely.union_all([rest,county])
kom=[(re.sub(r's? kommun$','',dn(x)) ,g) for x,g in land if x['subtype']=='county']
fix={'Västerå':'Västerås','Trosa':'Trosa','Strängnä':'Strängnäs'};kom=[(fix.get(n,n),g) for n,g in kom]
for _,g in kom: shapely.prepare(g)
def feat(g,**p):return {'type':'Feature','properties':p,'geometry':g}
sea=wkb.loads(open(D+'/sea.wkb','rb').read())  # se scripts/sea.py
sea=shapely.MultiPolygon([z for q in sea.geoms for z in getattr(q.buffer(0),'geoms',[q.buffer(0)])])
hav=shapely.union_all(list(sea.geoms))
# Länets yta med den detaljerade kustlinjen i stället för den grova länsgränsen
lan=shapely.union_all([county]+[transform(F,wkb.loads(x['geometry'])).buffer(0) for x in div if x['subtype']=='region' and x['region']=='SE-D' and x['class']=='maritime']).difference(hav)
base=[feat(geo(rest,150,40000),k='rest'),feat(geo(lan,40,8000),k='lan')]
for n,g in kom:
    if any(x['region']=='SE-D' and h.equals(g) for x,h in land): base.append(feat(geo(g.boundary,120),k='kom'))
rows=json.load(open(sys.argv[3])); ids={i:r for r in rows for i in r['ids']}
G=collections.defaultdict(list)
G['ostersjon']=[sea]
fv={f['properties']['ORIGINALID']:transform(F,shapely.geometry.shape(f['geometry'])).buffer(0) for f in json.load(open(D+'/lst/l1.json'))['features']}
ar=collections.defaultdict(list)
for w in rd('rivers'):
    n=(w['names'] or {}).get('primary')
    if n in('Nyköpingsån','Trosaån','Svärtaån','Eskilstunaån','Torshällaån'): ar[n].append(transform(F,wkb.loads(w['geometry'])))
line=lambda *n:shapely.union_all([g for k in n for g in ar[k]]).buffer(35)
G['norranykopingsan']=[fv[805].buffer(10)]
G['nykopingsan']=[line('Nyköpingsån').difference(fv[805].buffer(40)).intersection(county.buffer(500))]
G['trosaan']=[fv[799].buffer(20)]
G['svartaan']=[shapely.union_all([g for g in ar['Svärtaån'] if g.length<2000]).buffer(35)]
G['eskilstunaan']=[line('Eskilstunaån','Torshällaån')]
okanda=[]
for w in rd('water'):
    if w['subtype'] not in('lake','reservoir','water'):continue
    g=wkb.loads(w['geometry'])
    if 'Polygon' not in g.geom_type:continue
    k=w['id'][:13]
    g=transform(F,g).buffer(0)
    if k in ids: G[ids[k]['id']].append(g); continue
    nm=(w['names'] or {}).get('primary')
    if nm and g.area>2e5 and w['class']=='lake' and g.intersection(county).area>g.area*.3:
        okanda.append((k,nm,g)); continue
    if g.area>8e4 and g.is_valid and g.intersects(box) and w['class'] not in('wastewater',): base.append(feat(geo(g,40,5000),k='vatten',n=(w['names'] or {}).get('primary') if g.area>8e5 else None))
lakes=[]
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import arter
slu=arter.las(D+'/arter_slu.json',lambda x,y:transform(F,shapely.Point(x,y)))
# Vatten där utsatt fisk är huvudsaken: föreningens egna uppgifter gäller
EGNA={'navsjon','holmsjon','algsjon','tallsjon','jungfrun','ljusgryten','uttersjon','ostersjon'}
def slu_arter(p,g):
    if p['id'] in EGNA or p.get('utanyta'):return
    a,ar,k=arter.arter(slu,p['namn'],g);nya=[x for x in a if x not in p['arter']]
    if not nya:return
    if ar>=arter.MODERN:p['arter']=p['arter']+nya
    else:p['aldre']=nya
    p['artar']=ar;p['slu']=k
for r in rows:
    assert G[r['id']] and len(G[r['id']])==max(1,len(r['ids'])),r['id']
    g=G[r['id']][0] if r['id']=='ostersjon' else shapely.union_all(G[r['id']]);a=g.area/1e4
    f=geo(g,8,0) if r['id'].endswith('an') and not r['ids'] else json.loads(shapely.to_geojson(transform(B,g))) if r['id']=='ostersjon' else geo(g,60 if a>20000 else 25 if a>800 else 10,3000 if a>800 else 300)
    p={k:v for k,v in r.items() if k!='ids'};p['ha']=round(a);c=transform(B,g.representative_point());p['c']=[round(c.y,4),round(c.x,4)]
    p['kommun']=[] if r['id']=='ostersjon' else [n for n,h in kom if h.intersects(g)and h.intersection(g).area>1e4]
    if r['id']=='ostersjon': p['kommun']=['Nyköping','Oxelösund','Trosa'];p['c']=[58.68,17.35]
    if not r['ids']: p['utanyta']=1
    slu_arter(p,g);lakes.append(feat(f,**p))
# Fångstrapporter från Fishbrain, matchade på namn och läge: id-början -> (arter, sida)
FB={'6e1c7bce':('abborre gädda gös','puMn-8q7/sillen'),'d82ceab0':('abborre gädda','YuCfXZNh/eklangen'),'0a9149ca':('abborre gädda gös','CR_xNedw/gisesjon'),
 '8bcf699f':('abborre gädda gös','kcKeAbBo/lannasjon'),'fe96cedf':('abborre braxen','X0qw1Pd4/hensjon'),'cd1ad311':('abborre gädda regnbåge','ACyKCV-O/brosjon'),
 'b96244cc':('abborre gädda sarv','dGLn5JdE/mortsjon'),'c1b2a47e':('abborre gädda','XRQtM1fl/hosjon'),'c4cf9104':('abborre gädda sutare regnbåge','ijiorYEW/bredsjon')}
for k,nm,g in okanda:
    c=transform(B,g.representative_point())
    p=dict(id='x'+k,namn=nm,typ='okand',arter=[],pris='',info='Uppgift om fiskekort eller fritt fiske saknas. Fråga markägaren eller fiskerättsägaren innan du fiskar.',kort='',kalla='',ha=round(g.area/1e4),c=[round(c.y,4),round(c.x,4)],kommun=[n for n,h in kom if h.intersection(g).area>1e4])
    if k[:8] in FB:
        a,u=FB[k[:8]];p['arter']=a.split();p['artkalla']='https://fishbrain.com/fishing-waters/'+u
        p['info']+=' Arterna kommer från sportfiskares fångstrapporter, så fler arter kan finnas.'
    slu_arter(p,g);lakes.append(feat(geo(g,30,2000),**p))
rl=collections.defaultdict(list)
for x in rd('roads'):
    if x['class'] in('motorway','trunk','primary'):
        g=transform(F,wkb.loads(x['geometry'])).intersection(box)
        if not g.is_empty: rl[x['class']].append(g)
for c,l in rl.items(): base.append(feat(geo(linemerge(shapely.union_all(l)),50),k='väg',c=c))
OMR={806:['yngaren'],804:['nedingen'],802:['oljaren'],797:['marsjon'],808:['kolsnaren','viren'],798:['henaren','kvarnsjon','asten'],801:['baven'],1446:['lovsjon'],805:['norranykopingsan','langhalsen'],799:['trosaan'],795:['eskilstunaan'],796:['nasnaren','halvetten','stensjon','malmsjon'],793:['djulosjon','backasjon','duveholmssjon'],1463:['tisnaren'],794:['hogsjon','olangen','finningesjon'],803:['lidsjon'],800:['klammingen','frosjon']}
areas=[]
for f in json.load(open(D+'/lst/l1.json'))['features']:
    i=f['properties']['ORIGINALID']
    if i in OMR: areas.append(feat(geo(transform(F,shapely.geometry.shape(f['geometry'])).buffer(0),20,2000),namn=f['properties']['FOR_NAMN'].strip(),sjoar=OMR[i]))
assert len(areas)==len(OMR)
near=county.buffer(25000);shapely.prepare(near);pl={}
for x in rd('places'):
    n=(x['names'] or {}).get('primary')
    if x['subtype'] not in('locality','neighborhood','macrohood','microhood') or not n:continue
    g=wkb.loads(x['geometry']);q=transform(F,g)
    if not near.contains(q):continue
    k=next((a for a,h in kom if h.contains(q)),'')
    pl.setdefault((n,k),[n,k,round(g.y,4),round(g.x,4),{'city':3,'town':2,'village':1}.get(x['class'],0),x['population'] or 0])
def runda(o): return round(o,5) if isinstance(o,float) else [runda(i) for i in o] if isinstance(o,(list,tuple)) else {k:runda(v) for k,v in o.items()} if isinstance(o,dict) else o
def dump(f,l):
    l=runda(l)
    open(f'{O}/{f}','w').write('[\n'+',\n'.join(json.dumps(i,ensure_ascii=False,separators=(',',':')) for i in l)+'\n]\n')
dump('base.json',base);dump('lakes.json',lakes);dump('areas.json',areas);dump('places.json',sorted(pl.values(),key=lambda p:(-p[4],-p[5],p[0])))
for f in lakes:print(f['properties']['namn'],f['properties']['ha'],f['properties']['kommun'],f['properties']['c'])
print(len(pl),[p for p in pl.values() if p[4]>=2])
