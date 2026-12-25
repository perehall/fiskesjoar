# Hämtar namngivna åar (ytor och linjer) i Sörmland till data/rivers.parquet
import sys,os,pyarrow.dataset as ds,pyarrow.compute as pc,pyarrow.parquet as pq
from pyarrow import fs
s3=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=os.environ.get('HTTPS_PROXY') or None,tls_ca_file_path=os.environ.get('SSL_CERT_FILE') or os.path.expanduser('~/.ccr/ca-bundle.crt'))
f=(pc.field('bbox','xmin')<17.8)&(pc.field('bbox','xmax')>15.4)&(pc.field('bbox','ymin')<59.7)&(pc.field('bbox','ymax')>58.4)&pc.field('subtype').isin(['river','stream','canal'])
t=ds.dataset('overturemaps-us-west-2/release/2026-12-16.0/theme=base/type=water',filesystem=s3,format='parquet').to_table(filter=f,columns=['id','names','subtype','class','geometry'])
pq.write_table(t,sys.argv[1]+'/rivers.parquet');print(t.num_rows)
