# Evidence and revision log

| Question or failure | Check | Revision and interpretation |
|---|---|---|
| Why these records? | Require both a pair-specific controlled study and separately traceable human markers. | Purposive case study. One receptor marker per compound from binding or structure, one enzyme per compound from human exposure studies. No claim of an exhaustive target search. |
| Could two metabolic maps explain symptoms? | Compare the actual IDs in audit.json and four mixed pairs. | Report set overlap, not reaction rates. Broad pathways are weak evidence for a specific outcome. |
| Failed direct Reactome requests | HTTP 404 | Use UniProt Reactome references only. A missing reference is not a negative experiment. |
| Wrong threshold prose | Earlier narrative dismissed two scores above 0.4. | Compute returned mixed links and surviving pair from raw STRING records. Check each threshold independently. Reject the old sentence as a regression test. |
| Structure described as a crystal | Compare PDB 6HUP method with generated prose. | Require the identifier and reject crystal attribution. |
| AOP relevance | Compare seizure endpoint with sedation. | Exclude AOP 10 from causal support. |
| Genetic exposure and symptoms | Contrast independent samples, not linked patient records. | No genotype-specific harm prediction. |
| Missing LINCS match | Audit exact-name filters, both releases. | Coverage only. No claim about compound absence under aliases. |
| Reproduction | Archive inputs, regenerate from an empty work directory, check the report. | Score scientific agreement separately from wording. API access and Python are prerequisites. |

## Source links added 18 December 2026
- [KEGG map list](https://rest.kegg.jp/list/pathway/hsa) and [AOP-Wiki 10](https://aopwiki.org/aops/10)
- [OPRM1 GWAS](https://pubmed.ncbi.nlm.nih.gov/32492095/) and [anxiety indication trial](https://pubmed.ncbi.nlm.nih.gov/6132936/)
- [ClinPGx methadone](https://www.clinpgx.org/chemical/PA450401/clinicalAnnotation), [benzodiazepine metabolism](https://www.clinpgx.org/pathway/PA165111375) and [genotype and sedation](https://pmc.ncbi.nlm.nih.gov/articles/PMC2744010/)
- Comparative Toxicogenomics Database (CTD), NC State University, November 24 2026 reports. [Diazepam](https://ctdbase.org/detail.go?type=chem&acc=D003975), [anxiety disorders](https://ctdbase.org/detail.go?type=disease&acc=MESH:D001008), [GABRA1](https://ctdbase.org/detail.go?type=gene&acc=2554), [CYP2C19](https://ctdbase.org/detail.go?type=gene&acc=1557). Literature pointers in links.csv. See [terms](https://ctdbase.org/about/legal.jsp). Optional ctd_verify.py streams two reports and checks human references. Do not run for offline grading.
