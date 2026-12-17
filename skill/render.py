import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle
import csv,json,textwrap
navy='#152F46';teal='#00796F';light='#E9F4F1';rust='#B54B2E'
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'text.color':navy})
pages=json.load(open('report/solar.json'))
rows=list(csv.reader(open('experiment/results.csv')))
g=json.load(open('experiment/genes.json'))
pdf=PdfPages('report/SafetyReview.pdf')
def txt(x,y,t,size=11,c=navy,b=False,width=0,**kw):
 return f.text(x,y,textwrap.fill(t,width,break_long_words=False,break_on_hyphens=False) if width else t,fontsize=size,color=c,weight='bold' if b else 'normal',va='top',linespacing=1.39,**kw)
def rect(x,y,w,h,c):
 f.add_artist(Rectangle((x,y),w,h,transform=f.transFigure,color=c,zorder=-1))
def table(lines,cols,dy=.051,y=.677,sz=10):
 for j,line in enumerate(lines):
  rect(.075,y-j*dy-dy+.012,.85,dy,navy if not j else light if j%2 else '#F3F6F8')
  for x,v in zip(cols,line):txt(x,y-j*dy,str(v),sz,'white' if not j else navy,not j or x==cols[0])
def start(i,name):
 global f
 f=plt.figure(figsize=(8.27,11.69))
 rect(.075,.94,.85,.003,teal)
 txt(.075,.973,'DATA MINING     /     INCB SAFETY REVIEW',9,teal,True)
 txt(.72,.973,name,9,teal,True)
 txt(.075,.049,'17 DEC 2026     /     HUMAN EVIDENCE                                      SOLAR PRO 4',8,navy,True)
 txt(.86,.049,f'{i:02} / 07',9,teal,True)
def finish():
 f.canvas.draw()
 for t in f.texts:
  box=t.get_window_extent().transformed(f.transFigure.inverted())
  if box.x1>.96 or box.y0<0:print('overflow',t.get_text()[:45],box)
 pdf.savefig(f);plt.close(f)
