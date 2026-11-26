# FACTS: verified record for Paper 1

Audit date: 26 Nov 2026. Working tree of `ShellBench` as found. No sweep was re-run. No manuscript, note, script, figure or result file outside `paper/audit/` was changed.

Numbers below are copied from the named file or computed from it in this audit. Where the repository itself marks a clause or a factor as still to be confirmed in the author's copy, that is repeated here. If this file and a result file disagree, the result file wins.

Last handoff (`docs/handoff.md`, 20 Nov 2026): pytest 287 passed; `results/` unchanged after `python -m shellbench.anchor_frame`; the ribs study is in another repository; the seismic floor study was not started.

## 1. Current manuscript and asset inventory

`paper/` does not hold a submission manuscript. It holds the Paper 1 kit and a one-line pointer to Paper 2.

| Path | What it is | Status in the file |
|---|---|---|
| `paper/README.md` | Index. Paper 1 is the whole-building carbon study. Paper 2 is the surrogate study. | Points at `paper/paper1/` |
| `paper/paper1/README.md` | Materials index, 16 Nov 2026 | Steps 1–2 of `docs/finishing_path.md` done. Methods through submission still open. Two schematics (Fig. 1, Fig. 2) not drawn. Target journal left for the author. |
| `paper/paper1/00_core.md` | Contribution, gap, narrative, Reviewer 2 note, journal shortlist, figure list | Dated 6 Nov 2026; section 9 updated 16 Nov 2026. Section 5 still says the headline number is unverified. That sentence is stale. See section 3. |
| `paper/paper1/02_methods_skeleton.md` | Methods outline | Skeleton, 5 Nov 2026, before the frozen verdicts |
| `paper/paper1/reviews/02_methods_skeleton.md` | Review of that skeleton | 5 Nov 2026 |
| `paper/paper1/numbers.md` | One row per manuscript number, with source file and tag | Check window 13 Nov 2026. Author column still empty. |
| `paper/paper1/references.md` | Seeded reference rows | DOIs to be checked at finishing step 10 |
| `paper/paper1/tables/table1_anchor_validation.csv` and `.tex` | Anchor errors | Built by `scripts/paper1_tables.py` |
| `paper/paper1/tables/table2_floor_library.csv` and `.tex` | Library by span | Same |
| `paper/paper1/tables/table3_carbon_factors.csv` and `.tex` | Factors used in the base case | Same |
| `paper/paper1/tables/table4_benchmarks.csv` and `.tex` | Mesh ratios at 4, 8 and 16 elements per side | Same |
| `paper/paper1/tables/table5_verdicts.csv` and `.tex` | H1–H4 verdicts | Same |

`docs/handoff.md` (16 Nov 2026) says a 26-page Journal of Building Engineering package, with supplements S1–S5, sits at `C:\Users\ASUS\Submissions\ShellBench_Paper1_JoBE\` and is not in this repository. This audit did not open that folder.

Figures already drawn, each as `.png`, `.pdf` and `.svg`, from `results/` by `src/shellbench/figures.py`. Paper copies (no footer) are in `figures/paper/`. House copies are in `figures/`. `figures/README.md` lists the anchor, benchmark and surrogate figures. The verdict figures are listed in `paper/paper1/00_core.md` section 9 and are on disk:

- `figures/paper/anchor_waterfall`, `anchor_seismic_compare`, `anchor_quantities`, `anchor_carbon`
- `figures/paper/benchmarks_convergence`
- `figures/paper/verdict_h1`, `verdict_h2`, `verdict_split`, `verdict_sensitivity`
- `figures/paper/surrogate_parity`, `surrogate_coverage`, `surrogate_decision`

`docs/reviewer2_audit.md` (13 Nov 2026) is an earlier ten-point audit. It is not this file.

`.zenodo.json`: software record. Title "ShellBench: whole-building embodied carbon of thin-shell floors in GB-code reinforced-concrete frames". Creator Hasib, Syed Nafiz Reja, ORCID `0009-0002-7162-7890`. Licence MIT. Upload type `software`. Related identifier `https://github.com/syednafizreja/ShellBench`.

`CITATION.cff`: version 1.0.0, date-released 2026-11-16, same title and author. Identifiers: software concept DOI `10.5281/zenodo.23851675`; dataset v0.4.0 DOI `10.5281/zenodo.24194144` (CC BY 4.0). `docs/reviewer2_audit.md` still says the citation file was at 0.5.0. The file on disk is 1.0.0. Use the file.

