# Förenklar havsytan till data/sea.wkb. Körs efter fetch4.py, före build.py
import sys,pyarrow.parquet as pq,shapely
from shapely import wkb
from pyproj import Transformer
from shapely.ops import transform
D=sys.argv[1]
F=Transformer.from_crs(4326,3006,always_xy=True).transform
rd=lambda n:pq.read_table(f'{D}/{n}.parquet').to_pylist()
county=shapely.union_all([transform(F,wkb.loads(x['geometry'])) for x in rd('div') if x['subtype']=='region' and x['region']=='SE-D' and x['class']=='land']).buffer(0)
# Havet: detaljerad kustlinje nära Sörmland, grövre längre bort
nara=county.simplify(500).buffer(12000);shapely.prepare(nara)
sea=shapely.union_all([transform(F,wkb.loads(w['geometry']).intersection(shapely.box(15.9,58.0,19.4,60.0))).simplify(15).buffer(0) for w in rd('ocean')])
def tunna(g,tol,ha):
    ut=[]
    for q in getattr(g,'geoms',[g]):
        if q.geom_type=='Polygon' and q.area>2e5:
            q=shapely.Polygon(q.exterior,[r for r in q.interiors if shapely.Polygon(r).area>ha*1e4]).simplify(tol).buffer(0)
            ut+=[z for z in getattr(q,'geoms',[q])]
    return ut
sea=shapely.MultiPolygon([p.simplify(1) for p in tunna(sea.intersection(nara),25,1)+tunna(sea.difference(nara),200,40)])
assert all(p.is_valid for p in sea.geoms)
open(D+'/sea.wkb','wb').write(wkb.dumps(sea));print(len(sea.geoms),shapely.get_num_coordinates(sea))
