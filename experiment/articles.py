import requests,json
for pm in [16702892,35797876,36162369,38863207]:
 u='https://www.ebi.ac.uk/europepmc/webservices/rest/search'
 d=requests.get(u,params={'query':f'EXT_ID:{pm} AND SRC:MED','format':'json','resultType':'core'},timeout=12).json()['resultList']['result'][0]
 json.dump({k:d.get(k) for k in ['id','doi','title','abstractText','authorString']},open(f'data/{pm}.json','w'))
 if pm==16702892:print(d['abstractText'][-780:])
