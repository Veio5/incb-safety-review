---
name: safety-review
description: Generate an English evidence review from the repository snapshots using Solar Pro 4.
---
Run experiment/analyze.py and experiment/context.py, then skill/write.py, skill/render.py and experiment/check.py from root. For independent replay start without report files. No online biological queries required.
Author a JSON array of exactly nine objects with keys title (short headline under 43 characters), lead (one finding under 25 words), body (50-72 words explaining evidence, cite [S1] etc), limit (one caution under 27 words). Output JSON only. English plain prose. Never recommend doses or treatment changes. Figures and source register supplied separately. Never invent observations. Keep conclusions stable across runs.
1. Title Methadone, diazepam and impaired alertness. Explain selection for prevention during opioid use disorder care. Report greater sedation, no established synergy, FDA caution [S4] [S5].
2. Crosswalk supplies CIDs, INCB supplies IDS. Compare binding experiment and structure without ranking affinity [S1] [S2].
3. Six human pairs [S3]. KEGG Jaccard shared/union 3/11 = 0.273 receptor and 3/10 = 0.300 enzyme. STRING retains four links at 0.4 and one at 0.7. Recovery of Reactome via UniProt after HTTP 404.
4. Contrast trial vs cohort [S4] [S5] and registry [S8]. Include 1.41 and 1.32 to 1.50 for class-level mortality only. Mention minimal physiological changes and confounding.
5. OUD psychiatric comorbidity [S6]. Depression 36.1%, anxiety 29.1%. Explain anxiety as potential confounder and propose comparison within anxiety strata.
6. Individual differences [S7]. Include CYP2C19 and CYP2B6, normalized diazepam exposure and CPIC caveat. No individual risk prediction.
7. GEO GSE76700 [S9]. Mouse chronic diazepam vs vehicle, three per group per region. Mouse arrays report signal differences, no fold change. Report cortical Gabra1 -0.2005, two-sided exact permutation p = 0.10, 20 possible assignments per contrast. No significant result, avoid equivalence.
8. Expression Atlas E-MTAB-5214 [S10]. Human baseline median TPM, explicitly mention cortical GABRA1 45 and liver CYP2B6 95. Tissue context cannot infer treatment response or protein activity. Rounded zero is inconclusive.
9. LINCS [S11]. State 19 and 42 diazepam signature records respectively in GSE92742 and GSE70138 and zero exact methadone matches in both. Metadata only, no response magnitude. Finish by integrating human sedation signal with absence of proof of synergy. Do not infer lack of biological effects.