Provenance sidecar `results/family_shell.provenance.json`: 5,184 rows, seed `20261103`, shellbench 0.4.0, commit `a0d374a6efd5e13acb4d8885c4d106ae041fcb03`, toppings 0, 40, 50 and 60 mm. The recorded Python in that sidecar is 3.13.17. The project rule for this machine is the `research` environment, Python 3.12. The sidecar is what the run wrote.

## 2. Experimental matrix and structural protocol

### Matrix

From `docs/data_card.md` and `docs/preregistration.md` section 2.0, checked against `results/day31_checks.csv` and `results/family_shell.provenance.json`.

- 6 storey counts (3, 4, 5, 6, 7, 8) × 6 design accelerations (0.05, 0.10, 0.15, 0.20, 0.30, 0.40 g) = 36 conventional frames.
- One plan for every frame. Transverse spans 7.2 / 6.6 / 7.2 m. Frame spacing 7.2 m. Ground storey 4.55 m, then 3.6 m. Tg = 0.35 s. Concrete C40. Live load in the generator follows the anchor decisions in `docs/baseline_spec.md` (office 2.5 kN/m², corridor 3.0 kN/m²). Those live loads sit 0.5 kN/m² above the author's reading of GB 50009-2012 Table 5.1.1 (office 2.0, office-building corridor 2.5). Author to confirm in the official copy.
- Shell designs: 36 floor variants × 4 toppings = 144 rows per frame, 36 × 144 = 5,184 rows. Variants are 6 rise ratios (1/8, 1/10, 1/12, 1/15, 1/18, 1/20) × 3 levellings (foamed fill, recycled fill, raised floor) × 2 mesh layouts (1 or 2 layers), paired across the 6.0 m and 6.6 m bays (`docs/floor_library.md`, `docs/data_card.md`).
- Status, `results/day31_checks.csv`: conventional family `ok` 33, `outside_code` 2, `failed` 1. Shell family `ok` 4,856, `outside_code` 288, `failed` 40.

Why 33 frames are compared. `src/shellbench/verdicts.py` keeps a frame only when the conventional design is `ok` and at least one shell row is `ok` and rigid. `results/verdicts_summary.csv`, case `base`, hypothesis `coverage`:

> 33 of 36 buildings compared; the rest have no ok conventional or no ok rigid shell design: s05-p040-tg35-C40, s07-p040-tg35-C40, s08-p040-tg35-C40

Checked this audit on `results/family_rc_r14_building_v2.csv` and `results/family_shell.csv`:

| Building | Conventional | Shell rows | Why it drops out |
|---|---|---|---|
| `s05-p040-tg35-C40` | `failed` | 116 ok, 28 failed | No passing conventional design. Failure text: generator did not converge in `MAX_ITERATIONS` resizes. |
| `s07-p040-tg35-C40` | `outside_code` | 144 `outside_code` | Frame height 26.15 m > 24 m |
| `s08-p040-tg35-C40` | `outside_code` | 144 `outside_code` | Frame height 29.75 m > 24 m |

The 24 m cap is GB 50011-2010 Table 6.1.1 at 0.40 g (intensity 9). Heights are 4.55 + (n−1)×3.6 m. `s04-p040` and `s06-p040` lose some shell rows (1 and 11) but still have `ok` shell rows, so they stay in the 33.

32 of those 33 have whole-building saving S_b > 0. The one that does not is `s05-p030-tg35-C40` (S_b = −0.003313). Source: `results/verdicts_summary.csv` (`n_s_b_positive` = 32) and `results/verdicts_buildings.csv`, case `base`.

The shell row used for each frame is the lowest-carbon row that passes the diaphragm test (`verdicts.py`). In all 33 base rows the chosen topping is 0 mm. Chosen variants, case `base`: recycled fill (`rf`) in 27, raised floor (`rs`) in 5, foamed fill (`ff`) in 1 (`s07-p030`, two-layer mesh, rise 1/18). The modal choice is `L60-r12-rf-m1+L66-r12-rf-m1` (13 frames).

### GB rules used by the generator

Authority for the rule list: `docs/design_rules.md` and `docs/data_card.md`. Several clauses are marked in those files as read from an English or third-party copy. The author still confirms them in the official copy. This audit does not add clause numbers that those files do not give.

GB 50011-2010, as recorded:

