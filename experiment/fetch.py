import requests,concurrent.futures as cf,json,pathlib
u={'pubchem':'https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/4095,3016/property/InChIKey,MolecularFormula/JSON','trial':'https://clinicaltrials.gov/api/v2/studies?query.term=methadone%20AND%20diazepam&fields=NCTId,BriefTitle&pageSize=15','pdb':'https://data.rcsb.org/rest/v1/core/entry/6HUP','string':'https://string-db.org/api/json/network?identifiers=OPRM1%0dGABRA1%0dCYP2B6%0dCYP2C19&species=9606&required_score=400'}
for id,p in zip([4988,2554,1555,1557],['P35372','P14867','P20813','P33261']):
 u[p]='https://rest.uniprot.org/uniprotkb/'+p+'.json'
 u[str(id)]='https://rest.kegg.jp/link/pathway/hsa:'+str(id)
 u['r'+p]='https://reactome.org/ContentService/data/pathways/low/entity/'+p+'?species=9606'
def get(k):
 try:
  r=requests.get(u[k],timeout=18);r.raise_for_status()
  pathlib.Path('data/'+k+'.txt').write_bytes(r.content);print(k,len(r.content))
 except Exception as e:print(k,str(e)[:55])
if __name__=='__main__':
 with cf.ThreadPoolExecutor(5) as pool:list(pool.map(get,u))
 pathlib.Path('data/urls.json').write_text(json.dumps(u,indent=2))
