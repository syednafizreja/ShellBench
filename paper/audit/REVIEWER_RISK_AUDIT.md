# Reviewer risk audit: Journal of Building Engineering

Audit date: 26 Nov 2026. Written as a desk-reject and major-revision check against the frozen files in this repository. Evidence is in `paper/audit/FACTS.md`. Nothing here was fixed in the manuscript, and the 5,184-row sweep was not re-run.

Scope fit. The journal's stated scope includes seismic hazards and structural components (`docs/q1_standards.md` section 1). A whole-building A1–A3 comparison of two floors in code-designed frames can sit in that scope. The rejection risk is not the topic. It is claim strength, validation, boundary, and a draft that does not yet match the frozen numbers.

## Gaps

### G1. The in-repo draft is not a paper, and it contradicts the frozen numbers

`paper/paper1/00_core.md` section 5 still says the headline is unverified and waiting for H1–H3. Those verdicts have been in `results/verdicts_summary.csv` since v0.5.0, and `paper/paper1/numbers.md` and `table5_verdicts.csv` already quote them. `02_methods_skeleton.md` is dated 5 Nov 2026, before that freeze. Fig. 1 and Fig. 2 do not exist (`paper/paper1/README.md`). A 26-page package is described in `docs/handoff.md` (16 Nov 2026) as living outside the repository. This audit did not open it, so it is not evidence that the submitted PDF matches `results/`.

Desk-reject route: an incomplete file, or a file whose abstract states a trend the verdicts reject (H2 is "not supported").

Minimal fix. Do not re-run the sweep. Write the Results section from `table5_verdicts.csv`, `verdicts_buildings.csv` and `FACTS.md` section 3 only. Replace the unverified sentence in `00_core.md` when the author next edits that note. Diff every percentage in the external manuscript against `scripts/paper1_tables.py` and `numbers.md` before upload. The handoff says `scripts/check_numbers.py` scored 54 of 54 on 16 Nov 2026. Re-run that script on the external manuscript. Do not treat this audit as that check.

### G2. The baseline the code uses is not the baseline the preregistration named

`docs/preregistration.md` section 2.0 defines the primary baseline as the lowest-carbon code-compliant conventional floor. Change C4, `src/shellbench/verdicts.py` and `docs/reviewer2_audit.md` finding F1 say the run uses one conventional design per frame: the 120 mm slab on secondary beams. `00_core.md` section 6 still calls that design the best code-compliant conventional floor and the hardest fair comparison. Both wordings cannot stand.

A reviewer who reads C4 will treat 5.7 % as the saving against this one floor, not against flat slabs, ribbed slabs or voided slabs. A leaner conventional floor would shrink S_f and S_b. The repository already says this (`preregistration.md`, C4).

Minimal fix. One paragraph in Methods and one sentence in the abstract: the comparator is the anchor beam-and-slab, not a searched conventional minimum. Delete "best" and "hardest". A second conventional family is new analysis. It is out of scope for a post-processing fix. Say so as a limit, which C4 already requires.

### G3. Frame validation will not satisfy an associate editor as "validated"

Table 1 is honest, and that honesty is the risk. Live-load beam-end moments: 26 of 40 targets differ by more than 10 %, median absolute difference 28.50 % (`paper/paper1/tables/table1_anchor_validation.csv`). Wind drift: the model is 45.5 % to 87.4 % stiffer than the thesis table, and the thesis table itself fails V/ΣD (flags D7 and D22 in `validation/thesis_values/README.md`). Base shear of the bare frame is 214.75 kN against 264.77 kN. The comparison building is the author's own thesis, not an independent published frame. Shell elements are checked on MacNeal and Harder (1985) only (`validation/benchmarks.csv`). There is no nonlinear frame benchmark and no shell test.

