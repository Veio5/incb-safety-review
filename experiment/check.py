from pathlib import Path
import sys,csv,json,itertools
sys.path.insert(0,str(Path('skill').resolve()))
from validate import issues,load
a=load('report/solar.json')
assert len(a)==11
for j,p in enumerate(a,1):
 assert not issues(j,p),(j,issues(j,p))
raw=load('data/string.txt')
genes=load('experiment/genes.json')
audit=load('experiment/audit.json')
scores={frozenset((x['preferredName_A'],x['preferredName_B'])):x['score'] for x in raw}
rows=list(csv.reader(open('experiment/results.csv')))[1:]
assert len(rows)==len(list(itertools.combinations(genes,2)))
for g,h,k,l,j,r,v in rows:
 x,y=[set(genes[t]['kegg']) for t in (g,h)]
 assert (int(k),int(l),float(j))==(len(x&y),len(x|y),round(len(x&y)/len(x|y),3))
 assert set(audit['shared'].get(g+' / '+h,{}))==x&y
 pair=frozenset([g,h])
 assert (float(v)==scores[pair] if pair in scores else v.startswith('<'))
 for cut,names in audit['retained'].items():
  assert (pair in [frozenset(n.split(' / ')) for n in names])==(scores.get(pair,0)>=float(cut))
assert load('data/nct.json')['hasResults']==False
assert float(load('data/ki.json')['rows'][0]['standard_value'])==13
assert load('report/model.json')['model'].startswith('solar-pro4')
assert Path('report/SafetyReview.pdf').stat().st_size>10000
bad=dict(a[2],body='Other pairs show Jaccard 0.0 and STRING below 0.4 or absent.')
assert issues(3,bad)
print('PASS: source comparisons, network regression, page constraints and model')
