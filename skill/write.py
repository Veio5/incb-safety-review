import requests,json,os,pathlib
P=pathlib.Path
files=['skill/SKILL.md','data/evidence.txt','experiment/results.csv','data/prevalence.csv']
key=os.getenv('UPSTAGE_API_KEY') or json.loads((P.home()/'.local/share/opencode/auth.json').read_text())['upstage']['key']
payload=dict(model='solar-pro4',messages=[dict(role='system',content=P(files[0]).read_text()),dict(role='user',content='Write the six pages using these extracts.\n'+'\n'.join(P(f).read_text() for f in files[1:]))])
import sys
revise='--revise' in sys.argv
single="--network" in sys.argv
if single:
 revise=True
 payload["messages"].append(dict(role="user",content="Return a JSON array with ONE object for page 3 only. Six possible pairs. Four returned links at 0.4 and one at 0.7."))
elif revise:
 payload["messages"].append(dict(role="user",content="Only return two objects this time, for pages 3 and 4 respectively, following the final revision rules."))
r=requests.post('https://api.upstage.ai/v1/chat/completions',headers={'Authorization':'Bearer '+key},json=payload,timeout=180)
r.raise_for_status()
d=r.json()
out=d['choices'][0]['message']['content']
a=json.loads(out[out.index('['):out.rindex(']')+1])
if revise:
 assert len(a)==(1 if single else 2)
 full=json.loads(P("report/solar.json").read_text())
 full[2:2+len(a)]=a
 a=full
assert len(a)==6
P('report/solar.json').write_text(json.dumps(a,indent=2))
P('report/network.json' if single else 'report/revision.json' if revise else 'report/model.json').write_text(json.dumps({k:d.get(k) for k in ['model','created','usage','id']},indent=2))