Minimal fix. In the validation section, lead with what passed for a stated reason (dead-load median 4.25 %; shell ratios 0.9984 and 0.9965 at 16 elements per side; equilibrium tests) and state the live-load and wind gaps as limits on the anchor, not as a general verification of the generator. Add one sentence that the family is code-checked elastic design, not a reproduction of the thesis member sizes (generator columns at the anchor case are 500 mm, thesis columns 600 mm; `numbers.md`). Do not claim the frame model is validated to 10 %. An independent benchmark would be a new model and is not a CSV post-process.

### G4. The 30.7 % tail is a grade-I column-size result

`s08-p030` has S_b = 30.676 % and `s07-p030` has S_b = 17.329 %. Both are seismic grade I with 1,300 mm conventional columns (`family_rc_r14_building_v2.csv`). `docs/preregistration.md` section 3 already says the generator grows grade-I columns when no bar layout fits, and that those two values may reflect that limit. Without the seven grade-I frames, the maximum is 9.637 % and the median is 5.655 % (`verdicts_summary.csv`, case `drop_grade_I`). An abstract that quotes 31 % as the upper end of the floor effect will be read as over-claim.

Minimal fix. Report the grade-I case beside the base case in Table 5's caption and in the first results paragraph. The rows already exist. No new run. State the column sides (750 to 1,300 mm) from the conventional CSV. Keep H1 as partly supported, which does not change when those rows are dropped (25 of 26 still positive).

### G5. H2 is a null result, and the design cannot show a PGA trend cleanly

S_b does not rise with acceleration (0 of 6 storey slices) and rises with storey count in 1 of 6 acceleration slices (`verdicts_slices.csv`). The 0.40 g slice has three frames, so the test refuses it (`MIN_SLICE` = 4). Two further 0.40 g frames were not analysed because they exceed Table 6.1.1. The median lateral saving is −2.53 kgCO2e/m²: the lateral system is heavier in the middle of the set, which cuts against the mechanism H2 stated.

Minimal fix. Results and conclusions state H2 as not supported, with the slice table (already `verdicts_slices.csv` and Fig. `figures/paper/verdict_h2.pdf`). Do not write "the saving grows with height and seismicity". The research question asks how the saving changes. The supported answer is that, in this 33-frame set, it does not change in the way H2 predicted.

### G6. System boundary is A1–A3 product stage, with pieces missing on both sides, and no A5 formwork case

Counted: shell or slab, ties, fill or raised floor, topping, secondary beams, frame beams, columns, and the R14 stirrups, on the `building_v2` strip plus fixed plan items (`data_card.md`). Not counted: footings, corner columns, joint cores, formwork, transport, site energy, laps, wastage, use stage, and end of life. Footings exist for the anchor (`results/anchor_footings.csv`) and are outside the family carbon. `docs/anchor_notes.md` names formwork as excluded. There is no formwork quantity column, so a reuse factor cannot be computed from the CSVs without an extra assumption.

The shell is a tied vault with prestress. Its formwork is not the slab's formwork. A reviewer who works to EN 15978 will ask why A5 is omitted, and why a thin shell is not charged for moulds. Raised-floor carbon is A1 only, from an ecoinvent row (Oval et al. 2023 Table 6), mixed into a GB/T 51366 total. Five of the 33 chosen variants use that row (`FACTS.md` section 2). C40 at 340 kgCO2e/m³ is the mean of the C30 and C50 table rows, not a published C40 factor (`data/carbon_factors.csv`).

Minimal fix, in order:

1. Methods: one boundary table. Modules included A1–A3. Modules excluded A4, A5, B, C, D. Elements excluded, listed as above. Functional unit per square metre of strip floor. C40 called an interpolation. Raised floor called a different database and reported as a count (5 of 33), which is a filter on `verdicts_buildings.csv` and needs no new simulation.
2. Optional one-parameter sheet, not a new sweep: from the 33 base rows, C_bldg,shell and C_bldg,conv are columns `s_bld` and `c_bld`. An author-chosen formwork delta δ in kgCO2e/m², added only to the shell floor, gives a new S_b = 1 − (s_bld + δ) / c_bld. Sweep δ across a range the author takes from a cited formwork factor. Label it exploratory, as with the 1.3125 strip factor. Do not invent δ in the paper.
3. The 1.3125 lateral bound is already in `numbers.md` (median 4.13 %). Put it in the sensitivity table next to C1. Re-run `scripts/strip_factor_bound.py` only to confirm the committed sentence. Do not change factors.

