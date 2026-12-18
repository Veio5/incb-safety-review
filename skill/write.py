import requests,json,os,pathlib
P=pathlib.Path
files=['skill/SKILL.md','data/evidence.txt','experiment/results.csv','data/prevalence.csv','experiment/context.json','experiment/audit.json','data/links.csv']
key=os.getenv('UPSTAGE_API_KEY') or json.loads((P.home()/'.local/share/opencode/auth.json').read_text())['upstage']['key']
payload=dict(temperature=0,model='solar-pro4',messages=[dict(role='system',content=P(files[0]).read_text()),dict(role='user',content='Write the eleven pages using these extracts.\n'+'\n'.join(P(f).read_text() for f in files[1:]))])

from validate import constraints,issues
payload['messages'][1]['content']+='\nExact network opening: '+' '.join(constraints())
receipts=[]
def generate(instruction):
 messages=payload['messages']+[dict(role='user',content=instruction)]
 r=requests.post('https://api.upstage.ai/v1/chat/completions',headers={'Authorization':'Bearer '+key},json={**payload,'messages':messages},timeout=180)
 r.raise_for_status()
 d=r.json()
 assert d['model'].startswith('solar-pro4')
 receipts.append({k:d.get(k) for k in ['model','created','usage','id']})
 out=d['choices'][0]['message']['content']
 return json.loads(out[out.index('['):out.rindex(']')+1])
a=generate('Write all eleven pages. Preserve the supplied network opening exactly in page C body.')
assert len(a)==11
for j in range(11):
 for attempt in range(3):
  errors=issues(j+1,a[j])
  if not errors:break
  print('Retry',j+1,errors,flush=True)
  a[j]=generate('Return a JSON array with only page '+chr(65+j)+'. Correct these issues: '+str(errors)+' Network opening if page C: '+' '.join(constraints()))[0]
 assert not issues(j+1,a[j]),(j+1,issues(j+1,a[j]))
P('report').mkdir(exist_ok=True)
P('report/solar.json').write_text(json.dumps(a,indent=2))
P('report/model.json').write_text(json.dumps(dict(model=receipts[0]['model'],calls=receipts),indent=2))
