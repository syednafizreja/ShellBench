# Risk closures

26 Nov 2026. The 5,184-row sweep was not re-run. Nothing under `results/` was edited. Numbers below were recomputed in this session or copied from the file named beside them.

## Pytest

Command: `C:\Users\ASUS\miniconda3\Scripts\conda.exe run -n research python -m pytest -q --tb=no`

Result on HEAD `e00e4d8`, before these closure files were committed: **287 passed in 66.27 s**. Exit code 0. The new checks live outside `tests/`, so they are not part of that 287.

## Risk 1. Independent frame check, and why the thesis offsets exist

Script: `validation/verify_frame_independent.py`. Table: `validation/independent_frame_benchmark.csv`. The script calls `generator.solve` and `anchor_frame.solve_static` (BandGeneral, RCM, Plain constraints, LoadControl 1.0, Linear algorithm, one static step) and `eigen -fullGenLapack`, which is the call in `generator.period_s`. Elements are `elasticBeamColumn` with a `Linear` transformation, the same element `generator.build` creates. The script timer reported 0.002 s. Twelve comparisons, all under 0.5%. The largest absolute relative error is the portal beam-end moment, 0.196%.

| Check | Reference | OpenSees | Absolute relative error |
|---|---|---|---|
| Cantilever tip displacement | 0.0053333333 m | same | 3.3e-16 |
| Cantilever base moment | 36 kN·m | same | 3.9e-16 |
| Fixed-beam end moment, \(wL^2/12\) | −80 kN·m | −80 kN·m | 0 |
| Portal beam-end moment, slope deflection | −48.377953 kN·m | −48.283097 kN·m | 0.001961 |
| Three-storey shear building, \(T_1\) | 0.428975 s | 0.429009 s | 8.05e-5 |
| Three-storey shear building, roof drift | 0.00639278 m | 0.00639392 m | 1.79e-4 |
| Three-storey shear building, base shear | 210 kN | 210 kN | 3.7e-12 |
| Two-storey moment frame, displacement norm | 0.018735843 m | same | 1.3e-14 |
| Two-storey moment frame, \(T_1\) | 0.45175716 s | same | 2.1e-14 |

The shear building uses `anchor_frame.RIGID_AXIAL_AREA_FACTOR` (10,000) on member area, and a beam \(I\) factor of 10,000. That is the inextensible rigid-girder hypothesis behind \(12EI/h^3\). With physical areas the same frame is softer than that formula, because the beam shortens and the columns rock. The moment-frame rows do not use that factor. They match a direct-stiffness matrix that includes axial deformation.

The portal residual of 0.196% is the same effect at physical area. Slope deflection sets the beam chord change to zero. OpenSees shortens the beam by about 0.024 mm and the end moment falls from 48.378 kN·m to 48.283 kN·m. Joint equilibrium still holds.

### Why D1–D23 are not a solver error

Checked in `validation/thesis_values/README.md`, `src/shellbench/anchor_frame.py` and `src/shellbench/generator.py`.

Centre-line joints are not the difference. `build_frame` says members meet at centre-line nodes, with no rigid offsets, as in the thesis hand analysis. `generator.build` is the same centre-line model.

Slab amplification is in the model. `BEAM_INERTIA_FACTOR` is 2.0 on the gross rectangular \(I_0\), commented as the middle-frame T-beam of thesis section 2.6. The generator applies `beam_i_factor` the same way. Cracked-section stiffness is not a switch in this model. Crack width and deflection under GB 50010 clause 3.4 are recorded as not applied.

The hand lateral stiffness is the D-value, \(D = \alpha_c \times 12 i_c / h^2\). OpenSees is an Euler-Bernoulli element with joint equilibrium. Flag D6: the printed \(K\) and \(\alpha_c\) in Table 7-6 are not reproducible from the section 2.6 line stiffnesses, and one printed \(\alpha_c\) is 1.02, which cannot occur. Flag D5 is a 0.3% to 1% hand difference on one ground column. The anchor can multiply column area by `RIGID_AXIAL_AREA_FACTOR` because the hand method leaves axial shortening out. `docs/anchor_report.md` attributes the dead-load outliers above 10% to that shortening and to joint imbalance D15.

Wind. Flags D7 and D22: Table 8-2 drift is not \(V/\sum D\). Read backwards, the printed drifts imply storey stiffnesses 54,705, 35,088, 42,804 and 10,106 N/mm, and storeys 2–4 are the same storey. No single elastic frame can match those four drifts. Table 1 records model drifts 45.5% to 87.4% smaller than the thesis. Flag D23: the anchor keeps the printed roof wind force, which uses a full storey height above the roof.

