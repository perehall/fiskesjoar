import sys,pyarrow.dataset as ds,pyarrow.compute as pc,pyarrow.parquet as pq,os
from pyarrow import fs
out=sys.argv[1]
s3=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=os.environ.get('HTTPS_PROXY'),tls_ca_file_path=os.path.expanduser('~/.ccr/ca-bundle.crt'))
b='overturemaps-us-west-2/release/2026-12-16.0/'
f=(pc.field('bbox','xmin')<17.8)&(pc.field('bbox','xmax')>15.4)&(pc.field('bbox','ymin')<59.7)&(pc.field('bbox','ymax')>58.4)
for n,p,x in [('div','theme=divisions/type=division_area',pc.field('country')=='SE'),('water','theme=base/type=water',pc.field('subtype').isin(['lake','reservoir','pond','water','human_made']))]:
    d=ds.dataset(b+p,filesystem=s3,format='parquet')
    if n=='water': print(d.schema)
    t=d.to_table(filter=f&x); print(n,t.num_rows); pq.write_table(t,f'{out}/{n}.parquet')
