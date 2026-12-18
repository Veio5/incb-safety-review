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

## Level 5 expression and endpoint review
- [Broad CLUE documentation](https://clue.io/connectopedia/data_levels) defines MODZ as a replicate-collapsed differential score. The selected GCTX file, version ETag, matrix row indices and metadata URLs are in data/l1000_source.json. Only the 17 selected signatures are retained. A parent InChIKey and compound name lookup tied diazepam to BRD-K16508793. Exact parent identity did not retrieve methadone. Missing coverage cannot rule out other aliases or salts.
- Of the 17 profiles, 16 signature IDs also occur in the older metadata extracts. The releases overlap and must not be summed. All 978 measured landmarks enter correlations. The four project markers are appended for an inference audit only. No pooling with mouse data or human brain expression. No treated patient samples here.
- Pair the same screen, cell and perturbation suffix across 6 and 24 hours. Six complete pairs use twelve profiles. Other profiles contribute to the descriptive heatmap only. Fourteen ordered comparisons use the same complete set but a different cell within each screen. They share observations and do not form an independent control group. No statistical test or claim of time stability. Median absolute MODZ selects six heatmap rows for illustration only. Signed correlation uses every landmark. Colour clipping affects only display.
- Optional live retrieval from the repository root: install h5py in a separate environment and run python experiment/fetch_l1000.py. The script uses HTTP ranges, not a download of the entire matrix. Recheck upstream ETag and IDs after refresh. For grading, use the included CSV.
- Targeted PubMed abstract review, 18 December 2026. Query concepts: methadone AND diazepam AND (interaction OR sedation OR placebo). Retain human comparisons, separate clinical endpoints from plasma levels, and distinguish response greater than either condition from response beyond a prespecified additive expectation. No pooled estimate or dose analysis. The two Preston reports may have overlapping participants. The previous blanket statement about missing single-drug comparisons has been withdrawn.
- [Preston 1984](https://pubmed.ncbi.nlm.nih.gov/6478738/), [Preston 1986](https://pubmed.ncbi.nlm.nih.gov/3096681/), [Lintzeris 2006](https://pubmed.ncbi.nlm.nih.gov/16702892/), [Lintzeris 2007](https://pubmed.ncbi.nlm.nih.gov/17624687/), [Foucquier and Guedj 2015](https://pubmed.ncbi.nlm.nih.gov/26171228/). See data/interaction_review.csv.

## Final grading audit
- Clinical scope: the controlled sedation question concerns diazepam versus placebo during maintenance. The cohort estimate in data/cohort.json concerns any prescribed benzodiazepine. The two outcomes are kept separate. No claim about confidence interval width.
- Network: assign one receptor marker and one metabolism marker per drug (data/panel.csv). Within each drug, union the two human annotation sets. Compare the resulting sets in experiment/projection.json. KEGG and Reactome are separate vocabularies. Do not add their counts. Receptor-only sensitivity removes enzymes. Removing lower-scoring STRING edges does not change the controlled clinical observation. A shared pathway is not independent evidence of a clinical endpoint.
- Psychiatric evidence: CTD points to an indirect indication record in depressed ECT inpatients. The separate anxiety trial and the OPRM1 population association answer different questions. Exposure and sedation were measured in distinct cohorts.
- Validation: field-level decimal checks, negative controls for 11.41, 0.9992, a contradicted conclusion and character corruption. PDF text extraction verifies the generated text and selected table values after rendering. These tests do not prove every generated sentence is true. Check clinical interpretation manually.
- Record counts: the LINCS coverage chart counts trt_cp signature records. The older releases overlap the new matrix. The 6 paired cells are a subset of 9 total, with different-cell comparisons made within each screen.