- Intensity from Table 3.2.2: 0.05 g → 6, 0.10 and 0.15 g → 7, 0.20 and 0.30 g → 8, 0.40 g → 9 (`data_card.md`; checked by the author, 4 Nov 2026, 2016 edition, p. 6).
- Frequent-earthquake α_max from Table 5.1.4-1: 0.04, 0.08, 0.12, 0.16, 0.24, 0.32 for those six accelerations (0.10 g confirmed by the author, 25 Oct 2026; the other five checked 4 Nov 2026, p. 33).
- Height limit Table 6.1.1, p. 48 of the copy used: 60, 50, 50, 40, 35 and 24 m across the six accelerations. Only the two frames above are outside it.
- Frame grade from Table 6.1.2 (p. 49) by intensity and height. Axial-ratio limits from Table 6.3.6 (p. 62): 0.65, 0.75, 0.85, 0.90 for grades 1–4.
- Design method: base shear, clause 5.2.1. Storey weight G_i = dead + 0.5 × floor live (Table 5.1.3). Period factor ψ_T = 0.7 is an anchor decision tied to JGJ 3-2010 clause 4.3.17, marked unverified in `design_rules.md` R8.
- Drift limit 1/550, Table 5.5.1 (English edition p. 40; checked by the author, 5 Nov 2026, IISEE copy).
- Beam proportions clause 6.3.1 (English edition p. 55; checked 5 Nov 2026).
- Strong column / weak beam clause 6.2.2 (English edition p. 50; checked 5 Nov 2026). η_c = 1.7, 1.5, 1.3, 1.2 for grades I–IV. Grade I uses 1.2 × ΣM_bua (`design_rules.md` R14; preregistration change C2).
- Seismic combination in the family (Layer 2): at least 1.3 gravity and 1.4 earthquake, GB 55002-2021 clause 4.3.2, flag D21. The thesis printed 1.2 and 1.3 under GB 50011-2010 clause 5.4.1. The anchor reproduces the thesis. The generator uses the later minimum.

GB 50010-2010, as recorded:

- HRB400 f_y = 360 N/mm², Table 4.2.3-1. C40: E = 3.25×10^4 MPa, f_c = 19.1 MPa, f_t = 1.71 MPa (`panel.py` constants, spec X2–X5). ν = 0.2, clause 4.1.5.
- Beam steel: face moments, h_0 = h − 50 mm, clause 6.2.10, γ_RE = 0.75 for flexure (clause 11.1.6). ξ limits and minimum steel by grade from clauses 11.3.1 and 11.3.6 and Table 11.3.6-1 (`design_rules.md` R13). Pages cited there are of the translation.
- Column steel: Table 11.4.12-1, plus the R14 bar layout (clause 6.2.17, spacing clauses 11.4.13 and 9.3.1).
- Shell section: clause 6.2.17, with e_a = max(20 mm, t/30) from clause 6.2.5, and the moment amplified by 1/(1 − 1/λ) where λ is the linear buckling factor (`docs/floor_concept.md`, `docs/floor_library.md`). Mesh minimum from Table 8.5.1 note 2: max(0.15 %, 45 f_t / f_y). Cover 15 mm, Table 8.2.1, category I. Plain concrete is out (Appendix D, clause D.1.1).
- Crack width and deflection, clause 3.4, are listed in `design_rules.md` as not applied. `data_card.md` repeats that exclusion for `building_v2`.

GB 50009, as recorded. The family generator does not design the frames for wind. The only GB 50009 hit in `src/shellbench/generator.py` is the concrete unit weight 25 kN/m³, commented as Appendix A and marked unverified. Wind exists in the anchor only, from the thesis Table 8-1 inputs in `docs/baseline_spec.md` A5: w_0 = 0.30 kN/m², terrain class B, μ_s = 1.3, μ_z = 1.00, 1.00, 1.03, 1.13, β_z = 1.00, loaded width 7.2 m. `design_rules.md` R8 says those wind loads are "from GB 50009 as in Th Table 8-1" and does not quote a GB 50009 clause number. Do not add one.

### OpenSeesPy seismic model

