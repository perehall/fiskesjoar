"""Fiskarter per sjö från SLU via GBIF: provfisken (NORS) och PIKE-databasen. -> data/arter_slu.json"""
import json,sys,urllib.request,concurrent.futures as c
DS={'nors':'31c78bdc-7145-4abb-a151-cb1220bc09fc','pike':'3b88fd26-936c-4fe7-bbb7-684ba6264cf1'}
def g(d,o):
    u=f'https://api.gbif.org/v1/occurrence/search?datasetKey={DS[d]}&decimalLatitude=58.5,59.7&decimalLongitude=15.5,17.8&limit=300&offset={o}'
    return json.load(urllib.request.urlopen(u,timeout=40))
ut=[]
for d in DS:
    a=g(d,0);r=a['results']
    with c.ThreadPoolExecutor(5) as p:
        for x in p.map(lambda o:g(d,o),range(300,a['count'],300)):r+=x['results']
    print(d,a['count'],len(r),json.dumps({k:v for k,v in r[0].items() if isinstance(v,(str,int,float))},ensure_ascii=False)[:1600])
    ut+=[[d,x.get('locality') or x.get('waterBody') or '',x['decimalLatitude'],x['decimalLongitude'],x.get('species') or x.get('scientificName'),x.get('year') or 0,x.get('occurrenceStatus'),x.get('occurrenceRemarks') or '',x.get('genericName'),x.get('establishmentMeans'),x.get('license')] for x in r]
json.dump(ut,open(sys.argv[1]+'/arter_slu.json','w'),ensure_ascii=False)