for i,p in enumerate(pages,1):
 start(i,['01   QUESTION','02   IDENTITY','03   NETWORK','04   OUTCOMES','05   PSYCHIATRY','06   VARIATION'][i-1])
 txt(.075,.908,p['title'],22,navy,True,36)
 txt(.075,.802,p['lead'],12.2,teal,False,76)
 if i==1:
  for j,cut in enumerate([.4,.7]):
   ax=f.add_axes([.075+.437*j,.48,.41,.185])
   ax.set(xlim=(-.4,1.4),ylim=(-.3,1.3));ax.axis('off')
   pos=dict(zip(g,[(0,1),(1,1),(0,0),(1,0)]))
   for a,b,*_,v in rows[1:]:
    if v.startswith('<') or float(v)<cut:continue
    x,y=pos[a];u,w=pos[b];ax.plot([x,u],[y,w],color=teal,lw=3*float(v))
    ax.text((x+u)/2,(y+w)/2,v,ha='center',va='center',fontsize=8,backgroundcolor='white')
   for n,(x,y) in pos.items():
    ax.text(x,y,n,color='white',ha='center',va='center',fontsize=9,weight='bold',bbox=dict(boxstyle='round,pad=.5',fc=navy if y else teal,ec='none'))
   ax.set_title('STRING   /   score >= '+str(cut),fontsize=10,color=navy)
  txt(.08,.452,'Functional associations [S3]     /     Navy = receptor proteins     ?     Teal = metabolic enzymes',9,teal)
 elif i==2:
  table([['INCB source','PubChem','Evidence','Human protein'],['Yellow 65  /  p. 5','4095','CHEMBL5046487','OPRM1   P35372'],['Green 36  /  p. 10','3016','PDB 6HUP','GABRA1   P14867']], [.09,.315,.49,.71])
  for j,(n,v) in enumerate(g.items()):txt(.09+.21*j,.492,n+'\n'+v['accession']+'\nGene '+v['gid'],10,teal,True)
 elif i==3:
  table([['Human pair','KEGG','Jaccard','Reactome','STRING']]+[[a+' / '+b,k+'/'+l,m,n,s if len(s)<7 else '---'] for a,b,k,l,m,n,s in rows[1:]],[.09,.37,.49,.62,.805],.033,sz=9.4)
  txt(.08,.438,'KEGG shared / union     •     Reactome shared IDs     •     --- no returned edge at 0.4',9,teal)
 elif i==4:
  table([['Source','Comparison','Finding'],['Trial [S4]','Diazepam vs placebo','More reported sedation'],['Cohort [S5]','Any benzodiazepine vs none','HR 1.41  (1.32–1.50)'],['Registry [S8]','NCT04622995','No posted results']], [.09,.29,.67])
  txt(.08,.461,'All-cause mortality among methadone recipients   /   hazard ratio and 95% CI',9,teal,True)
 elif i==5:
  ax=f.add_axes([.29,.485,.58,.18])
  for j,(n,v,l,h) in enumerate(list(csv.reader(open('data/prevalence.csv')))[1:]):
   a,b,c=map(float,[v,l,h]);ax.plot([b,c],[j,j],lw=2,color=teal);ax.scatter(a,j,s=48,color=navy,zorder=3);ax.text(c+1,j,v+'%',va='center',fontsize=9);ax.text(-1,j,n,ha='right',va='center')
  ax.set(xlim=(0,49),ylim=(4.6,-.6),yticks=[],xlabel='Current prevalence (%) with 95% confidence intervals   [S6]');ax.spines[:].set_visible(False);ax.grid(axis='x',alpha=.2)
 else:
  table([['Marker','Contrast','Exposure finding'],['CYP2C19','Poor vs normal or rapid','Nearly 2× diazepam AUC'],['CYP2C19','Poor vs intermediate','1.46× diazepam AUC'],['CYP2B6','Reduced function','Larger effect on S than R']], [.09,.29,.62],sz=9.7)
  txt(.08,.46,'AUC = area under the concentration–time curve, normalized in the diazepam study.',9,teal)
 txt(.075,.396,p['body'],10,navy,False,82 if i==3 else 94)
 rect(.075,.082,.85,.12,light);txt(.094,.187,'INTERPRETATION',9,teal,True);txt(.094,.161,p['limit'],9.5,navy,False,92)
 finish()
start(7,'07   SOURCES')
txt(.075,.902,'Evidence register',24,navy,True)
for j,(k,t) in enumerate([
('S1   Identity','INCB Yellow List 65, NM 002 (I), p. 5 and Green List 36, PD 006 (IV), p. 10. Course crosswalk and PubChem PUG REST, CIDs 4095 and 3016.'),
('S2   Experimental records','ChEMBL activity 24411913, CHEMBL651 / CHEMBL233. RCSB Protein Data Bank, 6HUP, human GABA-A receptor complex.'),
('S3   Network','UniProt P35372, P14867, P20813, P33261. KEGG hsa gene links and Reactome IDs via UniProt. STRING 9606, four proteins, minimum score 400.'),
('S4   Controlled comparison','Lintzeris et al. (2006). Interactions on mixing diazepam with methadone or buprenorphine in maintenance patients. PMID 16702892.'),
('S5   Cohort and safety context','Best et al. (2024). BMJ Open, Table 3. doi.org/10.1136/bmjopen-2023-074668. FDA methadone label 017116s048lbl (2025), p. 8.'),
('S6   Mental health','Prevalence of mental disorders among people with opioid use disorder. Systematic review and meta-analysis (2022). PMID 35797876.'),
('S7   Pharmacogenetics','Diazepam pharmacokinetics and safety (2022), PMID 36162369. CPIC guideline for CYP2B6 genotype and methadone therapy (2024), PMID 38863207.'),
('S8   Registry','ClinicalTrials.gov NCT04622995. Benzodiazepines in Opiate Replacement Therapy. Status and results fields retrieved 17 December 2026.')]):
 y=.831-j*.092;txt(.075,y,k,11,teal,True);txt(.075,y-.025,t,10,navy,False,93)
finish();pdf.close()
