import json,csv,itertools,pathlib
def read(name):return json.loads(pathlib.Path('data/'+name).read_text(encoding='utf8'))
ids=list(csv.reader(open('data/identity.csv')))[1:]
assert {r[-2] for r in ids}=={x['InChIKey'] for x in read('pubchem.txt')['PropertyTable']['Properties']}
genes={}
for acc in ['P35372','P14867','P20813','P33261']:
 d=read(acc+'.txt');assert d['organism']['taxonId']==9606
 refs=d['uniProtKBCrossReferences']
 gid=next(x['id'] for x in refs if x['database']=='GeneID')
 genes[d['genes'][0]['geneName']['value']]=dict(accession=acc,gid=gid,kegg=sorted({l.split(':')[-1] for l in open('data/'+gid+'.txt').read().splitlines()}),reactome=[x['id'] for x in refs if x['database']=='Reactome'])
edges={tuple(sorted([x['preferredName_A'],x['preferredName_B']])):x['score'] for x in read('string.txt')}
rows=[]
for a,b in itertools.combinations(genes,2):
 k,l=[set(genes[g]['kegg']) for g in [a,b]]
 r,s=[set(genes[g]['reactome']) for g in [a,b]]
 rows.append([a,b,len(k&l),len(k|l),round(len(k&l)/len(k|l),3),len(r&s),edges.get(tuple(sorted([a,b])),'<0.4 or absent')])
with open('experiment/results.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['A','B','KEGG shared','union','Jaccard','Reactome shared','STRING']);w.writerows(rows)
json.dump(genes,open('experiment/genes.json','w'),indent=2)
maps=dict(list(csv.reader(open('data/maps.csv')))[1:])
shared={}
for a,b,*_ in rows:
 common=set(genes[a]['kegg'])&set(genes[b]['kegg'])
 if common:shared[a+' / '+b]={k:maps[k] for k in sorted(common)}
audit=dict(shared=shared,retained={str(c):[a+' / '+b for (a,b),v in edges.items() if v>=c] for c in [.4,.7]},mixed=[r for r in rows if r[0].startswith(('OPRM','GABRA')) and r[1].startswith('CYP')])
json.dump(audit,open('experiment/audit.json','w'),indent=2)
