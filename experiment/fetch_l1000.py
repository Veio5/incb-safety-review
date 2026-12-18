"""Optional live refresh. Install h5py separately. Download only HDF5 metadata and selected rows."""
import csv,io,requests,h5py,json,concurrent.futures
from pathlib import Path
import numpy as np
from requests.adapters import HTTPAdapter
base='https://s3.amazonaws.com/macchiato.clue.io/builds/LINCS2020/'
url=base+'level5/level5_beta_trt_cp_n720216x12328.gctx'
def session():
 s=requests.Session();s.mount('https://',HTTPAdapter(max_retries=3));return s
s=session()
head=s.head(url,timeout=40);head.raise_for_status()
size=int(head.headers['Content-Length'])
etag=head.headers['ETag']
def fetch(i,n):
 with s.get(url,headers={'Range':f'bytes={i}-{i+n-1}','If-Match':etag},timeout=120,stream=True) as r:
  assert r.status_code==206 and r.headers['Content-Range'].startswith(f'bytes {i}-{i+n-1}/')
  data=r.content
  assert len(data)==n
  return data
class Remote(io.RawIOBase):
 def __init__(self):
  self.pos=0;self.tail=size-4*1024**2;self.blocks=[(0,fetch(0,65536)),(self.tail,fetch(self.tail,size-self.tail))]
 def tell(self):return self.pos
 def seek(self,n,w=0):
  self.pos=n+[0,self.pos,size][w];return self.pos
 def readinto(self,b):
  i=self.pos;n=len(b);self.pos+=n
  for k,v in self.blocks:
   if k<=i and i+n<=k+len(v):
    b[:]=v[i-k:i-k+n];return n
  b[:]=fetch(i,n);return n
def info(name):
 r=s.get(base+name+'info_beta.txt',timeout=90);r.raise_for_status()
 return list(csv.DictReader(io.StringIO(r.content.decode()),delimiter='\t'))
comp=info('compound')
cross=list(csv.DictReader(open('data/identity.csv')))
keys={x['name'].lower():x['InChIKey'] for x in cross}
def matches(n):
 return sorted({x['pert_id'] for x in comp if x['cmap_name'].lower()==n or x['inchi_key']==keys[n]})
ids=matches('diazepam')
assert ids==['BRD-K16508793']
assert any(x['pert_id'] in ids and x['inchi_key']==keys['diazepam'] for x in comp)
genes={x['gene_id']:x for x in info('gene')}
cells={x['cell_iname']:x for x in info('cell')}
with h5py.File(Remote(),'r') as f:
 d=f['0/DATA/0/matrix'];offset=d.id.get_offset();shape=d.shape
 assert d.chunks is None and d.dtype==np.dtype('<f4')
 profiles=[(i,x.decode()) for i,x in enumerate(f['0/META/COL/id'][:]) if x.decode().split(':')[1][:13] in ids]
 rows=[x.decode() for x in f['0/META/ROW/id'][:]]
assert len(profiles)>0
def values(item):
 i,sig=item
 return np.frombuffer(fetch(offset+i*len(rows)*4,len(rows)*4),dtype='<f4')
with concurrent.futures.ThreadPoolExecutor(4) as pool:matrix=np.array(list(pool.map(values,profiles)))
assert np.isfinite(matrix).all()
with open('data/l1000.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['gene_id','symbol','feature_space']+[x[1] for x in profiles])
 for k,gid in enumerate(rows):
  x=genes[gid]
  if x['feature_space']=='landmark' or gid in ('4988','2554','1555','1557'):
   w.writerow([gid,x['gene_symbol'],x['feature_space'],*matrix[:,k]])
meta=dict(matrix=url,etag=etag,shape=shape,metadata=[base+k+'info_beta.txt' for k in ['compound','cell','gene']],name_or_parent_key={n:matches(n) for n in keys},selected=[])
for index,sig in profiles:
 plate,cell,time=sig.split(':')[0].split('_')
 meta['selected'].append(dict(index=index,signature=sig,plate=plate,cell=cell,hours=int(time[:-1]),lineage=cells[cell]['cell_lineage']))
Path('data/l1000_source.json').write_text(json.dumps(meta,indent=2))
print(matrix.shape,meta['name_or_parent_key'])
