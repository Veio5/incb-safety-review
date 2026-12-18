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
 txt(.075,.049,'18 DEC 2026     /     SAFETY EVIDENCE                                      SOLAR PRO 4',8,navy,True)
 txt(.86,.049,f'{i:02} / 14',9,teal,True)
def finish():
 f.canvas.draw()
 for t in f.texts:
  box=t.get_window_extent().transformed(f.transFigure.inverted())
  if box.x1>.96 or box.y0<0:print('overflow',t.get_text()[:45],box)
 pdf.savefig(f);plt.close(f)
ctx=json.load(open('experiment/context.json'))
audit=json.load(open('experiment/audit.json'))
projection=json.load(open('experiment/projection.json'))
cohort=json.load(open('data/cohort.json'))
lincs=json.load(open('experiment/l1000.json'))
estimate="HR %.2f  (%.2f–%.2f)"%(cohort['HR'],cohort['low'],cohort['high'])
for page,p in enumerate(pages,1):
 i=[0,2,3,12,4,5,6,7,8,9,13,14,11][page-1]
 name=['OVERVIEW','TARGETS','NETWORK','PATHWAYS','CLINICAL','PSYCHIATRY','VARIATION','GEO','ATLAS','COVERAGE','L1000','INTERACTION','SYNTHESIS'][page-1]
 start(page,f'{page:02}   {name}')
 txt(.075,.908,p['title'],20,navy,True,40)
 txt(.075,.802,p['lead'],11.6,teal,False,77)
 if i==0:
  ax=f.add_axes([.07,.437,.86,.265]);ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off')
  def box(x,y,t,c):
   ax.text(x,y,t,ha='center',va='center',fontsize=9,color='white',weight='bold',bbox=dict(boxstyle='round,pad=.6',fc=c,ec='none'))
  for x,t,u,v in [(.16,'INCB / PubChem','ChEMBL / PDB','UniProt / KEGG'),(.50,'CTD / ClinPGx','Human evidence','Trial / cohort'),(.84,'GEO / Atlas','RNA context','LINCS MODZ')]:
   ax.plot([x,x],[.34,.90],color=navy,lw=1.4,ls='-' if x<.3 else '--')
   for y,l in [(.91,t),(.625,u),(.34,v)]:box(x,y,l,navy if y>.8 else teal)
   ax.plot([x,.5],[.29,.095],ls='--',color=rust,lw=1.3)
  for x,t,u in [(.16,'CID + structure','accession / GeneID'),(.50,'drug + phenotype','population / endpoint'),(.84,'species + symbol','compound name')]:
   for y,v in [(.766,t),(.48,u)]:ax.text(x,y,v,ha='center',va='center',fontsize=8,backgroundcolor='white')
  box(.5,.08,'Clinical question   /   impaired alertness',navy)
  txt(.08,.423,'Solid = record linkage       Dashed = contextual comparison or interpretation',9,teal)
 elif i==2:
  table([['INCB source','PubChem','Evidence','Human protein'],['NM 002  /  I  /  p. 5','4095','CHEMBL5046487','OPRM1   P35372'],['PD 006  /  IV  /  p. 10','3016','PDB 6HUP','GABRA1   P14867']], [.09,.315,.49,.71])
  for j,(n,v) in enumerate(g.items()):txt(.09+.21*j,.504,n+'   '+v['accession']+'\nGene '+v['gid'],9,teal,True)
  txt(.086,.451,'Marker pairs   /   Methadone: OPRM1 + CYP2B6     |     Diazepam: GABRA1 + CYP2C19',9,navy,True)
 elif i==3:
  for j,cut in enumerate([.4,.7]):
   ax=f.add_axes([.075+.437*j,.553,.41,.129])
   ax.set(xlim=(-.4,1.4),ylim=(-.3,1.3));ax.axis('off')
   pos=dict(zip(g,[(0,1),(1,1),(0,0),(1,0)]))
   for a,b,*_,v in rows[1:]:
    if v.startswith('<') or float(v)<cut:continue
    x,y=pos[a];u,w=pos[b];ax.plot([x,u],[y,w],color=teal,lw=3*float(v))
    ax.text((x+u)/2,(y+w)/2,v,ha='center',va='center',fontsize=8,backgroundcolor='white')
   for n,(x,y) in pos.items():
    ax.text(x,y,n,color='white',ha='center',va='center',fontsize=9,weight='bold',bbox=dict(boxstyle='round,pad=.5',fc=navy if y else teal,ec='none'))
   ax.set_title('STRING   /   score >= '+str(cut),fontsize=10,color=navy)
  for j,r in enumerate(audit['mixed']):
   x=.08+.425*(j//2)
   txt(x,.538-(j%2)*.041,r[0]+' / '+r[1]+'    '+(str(r[-1]) if isinstance(r[-1],float) else 'no edge returned'),9,navy,True)
  txt(.08,.429,'Functional associations [S3]     /     Navy = receptor proteins     |     Teal = metabolic enzymes',9,teal)
 elif i==12:
  lines=[['Protein pair','KEGG ID','Shared map']]
  for pair,m in audit['shared'].items():
   for n,(code,v) in enumerate(m.items()):lines.append([pair if n==0 else '',code,v])
  table(lines,[.088,.36,.51],.031,sz=9.1)
  counts=projection['shared']
  txt(.08,.454,'Across selected drug panels   /   '+ '     '.join(f"{db}  {len(counts[key]['ids'])}/{counts[key]['union']}" for db,key in [('KEGG','kegg'),('Reactome','reactome')])+f"     Receptors alone: {len(projection['receptor_only'])} KEGG maps",9,navy,True)
  txt(.08,.428,'Jaccard = shared / union      '+ '     '.join(f'{r[0]} / {r[1]}  {r[2]}/{r[3]} = {float(r[4]):.3f}' for r in (rows[1],rows[-1])),8.6,teal,True)
 elif i==4:
  table([['Source','Comparison','Finding'],['Trial [S4]','Diazepam vs placebo','More reported sedation'],['Cohort [S5]','Any benzodiazepine vs none',estimate],['Registry [S8]','NCT04622995','No posted results']], [.09,.29,.67])
  txt(.08,.461,'Crossover n = 8 per group     |     Cohort: all-cause mortality hazard ratio and 95% CI',9,teal,True)
 elif i==5:
  ax=f.add_axes([.29,.485,.58,.18])
  for j,(n,v,l,h) in enumerate(list(csv.reader(open('data/prevalence.csv')))[1:]):
   a,b,c=map(float,[v,l,h]);ax.plot([b,c],[j,j],lw=2,color=teal);ax.scatter(a,j,s=48,color=navy,zorder=3);ax.text(c+1,j,v+'%',va='center',fontsize=9);ax.text(-1,j,n,ha='right',va='center')
  ax.set(xlim=(0,49),ylim=(4.6,-.6),yticks=[],xlabel='Current prevalence (%) with 95% confidence intervals   [S6]');ax.spines[:].set_visible(False);ax.grid(axis='x',alpha=.2)
 elif i==6:
  table([['Endpoint','Study or source','Evidence'],['Exposure','30 volunteers','CYP2C19 and AUC [S7]'],['Sedation','15 volunteers','CYP2C19: inconclusive [S14]'],['CYP2B6 dosage','ClinPGx PA450401','rs3745274   /   Level 3 [S14]'],['CYP2B6 guidance','CPIC 2024','No prescribing change [S7]']], [.09,.29,.56],.045,sz=9.5)
  txt(.08,.449,'AUC = area under the concentration-time curve. Different samples for exposure and sedation.',9,teal)
 elif i==7:
  ax=f.add_axes([.34,.495,.54,.185])
  for j,(gene,t,c,d,v,pval) in enumerate(ctx['mouse']):
   ax.barh(j,v,color=teal if gene=='Gabra1' else navy,height=.55)
   ax.text(-.24,j,gene+'   '+t,ha='right',va='center',fontsize=9)
   ax.text(.052,j,f'{v:+.4f}    p={pval:.2f}',va='center',fontsize=9)
  ax.axvline(0,color=navy,lw=.7)
  ax.set(xlim=(-.23,.19),ylim=(5.6,-.6),yticks=[],xticks=[-.2,-.1,0,.1],xlabel='Mean array signal difference (diazepam minus vehicle)')
  ax.spines[:].set_visible(False)
  txt(.09,.432,'GSE76700   /   GPL20775     |     Three mice per group     |     Unadjusted permutation tests',9,teal)
 elif i==8:
  import numpy as np
  genes=list(g)
  vals=np.array([[r[k] for k in genes] for r in ctx['human'].values()])
  ax=f.add_axes([.325,.49,.56,.17])
  ax.imshow(np.log1p(vals),cmap='BuGn',aspect='auto')
  ax.set(xticks=range(4),xticklabels=genes,yticks=range(4),yticklabels=list(ctx['human']))
  ax.tick_params(length=0,pad=7,labelsize=9);ax.xaxis.tick_top();ax.spines[:].set_visible(False)
  for (j,k),v in np.ndenumerate(vals):ax.text(k,j,f'{v:g}',ha='center',va='center',color='white' if v>=13 else navy,weight='bold')
  txt(.09,.459,'Median TPM   /   Darker cells indicate higher expression on a log(1 + TPM) scale.',9,teal)
 elif i==13:
  import numpy as np
  z=json.load(open('experiment/l1000.json'))
  pairs=z['paired_time']
  ax=f.add_axes([.175,.488,.30,.174])
  ax.barh(range(len(pairs)),[r['r'] for r in pairs],color=teal,height=.62)
  ax.axvline(z['median_r'],ls='--',color=rust,lw=1)
  for j,r in enumerate(pairs):ax.text(r['r']+.013,j,f"{r['r']:.3f}",va='center',fontsize=8)
  ax.set(yticks=range(len(pairs)),yticklabels=[r['cell'] for r in pairs],xlim=(0,.65),ylim=(5.6,-.6))
  ax.set_title('6 h vs 24 h   /   Pearson r',fontsize=10,weight='bold')
  ax.spines[:].set_visible(False);ax.tick_params(labelsize=8,length=0)
  matrix=list(csv.reader(open('data/l1000.csv')))[1:]
  lm=[r for r in matrix if r[2]=='landmark']
  values=np.array([r[3:] for r in lm],float)
  pick=np.argsort(-np.median(abs(values),axis=1))[:6]
  ax=f.add_axes([.623,.488,.29,.174])
  ax.imshow(values[pick],cmap='BrBG',aspect='auto',vmin=-3,vmax=3)
  ax.set(yticks=range(6),yticklabels=[lm[k][1] for k in pick],xticks=[0,4,8,12,16],xticklabels=[1,5,9,13,17])
  ax.tick_params(length=0,labelsize=8);ax.spines[:].set_visible(False)
  ax.set_title('MODZ   /   signature index',fontsize=10,weight='bold')
  txt(.08,.462,f"Median r: matched {lincs['median_r']} (n = 6, dashed line)    |    different cells {lincs['mismatch_median_r']} (n = 14, reused profiles)",8.7,teal,True)
  txt(.08,.438,'Top six by median |MODZ|. Brown: negative. Teal: positive. Clipped at ±3. Source order.',9,teal)
 elif i==14:
  table([['Study','Outcome','What the comparison supports'],['Preston 1984','Pupil / opioid ratings','Above either in some tests'],['Preston 1986','Plasma levels','No clear kinetic interaction'],['Lintzeris 2006','Reported sedation','Increase vs placebo on maintenance'],['Lintzeris 2007','Sedation / performance','No additive estimate in abstract']], [.087,.293,.54],.045,sz=9.1)
  txt(.08,.454,'Decision rule   /   Compare the same endpoint against an explicit additive expectation.',9,teal,True)
 elif i==11:
  for j,(tag,claim,source) in enumerate([('OBSERVED','Greater subjective sedation','Crossover   [S4]'),('ASSOCIATED','Class-level mortality signal','Cohort   [S5]'),('PLAUSIBLE','Convergence on alertness','Distinct markers   [S2]'),('UNRESOLVED','Effect beyond additivity','Sedation   [S17-S18]')]):
   y=.675-j*.058
   rect(.075,y-.036,.85,.05,light if j<2 else '#F6F1EC')
   txt(.089,y,tag,9,teal if j<2 else rust,True);txt(.29,y,claim,10,navy,True);txt(.676,y,source,9)
  txt(.08,.441,'Sensitivity   /   Removing weak STRING links leaves the controlled comparison unchanged.',9,teal,True)
 else:
  table([['Release','Screened','Diazepam','Methadone','Cell IDs']]+[[k,f"{r['screened']:,}",r['diazepam'],r['methadone'],r['cells']] for k,r in ctx['signatures'].items()],[.09,.28,.46,.63,.81])
  txt(.09,.519,'Exact names in trt_cp    /    Cell IDs count matching contexts only.',9,teal)
  rect(.075,.421,.85,.073,light)
  txt(.093,.483,f"Identifier overlap   /   {lincs['overlap_old_ids']} of {lincs['profiles']} Level 5 IDs also occur in the older extracts.",10,navy,True)
  txt(.093,.452,'Coverage and expression use overlapping records. Counts must not be added.',9,teal)
 txt(.075,.396,p['body'],10.1 if page==13 else 10.5,navy,False,84 if page==13 else 80)
 if page==13:
  txt(.076,.246,p['limit'],9.4,teal,True,86)
  table([['Review step','Problem','Change'],['Reactome','Direct request failed','Used UniProt cross-references'],['STRING','Mixed edges omitted','Checked both score thresholds'],['LINCS','Overlapping releases','Matched IDs before interpretation']], [.086,.29,.567],.031,.172,8.8)
 else:
  rect(.075,.082,.85,.12,light);txt(.094,.187,'LIMIT OF EVIDENCE',9,teal,True);txt(.094,.161,p['limit'],10,navy,False,83)
 finish()
start(14,'14   SOURCES')
txt(.075,.902,'Evidence register',24,navy,True)
for j,(k,t) in enumerate([
('S1   Identity','INCB Yellow List 65, NM 002 (I), p. 5 and Green List 36, PD 006 (IV), p. 10. Course crosswalk and PubChem PUG REST, CIDs 4095 and 3016.'),
('S2   Experimental records','ChEMBL activity 24411913, CHEMBL651 / CHEMBL233. RCSB Protein Data Bank, 6HUP, human GABA-A receptor complex.'),
('S3   Network','UniProt P35372, P14867, P20813, P33261. KEGG hsa gene links and Reactome IDs via UniProt. STRING 9606, four proteins, minimum score 400.'),
('S4   Controlled comparison','Lintzeris et al. (2006). Interactions on mixing diazepam with methadone or buprenorphine in maintenance patients. PMID 16702892.'),
('S5   Cohort and safety context','Best et al. (2024). BMJ Open, Table 3. doi.org/10.1136/bmjopen-2023-074668. FDA methadone label 017116s048lbl (2025), p. 8.'),
('S6   Mental health','Prevalence of mental disorders among people with opioid use disorder. Systematic review and meta-analysis (2022). PMID 35797876.'),
('S7   Pharmacogenetics','Diazepam pharmacokinetics and safety (2022), PMID 36162369. CPIC guideline for CYP2B6 genotype and methadone therapy (2024), PMID 38863207.'),
('S8   Registry','ClinicalTrials.gov NCT04622995. Benzodiazepines in Opiate Replacement Therapy. Status and results fields retrieved 17 December 2026.'),
('S9   GEO','GSE76700, GPL20775. GSM2035906 through GSM2035923. Gene-level Mouse Transcriptome Array. PMID 28596835.'),
('S10   Expression Atlas','E-MTAB-5214, GTEx. Gene TPM file and assay-group configuration. Groups g14, g25, g6 and g27.'),
('S11   LINCS','Broad L1000 signature metadata. GEO GSE92742 and GSE70138 (2017-03-06 file). Exact-name screen, 18 December 2026.'),
('S12   KEGG and AOP-Wiki','KEGG human pathway list. AOP-Wiki AOP 10, seizure endpoint. Excluded as a sedation pathway.'),
('S13   Psychiatric links','OPRM1 and opioid use disorder, PMID 32492095. Anxiety trial, PMID 6132936.'),
('S14   Pharmacogenetics','ClinPGx PA450401 and PA165111375. Sedation by CYP2C19 genotype, PMID 18777597.'),
('S15   CTD','Comparative Toxicogenomics Database, NC State University. D003975, 24 Nov 2026. PMIDs 15864560, 15286053 and 1201456.'),
('S16   Expression','Broad LINCS2020 beta trt_cp, Level 5 MODZ. BRD-K16508793. Matrix identifiers and metadata in data/l1000_source.json.'),
('S17   Comparator evidence','Preston et al. (1984), PMID 6478738. Plasma study (1986), PMID 3096681.'),
('S18   Interpretation','Lintzeris et al. (2007), PMID 17624687. Foucquier and Guedj (2015), PMID 26171228. Abstract-level evidence review.')]):
 y=.82-(j%9)*.082;x=.075+.435*(j//9)
 txt(x,y,k,9.4,teal,True);txt(x,y-.017,t,8.1,navy,False,54)
finish();pdf.close()