### G7. The diaphragm rule is not a GB rule, and it cannot fail in this model

All 4,856 ok shell rows are rigid. The largest ratio of in-plane deflection to twice the storey drift is 0.0113, including untopped shells (`family_shell_diaphragm.csv`). H3 is "not supported" because topping was never required, not because topping was tested and found cheap. The numerical test is ASCE/SEI 7-16 clause 12.3.1.3, adopted after GB 50011 Table 6.1.6 and JGJ 3-2010 clauses 3.6.2 and 5.1.5 were read as giving no number (`docs/floor_concept.md`). Shear stress over f_t is stored and not used (maximum untopped value 0.174). The shell model is elastic, uncracked and fully bonded. A cracked vault would be softer. The paper must not say Chinese code confirms these diaphragms.

Minimal fix. Methods: state the clause that was sought, the clause that was used, and that strength is unchecked. Discussion: H3 fails because the elastic test is passed by every untopped ok variant (1,180 in the compared set). A stiffness sensitivity is a post-process on `family_shell_diaphragm.csv`: scale `ratio` by a cracked-section factor and recount how many untopped rows exceed 1. That does not need CalculiX. It is a stated assumption, not a GB check. Keep it out of the preregistered verdict.

### G8. No Eurocode 8 or ACI 318 redesign, and GB 50009 does not design the family

`LOG.md` records a second design-code module (Eurocode 8 or ASCE 7) as not in this project. `docs/direction_review.md` asks for one qualitative transfer paragraph. `paper/` does not contain it. Behaviour factors, drift limits, axial-ratio caps and load combinations differ enough that 5.7 % is not a Eurocode result and not an ACI result.

GB 50009 is easy to over-claim. The generator does not apply wind. The anchor wind case copies thesis Table 8-1. The concrete density comment in `generator.py` points at GB 50009 Appendix A and is marked unverified. Live loads used in design are the thesis values 2.5 and 3.0 kN/m², which the author read as 0.5 kN/m² above GB 50009-2012 Table 5.1.1 (`docs/baseline_spec.md` B3).

Minimal fix. Discussion paragraph, no new model: name the three limits that would move under another code (drift limit, column axial cap, combination factors) and state that the study does not cross them. Cite GB clauses only where `design_rules.md` or `data_card.md` already gives the clause, and keep the author's confirm-in-copy flag. Do not write Eurocode or ACI savings.

### G9. One plan, elastic design, three frames dropped at 0.40 g

All 36 frames share one corridor plan, one Tg and one concrete grade (`data_card.md`). The 33-frame median is not a population mean. At 0.40 g the compared set has three frames, not six. The missing ones are outside Table 6.1.1 or, for `s05-p040`, unconverged. Intensity 9 is almost absent. Foundations are not redesigned when the shell sheds mass, so any footing saving is missing and any footing penalty is missing.

Minimal fix. State n = 33, name the three excluded ids and the clause, and call the result a controlled sweep (`00_core.md` section 6 already has this shape). Footings: either leave them out on both sides in one sentence, or add the anchor footing carbon as a constant per square metre from `results/anchor_footings.csv` to both systems and show that S_b does not move when the same footing is added to both. A differential footing needs soil and sizing that are not in the family CSV. Do not imply one.

### G10. Reproducibility claims that a reviewer can break

