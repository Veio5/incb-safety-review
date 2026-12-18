from download_extra import *
import csv,gzip,xml.etree.ElementTree as ET,json
def src(i):return pathlib.Path(tempfile.gettempdir())/f'dmex{i}'
def save(n,a):
 with open('data/'+n+'.csv','w',newline='') as f:csv.writer(f).writerows(a)
genes={}
for line in gzip.open(src(8),'rt',errors='replace'):
 if line.startswith('!platform_table_end'):break
 for g in ['Oprm1','Gabra1']:
  if ' // '+g+' //' in line:genes[line.split('\t')[0]]=g
a=[['symbol','probe','sample','title','signal']]
for r in csv.reader(gzip.open(src(0),'rt'),delimiter='\t'):
 if not r:continue
 if r[0]=='!Sample_title':titles=r[1:]
 if r[0]=='ID_REF':ids=r[1:]
 if r[0] in genes:a.extend([genes[r[0]],r[0],*x] for x in zip(ids,titles,r[1:]))
save('geo',a)
labels={x.get('id'):x.get('label') for x in ET.parse(src(9)).iter('assay_group')}
a=[['symbol','ensembl','group','tissue','five_values']]
for r in csv.reader(open(src(2),encoding='utf8'),delimiter='\t'):
 if r[0]=='GeneID':groups=r[2:]
 if r[1] in ['OPRM1','GABRA1','CYP2B6','CYP2C19']:a.extend([r[1],r[0],g,labels[g],v] for g,v in zip(groups,r[2:]))
save('atlas',a)
a=[['release','sig_id','name','cell','time']]
counts={}
for i,release in [(1,'GSE92742'),(5,'GSE70138')]:
 n=0
 for r in csv.DictReader(gzip.open(src(i),'rt'),delimiter='\t'):
  if r['pert_type']!='trt_cp':continue
  n+=1
  if r['pert_iname'].strip().lower() in ('methadone','diazepam'):a.append([release,r['sig_id'],r['pert_iname'],r['cell_id'],r['pert_itime']])
 counts[release]=n
save('lincs',a)
pathlib.Path('data/screen.json').write_text(json.dumps(dict(compound_rows=counts,urls={i:urls[i] for i in [0,1,2,5,7,8,9]}),indent=2))
