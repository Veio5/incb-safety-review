import requests,concurrent.futures,pathlib,tempfile
urls=['https://ftp.ncbi.nlm.nih.gov/geo/series/GSE76nnn/GSE76700/matrix/GSE76700-GPL20775_series_matrix.txt.gz','https://ftp.ncbi.nlm.nih.gov/geo/series/GSE92nnn/GSE92742/suppl/GSE92742_Broad_LINCS_sig_info.txt.gz','https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-5214/E-MTAB-5214-tpms.tsv','https://www.ebi.ac.uk/gxa/experiments-content/E-MTAB-5214/resources/ExperimentDownloadSupplier.RnaSeqBaseline/tpms.tsv','https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-5214/','https://ftp.ncbi.nlm.nih.gov/geo/series/GSE70nnn/GSE70138/suppl/GSE70138_Broad_LINCS_sig_info_2017-03-06.txt.gz']
urls+=['https://ftp.ncbi.nlm.nih.gov/geo/series/GSE76nnn/GSE76700/matrix/','https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE76700&targ=self&form=text&view=full']
urls.append('https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL20nnn/GPL20775/soft/GPL20775_family.soft.gz')
def get(i):
 try:
  r=requests.get(urls[i],timeout=120);print(i,r.status_code,len(r.content),r.content[:50],flush=True)
  if r.ok:(pathlib.Path(tempfile.gettempdir())/('dmex'+str(i))).write_bytes(r.content)
 except Exception as e: print(e)
urls.append(urls[4]+'E-MTAB-5214-configuration.xml')

if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(3) as pool:list(pool.map(get,[0,1,2,5,7,8,9]))
