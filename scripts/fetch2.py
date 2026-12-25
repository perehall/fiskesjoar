import sys,os,pyarrow.dataset as ds,pyarrow.compute as pc,pyarrow.parquet as pq
from pyarrow import fs
out=sys.argv[1]
s3=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=os.environ.get('HTTPS_PROXY'),tls_ca_file_path=os.path.expanduser('~/.ccr/ca-bundle.crt'))
b='overturemaps-us-west-2/release/2026-12-16.0/'
f=(pc.field('bbox','xmin')<17.8)&(pc.field('bbox','xmax')>15.4)&(pc.field('bbox','ymin')<59.7)&(pc.field('bbox','ymax')>58.4)
for n,p,x,cols in [('places','theme=divisions/type=division',pc.field('country')=='SE',['id','names','subtype','class','population','geometry']),
 ('roads','theme=transportation/type=segment',pc.field('class').isin(['motorway','trunk','primary','secondary']),['id','class','routes','geometry'])]:
    t=ds.dataset(b+p,filesystem=s3,format='parquet').to_table(filter=f&x,columns=cols); print(n,t.num_rows,flush=True); pq.write_table(t,f'{out}/{n}.parquet')
try:
    d=ds.dataset(b+'theme=addresses/type=address',filesystem=s3,format='parquet'); print('addr',d.count_rows(filter=f&(pc.field('country')=='SE')))
except Exception as e: print(e)
