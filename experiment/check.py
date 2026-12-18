import csv,json
from pathlib import Path
read=lambda f:json.loads(Path(f).read_text(encoding='utf8'))
rows=list(csv.reader(open('experiment/results.csv')))[1:]
assert len(rows)==6 and [r[4] for r in rows]==['0.273','0.0','0.0','0.0','0.0','0.3']
assert [sum(float(e['score'])>=cut for e in read('data/string.txt')) for cut in [.4,.7]]==[4,1]
assert read('data/nct.json')['hasResults']==False
assert read('data/ki.json')['rows'][0]['standard_value']=='13.0'
a=read('report/solar.json')
import re
def contains(page,term):
 if term[0].isdigit():
  return float(term) in [float(n) for n in re.findall(r"(?<![A-Za-z0-9])\d+(?:\.\d+)?",str(page))]
 return term.lower() in str(page).lower()
for i,terms in [(2,['0.273','0.300']),(3,['1.41','1.32','1.50']),(4,['36.1','29.1']),(5,['CYP2C19','CYP2B6'])]:
 assert all(contains(a[i],t) for t in terms)
assert len(a)==9 and Path('report/SafetyReview.pdf').stat().st_size>10000
for i,terms in [(6,['0.2005','0.1']),(7,['45','95']),(8,['19','42'])]:
 assert all(contains(a[i],t) for t in terms),i
assert read('report/model.json')['model'].startswith('solar-pro4')
assert rows[0][-1]=='0.401' and rows[-1][-1]=='0.929'
assert 'sedation' in str(a[0]).lower()
assert any(t in str(a).lower() for t in ['without established synergy','no established synergy','do not establish synerg','no proof of synergy','cannot establish synergy'])
assert 'methadone' in str(a[8]).lower() and ('zero' in str(a[8]).lower() or contains(a[8],'0') or 'no exact' in str(a[8]).lower())
ctx=read('experiment/context.json')
assert ctx['mouse'][3][-2:]==[-0.2005,0.1]
assert [r['diazepam'] for r in ctx['signatures'].values()]==[19,42]
assert all(r['methadone']==0 for r in ctx['signatures'].values())
assert ctx['human']['liver']['CYP2B6']==95 and ctx['human']['cerebral cortex']['GABRA1']==45
print('PASS')