- Package version in the shell provenance sidecar: OpenSeesPy 3.8.0.0.
- Anchor and generator: 2D linear-elastic `elasticBeamColumn` elements, `geomTransf` Linear (`src/shellbench/anchor_frame.py`, `src/shellbench/generator.py`). Units in OpenSees: kN, m, s.
- Design action is the GB 50011 base-shear method, not the response spectrum. The spectrum (three modes, SRSS) is an anchor check (`results/anchor_rsa.csv`). A 3D rigid-floor model supplies anchor periods only (`results/anchor_3d_periods.csv`: T1 = 0.622 s). Bare 2D T1 = 0.698 s; with ψ_T = 0.7, T1 = 0.489 s and base shear 296.04 kN (`paper/paper1/numbers.md`, from `results/anchor_seismic.csv` and `results/anchor_seismic_runs.csv`).
- Family columns grow by the axial-ratio check, the 1/550 drift check (`best_ratio` since 5 Nov 2026), and the strong-column step. One bar set is used for every column.

On the 33 `ok` conventional rows, the largest drift ratio is 0.00172, which is 1/581. Two of the 33 sit within 10 % of 1/550. The largest axial ratio is 0.647 of that frame's grade limit, so the axial cap does not bind the passing set. On the 4,856 `ok` shell rows, the largest drift ratio is 0.001811, which is 1/552. These two drift figures match the sentence in `docs/reviewer2_audit.md`.

### CalculiX shell floor

- Solver path: `src/shellbench/shellfe.py` writes an S8R deck and reads displacements, stresses and buckling factors. CalculiX 2.23 is the version named in `LOG.md` Day 0 and in `docs/floor_concept.md`.
- Mesh for a library panel: 16 elements along the span, 4 across the 1.2 m tie bay (`panel.py`). The tie bay is the strip between prestressed ties at 1.2 m.
- Supports: springing A fixed in ux and uz; springing B on a roller (uz = 0). The tie force comes from compatibility of the spread, not from a truss element in the deck (`panel.py` header). Translational supports only, because CalculiX expands S8R to solids.
- Pass rule in `panel.size_row`: a bar exists, cover is satisfied, section utilisation ≤ 1.0 under uniform ultimate load and under dead load plus live load on half the span, membrane stress ≤ f_c, linear buckling factor > 1, and the rigid-tie thrust check where the fill is not shaped. The library's buckling factors are 9.0 to 33.2 (`docs/floor_library.md`). No separate imperfection knock-down. JGJ 22-2012 clause 3.2.9 is cited there as asking for a stability analysis, with no cylindrical-shell formula in its chapter 7.
- There is no deflection limit and no crack-width check in that pass rule.
- Diaphragm test (`docs/floor_concept.md`, `docs/data_card.md`): rigid if the largest in-plane deflection under the storey seismic force is at most twice the frame storey drift. The files adopt this from ASCE/SEI 7-16 clause 12.3.1.3 because the Chinese clauses they read (GB 50011 Table 6.1.6, JGJ 3-2010 clauses 3.6.2 and 5.1.5) give no number for this cast-in-place vault. Author to confirm. On `results/family_shell_diaphragm.csv` (4,856 ok rows) every row is rigid. Largest `ratio` (deflection / (2 × drift)) is 0.0113. Untopped rows inside the 33 compared frames: 1,188, of which 1,180 are `ok` and all 1,180 are rigid. That is the "0 of 1180" in `results/verdicts_summary.csv`. Largest untopped `tau_over_ft` is 0.174. The files say shear stress is information only. Strength of the diaphragm is not a pass check.

Floor library, separate from the 5,184-row sweep: 72 cases, all sized, thickness 70–100 mm, concrete 0.071–0.104 m³/m² (`results/floor_library.csv`, `paper/paper1/tables/table2_floor_library.csv`).

## 3. Embodied carbon (A1–A3) and the frozen results

### Boundary and factors

Module is A1–A3 only. The anchor boundary in `docs/anchor_notes.md` (Day 12) is structure only: suspended slabs, frame beams, longitudinal and secondary beams, columns and pad footings. Left out there: ground-floor slab on grade, blinding, stairs, parapets, infill, finishes, formwork, laps, anchorages and wastage.

The family scope that the verdicts use is `building_v2` (`docs/data_card.md` column `takeoff_scope`, files `results/family_rc_r14_building_v2.csv` and `results/family_shell.csv`). It is one frame strip, plus grid-plan elements that do not depend on member size, plus frame-beam and column stirrups from rule R14. Still excluded: footings, corner columns, joint cores, crack and deflection checks. The same note says the plan holds 1.3125 times the strip's columns and frame beams per square metre because of the edge frames, so leaving them out pushes S_b up. `paper/paper1/numbers.md` records an exploratory bound, not preregistered: with lateral carbon × 1.3125, 32 of 33 stay positive, median S_b 4.13 %, minimum −0.29 %, maximum 32.36 %. That row cites `scripts/strip_factor_bound.py`. This audit did not re-run the script.

