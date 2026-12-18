import json,csv,re
from pathlib import Path
def load(f):return json.loads(Path(f).read_text(encoding='utf8'))
def constraints():
 audit=load('experiment/audit.json')
 mixed=[x for x in audit['mixed'] if isinstance(x[-1],float)]
 lo,hi=sorted(audit['retained'],key=float)
 names=[' with '.join(x[:2]) for x in mixed]
 only=audit['retained'][hi]
 assert len(only)==1 and len(names)==2
 return [f'At {lo}, STRING retains {names[0]} and {names[1]}.',f'At {hi}, only the enzyme pair remains.']
def issues(i,p):
 s=' '.join(p.values()).lower().replace('?','-')
 errors=[]
 def require(test,msg):
  if not test:errors.append(msg)
 require(set(p)=={'title','lead','body','limit'},'keys')
 require(len(p['body'].split())<=100,'shorten body')
 require(len(p['limit'].split())<=36,'shorten limit')
 if i==1:require('sedation' in s and 'methadone' in s and 'diazepam' in s,'name drugs and outcome')
 if i==2:require('crystal' not in s and '6hup' in s,'identify cryo-EM complex 6HUP')
 if i==3:
  require(p['body'].startswith(' '.join(constraints())), 'use exact opening from computed threshold audit')
  require('below' not in s and 'stricter' not in s,'avoid redundant threshold claims')
 if i==4:require('seizure' in s and 'jaccard' in s,'address seizure exclusion and Jaccard')
 if i==5:require(all(t in s for t in ['1.41','1.32','1.5','benzodiazepine','confound']),'include cohort interval and confounding')
 if i==6:require('anxiety' in s and 'oprm1' in s and '[s15]' in s,'cite CTD and OPRM1 evidence')
 if i==7:require('cyp2c19' in s and 'cyp2b6' in s and 'cpic' in s,'compare both genes and CPIC')
 if i==8:
  r=load('experiment/context.json')['mouse'][3]
  require(str(r[4]) in s and str(r[5]) in s,'report signed difference and p')
 if i==9:require('liver' in s and 'absent' not in s,'discuss liver and avoid claims of absence')
 if i==10:require('no exact methadone' in s and 'two signatures' not in s,'use releases not two signatures')
 if i==11:
  z=load('experiment/l1000.json')
  require(all(str(z[k]) in s for k in ('landmarks','median_r','mismatch_median_r')) and 'inferred' in s,'report exact median_r, mismatch_median_r, landmark count and inferred status')
 if i==12:require('preston' in s and 'pupil' in s and 'additiv' in s and 'sedation' in s,'include Preston pupil results versus sedation additivity')
 if i in [12,13]:require(not any(x in s for x in ['missing single','no single-agent','lack of single','no single drug','no monotherapy']),'acknowledge single conditions in Preston')
 if i==13:require('greater sedation' in s and 'synergy remains unproven' in s,'state both conclusion phrases')
 if i==1:require('two named drugs' not in s,'describe the clinical question without filler')
 if i==2:require('crosswalk links compounds to uniprot' not in s,'separate the chemical crosswalk from protein evidence')
 if i==4:require('gene sets' not in s and 'pathway' in s,'Jaccard compares sets of pathway identifiers per protein')
 if i==5:require(p['lead'].lower() not in p['body'].lower(),'do not repeat lead verbatim')
 if i==13:require('placebo' in s and 'single-agent comparisons' not in p['lead'].lower(),'describe diazepam vs placebo during maintenance')
 if i==2:require('to proteins' not in s and 'cryo' in s,'Use separate sentences. The crosswalk identifies compounds only. PDB 6HUP is cryo-EM. ChEMBL is a separate assay source.')
 if i==13:require('this single-agent comparison' not in s and 'prevention-oriented implication:' not in s,'call the crossover an add-on comparison, and explain how FDA preserves treatment access')
 if i==2:require('distinguish assay' not in s and 'different measurements.' not in s,'rewrite notes in fluent academic English')
 return errors
