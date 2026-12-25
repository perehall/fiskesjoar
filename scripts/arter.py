"""Kopplar fiskarter från SLU:s provfisken (NORS) och PIKE-databasen till sjöarna på kartan."""
import json,collections,shapely
NAMN={'Perca fluviatilis':'abborre','Esox lucius':'gädda','Sander lucioperca':'gös','Lota lota':'lake','Coregonus lavaretus':'sik','Coregonus maraena':'sik','Coregonus albula':'siklöja','Leuciscus aspius':'asp','Abramis brama':'braxen','Blicca bjoerkna':'björkna','Ballerus ballerus':'faren','Rutilus rutilus':'mört','Alburnus alburnus':'löja','Gymnocephalus cernua':'gers','Osmerus eperlanus':'nors','Tinca tinca':'sutare','Carassius carassius':'ruda','Scardinius erythrophthalmus':'sarv','Leuciscus idus':'id','Vimba vimba':'vimma','Squalius cephalus':'färna'}
# Ål och mal får inte fiskas. Laxfiskar är ofta gamla utsättningar som inte finns kvar, så de tas bara från handgjorda uppgifter.
ORD=list(dict.fromkeys(NAMN.values()));MODERN=1980
def las(fil,till_plan):
    d=collections.defaultdict(list)
    for q,lok,lat,lon,art,ar,st,anm,lic,*_ in json.load(open(fil)):
        if lok and not anm.startswith(('Very strange','planned')):d[lok.lower()].append((till_plan(lon,lat),q,art,ar,st))
    return d
def arter(d,namn,g):
    """-> (arter, år, källa) med bara nyare uppgifter om sådana finns, annars de äldre."""
    r=[x for n in namn.split(' (')[0].split(' och ') for x in d.get(n.lower(),[]) if g.distance(x[0])<1500]
    borta={}
    for _,_,a,ar,st in r:
        if st!='DETECTED':borta[a]=max(ar,borta.get(a,0))
    r=[x for x in r if x[4]=='DETECTED' and x[2] in NAMN and x[3]>borta.get(x[2],-1)]
    ny=[x for x in r if x[3]>=MODERN]
    if not ny:
        ny=[x for x in r if x[3]>0]
    fynd={NAMN[x[2]] for x in ny}
    return [a for a in ORD if a in fynd],max((x[3] for x in ny),default=0),'nors' if any(x[1]=='nors' for x in ny) else 'pike'
