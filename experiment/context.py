import csv,json,statistics as st,itertools
from pathlib import Path
def records(f):return list(csv.DictReader(open('data/'+f+'.csv')))
geo,atlas,lincs=map(records,['geo','atlas','lincs'])
assert len(geo)==36 and len(atlas)==212
out={'mouse':[],'human':{},'signatures':{}}
for g,t in itertools.product(['Oprm1','Gabra1'],['cerebral cortex','hippocampus','amygdala']):
 c,d=([float(r['signal']) for r in geo if r['symbol']==g and r['title'].startswith(k+' '+t)] for k in ['control','DZP'])
 assert len(c)==len(d)==3
 effect=st.mean(d)-st.mean(c)
 z=d+c
 null=[2*st.mean(x)-2*st.mean(z) for x in itertools.combinations(z,3)]
 out['mouse'].append([g,t,*map(lambda x:round(x,4),[st.mean(c),st.mean(d),effect]),sum(abs(x)>=abs(effect)-1e-9 for x in null)/20])
for t in ['cerebral cortex','hippocampus proper','amygdala','liver']:
 out['human'][t]={r['symbol']:float(r['five_values'].split(',')[2]) for r in atlas if r['tissue']==t}
for k,n in json.load(open('data/screen.json'))['compound_rows'].items():
 a=[r for r in lincs if r['release']==k]
 out['signatures'][k]=dict(screened=n,diazepam=sum(r['name']=='diazepam' for r in a),methadone=sum(r['name']=='methadone' for r in a),cells=len(set(r['cell'] for r in a)))
Path('experiment/context.json').write_text(json.dumps(out,indent=2))
print(out)
