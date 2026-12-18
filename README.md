# Methadone, diazepam and impaired alertness
[Final report (14 pages)](report/SafetyReview.pdf) | [Evidence links](data/links.csv) | [Methods and corrections](experiment/LOG.md) | [Computed network audit](experiment/audit.json)

This prevention case study separates controlled human observations from population associations, mouse experiments and expression reference data. No patient-level inference or treatment instructions.

[LINCS measured expression](data/l1000.csv) | [Matched comparisons](experiment/l1000.json) | [Literature review](data/interaction_review.csv)

## Fresh reproduction for grading
Clone this repository and enter its root. Use Python 3.14 with a local Upstage API credential (UPSTAGE_API_KEY or an existing OpenCode Upstage login). Never paste keys into chat. These commands install dependencies and request 13 paid Solar Pro 4 pages with up to three additional calls for each page that fails validation.

    python -m pip install -r requirements.txt
    python reproduce.py

The runner creates a new solar-* directory using only data, experiment scripts and skill files. It does not read the submitted PDF, archived model prose, verification folder or previous computed results. The new PDF and model receipt appear in the printed report directory. Compare findings, not exact wording. If generation fails, report the error without substituting the archived PDF.

## Replay from repository root (Python 3.14 tested)
1. python -m pip install -r requirements.txt
2. python experiment/analyze.py
3. Run python experiment/context.py and then python experiment/l1000.py
4. For fresh authorship run python skill/write.py with UPSTAGE_API_KEY set locally or local OpenCode Upstage credentials. This calls the paid Solar Pro 4 API and may retry individual pages. Skip only for offline rendering from archived prose.
5. python skill/render.py
6. python experiment/check.py

Run in a clean copy. Default generation reads no previous prose. The author-only --review option regenerates selected pages with Solar and --resume reads local drafts after an interrupted run. Neither is used by reproduce.py. Each page has Solar-authored text and deterministic graphics. Archive report/model.json and compare claims against the frozen evidence. If an interpretation changes, correct the skill and regenerate. Do not edit the prose. No individual clinical decisions.

## New expression analyses | 2026-12-18
See data/screen.json for direct URLs. The supplied CSV subsets suffice. Optional refresh in a disposable copy uses experiment/download_extra.py then experiment/extract.py (platform archive exceeds 1 GB). Check all downloads before extraction. GEO probe mapping uses the GPL20775 gene assignment field. For each region and gene enumerate all 20 splits, count absolute differences at least as large as observed. Regions from the same animals are not pooled. Raw p values, exploratory only. The Atlas matrix uses the third value of each five-number group, no across-species normalization. LINCS uses exact lowercased compound names without synonym expansion. Filtered signature counts are metadata coverage only. Screen denominators are frozen in screen.json.
## Evidence audit | 2026-12-17
- S1 identity.csv is a two-row extract from the instructor INCB PubChem workbook. Original row fields refer to Yellow 65 and Green 36. Match CID and full InChIKey against pubchem.txt. Parent identities are not proof of enantiomer or formulation equivalence.
- S2 ki.json is the ChEMBL assay subset. Molecule lookup by methadone InChIKey, target CHEMBL233. pdb.txt is the RCSB entry. GABRA1 represents a subunit, not the entire binding site.
- S3 urls.json records API endpoints. Human reviewed UniProt records P*.txt supply GeneID and Reactome links. Numeric files contain KEGG pathway IDs. STRING uses symbols, organism 9606 and score >=400/1000. Missing edges are censored. No added neighbors. Reactome direct queries failed (404), so intersections refer only to cross-references. Broad pathway membership may reflect annotation density. No formal enrichment test.
- S4-S7 evidence.txt contains manually curated study summaries and prevalence.csv contains published estimates, not synthetic individual observations. PubMed records https://pubmed.ncbi.nlm.nih.gov/16702892/ , https://pubmed.ncbi.nlm.nih.gov/35797876/ , https://pubmed.ncbi.nlm.nih.gov/36162369/ , https://pubmed.ncbi.nlm.nih.gov/38863207/ . Cohort https://doi.org/10.1136/bmjopen-2023-074668 and FDA https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/017116s048lbl.pdf . An exploratory Europe PMC request failed to return JSON. Direct record checks replaced that approach.
- S8 trial.txt contains search hits. nct.json comes from https://clinicaltrials.gov/api/v2/studies/NCT04622995 . Completed status did not imply results. See report p.5.
- Optional live collection scripts fetch.py and assay.py overwrite snapshots. Use only in a disposable copy. articles.py records the unsuccessful Europe PMC attempt. Reproduction uses the frozen files.
