# A Hash-Frozen 2027--2029 Gaia DR4 Eclipse Prediction Ledger

- **Version:** `1.0.0` (December 25, 2026)
- **Author:** Keven Crick ([kevencrick@icloud.com](mailto:kevencrick@icloud.com) · ORCID [0009-0005-1705-5205](https://orcid.org/0009-0005-1705-5205))
- **DOI:** [`10.5281/zenodo.25632100`](https://doi.org/10.5281/zenodo.25632100) (Concept DOI [`10.5281/zenodo.25632099`](https://doi.org/10.5281/zenodo.25632099))
- **License:** `Apache-2.0`
- **Contribution Category:** `Benchmark` (hash-frozen 2027--2029 eclipse ledger, pre-registered unopened-star and archival audits, prospective October 2026 raw-FFI validation) and `Formalization` (`ObservatoryCert`, 168 pure-`Init` Lean 4.37.0 theorems).
- **Compounding Leverage:** Provides a bit-exact, dual-architecture reproducible 2027--2029 public prediction benchmark, a dead-pixel-safe TESS full-frame image quick-look recipe validated for bright isolated stars, and a zero-dependency Lean 4 audit kernel reusable for any dated forecast evaluation.

## Summary

This repository accompanies the 13-page research paper (`main.pdf`, compiled from `main.tex` and `references.bib`) presenting a cryptographically hash-frozen prediction ledger for **394 long-period eclipses** ($P = 26.5\text{--}552.7\text{ d}$) across **18 binary systems** spanning **2027 January 1 to 2029 December 31**, together with its frozen grading software, two pre-registered validation audits, an early prospective test in raw NASA TESS Sector 108 full-frame images (FFIs), and a pure-`Init` Lean 4.37.0 formalization of the underlying integer audit arithmetic.

### Headline Verified Results

| Component | Key Quantitative Result | Reproducibility Digest |
|---|---|---|
| **Unopened-Star Test (TESS QLP S60--105)** | **33/98** edge-on hits vs **2.59** expected ($p_{\mathrm{count}}=0.0005$, $p_{\mathrm{phase}}=0.00012$); **1/100** tilted controls (2.49 expected); leave-10-out **23/88** ($p=0.0005$); DR4 timing scatter $1.29\times\;[0.94,1.72]$ | `6da25585ad9896b3` (`x86_64` == `aarch64`) |
| **2012--2022 Multi-Survey Archival Audit** | **26/56** all edge-on hits, recovery share **0.87 [0.63, 1.10]** (`HOLDS`, $p=0.00005$); **6/20** unreported subset, **0.35 [0.08, 0.70]** (`NO ANSWER`); **KIC 10732098** refuted across 17 Kepler quarters; post-erratum removing known compact triple `TIC 315721826`: **25/55**, **0.89 [0.65, 1.11]** (`HOLDS` unchanged) | `0febf07c6ef23cfd` (`x86_64` == `aarch64`) |
| **Hash-Frozen 2027--2029 Ledger** | **18** strict-period binaries ($p_{\chi^2} \in [0.41,1.00]$), **394** frozen eclipses (**3** Group A with no earlier report found; **15** Group B comparison stars); $1.04\times\text{--}11.24\times$ (median **$1.59\times$**) error sharpening; **100/105** leave-one-out dips within $1\sigma$, **105/105** within $2\sigma$ | Ledger `6d3546c3dc953fe6...`; Trial `6772cca49fe924b7` (`x86_64` == `aarch64`) |
| **Prospective 2 Oct 2026 TESS S108 FFI Test (`TIC 423782255`)** | **`HOLDS`**; mid-eclipse $\mathrm{BJD}_{\mathrm{TDB}} = 2461316.2325 \pm 0.0006$ (17:28 UTC Earth-seen), **+14 min** after pre-registered sharper ASAS-SN+Gaia fit ($P=238.376\pm 0.008\text{ d}$) and **+13.4 h** ($0.95\sigma$) after base ledger; corrected depth **$7.55 \pm 0.02\%$** (vs $6.86\%$ graded CCD-edge bias); **0/12** comparison stars $>0.014\%$; next deep eclipse **2027 Jan 29 22:07 UTC** (95%: 19:49--00:34 UTC) | `a46c31e7d1211bed` (`aarch64` == `x86_64`) |
| **`ObservatoryCert` (Lean 4.37.0, pure `Init`)** | **168/168** public theorems across 13 modules (temporal cutoffs, exact leave-$k$-out extremes, exact binomial/Wilson tests, conformal rank counts, 15 fail-closed controls); 0 Mathlib, 0 `sorry`, 0 custom axioms, `leanchecker --fresh` PASS | Audit `5fbc7806b2676d60` |

## Explicit Scope Boundaries and Negative Controls

- **Zero method novelty claimed:** TESS full-frame image light-curve extraction (`eleanor`, doi:10.1088/1538-3873/ab291c) and orbital phase-folding are standard methods.
- **No astrophysical discovery claimed:** Group B (15 stars) consists of previously reported comparison binaries. For the three Group A stars (`Gaia DR3 5060890982857559424`, `1114170321094594688`, `1928636857906030080`), searches on 2026 December 25 found no earlier eclipse report (`1928636857906030080` appears in the unvetted automated list of Kostov et al. 2025, `J/ApJS/279/50`).
- **Recipe failure disclosure (Check 1 -> Check 1b):** The raw-FFI extraction recipe failed Check 1 on 25 unrestricted fields (22/25 vs 23/25 required due to crowding and bright sky), restricting its validated scope to bright isolated stars ($8.5 \le G \le 12.5$, $\ge 90\%$ Gaia flux within $63''$), where Check 1b passed at both exact boundaries (23/25 found, 2 additional real dips).
- **CCD-edge sky-pixel bias:** `TIC 423782255` fell on the edge of Camera 2 CCD 4 with 44 off-CCD zero pixels, biasing the frozen graded depth to $6.86\%$ vs $7.55 \pm 0.02\%$ after masking zero-median pixels post-grade.
- **Single-star erratum & single-event scope:** `Gaia DR3 2290881958791909248` (`TIC 315721826`) is the known compact triple described by Dmitriev (2026, doi:10.5281/zenodo.25287394) and failed strict-period testing ($\chi^2 = 1.54 \times 10^6$). The 2 October 2026 eclipse of `TIC 423782255` is a single prospective event outside the 2027--2029 frozen grading window.

## Prior Art Credited

This work builds directly on ESA Gaia DR3/DR4, NASA TESS/SPOC/QLP, `eleanor` (Feinstein et al. 2019, doi:10.1088/1538-3873/ab291c), ASAS-SN, ZTF, and the October--December 2026 Gaia/TESS conjunction literature: Chopard-Vilhem (doi:10.5281/zenodo.23342416, doi:10.5281/zenodo.24025988, doi:10.5281/zenodo.24615588), Morawski (doi:10.5281/zenodo.23351697), Banyal et al. (doi:10.5281/zenodo.24547891), Vats (doi:10.5281/zenodo.24885343), Wallner (doi:10.5281/zenodo.24985641), Schultz (doi:10.5281/zenodo.25108837), MV2 of Munim, Inc. (doi:10.5281/zenodo.25277292), Dmitriev (doi:10.5281/zenodo.25287393 / 25287394), Elbehidy (doi:10.5281/zenodo.25501289), Clinton (doi:10.5281/zenodo.25539040, doi:10.5281/zenodo.25548218), Kadlec (doi:10.5281/zenodo.25560605, Concept doi:10.5281/zenodo.24881306), and our companion compact-triple study (Crick 2026, doi:10.5281/zenodo.25548630). Formal verification builds on `StatClaim` (Manathunga 2026, arXiv:2611.30021) and temporal non-interference (Fonseca 2026, arXiv:2607.04958).

## Files

- `main.pdf` — 13-page compiled paper (pure vector fonts and `pgfplots` figures, zero Type-3 fonts).
- `main.tex`, `references.bib` — Complete LaTeX and BibTeX sources.
- `.zenodo.json`, `CITATION.cff` — Release metadata.
- `SHA256SUMS` — Strict SHA-256 manifest (`sha256sum --strict -c SHA256SUMS`).