Functional unit of the reported savings: per square metre of the strip floor area (storeys × sum of spans × 7.2 m).

Base factors, `data/carbon_factors.csv` and `paper/paper1/tables/table3_carbon_factors.csv`. GB/T 51366-2019 Table D.0.1 unless noted. The factor file says the official-copy check of the GB/T rows was closed on 6 Nov 2026 against a PDF the author states came from mohurd.gov.cn. C40 is not a table row.

| Material | Value | Note in the factor file |
|---|---|---|
| C30 concrete | 295 kgCO2e/m³ | Table row |
| C40 concrete | 340 kgCO2e/m³ | Linear interpolation of C30 295 and C50 385. Judgement in the file. |
| C50 concrete | 385 kgCO2e/m³ | Used only in the C50 sensitivity (`verdicts.py`). Not a row of Table 3. |
| HRB400 and HPB300 bars | 2,340 kgCO2e/t | HPB300 has no own row; the hot-rolled bar row is used |
| Tie bars, base | 2,340 kgCO2e/t | Same bar row |
| EAF crude steel (sensitivity) | 3,030 kgCO2e/t | Higher of the two crude-steel rows |
| BOF / converter crude steel (sensitivity) | 1,990 kgCO2e/t | |
| Recycled fill proxy | 2.18 kgCO2e/t | Crushed-stone row. Judgement in `data_card.md`. |
| Foamed fill | 472.7 kgCO2e/t | Cement only. Yang et al. (2025) Sci. Rep. 15:18077, Table 1, 800 kg/m³, cement 514.47 kg/m³, times the ordinary Portland cement row 735 kgCO2e/t. |
| Raised floor | 534.5 kgCO2e/t | Oval et al. (2023) Table 6, stage A1 only, ecoinvent background, not GB/T 51366. 29 kg/m² → 15.50 kgCO2e/m². |

### Headline, case `base`

Definitions (`docs/preregistration.md` section 2.1): S_f = (C_floor,conv − C_floor,shell) / C_floor,conv. S_b uses the same form for the whole take-off. Fractions in the CSV. The 5.7 % and 14.3 % figures are those medians rounded to one decimal place, as `docs/preregistration.md` section 3 already does.

From `results/verdicts_summary.csv`, case `base`, H1, and the 33 base rows of `results/verdicts_buildings.csv` (percentiles recomputed in this audit; min, median and max match the summary file):

| Quantity | Min | Q1 | Median | Q3 | Max | IQR (Q3−Q1) |
|---|---|---|---|---|---|---|
| S_b | −0.331 % | 4.252 % | 5.663 % (file 0.0566346) | 7.721 % | 30.676 % | 3.469 percentage points |
| S_f | −62.877 % | 11.012 % | 14.338 % (file 0.143377) | 17.297 % | 17.756 % | 6.284 percentage points |

S_b > 0 in 32 of 33 (share 0.969697). S_b < S_f in 27 of 33. S_f itself is positive in 27 of 33. The six negative floor savings are `s03-p040`, `s05-p030`, `s06-p030`, `s06-p040`, `s07-p030` and `s08-p030`. Five of those six still have S_b > 0. The extreme floor penalty is `s07-p030` (S_f = −0.628774) with the foamed-fill variant, and S_b = +17.329 % on that same frame.

Lateral-system saving (shell minus conventional, kgCO2e/m², sign as stored: positive means the shell frame is lighter): minimum −5.338, Q1 −3.392, median −2.529, Q3 −0.642, maximum +83.203. The median lateral system is heavier, not lighter. `paper/paper1/00_core.md` quotes the split-figure medians as 8.26 and −2.53 kgCO2e/m² for the floor term and the lateral term.

H1 verdict: partly supported. The written rule wants S_b > 0 in every frame for "supported", and in at least 90 % for "partly supported".

H2: not supported. Positive and significant Spearman slices: S_b against PGA in 0 of 6 storey counts; S_b against storey count in 1 of 6 accelerations (0.05 g, ρ = 0.943, p = 0.0175). Median ρ = −0.136 for PGA and −0.143 for storeys. Lateral saving against PGA: 0 of 6. Source: `results/verdicts_summary.csv` and `results/verdicts_slices.csv`, case `base`. Slices with fewer than 4 frames cannot be called significant (`verdicts.py`). The 0.40 g storey slice has n = 3.