Live load and combinations. Flags D2, D4, D18, D19 and D20 are arithmetic faults in the thesis live-load tables. Table 1: 26 of 40 live-load beam-end moments differ by more than 10%, median absolute difference 28.50%. Dead load: 11 of 40 above 10%, median absolute difference 4.25%, with D13, D14 and D15 on the thesis side. Flags D16 and D17: Table 8-13 is not a frame-force target. Flag D21: the thesis combination is 1.2 gravity and 1.3 earthquake (GB 50011-2010 clause 5.4.1, as recorded). The generator uses at least 1.3 and 1.4 (`GAMMA_G_SEISMIC`, `GAMMA_EH`, GB 55002-2021 clause 4.3.2). The anchor reproduces the thesis. Confirm both clauses in the official copies.

The independent benchmarks check the element and the solver. They do not turn the thesis building into a published frame from another author.

## Risk 3A. A5 formwork on the frozen 33 rows

Script: `paper/scripts/a5_formwork_sensitivity.py`. It reads only `results/verdicts_buildings.csv`, case `base` (33 rows). Outputs: `paper/tables/a5_sensitivity.csv` (660 rows) and `paper/tables/tab_a5_sensitivity.tex`.

The allowance before the whole-building saving disappears is \(\delta = c_{bld} - s_{bld}\), in kgCO2e per square metre of strip floor. Rebuilding \(S_b\) from the rounded carbons in that CSV moves the fraction by at most about \(6 \times 10^{-6}\).

| Quantity | Value |
|---|---|
| Frames | 33 |
| Already above the conventional take-off | 1, `s05-p030-tg35-C40`, \(S_b = -0.33\%\), \(\delta = -0.50\) kgCO2e/m² |
| Smallest positive allowance | 3.92 kgCO2e/m², `s03-p030-tg35-C40` |
| Median allowance, 33 frames | 6.35 kgCO2e/m² |
| Grade-I allowances | `s07-p030` 46.72 kgCO2e/m²; `s08-p030` 82.78 kgCO2e/m² |

Formwork factors are first-use production and construction, per square metre of formwork, from Tighnavard Balasbaneh, Sher and Ibrahim, Ain Shams Engineering Journal 15 (2024) 102585, doi:10.1016/j.asej.2023.102585. Timber 55, plywood 76, plastic 194, steel 262.9 kgCO2eq/m². The same paper limits timber and plywood to 7 uses and evaluates plastic and steel at 50 uses. No GFRP shell-mould factor in kgCO2e/m² was verified, so none is used. The timber number is conventional timber formwork, not a CNC-milled shell mould.

The charge at \(n\) uses is \(F/n\), with the assumption that one square metre of formwork contact covers one square metre of floor. A vault soffit is larger, so this understates a shell mould. The frozen files have no formwork area. The sheet is exploratory.

Minimum reuses so that \(F/n\) stays inside the allowance, on the 32 frames that still save carbon before formwork:

| Material | At the tightest frame (3.92 kgCO2e/m²) | At a mid allowance | Frames inside the published life | Frames that need more uses than that life |
|---|---|---|---|---|
| Timber, life 7 | 15 | 9 | 9 | 23 |
| Plywood, life 7 | 20 | 12 | 5 | 27 |
| Plastic, life 50 | 50 | 30 | 32 | 0 |
| Steel, life 50 | 68 | 41 | 26 | 6 |

Frames still below the conventional take-off after \(F/n\) is added (of 33):

| Material | 1 use | 5 | 10 | 20 | 50 |
|---|---|---|---|---|---|
| Timber | 1 | 5 | 24 | 32 | 32 |
| Plywood | 1 | 3 | 9 | 32 | 32 |
| Plastic | 0 | 2 | 3 | 7 | 32 |
| Steel | 0 | 1 | 2 | 3 | 26 |

At one published use, only `s08-p030` (the 30.7% grade-I frame) still saves carbon, and only for timber or plywood. Counts past 7 uses for timber and plywood assume one set is spread further than that paper allows.

"Net carbon-negative" here means the shell A1–A3 take-off plus this A5 term is still below the conventional A1–A3 take-off. It does not mean the building emits less than zero.

## Risk 3B. Code map

