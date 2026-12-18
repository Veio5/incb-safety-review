"""Optional CTD pointer verification. Stream official files without republishing bulk data."""
import requests,gzip
from collections import defaultdict
hits=defaultdict(set)
for table in ('chem_gene_ixns','chemicals_diseases'):
 with requests.get('https://ctdbase.org/reports/CTD_'+table+'.tsv.gz',stream=True,timeout=180) as r:
  r.raise_for_status()
  for line in gzip.GzipFile(fileobj=r.raw):
   if not line.startswith(b'Diazepam\t'):continue
   x=line.decode().strip().split('\t')
   if table=='chem_gene_ixns' and x[7]=='9606' and x[3] in ('GABRA1','CYP2C19'):
    hits[x[3]].update(x[-1].split('|'))
   if table=='chemicals_diseases' and x[4:6]==['MESH:D001008','therapeutic'] and '9606' in x[6]:
    hits['anxiety'].update(x[-1].split('|'))
for k,p in [('GABRA1','15864560'),('CYP2C19','15286053'),('anxiety','1201456')]:
 print(k,p,p in hits[k])