H3: not supported. Untopped floors fail the diaphragm rule in 0 of 33 frames and 0 of 1,180 ok untopped variants. Median and maximum R = 0. The hypothesis expected topping to be needed. The model says it is not, under the elastic uncracked diaphragm test above.

H4 (surrogate, Paper 2 material, already in Table 5): partly supported. Unseen-storey RMSE 25.62 kgCO2e/m² against random-split RMSE 11.30, ratio 2.27. Pooled conformal coverage on unseen storeys 73.3 % (nominal 90 %; folds 56.1–87.1 %). Decision agreement 31/33 (93.9 %). An always-shell rule scores 32/33. Sources: `results/surrogate_accuracy.csv`, `results/surrogate_coverage.csv`, `results/surrogate_decision_summary.csv`, as rowed in `paper/paper1/numbers.md`.

### By storey count and by acceleration

Case `base`, from `results/verdicts_buildings.csv`. Median S_b is the middle of that slice. "Positive" is the count with S_b > 0.

| Storeys | n | Median S_b | Min S_b | Max S_b | Positive | Median S_f |
|---|---|---|---|---|---|---|
| 3 | 6 | 6.576 % | 2.951 % | 9.038 % | 6 | 13.272 % |
| 4 | 6 | 4.038 % | 2.840 % | 6.219 % | 6 | 14.338 % |
| 5 | 5 | 5.528 % | −0.331 % | 9.637 % | 4 | 14.338 % |
| 6 | 6 | 6.024 % | 4.790 % | 8.474 % | 6 | 15.817 % |
| 7 | 5 | 5.899 % | 4.252 % | 17.329 % | 5 | 17.297 % |
| 8 | 5 | 5.663 % | 3.366 % | 30.676 % | 5 | 17.297 % |

| PGA | n | Median S_b | Min S_b | Max S_b | Positive |
|---|---|---|---|---|---|
| 0.05 g | 6 | 5.769 % | 4.559 % | 5.951 % | 6 |
| 0.10 g | 6 | 6.164 % | 5.083 % | 9.038 % | 6 |
| 0.15 g | 6 | 5.801 % | 4.243 % | 9.637 % | 6 |
| 0.20 g | 6 | 4.160 % | 3.366 % | 5.528 % | 6 |
| 0.30 g | 6 | 5.928 % | −0.331 % | 30.676 % | 5 |
| 0.40 g | 3 | 7.721 % | 2.840 % | 8.474 % | 3 |

The two large S_b values are grade I: `s07-p030` 17.329 % (conventional columns 1,300 mm) and `s08-p030` 30.676 % (1,300 mm). Seven of the 33 frames are grade I. Their conventional column sides, from `family_rc_r14_building_v2.csv`: 750 mm (`s07-p020`, `s08-p020`), 850 mm (`s03-p040`), 950 mm (`s04-p040`), 1,200 mm (`s06-p040`), 1,300 mm (the two 0.30 g frames above). Dropping grade I (`verdicts_summary.csv`, case `drop_grade_I`): n = 26, 25 positive, median S_b = 0.056550 (5.655 %), minimum −0.331 %, maximum 0.096367 (9.637 %). `paper/paper1/numbers.md` rounds that maximum to 9.6 % and that median to 5.65 %.

Sensitivity cases do not change any H1–H3 verdict (`table5_verdicts.csv`: `same_in_all_sensitivity_cases` = True). Median S_b moves between 0.049495 (electric-arc steel) and 0.060872 (C50). C50 and electric-arc steel make all 33 S_b values positive. Converter steel and C30 keep 32 of 33.

### What stops a design

These are the statuses in the family files, not inferred collapse modes. The analysis is linear-elastic.

1. Height above GB 50011-2010 Table 6.1.1: `s07-p040` (26.15 m) and `s08-p040` (29.75 m), both families, not analysed.
2. Resize loop stops at `MAX_ITERATIONS`: the conventional frame `s05-p040`, and 40 shell rows (1 in `s04-p040`, 28 in `s05-p040`, 11 in `s06-p040`). All three buildings are at 0.40 g. No other failure text appears.
3. Inside the passing set, drift reaches 1/581 (conventional) and 1/552 (shell) against a limit of 1/550. The axial-ratio limit is not reached (maximum 0.65 of the cap on the passing conventional frames).
4. A shell thickness fails closed-form section utilisation, membrane stress, cover, tie size, or a buckling factor ≤ 1. The committed library has no such failure: 72 of 72 sized, and the lowest λ is 9.0. Serviceability (deflection, crack width) is not a recorded failure mode because it is not checked.

