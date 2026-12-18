"""Descriptive concordance across matched time points. All landmarks; no inferred rows."""
import csv,json,itertools
from pathlib import Path
import numpy as np
meta=json.loads(Path('data/l1000_source.json').read_text())['selected']
with open('data/l1000.csv') as f:
 header,*rows=csv.reader(f)
assert header[3:]==[m['signature'] for m in meta]
assert len(set(header))==len(header)
lm=[r for r in rows if r[2]=='landmark']
matrix=np.array([r[3:] for r in lm],dtype=float).T
assert matrix.shape==(len(meta),978) and np.isfinite(matrix).all()
labels=[(m['plate'],m['cell'],m['hours']) for m in meta]
assert len(labels)==len(set(labels))
pairs=[(j,labels.index((p,c,24))) for j,(p,c,h) in enumerate(labels) if h==6 and (p,c,24) in labels]
corr=np.corrcoef(matrix)
summary=[]
for i,j in pairs:
 assert meta[i]['signature'].split(':')[1:]==meta[j]['signature'].split(':')[1:]
 x,y=matrix[i],matrix[j]
 nz=(x*y)!=0
 summary.append(dict(cell=meta[i]['cell'],plate=meta[i]['plate'],r=round(float(corr[i,j]),4),sign_agreement=round(float(np.mean(x[nz]*y[nz]>0)),4),nonzero=int(sum(nz))))
# All mismatched cell pairs within the same screen using the same paired set.
control=[float(corr[i,j]) for i,_ in pairs for _,j in pairs if labels[i][0]==labels[j][0] and labels[i][1]!=labels[j][1]]
idx=[u for pair in pairs for u in pair]
with open('experiment/landmarks.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['GeneID','symbol','median_MODZ_all','median_abs_MODZ_all','min','max'])
 for r,v in zip(lm,matrix.T):w.writerow([*r[:2],np.median(v),np.median(abs(v)),min(v),max(v)])
out=dict(profiles=len(meta),cells=len(set(m['cell'] for m in meta)),landmarks=len(lm),paired_time=summary,
 median_r=round(float(np.median([corr[i,j] for i,j in pairs])),4),mismatch_n=len(control),mismatch_median_r=round(float(np.median(control)),4),
 inferred_markers={r[1]:r[2] for r in rows if r[2]!='landmark'},overlap_old_ids=len(set(header[3:])&{r['sig_id'] for r in csv.DictReader(open('data/lincs.csv'))}))
Path('experiment/l1000.json').write_text(json.dumps(out,indent=2))
print(out)
