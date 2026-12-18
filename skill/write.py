import requests,json,os,pathlib
P=pathlib.Path
files=['skill/SKILL.md','data/evidence.txt','experiment/results.csv','data/prevalence.csv','experiment/context.json']
key=os.getenv('UPSTAGE_API_KEY') or json.loads((P.home()/'.local/share/opencode/auth.json').read_text())['upstage']['key']
payload=dict(temperature=0.15,model='solar-pro4',messages=[dict(role='system',content=P(files[0]).read_text()),dict(role='user',content='Write the nine pages using these extracts.\n'+'\n'.join(P(f).read_text() for f in files[1:]))])
r=requests.post('https://api.upstage.ai/v1/chat/completions',headers={'Authorization':'Bearer '+key},json=payload,timeout=180)
r.raise_for_status()
d=r.json()
out=d['choices'][0]['message']['content']
a=json.loads(out[out.index('['):out.rindex(']')+1])
assert len(a)==9 and all(set(p)=={'title','lead','body','limit'} for p in a)
P('report').mkdir(exist_ok=True)
P('report/solar.json').write_text(json.dumps(a,indent=2))
P('report/model.json').write_text(json.dumps({k:d.get(k) for k in ['model','created','usage','id']},indent=2))
