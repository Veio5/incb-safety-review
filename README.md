# Methadone, diazepam and impaired alertness
[Final report (14 pages)](report/SafetyReview.pdf) | [Evidence links](data/links.csv) | [Methods and corrections](experiment/LOG.md) | [Computed network audit](experiment/audit.json)

This prevention case study separates controlled human observations from population associations, mouse experiments and expression reference data. No patient-level inference or treatment instructions.

[LINCS measured expression](data/l1000.csv) | [Matched comparisons](experiment/l1000.json) | [Literature review](data/interaction_review.csv)

## 교수님용 재현 안내 (Windows PowerShell)

[제출 PDF 14쪽](report/SafetyReview.pdf) · [작성 지침](skill/SKILL.md) · [이전 버전 시험 기록](verification/clean-replay.json)

**준비물** — Git, uv(시험 버전 0.13.15), 인터넷 연결, Solar Pro 4 호출 권한과 잔액이 있는 [Upstage](https://console.upstage.ai/) API 키가 필요합니다. 공개 저장소는 GitHub 로그인 없이 받을 수 있습니다. 제출 PDF 열람은 무료이며 **새 보고서를 생성하면 API 비용이 발생합니다.** 본문 13쪽을 작성하며 검증에서 탈락한 페이지는 각 3회까지 추가 요청합니다.

### 1. 저장소 복제와 가상환경 생성

Windows 64비트에서 PowerShell을 열고 `git --version`, `uv --version`을 확인하세요. 없는 도구는 각각 `winget install --id Git.Git -e`, `winget install --id astral-sh.uv -e`로 설치한 뒤 PowerShell을 새로 여세요.

**같은 이름의 저장소가 없는 쓰기 가능한 폴더**에서 아래 블록을 실행하세요. uv가 Python 3.14.11을 `.runtime`에 내려받고 새 `.venv`에 [고정된 패키지 17개](requirements.txt)를 설치합니다. 시스템 Python, py 런처, 가상환경 활성화가 필요 없습니다. 이후에도 같은 창에서 진행하세요.

```powershell
git clone https://github.com/Veio5/incb-safety-review.git
if ($LASTEXITCODE) { throw "Clone failed" }
Set-Location incb-safety-review
$env:PYTHONPATH = $null
$env:PYTHONHOME = $null
$env:PYTHONNOUSERSITE = "1"
$env:UV_PYTHON_INSTALL_DIR = Join-Path $PWD ".runtime"
uv venv --no-cache --managed-python --python 3.14.11 .venv
if ($LASTEXITCODE) { throw "Python setup failed" }
.\.venv\Scripts\python.exe --version
uv pip sync --link-mode=copy --no-cache --python .\.venv\Scripts\python.exe requirements.txt
if ($LASTEXITCODE) { throw "Dependency installation failed" }
uv pip check --python .\.venv\Scripts\python.exe
if ($LASTEXITCODE) { throw "Dependency check failed" }
```

Python 3.14.11과 `All installed packages are compatible`을 확인하세요. 실패하면 다음 단계로 넘어가지 마세요.

### 2. 인증 방식 하나를 선택해 한 번만 실행

**A. 본인 API 키로 실행** — Upstage 콘솔에서 본인 키를 준비하세요. 아래 블록을 실행하고 입력창이 뜰 때만 키를 붙여넣으세요. 키는 화면에 표시되지 않으며 실행 후 환경 변수에서 제거됩니다. 코드, 파일, 채팅에 키를 기록하지 마세요.

```powershell
$secret = Read-Host "Upstage API key" -AsSecureString
try {
    if ($secret.Length -eq 0) { throw "Missing API key" }
    $env:UPSTAGE_API_KEY = [System.Net.NetworkCredential]::new("", $secret).Password
    .\.venv\Scripts\python.exe reproduce.py
    if ($LASTEXITCODE -ne 0) { throw "Reproduction failed" }
} finally {
    Remove-Item Env:UPSTAGE_API_KEY -ErrorAction SilentlyContinue
    $secret.Dispose()
}
```

[실행 스크립트](reproduce.py)는 매번 새 `solar-*` 폴더에 `data/`, `experiment/*.py`, `skill/`만 복사합니다. 저장된 데이터로 분석하고 Solar Pro 4가 영문 본문을 새로 작성한 뒤 그림과 표를 넣어 PDF를 생성하고 검사합니다. 기존 보고서와 분석 결과는 생성에 사용하지 않습니다. 원본 데이터베이스를 다시 다운로드할 필요가 없습니다.

**B. OpenCode에서 이미 Upstage API 키를 등록한 경우** — A를 건너뛰고 아래만 실행하세요. 프로그램은 `UPSTAGE_API_KEY` 환경 변수를 우선 확인하고, 값이 없으면 사용자 홈의 `.local/share/opencode/auth.json`에서 등록된 키를 읽습니다. 인증 파일을 저장소에 복사하지 마세요.

```powershell
.\.venv\Scripts\python.exe reproduce.py
if ($LASTEXITCODE) { throw "Reproduction failed" }
```

### 3. 성공 여부 확인

- 마지막에 **PASS 4개**와 새 PDF 경로가 출력되면 해당 경로의 파일을 여세요. 루트의 `report/SafetyReview.pdf`는 제출본입니다.
- 새 폴더의 `report/model.json`에서 모델과 요청 기록을, `experiment/`에서 분석 결과를 확인하세요. 제출본과 재현본의 13쪽 결론을 비교하세요.
- `Retry`는 해당 페이지를 자동으로 다시 작성하는 단계입니다. 오류로 종료되면 마지막 오류를 확인하세요. 인증 오류는 키와 모델 접근 권한을, 요청 제한 오류는 사용 한도와 잔액을 확인하세요. 재실행하면 새 호출 비용이 발생합니다.

### 4. 이전 버전의 신규 환경 시험 기록 (현재 PDF와 구분)

[시험한 커밋 b6c0681](https://github.com/Veio5/incb-safety-review/commit/b6c06817f5de493bfb3594e05fb631e5687c89c2)에서 공개 주소로 새로 복제했습니다. 같은 Windows PC에서 uv로 Python 3.14.11과 새 가상환경을 설치하고 시스템·사용자 패키지 및 설치 캐시를 제외했습니다. 당시에는 로컬 OpenCode의 Upstage 인증을 사용했습니다. 아래 수치와 해시는 해당 커밋 기준입니다.

| 확인 항목 | 시험 결과 |
|---|---|
| 설치 및 실행 | 의존성 충돌 없음, 종료 코드 0 |
| Solar Pro 4 | `solar-pro4-260806`, 재작성 포함 19회, 제출본과 요청 ID 중복 없음 |
| 분석 결과 | 핵심 파일 7개 SHA-256 전부 일치, LINCS 상관계수 중앙값 0.0992 |
| 자동 검사 | 원자료 대조, L1000 독립 재계산, 오류 탐지 시험, PDF 검사 모두 통과 |
| 보고서 | 두 파일 모두 14쪽, 문장과 PDF 해시는 다르며 핵심 결론은 일치 |

두 보고서 모두 메타돈 유지치료 중 디아제팜군에서 위약군보다 주관적 진정 효과가 컸다고 해석했습니다. 검토한 자료에 가산 효과의 비교 기준과 불확실성 추정치가 부족해 상승작용을 확정할 수 없다는 결론도 같았습니다. [검증 기록](verification/clean-replay.json)에서 패키지 버전, 파일별 해시와 두 결론의 영문 원문을 확인할 수 있습니다.

---


## Optional manual steps for maintainers (separate copy, Python 3.14)
Skip this section after the grading run. It can overwrite the submitted files.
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
