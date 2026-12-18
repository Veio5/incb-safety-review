import re,json,csv
from decimal import Decimal
from pathlib import Path
def load(f):return json.loads(Path(f).read_text(encoding='utf8'))
def issues(i,p):
 errors=[]
 def require(ok,msg):
  if not ok:errors.append(msg)
 if set(p)!=set(('title','lead','body','limit')) or not all(isinstance(v,str) and v.strip() for v in p.values()):return ['Use the four specified nonempty fields.']
 s=' '.join(p.values()).lower().replace('\u2212','-')
 require(len(p['body'].split())<=96 and len(p['lead'])<=195 and len(p['limit'])<=210 and len(p['title'])<=61,'Shorten the paragraph and headings.')
 require(p['lead'].lower().strip('. ') not in p['body'].lower(),'Do not repeat the lead.')
 require('concentration?time' not in s and '\ufffd' not in s,'Remove corrupt characters.')
 require(not re.search(r'\b(?:proven|confirmed|established|demonstrated) synergy|\bsynergy (?:is |was |has been )?(?:proven|confirmed|established|demonstrated)|\bis proven\b|\bproves? synergy',s),'Avoid contradictory assertions about synergy.')
 if i in (7,8):
  require(not re.search(r'\b(?:sedation|expression|effects?|groups?) (?:did not(?! reach)|was unchanged|were identical|was identical|was unaffected|does not differ)|\bno (?:difference|effect|change)s?\b|\b(?:proved|confirmed|established) equivalence',s),'Avoid categorical null claims. Report no significant difference, even in headings.')
 if i==7:
  lead=p['lead'].lower()
  require('sedation' in lead and re.search(r'no (?:statistically )?significant|not (?:statistically )?significant|nonsignificant|non-significant',lead),'Include no significant difference in sedation in the lead.')
 if i==8:
  require('equivalen' in s and re.search(r'cannot|does not|do not|did not|not establish',s),'Say non-significance cannot establish equivalence.')
 if i==6:require('does not predict sedation' not in s,'Avoid categorical prediction claims. The study addressed opioid use disorder.')
 if i==3:require('strengthens' not in s,'A lower threshold includes weaker links. Avoid claims of stronger evidence.')
 if i==10:require('aliases were not excluded' not in s,'State that synonyms were not searched.')
 if i==10:require('chart' not in s and 'figure' not in s,'Describe the join without referring to a chart.')
 if i==10:require('because' not in s and 'due to' not in s,'Do not explain zero matches. Their cause is unknown.')
 require(p['limit'].lower().strip('. ') not in p['body'].lower(),'Use a distinct caveat in limit. Do not repeat it in the body.')
 cohort=load('data/cohort.json')
 z=load('experiment/l1000.json')
 if i==10:
  ratio=f"{z['overlap_old_ids']} of {z['profiles']}"
  require(ratio in re.sub(r'\s*(?:/|\bout of\b|\bof\b)\s*(?:the )?', ' of ',s.replace('sixteen','16').replace('seventeen','17')) and not re.search(r'(limited|little|low|no|minimal|small) overlap|do not overlap',s),f'Lead must state {ratio} signature IDs overlap earlier metadata.')
 allowed={1:[],2:[13],3:[.4,.7],4:[.273,.3],5:[cohort[k] for k in ('HR','low','high')],6:[],7:[1.46],8:[v for r in load('experiment/context.json')['mouse'] for v in r[4:]],9:[],10:[],11:[z['median_r'],z['mismatch_median_r']],12:[],13:[]}
 allowed[6]=[v for row in list(csv.reader(open('data/prevalence.csv')))[1:] for v in row[1:]]
 allowed[9]=[v for row in load('experiment/context.json')['human'].values() for v in row.values()]
 for field,value in p.items():
  clean=value.replace('\u2212','-')
  for n in re.findall(r'(?<![\w.])-?\d+\.\d+',clean):
   require(Decimal(n) in {Decimal(str(x)) for x in allowed[i]},'Incorrect decimal in '+field+'. Leave decimals in the chart only.')
  for n in re.findall(r'(?i)\b(?:HR|hazard ratio)\s*(?:=|of|was|is|:)?\s*(\d+(?:\.\d+)?)',clean):
   require(i==5 and Decimal(n)==Decimal(str(cohort['HR'])),'Wrong HR value or scope.')
 if i==1:require(all(t in s for t in ['diazepam','methadone','sedat','placebo']) and not any(t in s for t in ['mortality','either drug','death']),'Use methadone, diazepam, placebo and sedation only.')
 if i==2:require('cryo' in s and '6hup' in s and 'crystal' not in s,'Mention cryo-EM structure 6HUP.')
 if i==3:require(all(t in s for t in ['0.4','0.7','cyp2b6','cyp2c19']) and 'other pairs' not in s,'At 0.4 four links remain. At 0.7 only CYP2B6 and CYP2C19 remain.')
 if i==4:require('seizure' in s and 'jaccard' in s and 'gene sets' not in s,'Jaccard compares pathway IDs. Exclude seizure endpoint.')
 if i==5:require('benzodiazepine' in s and 'confound' in s and not re.search(r'\b(wide|narrow|broad confidence)\b',s),'State benzodiazepine class and confounding. No interval width judgement.')
 if i==6:require('anxiety' in s and 'oprm1' in s and 'ctd' in s,'Mention OPRM1, anxiety and CTD.')
 if i==7:require(all(t in s for t in ['cyp2c19','cyp2b6','cpic']),'Distinguish CYP2C19, CYP2B6 and CPIC.')
 if i==10:require('methadone' in s and 'overlap' in s,'Mention methadone and identifier overlap.')
 if i==11:require('inferred' in s and 'diazepam' in s,'Mention inferred genes and diazepam alone.')
 if i==12:require('preston' in s and 'pupil' in s and 'additiv' in s,'Explain Preston pupil comparison and additivity.')
 if i==13:
  require('placebo' in s and 'sedat' in s and 'synerg' in s and re.search('greater|more |higher|increas',s),'Report the direction of sedation versus placebo and address synergy.')
  require(re.search('unproven|uncertain|unresolved|insufficient|not |cannot|doesn.t|no evidence|didn.t|lack',s),'State what remains uncertain.')
 if i==3:require('synergy between the retained' not in s,'Avoid clinical claims about enzyme pairs.')
 if i==5:require('retention benefits' not in s,'Retention is observational.')
 if i==6:require(('48' in s or 'randomized' in s) and ('ect' in s.split() or 'ect ' in s or 'electroconvulsive' in s or 'depressed' in s),'Mention the randomized anxiety trial and depressed inpatients.')
 if i==7:require('cyp2c19 exposure' not in s,'The exposure is to diazepam, not CYP2C19.')
 if i==9:require('absent' not in s,'Do not infer absence from rounding.')
 if i==10:require('alias' in s or 'synonym' in s,'Mention aliases.')
 if i==11:require(not re.search(r'mismatched screens|different screens|across nine|across 9|graph supplies',s),'Compare different cells within the same screen.')
 if i==12:require('showed no supra' not in s,'Distinguish missing evidence from a null result.')
 if i==13:require(len(p['body'])<445 and len(p['limit'])<130,'Use 45 words for the body and 12 for the limit.')
 if i==3:require(('four' in s or '4 links' in s) and 'oprm1' not in s and 'gabra1' not in s,'Report four links at 0.4, without listing names, and only CYP2B6 with CYP2C19 at 0.7.')
 if i==6:require('gabra1' not in s and 'cyp2c19' not in s,'Focus on indication, not molecular annotations.')
 if i==7:require('times higher' not in s,'Use fold ratio to describe AUC, not times higher.')
 if i==9:require(not re.search(r'higher .*than|lower .*than',s),'Discuss the baseline tissue pattern without ranking genes.')
 if i==11:require('one screen' not in s,'Two screens, matching within each screen.')
 if i==10:require(not re.search(r'\d+ (?:unique )?compounds',s) and 'signature' in s,'Use signature records as the unit, not compounds.')
 if i==3:require('string' not in p['title'].lower() or 'STRING' in p['title'],'Capitalize STRING in the title.')
 if i==10:require('17 older' not in s and '17 signature ids from the older' not in s and 'independent experiments contribute' not in s,'The newer matrix is the denominator. Omit numbers in prose.')
 if i==10:require('because aliases' not in s and 'due to aliases' not in s,'The cause of missing exact matches is unknown. Discuss aliases only as a possible limitation.')
 return errors
