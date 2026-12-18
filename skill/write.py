import requests,json,os,pathlib
P=pathlib.Path
files=['skill/SKILL.md','data/evidence.txt','experiment/results.csv','data/prevalence.csv','experiment/context.json','experiment/audit.json','data/links.csv','experiment/l1000.json','data/interaction_review.csv']
key=os.getenv('UPSTAGE_API_KEY') or json.loads((P.home()/'.local/share/opencode/auth.json').read_text())['upstage']['key']
payload=dict(temperature=0,model='solar-pro4',messages=[dict(role='system',content=P(files[0]).read_text()),dict(role='user',content='Write the thirteen pages using these extracts.\n'+'\n'.join(P(f).read_text() for f in files[1:]))])

from validate import constraints,issues
payload['messages'][1]['content']+='\nExact network opening: '+' '.join(constraints())
receipts=[]
def generate(instruction,index=None):
 messages=payload['messages']+[dict(role='user',content=instruction)]
 if index is not None:
  task=next(line for line in P(files[0]).read_text().splitlines() if line.startswith(chr(65+index)+'. '))
  sources=['1 4 5','1 2 7 14','3','3 12','4 5 8','6 13 15','7 14','9','10','11','16','17 18','4 5 17 18'][index].split()
  facts='\n'.join(l for l in P('data/evidence.txt').read_text().splitlines() if l.split('|')[0][1:] in sources)
  if index in (7,8,9):facts+=P('experiment/context.json').read_text()
  if index==10:facts+=P('experiment/l1000.json').read_text()
  if index in (2,3):facts+=P('experiment/audit.json').read_text()
  if index==1:task='Write a polished English paragraph explaining how chemical IDs [S1], a human binding assay and a cryo-EM receptor complex [S2] provide different kinds of evidence. Use complete sentences in active voice. Include 6HUP and cryo-EM. Never give editorial instructions.'
  if index==12:task='Summarize greater sedation with diazepam versus placebo during maintenance [S4]. Write the exact phrases greater sedation and synergy remains unproven. Explain that pupil findings [S17] cannot establish sedation additivity. Mention FDA access caution [S5].'
  messages=[dict(role='system',content='You write one page of an English safety report. Return a JSON array with one object. Keys title (under 40 characters), lead (one finding in 18 words), body (50 words), limit (one distinct caveat). No medical instructions, no doses. Cite supplied S codes inline. '+task),dict(role='user',content=facts+'\n'+instruction+' Revision '+str(attempt+1))]
 r=requests.post('https://api.upstage.ai/v1/chat/completions',headers={'Authorization':'Bearer '+key},json={**payload,'messages':messages},timeout=180)
 r.raise_for_status()
 d=r.json()
 assert d['model'].startswith('solar-pro4')
 receipts.append({k:d.get(k) for k in ['model','created','usage','id']})
 out=d['choices'][0]['message']['content']
 return json.loads(out[out.index('['):out.rindex(']')+1])
import sys
if '--review' in sys.argv:
 a=json.loads(P('report/solar.json').read_text())
 receipts.extend(json.loads(P('report/model.json').read_text())['calls'])
else:
 a=generate('Write all thirteen pages. Preserve the supplied network opening exactly in page C body.')
assert len(a)==13
for j in range(13):
 for attempt in range(3):
  errors=issues(j+1,a[j])
  if not errors:break
  print('Retry',j+1,errors,flush=True)
  a[j]=generate('Return a JSON array with only page '+chr(65+j)+'. Correct these issues: '+str(errors)+'. Output only 45 words for body. '+('Network opening: '+' '.join(constraints()) if j==2 else ''),j)[0]
 assert not issues(j+1,a[j]),(j+1,issues(j+1,a[j]))
P('report').mkdir(exist_ok=True)
P('report/solar.json').write_text(json.dumps(a,indent=2))
P('report/model.json').write_text(json.dumps(dict(model=receipts[0]['model'],calls=receipts),indent=2))