`results/family_shell.provenance.json` records Python 3.13.17. This machine's project environment is Python 3.12 (`AGENTS.md`). Figure PNGs are allowed to differ by platform (`figures/README.md`). `docs/reviewer2_audit.md` records 276, then 280 tests, against a later README figure of 287. The citation file on disk is version 1.0.0 (16 Nov 2026); the 13 Nov audit text still talks about 0.5.0. None of these change S_b. They do change trust at submission.

Minimal fix. Data-availability statement quotes `CITATION.cff` as it is (software concept DOI `10.5281/zenodo.23851675`, dataset `10.5281/zenodo.24194144`) and the provenance commit `a0d374a`. Say the verdict CSVs are byte-checked by `SHA256SUMS` and `tests/test_checksums.py`. Do not claim bit-identical figures. Before submission, run pytest once in the environment you will name, and put that count in the paper only if the run matches the README.

### G11. Novelty bar and the gap matrix

`docs/q1_standards.md` quotes the journal line that it publishes work which demonstrates significant scientific novelty, and it forbids that claim without the gap matrix. `00_core.md` still contains the word "first" in a "who cites it" note. The gap matrix is a 2020–2026 open-access search, not a proof of absence. Rows that the log says the author has read can be cited. Rows marked unverified cannot.

Minimal fix. Contribution sentence as a measurement result: how much of the floor-level A1–A3 difference remains at whole-building level in this GB-code sweep, after the frame is redesigned. Point at `docs/gap_matrix.md` for the search limit. No priority adjective.

### G12. Small mismatches to clean before anyone quotes a third significant figure

These are wording and rounding items, not new physics.

| Item | What the files say | Fix |
|---|---|---|
| Median S_b | CSV 0.0566346. `numbers.md` prints 5.66 %. `preregistration.md` prints 5.7 %. | Use 5.7 % only as one-decimal rounding, and show 5.66 % or the fraction once in the table. |
| S_f median | CSV 0.143377, already 14.3 % at one decimal. | Same rule. |
| IQR | Not in the manuscript kit. This audit: S_b 3.47 percentage points, S_f 6.28 percentage points (`FACTS.md`). | Add IQR to the results table from `verdicts_buildings.csv`. One short script can print Q1 and Q3. Do not type them by hand. |
| "33 frames" versus "36 frames" | 36 designed or classified; 33 compared. | Use both numbers every time a percentage is given. |
| Untopped count 1,180 | Ok untopped variants inside the 33. The raw untopped count in those frames is 1,188, with 8 failed. | Say "1,180 ok variants". |
| C2 text "6 grade-I rows" | The file has 7. `preregistration.md` already corrects this. | Do not revive "6". |
| Strip carbon cross-check in `data_card.md` | Floor 57.6 against 57.3 kgCO2e/m² and lateral 41.2 against 58.9 for `s04-p010`. | One sentence in Methods, or the reader will find it and think the take-off is unchecked. The causes are already written in that paragraph (stirrups, 500 mm versus 600 mm columns, strip versus plan). |

## What is not a gap

- The sign of the base result is stable across the five sensitivity cases in `verdicts_summary.csv`.
- Failures are kept: 288 outside-code shell rows and 40 unconverged shell rows are in the CSV and in `day31_checks.csv`.
- H3's zero topping is a reported negative result, not a hidden filter. All 33 chosen rows have topping 0 mm because every ok shell row is rigid.
- Checksums, the dataset DOI, and the table rebuild test exist. Use them. Do not rebuild the families to "refresh" a paper.

## Order of work before submission

1. Lock the claim to the frozen verdicts: H1 partly supported, median whole-building A1–A3 reduction 5.7 % (5.66 % in the table), median floor-level reduction 14.3 %, H2 not supported, H3 not supported, grade-I maximum set aside as 9.6 %.
2. Rewrite the baseline sentence so it matches C4.
3. Put the boundary table and the validation limits in Methods, including formwork as excluded and the ASCE diaphragm test as a substitute.
4. Only then draft Discussion transfer language. No second code, no second sweep, no new failure mode.