Table: `paper/tables/tab_code_mapping.tex`. No Eurocode 8 redesign was run. No ACI 318 redesign was run. No ASCE 7 redesign was run.

What the generator enforces, from `generator.py` and the frozen family file, re-read this session:

- Drift limit \(1/550\), constant `DRIFT_LIMIT`, GB 50011-2010 Table 5.5.1 as recorded. Confirm in the official copy.
- Height: `s07-p040-tg35-C40` failure text is "frame height 26.15 m > 24 m (GB 50011 Table 6.1.1)". `s08-p040-tg35-C40` is 29.75 m against the same 24 m. Confirm the table in the official copy.
- Axial caps 0.65, 0.75, 0.85, 0.90 by grade, as recorded for Table 6.3.6. The passing conventional set does not reach the cap (largest ratio 0.647 of the cap, from `paper/audit/FACTS.md`).
- Family combination 1.3 and 1.4, constants `GAMMA_G_SEISMIC` and `GAMMA_EH`.
- Diaphragm test actually run: ASCE/SEI 7-16 clause 12.3.1.3, because the Chinese clauses named in `FACTS.md` were read as giving no number. Confirm 12.3.1.3 in the ASCE copy.

EN 1998-1:2004 clause 4.4.3.2 limits a damage-limitation drift \(d_r \nu\), not the elastic frequent-earthquake drift of \(1/550\). Clause 5.4.3.2.1(3)P caps the DCM normalised axial force at 0.65 on \(f_{cd}\), which is not the GB ratio. ASCE 7-16 Table 12.12-1, read from the ASCE Amplify markup, limits inelastic design drift (0.020\(h_{sx}\) or 0.025\(h_{sx}\) for Risk Category I or II, depending on the row). ACI 318-19 Table 22.4.2.1, from secondary copies of the code text, caps tied-column axial strength at \(0.80P_0\). Confirm each of these in the official copy. The DCH axial clause was not quoted, because that page was not read in this pass.

## Risk 2. Canonical claims

Use these sentences. They match Change C4 and the frozen verdicts.

The comparator is one 120 mm cast-in-place RC beam-slab on secondary beams for each frame. It is the anchor floor, not the lowest-carbon code-compliant conventional floor named in the preregistration, section 2.0. That is a recorded deviation. The comparison is not against flat slabs, ribbed slabs or voided slabs, and it is not claimed to be the hardest fair comparison.

H1 is partly supported. On the 33 compared frames the median whole-building A1–A3 reduction is 0.0566346 (5.66% in the table; 5.7% at one decimal place). The median floor-level reduction is 0.143377 (14.3%). Source: `results/verdicts_summary.csv`, case `base`.

H2 is not supported. \(S_b\) rises with PGA in 0 of 6 storey slices and with storey count in 1 of 6 acceleration slices.

H3 is not supported. Untopped floors fail the diaphragm rule in 0 of 33 frames and in 0 of 1,180 ok untopped variants.

The 17.3% and 30.7% tails are a grade-I column result. `s07-p030-tg35-C40` and `s08-p030-tg35-C40` are seismic grade I and both have conventional columns of 1,300 mm (`results/family_rc_r14_building_v2.csv`, re-read this session). Seven of the 33 frames are grade I. Their conventional column sides are 750 mm (`s07-p020`, `s08-p020`), 850 mm (`s03-p040`), 950 mm (`s04-p040`), 1,200 mm (`s06-p040`) and 1,300 mm (the two frames above). Dropping grade I (`verdicts_summary.csv`, case `drop_grade_I`): 26 frames, 25 positive, median \(S_b = 0.0565499\) (5.65%), maximum 0.0963668 (9.64%). The robust median is 5.65%. The 17.3% and 30.7% values are the grade-I outliers, not the spread of the other 26 frames.

## Compile path for Chunk SB-3

`tectonic` and `pdflatex` are not on PATH. A working binary was found and run:

`C:\Users\ASUS\AppData\Local\Temp\tectonic-0.17.0\tectonic.exe --version`

It printed `Tectonic 0.17.0`. Call that full path. A second copy, `C:\Users\ASUS\AppData\Local\Temp\tectonic-bin\tectonic.exe`, printed `tectonic 0.15.0`. Both sit under Temp, so a disk cleanup removes them. No MiKTeX or TeX Live `pdflatex.exe` was found in Program Files or the usual user install folders. This pass did not compile a manuscript, because the submission PDF is outside this repository.
