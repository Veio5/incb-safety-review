# Methadone, diazepam and impaired alertness
English final report in report/SafetyReview.pdf. Educational analysis of existing human evidence. No patient-level inference or treatment instructions.

## Replay from repository root (Python 3.14 tested)
1. python -m pip install -r requirements.txt
2. python experiment/analyze.py
3. python skill/render.py
4. python experiment/check.py

These steps require no model key after installation. They recompute all six pathway comparisons and render the saved Solar prose. To author fresh prose in a separate checkout, set UPSTAGE_API_KEY locally, then run python skill/write.py followed by python skill/write.py --revise and python skill/write.py --network before step 3. These are paid API requests. Never commit credentials. Without the variable the script uses local OpenCode Upstage credentials. Model output varies. Inspect against evidence and rerun with revised skill instructions if checks fail. Do not hand-edit prose. Figures, bibliography, captions and tables are deterministic templates. Model metadata files record the base run, pages 3-4 revision and final page 3 revision. 

## Evidence audit | 2026-12-17
- S1 identity.csv is a two-row extract from the instructor INCB PubChem workbook. Original row fields refer to Yellow 65 and Green 36. Match CID and full InChIKey against pubchem.txt. Parent identities are not proof of enantiomer or formulation equivalence.
- S2 ki.json is the ChEMBL assay subset. Molecule lookup by methadone InChIKey, target CHEMBL233. pdb.txt is the RCSB entry. GABRA1 represents a subunit, not the entire binding site.
- S3 urls.json records API endpoints. Human reviewed UniProt records P*.txt supply GeneID and Reactome links. Numeric files contain KEGG pathway IDs. STRING uses symbols, organism 9606 and score >=400/1000. Missing edges are censored. No added neighbors. Reactome direct queries failed (404), so intersections refer only to cross-references. Broad pathway membership may reflect annotation density. No formal enrichment test.
- S4-S7 evidence.txt contains manually curated study summaries and prevalence.csv contains published estimates, not synthetic individual observations. PubMed records https://pubmed.ncbi.nlm.nih.gov/16702892/ , https://pubmed.ncbi.nlm.nih.gov/35797876/ , https://pubmed.ncbi.nlm.nih.gov/36162369/ , https://pubmed.ncbi.nlm.nih.gov/38863207/ . Cohort https://doi.org/10.1136/bmjopen-2023-074668 and FDA https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/017116s048lbl.pdf . An exploratory Europe PMC request failed to return JSON. Direct record checks replaced that approach.
- S8 trial.txt contains search hits. nct.json comes from https://clinicaltrials.gov/api/v2/studies/NCT04622995 . Completed status did not imply results. See report p.7.
- Optional live collection scripts fetch.py and assay.py overwrite snapshots. Use only in a disposable copy. articles.py records the unsuccessful Europe PMC attempt. Reproduction uses the frozen files.
- Initial Solar output reversed the Jaccard ranking and later miscounted possible pairs. Explicit fractions, mixed-pair counts and thresholds were added to the skill. Review generated claims against results.csv. The prevention conclusion should remain a sedation signal with no demonstrated synergy or genotype-specific risk prediction.
