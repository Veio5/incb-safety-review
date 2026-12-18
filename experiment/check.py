from pathlib import Path
import sys,csv,json,itertools
sys.path.insert(0,str(Path('skill').resolve()))
from validate import issues,load
a=load('report/solar.json')
assert len(a)==13
for j,p in enumerate(a,1):
 assert not issues(j,p),(j,issues(j,p))
assert issues(7,dict(a[6],lead='Exposure varied, but sedation did not.'))
assert issues(7,dict(a[6],title='Sedation was unchanged'))
assert issues(8,dict(a[7],lead='There was no effect on expression.'))
assert issues(10,dict(a[9],lead='LINCS signature coverage shows limited overlap with earlier metadata.'))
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
# Independent check using standard-library correlation on the frozen landmark rows.
import statistics as st
meta=load('data/l1000_source.json')['selected']
z=load('experiment/l1000.json')
with open('data/l1000.csv') as handle:
 header,*data=csv.reader(handle)
assert header[3:]==[m['signature'] for m in meta]
land=[list(map(float,row[3:])) for row in data if row[2]=='landmark']
assert len(land)==978 and len(meta)==17
assert set(z['inferred_markers'])==set(genes)
columns=list(zip(*land))
matched=[];other=[]
for i,a1 in enumerate(meta):
 for j,b1 in enumerate(meta):
  if (a1['hours'],b1['hours'])!=(6,24) or a1['plate']!=b1['plate']:continue
  if not any(t['cell']==a1['cell'] and t['plate']==a1['plate'] and t['hours']==24 for t in meta):continue
  if not any(t['cell']==b1['cell'] and t['plate']==b1['plate'] and t['hours']==6 for t in meta):continue
  group=matched if a1['cell']==b1['cell'] else other
  group.append(st.correlation(columns[i],columns[j]))
assert len(matched)==6 and len(other)==14
assert round(st.median(matched),4)==z['median_r']
assert round(st.median(other),4)==z['mismatch_median_r']
print('PASS: independent L1000 correlations')
# Reproduce previous false negatives in memory, never modify the report.
from pypdf import PdfReader
from decimal import Decimal
import re
for index,field,corrupt in [(5,'lead','HR 11.41'),(11,'lead','Median r was 0.9992.'),(13,'limit','Synergy remains unproven but is proven.'),(7,'limit','concentration?time')]:
 test=dict(a[index-1]);test[field]=corrupt
 assert issues(index,test),(index,field)
for field in ('lead','body','limit','title'):
 assert issues(5,dict(a[4],**{field:'HR 11.41'}))
assert not issues(5,dict(a[4],limit='The cohort reported HR 1.410.'))
print('PASS: corrupted values, contradiction, encoding and numeric formatting tests')
projection=load('experiment/projection.json')
for db in ('kegg','reactome'):
 groups=[set(genes[r['receptor']][db])|set(genes[r['enzyme']][db]) for r in csv.DictReader(open('data/panel.csv'))]
 assert set.intersection(*groups)==set(projection['shared'][db]['ids'])
 assert len(set.union(*groups))==projection['shared'][db]['union']
assert len({x['signature'] for x in meta}&{r['sig_id'] for r in csv.DictReader(open('data/lincs.csv'))})==z['overlap_old_ids']
def norm(s):return ''.join(s.lower().split()).replace('\u2013','-').replace('\u2212','-').replace('\u2019',"'")
pdf=PdfReader('report/SafetyReview.pdf')
assert len(pdf.pages)==14
text=[norm(page.extract_text()) for page in pdf.pages]
for i,page in enumerate(text):
 assert 'concentration?time' not in page and '\ufffd' not in page
 if i<13:
  for k,v in a[i].items():assert norm(v) in page,(i+1,k)
cohort=load('data/cohort.json')
assert norm('HR %.2f (%.2f-%.2f)'%(cohort['HR'],cohort['low'],cohort['high'])) in text[4]
for i,values in {2:[str(v) for v in scores.values()],3:[*projection['shared']['kegg']['ids'],'6/21','2/15'],5:[r['estimate']+'%' for r in csv.DictReader(open('data/prevalence.csv'))],6:['concentration-time','rs3745274'],7:[f'{v[4]:+.4f}' for v in load('experiment/context.json')['mouse']],9:[f"{z['overlap_old_ids']} of {z['profiles']}"],10:[str(z['median_r']),str(z['mismatch_median_r'])],12:['Reactome','STRING','LINCS']}.items():
 for v in values:assert norm(v) in text[i],(i+1,v)
print('PASS: all PDF prose, 14 pages, selected chart and table values, shared nodes and overlap')