## 4. Validation evidence already in the repository

`validation/` is the typed thesis target and the shell benchmark card. It is not a second, independent building.

`validation/benchmarks.csv`: MacNeal and Harder (1985) Scordelis-Lo roof and pinched hemisphere, with page locators. Reference displacements used for normalisation: 0.3024 (roof, Table 5(a)) and 0.0940 (hemisphere, Table 5(b)). The deep-shell value 0.3086 is stored and is not the normalisation value. `paper/paper1/tables/table4_benchmarks.csv`, 16 elements per side: hemisphere ratio 0.9965, Scordelis-Lo ratio 0.9984. `paper/paper1/numbers.md` states the same ratios.

`validation/thesis_values/`: eight CSVs typed from the thesis, plus `README.md`. Flags D1–D23 are arithmetic or modelling faults in the thesis tables, accepted by the author on the dates in that README. They are not corrections of the typed cells. Files:

- `gravity_beam_end_moments.csv` (48 rows)
- `gravity_column_axial_forces.csv` (16)
- `lateral_stiffness_d_values.csv` (4)
- `wind_drift.csv` (4)
- `seismic_storey_shear_drift.csv` (5)
- `beam_steel_areas.csv` (18)
- `live_distribution_table_7_2.csv` (296)
- `combination_beam_roof.csv` (15)

Anchor outcome, `paper/paper1/tables/table1_anchor_validation.csv`:

| Check | Result |
|---|---|
| Dead-load beam-end moments, 40 targets | 11 above 10 %; median absolute difference 4.25 % |
| Live-load beam-end moments, 40 targets | 26 above 10 %; median absolute difference 28.50 % |
| Wind storey drift, 4 storeys | Difference −45.5 % to −87.4 % (model stiffer). The thesis drifts fail V/ΣD (flags D7, D22). |
| Earthquake base shear, bare 2D | 214.75 kN against thesis Table 8-12 value 264.77 kN (−18.9 %). T1 0.698 s (2D), 0.622 s (3D). |

`docs/anchor_report.md` is the long form of that comparison. `docs/pilot_hand_checks.md` records generator-to-hand ratios 1.03–1.25 (`numbers.md`).

`tests/`: README and the 20 Nov 2026 handoff both say 287 tests passed. This audit did not re-run pytest. The suite is the check layer, grouped by file:

- Thesis targets and anchor: `test_thesis_values.py`, `test_thesis_checks.py`, `test_anchor_frame.py`, `test_anchor_live.py`, `test_anchor_wind.py`, `test_seismic.py`, `test_rsa.py`, `test_combinations.py`, `test_checks.py`, `test_capacity.py`, `test_carbon.py`, `test_equilibrium.py`
- Shell mechanics: `test_calculix.py`, `test_benchmarks.py`, `test_formfind.py`, `test_panel.py`, `test_floor_library.py`, `test_floorlib_cases.py`, `test_shellfloor.py`, `test_shell_equilibrium.py`, `test_shell_load_balance.py`, `test_thrust_results.py`, `test_diaphragm.py`
- Family, verdicts, release: `test_batch.py`, `test_batch_scope.py`, `test_drift_rule.py`, `test_generator_anchor.py`, `test_grow_beam.py`, `test_family_checks.py`, `test_verdicts.py`, `test_dataset.py`, `test_checksums.py`, `test_csv_wellformed.py`, `test_provenance.py`, `test_paper1_tables.py`
- Surrogate and style: `test_ml.py`, `test_style.py`, `test_metadata.py`, `test_docs_links.py`, `test_smoke.py`, `test_anchor_compare.py`

`results/day31_checks.csv`: building IDs match across families (36 and 36); 144 shell rows per building; floor + lateral carbon equals building carbon (largest shell residual 1.42×10⁻¹⁴); three hand pairs recomputed. `tests/test_checksums.py` checks `results/` against `SHA256SUMS`.

What this validation is. It shows the elastic frame against one hand-designed thesis building, the shell element against MacNeal and Harder, and the family arithmetic against itself. It does not show a published frame from another author, a nonlinear benchmark, or a physical shell test.

