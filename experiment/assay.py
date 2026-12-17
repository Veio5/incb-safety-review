import requests,json
u='https://www.ebi.ac.uk/chembl/api/data/activity.json?molecule_chembl_id=CHEMBL651&target_chembl_id=CHEMBL233&standard_type=Ki&limit=100'
r=requests.get(u,timeout=20).json()
a=[{k:x[k] for k in 'activity_id assay_chembl_id document_chembl_id standard_value standard_relation standard_units assay_description data_validity_comment potential_duplicate'.split()} for x in r['activities']]
print(len(a),a[:1]);json.dump(dict(url=u,total=r['page_meta']['total_count'],rows=a),open('data/ki.json','w'),indent=2)
