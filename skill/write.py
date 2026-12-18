import requests,json,os,sys,hashlib,concurrent.futures
from pathlib import Path as P
P('report').mkdir(exist_ok=True)
from validate import issues,load
key=os.getenv('UPSTAGE_API_KEY') or load(P.home()/'.local/share/opencode/auth.json')['upstage']['key']
rules,plan=P('skill/SKILL.md').read_text(encoding='utf8').split('@@')
tasks=plan.strip().splitlines()
refs=dict(line.split('|',1) for line in P('data/evidence.txt').read_text(encoding='utf8').splitlines() if line.strip())
sources=['1 4','1 2 7','3','3 12','4 5 8','6 13 15','7 14','9','10','11 16','16','4 17 18','4 5 17 18']
files=['data/panel.csv','data/links.csv','experiment/audit.json','experiment/projection.json','data/cohort.json','data/prevalence.csv','data/links.csv','experiment/context.json','experiment/context.json','experiment/l1000.json','experiment/l1000.json','data/interaction_review.csv','experiment/projection.json']
def generate(i):
 facts='\n'.join('[S'+n+'] '+refs['S'+n] for n in sources[i-1].split())
 data=P(files[i-1]).read_text(encoding='utf8')
 if i in (8,9):data=json.dumps(json.loads(data)['mouse' if i==8 else 'human'])
 if i==3:
  retained=load('experiment/audit.json')['retained']
  data='STRING retained protein pairs at two thresholds: '+str({k:len(v) if k in ('0.4','400') else v for k,v in retained.items() if k in ('0.4','0.7','400','700')})
 if i==6:facts=facts.replace('human GABRA1 activity (PMID 15864560), CYP2C19 metabolism (PMID 15286053), and ','')
 if i==6:data='Indication and outcome are different. Include both study populations.'
 if i==7:data='Separate exposure, sedation and dosing endpoints. Use ratios as times the reference, never times higher.'
 if i==9:data='GABRA1: cortex 45 TPM, liver rounded zero. CYP2B6: liver 95 TPM, cortex rounded zero. Compare tissues WITHIN each gene separately.'
 if i==11:
  z=load('experiment/l1000.json')
  data=f"{len(z['paired_time'])} pairs within screens. Median r {z['median_r']} vs {z['mismatch_median_r']} in different cells within screens. Inferred genes: {list(z['inferred_markers'])}."
 if i==10:facts=facts.split('[S16]')[0]
 if i==10:data=f"Join field: sig_id. {load('experiment/l1000.json')['overlap_old_ids']} of {load('experiment/l1000.json')['profiles']} diazepam Level 5 IDs overlap earlier metadata. Exact methadone name matches: none. Cause unknown. Synonym coverage untested."
 if i==4:data+=P('data/maps.csv').read_text()
 if i==13:data+=P('data/interaction_review.csv').read_text()
 errors=[];records=[]
 for attempt in range(4):
  task=tasks[i-1]+'\n'+facts+'\n'+data
  if errors:task+='\nRewrite carefully. '+' '.join(errors)+' Use 45 words for the body. Revision '+str(attempt)
  payload={'model':'solar-pro4','temperature':0.1,'messages':[{'role':'system','content':rules},{'role':'user','content':task}]}
  r=requests.post('https://api.upstage.ai/v1/chat/completions',headers={'Authorization':'Bearer '+key},json=payload,timeout=180)
  r.raise_for_status();d=r.json()
  assert d['model'].startswith('solar-pro4')
  records.append(dict(page=i,**{k:d.get(k) for k in ['id','model','created','usage']}))
  text=d['choices'][0]['message']['content']
  try:p=json.loads(text[text.index('{'):text.rindex('}')+1])
  except ValueError:errors=['Return only valid JSON.'];continue
  errors=issues(i,p)
  if not errors:
   P(f'report/.draft{i}').write_text(json.dumps([p,records]))
   print('Validated',i,flush=True)
   return p,records
  print('Retry',i,errors,flush=True)
 raise ValueError((i,errors))
assert len(tasks)==len(files)==len(sources)==13
if '--resume' in sys.argv:
 pages=[None]*13;calls=[];selected=set(range(1,14))
 for i in range(1,14):
  d=P(f'report/.draft{i}')
  if d.exists():
   page,rec=load(d)
   if not issues(i,page):
    pages[i-1]=page;calls.extend(rec);selected.remove(i)
elif '--review' in sys.argv:
 pages=load('report/solar.json');calls=load('report/model.json')['calls']
 selected={int(x) for x in sys.argv[2:]}
else:
 selected=set(range(1,14));pages=[None]*13;calls=[]
with concurrent.futures.ThreadPoolExecutor(3) as pool:
 futures={pool.submit(generate,i):i for i in sorted(selected)}
 for f in concurrent.futures.as_completed(futures):
  i=futures[f];pages[i-1],trace=f.result();calls.extend(trace)
P('report').mkdir(exist_ok=True)
P('report/solar.json').write_text(json.dumps(pages,indent=2))
P('report/model.json').write_text(json.dumps(dict(model=calls[0]['model'],calls=calls),indent=2))