## 5. Figure and dataset paths

Publication figures (use these, not the house copies, for a journal PDF):

- `figures/paper/anchor_carbon.pdf`
- `figures/paper/anchor_quantities.pdf`
- `figures/paper/anchor_seismic_compare.pdf`
- `figures/paper/anchor_waterfall.pdf`
- `figures/paper/benchmarks_convergence.pdf`
- `figures/paper/verdict_h1.pdf`
- `figures/paper/verdict_h2.pdf`
- `figures/paper/verdict_sensitivity.pdf`
- `figures/paper/verdict_split.pdf`
- `figures/paper/surrogate_coverage.pdf`
- `figures/paper/surrogate_decision.pdf`
- `figures/paper/surrogate_parity.pdf`

Each stem also has `.png` and `.svg` beside the PDF. The same stems without the `paper/` folder are the copies with the house footer.

Tables for the manuscript: `paper/paper1/tables/table1_anchor_validation.csv` through `table5_verdicts.csv`, with matching `.tex` files.

Datasets the verdicts and the paper numbers rest on:

- `results/family_rc_r14_building_v2.csv` (and `.parquet`) — 36 conventional frames, scope `building_v2`
- `results/family_shell.csv` (and `.parquet`) — 5,184 shell rows. Do not open this CSV in an editor. It is about 1.9 MB.
- `results/family_shell.provenance.json`
- `results/family_shell_diaphragm.csv` — diaphragm ratios for the 4,856 ok rows. About 0.5 MB.
- `results/verdicts_buildings.csv`, `results/verdicts_summary.csv`, `results/verdicts_slices.csv`
- `results/floor_library.csv`, `results/diaphragm_library.csv`
- `results/day31_checks.csv`
- `results/anchor_*.csv`, `results/benchmarks_convergence.csv` — anchor and shell benchmarks
- `results/surrogate_accuracy.csv`, `results/surrogate_coverage.csv`, `results/surrogate_decision.csv`, `results/surrogate_decision_summary.csv`, `results/surrogate_leakage.csv`
- `results/surrogate_predictions.csv` — about 0.8 MB. Do not open whole.
- `data/carbon_factors.csv`
- Release zip: `dist/shellbench_dataset_v0.4.0.zip`, contents also under `dist/shellbench_dataset_v0.4.0/`. Dataset DOI `10.5281/zenodo.24194144`. Card: `docs/data_card.md`.

`results/family_rc_sample.csv`, `results/family_rc_pilot*.csv` and `results/family_shell_sample.csv` are pre-release samples. The verdicts do not use them. They use `family_rc_r14_building_v2` and `family_shell`.

## 6. Pre-upload checks, 27 Nov 2026

`results/` was not edited. Both checks below were read from the frozen files.

### Anchor building totals

`results/anchor_waterfall.csv` and `results/anchor_slab_vs_shell.csv` store the same two whole-building totals for the four-storey, 0.10 g anchor:

- beam-slab: 102.05276699589588 kgCO2e/m²
- shell: 95.70665472280929 kgCO2e/m²
- stored \(S_b\): 0.06218461742778425 (`anchor_slab_vs_shell.csv`)

That fraction is 6.218461742778425%, which is 6.22% to two decimal places and 6.2% to one decimal place. The one-decimal labels on the waterfall figure are 102.1 and 95.7. Their ratio is \((102.1 - 95.7) / 102.1 = 0.06268364348677759\), or 6.27% to two decimal places. That ratio is not the stored saving. The manuscript states 6.22% for the stored saving and keeps 6.2% only as the one-decimal figure label.

### Held-out storey agreement

`results/surrogate_decision.csv`, column `agree`, grouped by `storeys`:

| Storeys | Agree | n | Share |
|---|---|---|---|
| 3 | 6 | 6 | 100% |
| 4 | 5 | 6 | 83.333...%, printed 83% |
| 5 | 4 | 5 | 80% |
| 6 | 6 | 6 | 100% |
| 7 | 5 | 5 | 100% |
| 8 | 5 | 5 | 100% |

The two disagreements are `s04-p005-tg35-C40` (4 storeys) and `s05-p030-tg35-C40` (5 storeys). The six printed rates in the manuscript, 100%, 83%, 80%, 100%, 100% and 100% for 3 to 8 storeys, match these rows.
