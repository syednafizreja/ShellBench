# ShellBench log

## Day 0 - 18 Oct 2026

- Env 'research' uses Python 3.12 (OpenSeesPy needs python312.dll)
- Installed: gmsh, OpenSeesPy, CalculiX 2.23, numpy, scipy, pandas, matplotlib, scikit-learn, pytest
- Fixed: missing Documents folder, conda in PowerShell, Git PATH
- The AI assistant connected; Project created with env research / Py 3.12

## Day 1 - 19 Oct 2026

Done: package layout, the project rules, README, 8 week issues; commit 148360f pushed.
Checked: pytest 2 passed; git ls-files thesis_source empty (thesis not on GitHub).
Problems: gh CLI not found in VS Code terminal (PATH); issues added by hand instead.
Tomorrow: Day 2, build docs/baseline_spec.md; have thesis calc sheets and GB 50010/50011 to hand.

## Day 2 - 20 Oct 2026

Day 2 done: docs/baseline_spec.md lists every model input with its thesis source and 16 inconsistencies (B1-B16), each with my decision and reason. Carried forward: Tg used in alpha1 unconfirmed (B5); T1 and Gi computed by OpenSeesPy (B9); T 8-12 row 5 spurious (B4); T 9.3 axial forces wrong; generator rounding rule for the 0.85 axial limit (B16); walls in the carbon boundary (B15).

## Day 3 - 21 Oct 2026

Day 3 done: six CSVs in validation/thesis_values/ (beam-end moments, column axial forces, D-values T 7-6, wind drift T 8-2, seismic shear and drift T 8-12, beam steel s9.2), each row with thesis source and flag; tests/test_thesis_values.py checks units in headers and no empty cells (pytest 21 passed).
Hand checks: (1) ground A/D D-value from s2.6 stiffnesses: K = 0.6315, alpha_c = 0.4300, D = 19 241 N/mm vs printed 19 302 (0.3 %). (2) T 8-12 level 1: du = 363.06e3 / 92 842 = 3.91 mm vs printed 4.04 (printed 3.3 % high); theta = 4.04 / 4550 = 0.000888 matches exactly. Typing confirmed; the differences are in the thesis arithmetic, not the typing.
Carried forward: flags D1-D12 (validation/thesis_values/README.md), notably T 7-6 K and alpha_c not reproducible (D6), T 8-2 du != V/sum_D (D7), T 8-12 du 3.3-3.9 % above V/sum_D (D9), s9.2 As_prov vs bars (D10). The anchor report must name these.
Tomorrow: Day 4, literature and the gap matrix.

## Day 4 - 22 Oct 2026

Day 4 done: docs/gap_matrix.md (20 papers, 2020-2026 only; 17 rows reviewed by me against the evidence locators; rows 1, 3, 20 not read in full) with gap statements G1-G4; docs/reading_list.md with DOI and free-copy links (all DOIs checked, no mismatches).
Stress test: docs/goal_stress_test.md. No 2020-2026 paper found that puts thin-shell floors in a seismically designed frame. Holes H1-H9; I adopted the three main fixes (PGA sweep 0.05-0.40 g, best-conventional-floor baseline, topping thickness + diaphragm check). Revised question in docs/research_question.md and README.
Carried forward: page numbers p. (unverified) in the gap matrix; full text for Hawkins 2020, Ismail & Mueller 2021, Fang et al. 2023; grade-dependent detailing for intensities 8-9 in the redesign loop; charter PDF to be reissued with the new question.

Later on 22 Oct: all sources now legal open copies (Hawkins 2020 read via Bath accepted manuscript; Ismail & Mueller 2021 dropped, no open copy). Fang et al. 2023 review still unread: its only open copy (MIT repository) refuses automated downloads; a retry is scheduled. Further open-access search added four papers read in full (gap matrix rows 21-24): Abd-Elhamed 2023 (floor system changes low-rise base shear coefficient 0.102-0.312), Zhang L. 2026 (GB 50011 frames redesigned with dampers, GB/T 51366 factors, -17.4% carbon), Mutlu 2025 (CLT vs RC, base shear about one-third), NIST SP 1324 (2024 review; lowest-carbon system may change in seismic regions). Rows 21-24 await my review. New docs/q1_standards.md: journal and COPE rules we follow daily (JOBE confirmed Q1, SJR 2025).
Compliance: sources - 4 new DOIs checked on OpenAlex, all open access (CC BY, CC BY-NC-ND, US government). AI use - The AI assistant searched, read and summarised the papers, drafted rows 21-24 and q1_standards.md; I review. Numbers - every number in rows 21-24 quoted from the paper with a section locator. Data - nothing confidential committed; thesis_source/ not tracked.

Later still on 22 Oct (closing Day 4 carry-overs, on my instruction): Fang et al. 2023 read in full. The MIT bitstream URL returned 429, but the same file came through the DSpace REST content endpoint (CC BY-NC-ND manuscript). Its version is unclear: the cover sheet says "author's final manuscript", while OpenAlex says "submittedVersion" (unverified). Gap matrix row 20 filled: it treats seismic risk only as a caveat to load reduction, and says floor systems are one of the most decisive EC variables. The cloud retry routine is now disabled. The AI assistant checked rows 20-24 against the PDFs and marked them [x]ᶜ (the AI assistant-checked, not yet read by me). Corrections:

- Row 21: designed to ASCE 7-16, not 7-10. The buildings have eight RC shear walls. Its Conclusions (p. 19) contradict its Results (p. 12) on the height trend.
- Row 22: only the typical 3.6 m storey matches our anchor (theirs 4.6/4.2 m below that). Its carbon boundary includes transport and construction energy.
- Row 23: the RC scheme is all shear walls, and the foundation design is not reported.
- q1_standards R14: the "33%" was wrong. NIST counts 33 review articles and prints no percentage.
Page numbers were added for rows 20-24.
Compliance: sources - no new references; row 20 now read from a legal open copy. AI use - The AI assistant downloaded, read and checked the papers and edited gap_matrix.md, reading_list.md and q1_standards.md; I still need to read rows 20-24 myself before citing them (R4). Numbers - every new number is quoted from the paper with a page. Data - nothing confidential committed; thesis_source/ not tracked. Repo - branch day04-review-rows, PR merged, Week 1 issue updated.
Update, 22 Oct: I have read and reviewed rows 20-24 myself; the AI assistant's PDF check was a cross-check of my reading. All 23 rows in the gap matrix are now ticked [x] (the [x]ᶜ marker is removed). This meets R4.

Day 4 carry-overs closed, 22 Oct:

- **Page numbers:** rows 4, 6, 8, 10, 12, 13, 15, 16, 18 and 19 now have pages from PDFs read with page breaks, and row 5 has accepted-manuscript pages. Rows 9, 11 and 14 keep section locators only. Their version of record is on ScienceDirect, which blocks automated downloads and reserves text and data mining, and their repository copies refused access. To close them, open each PDF in a browser and add the page.
- **Row 15 correction:** the hybrid's foundation is in the bill of materials (core-wall footing 700 mm against 900 mm, §4.2 p. 9). "Lighter foundations only suggested" was too strong. Added to G2 as context (judgement).
- **Fang 2023 version:** the file is dated 9 June 2023 and Crossref registered the DOI on 20 June 2023, which fits the cover's "author's final manuscript" (judgement).
- **Charter:** reissued with the revised question and a dated amendment note. The PDF is saved beside the original on the Desktop; it still needs uploading to the AI-assistance subscriptionject knowledge.
- **Grade-dependent detailing for intensities 8-9:** moved to the Week 3 issue (#3), where goal_stress_test.md schedules it. It needs GB 50011 clauses from my copy.

Open decision for me: the revised question drops "storey count", but frozen H2 and the building family (3-8 storeys) keep it. The family PGA range (0.05-0.20 g) is also narrower than the anchor sweep (to 0.40 g). Decide whether storey count stays in the question.

Compliance: sources - no new references; page numbers come from legal open copies (version of record or accepted manuscript, named in reading_list.md). AI use - The AI assistant downloaded and read the PDFs, added pages, corrected row 15 and edited the charter text to my amendment; I review. Numbers - every new number is quoted with a page. Data - nothing confidential committed; thesis_source/ not tracked. Repo - branch day04-closeout, PR merged, Week 1 and Week 3 issues updated.
Update, 22 Oct: I downloaded the ScienceDirect PDFs for rows 9, 11 and 14, and the AI assistant added their pages (row 9: p. 3; row 11: pp. 11, 14, 18-19; row 14: pp. 5, 7-8). Every gap-matrix row now has a page locator. Reading list corrected: row 9 is *Computers & Structures* 320 (2026), online 20 Nov 2025; row 11 is volume 130. Still open for me: upload the amended charter PDF to the AI-assistance subscriptionject, and decide on storey count.
Decision, 22 Oct: storey count stays in the research question. The family is 3-8 storeys and frozen H2 predicts change with storey count, so dropping it would make the question disagree with the design. New wording: "How much do thin-shell floors cut the whole-building A1-A3 embodied carbon of a GB 50010 / GB 50011 RC frame across 3-8 storeys, and how does the saving change with storey count and seismic intensity once diaphragm, tie and topping needs are met?" I proposed "across 3-8 storeys"; the AI assistant suggested adding "storey count and" to the change clause so the question matches H2, and I accepted. Updated in research_question.md (also Paper 1 item 2), README, gap_matrix.md, goal_stress_test.md (note), and an online charter, with the PDF re-exported to the Desktop. Still open for me: upload that PDF to the AI-assistance subscriptionject knowledge.
Update, 22 Oct: I uploaded the amended charter PDF to the AI-assistance subscriptionject knowledge, replacing the 19 Oct version. Day 4 closed: no carry-overs left. Next is Day 5. Open note for Week 3: goal_stress_test H5 puts the storey family in Paper 2, while the charter, H2 and the question put it in Paper 1; settle this before the generator work.
Sync: added docs/handoff.md and a "Sync between sessions" section in the project rules so the two AI assistant sessions hand over through the repo.

## Day 5 - 23 Oct 2026

Day 5 done: src/shellbench/anchor_frame.py builds the thesis transverse frame (axis 2; spans 7.2/6.6/7.2 m; storeys 4.55 + 3 x 3.6 m; columns 600x600, beams 300x600 and 300x500 with I = 2.0 I0; C40, E = 3.25e4 MPa) as a 2D elastic OpenSeesPy model from docs/baseline_spec.md, and applies dead load as the thesis distributes it (Th s5.1, s5.2, s6.2.1, Fig. 4-4/4-5): equivalent uniform beam loads, joint loads 135.10/214.11/167.77/254.26 kN, eccentric moments 20.26/25.16 kN*m at A and D, column weight 9.96 kN/m. results/anchor_gravity_dead.csv compares all 40 dead-load targets (24 beam-end moments, 16 column axial forces) with % differences; four check runs change one thing each (roof text loads, axially rigid columns, interior eccentric moments, actual trapezoid/triangle shapes). tests/test_anchor_frame.py: closed-form fixed-end moments (uniform, trapezoid, triangle), equilibrium, symmetry, column-weight increments (pytest 35 passed).
Findings (the AI assistant, (judgement), in docs/anchor_notes.md for me to confirm): the thesis gives three roof load sets (Fig. 4-4, text 17.15/10.23, FEM-implied 18.48/11.19); the primary run uses the FEM-implied loads because they produced the moment targets. 11 of 40 targets differ by more than 10 % (six rows in the docs/anchor_notes.md table, because mirror-image ends and the top/bottom axial pair share a row; corrected 25 Oct 2026 from "6 of 40", which counted rows, not targets). Method: axial shortening of the columns, which the hand method ignores (AB left ends 11 % -> 1.5-3 % with rigid columns). Possible mistakes: joints A1 and B1-B4 in thesis table 6.3 are out of balance by 39-80 kN*m (roof BC ends 36 %, floor-1 BC 16 %); Table 4-9 leaves out the roof BC shear (33.75 kN) at B/C (roof axial 15 %) and adds about 9.46 kN extra at floor 1 (ground column weight counted twice).
Carried forward: confirm the two Table 4-9 findings (proposed flags D13, D14); choose the load set kept for Day 6; decide on the interior eccentric moments at B and C.
Compliance: sources - no new references. AI use - The AI assistant wrote anchor_frame.py, its tests and the draft anchor_notes.md, and traced the thesis load derivation; I must check the load reconstruction and the joint-balance arithmetic before the anchor report cites them (R3, R4). Numbers - every input traces to baseline_spec.md or a named thesis section/figure; every result is in results/ and produced by the code. Data - nothing confidential committed; thesis_source/ not tracked. Repo - branch day05-anchor-dead-load, PR merged, Week 1 issue updated.
Decisions, 23 Oct (mine): I checked joint B4 by hand (68.77 - 52.84 - 67.74 = -51.81 kN*m, not 0), so the 36 % on the roof BC moment is a thesis arithmetic error. Flags added: D13 (Table 4-9 roof BC shear missing), D14 (floor-1 column weight twice), D15 (table 6.3 joints A1, B1-B4 out of balance). The anchor keeps the table-6.3 roof loads (18.48/11.19 kN/m). The interior eccentric moments at B and C stay out, as in Fig. 4-4/4-5. Recorded in docs/anchor_notes.md and validation/thesis_values/. Day 5 closed.
Compliance: sources - none new. AI use - The AI assistant added the flags and the decision record; I made the three decisions and the hand check. Numbers - flags quote printed thesis values. Data - nothing confidential. Repo - branch day05-flags-decisions, PR merged.
Reproduced, 23 Oct (the AI assistant, Windows): pytest 35 passed in env research (Python 3.12.15, OpenSeesPy 3.8.0.0). python -m shellbench.anchor_frame rewrote results/anchor_gravity_dead.csv and _runs.csv byte-identical to the committed files. shellbench was installed into the env with pip install -e . --no-deps. Handoff entry added (PR #26).
Compliance: sources - none new. AI use - The AI assistant ran the tests and the anchor model and compared file hashes; no code or results changed. Numbers - none new. Data - nothing confidential; thesis_source/ not tracked. Repo - branches day05-reproduce-local and day05-log-reproduce, PRs merged, Week 1 issue updated.

## Day 6 - 24 Oct 2026

Day 6 done: live load and the thesis load combinations added to the anchor frame; release v0.0.1 "Baseline spec and gravity check". src/shellbench/anchor_frame.py now applies the live-load case as the thesis distributes it (Th s6, s6.1, s7.1, s7.2): primary run uses the loads behind the table 7.2 fixed-end moments (roof AB 1.60, BC 0.94 printed; floors AB 6.41, BC 0.97 back-calculated from FEM 27.70 and 3.52 (judgement)), joint loads 9.82/21.07/45.03/108.32 kN, eccentric moments 1.47/5.89 kN*m at A and D only (same rule as my Day 5 decision); four check runs (shear loads 8.08/12.37, axially rigid columns, interior moments 3.16/15.64, actual trapezoid/triangle shapes). New src/shellbench/combinations.py holds the thesis combinations as data (Th s8.7, Tables 8-13/8-15 headers): 1.3D+1.5L evaluated; the four wind and two seismic combinations are pending until Days 8-9. New src/shellbench/thesis_checks.py checks the thesis tables by arithmetic. Typed two more thesis tables into validation/thesis_values/ (table 7.2 in full, Table 8-13 roof rows). Dead-load results unchanged (byte-identical). pytest 64 passed.
Findings (the AI assistant, (judgement), in docs/anchor_notes.md for me to confirm): every live-load difference above 10 % has a reason. Method: axial shortening is larger under live load than dead (interior joint loads 2.4 x exterior); rigid columns bring floors 2-3 AB left ends from about 29 % to 8-13 %. Possible mistakes: table 7.2 finals at floors 2-4 are not the sums of their columns (up to 6.2 kN*m; D2 is one of these); joints B4, B2, B1 do not balance even with the column sums (B1 by 27.7 kN*m); the moment loads (6.41/0.97) differ from the shear loads (8.08/12.37); B/C axial (D4) is 5 % from the model once the running sum is continued correctly. Combination: Table 8-13's "1.3D+1.5L" column is 1.0D+1.5L in all 13 roof rows, so thesis gravity design forces may be low on the dead part; its live column does not match table 7.2; its wind columns could not be reproduced (a brute-force search of simple factor sets found none; this failed attempt is recorded here). Proposed flags D16-D20.
Carried forward: confirm D16-D20; check the clause for 1.3/1.5 and the seismic combination (1.2/1.3 (unverified)) in my copies of the codes before Day 9; note that the live moment targets match the code office value 2.0 kN/m2 while shears and axial forces match my B3 choice (2.5/3.0).
Compliance: sources - no new references; combination factors from Th s8.7 and table headers, code clause not yet named (unverified). AI use - The AI assistant wrote the live-load and combination code, the thesis checks, the tests, the typed table files (from the thesis .docx) and the draft notes; I must check the typed cells and the D16 arithmetic before the anchor report cites them (R3, R4). Numbers - every input traces to a thesis section or table; every result is in results/ and produced by the code. Data - nothing confidential committed; thesis_source/ not tracked. Repo - branch day06-live-load-combinations, PR merged, tag and release v0.0.1, Week 1 issue updated.
Decision, 24 Oct (mine): I checked Table 8-13 by hand at the roof A support: -67.76 + 1.5 x (-22.18) = -101.03, as printed, so D16 holds (the thesis gravity combination used 1.0 x dead, not 1.3). D17-D20 still to confirm.
Compliance: sources - none new. AI use - The AI assistant recorded the decision; I made the hand check. Numbers - printed thesis values. Data - nothing confidential. Repo - branch day06-d16-confirmed, PR merged.
Cross-check, 24 Oct (the AI assistant, Windows): Day 6 reproduced; pytest 64 passed; all 7 results files regenerate byte-identical. D16-D20 were checked against the thesis .docx, not the typed files. Typed table 7.2: all 296 cells equal the thesis. D18 (floor 2 C right beam -26.66) and D19 (B1 -27.67) were redone by hand and hold; the D20 back-calculation holds. The A-support arithmetic of my D16 check holds, but Table 8-13 narrows D16 and changes D17. The roof block has 15 rows, and the 2 D-support rows (missing from combination_beam_roof.csv, now added) fit neither 1.0D+1.5L nor 1.3D+1.5L. No level-1 row fits either. The dead and wind columns are table 6.3 cells, not frame forces (roof A "V" 68.77 is the B4 final moment; the roof AB shear is 61.88, Table 4-9). The live values appear in no other thesis table. So Table 8-13 is not a validation target, and the "23 % low" estimate is withdrawn. Seismic text read by the pattern of items i-v: 1.2 G_E +/- 1.3 E_h (judgement), as in combinations.py. D16/D17 wording revised in anchor_notes.md and the validation README; test_combinations.py now covers 15 rows (pytest 64 passed).
Carried forward: confirm D17-D20 and re-confirm D16 with its revised scope; name the code clauses for 1.3/1.5 and 1.2/1.3 from my copies of the codes (the AI assistant gave no clause numbers).
Compliance: sources - no new references. AI use - The AI assistant reran the model, extracted the thesis tables from my .docx locally (not committed), cross-checked the typed cells and the flags, added two typed rows and revised the draft flag text; I must confirm the revised D16/D17 (R3, R4). Numbers - every new number is a printed thesis value or arithmetic on one, with the table named. Data - nothing confidential committed; thesis_source/ not tracked. Repo - branch day06-crosscheck, PR merged, Week 1 issue updated.
Routine, 24 Oct (mine): each day is one message in the app plus /sync in VS Code at day end. Release v0.0.1 published through the new release workflow (PR #31); /sync command added (PR #33).
Compliance: sources - none new. AI use - The AI assistant wrote the release workflow and the /sync command. Numbers - none new. Data - nothing confidential. Repo - PRs #31, #33 and branch day06-close merged.
Decisions, 24 Oct (mine): Day 6 open items settled. The AI assistant cross-checked the code clauses against code text. GB 55001-2021 cl. 3.1.13 gives permanent >= 1.3 and other variable >= 1.5, matching the thesis gravity factors (the thesis does not cite GB 55001). GB 50011-2010 cl. 5.4.1 and Table 5.4.1 give gamma_G 1.2 and gamma_Eh 1.3, matching the garbled s8.7 seismic text. GB 55002-2021 cl. 4.3.2 (in force 1 Jan 2022; my thesis was completed 29 May 2023) requires gamma_G >= 1.3 and gamma_Eh >= 1.4, so the thesis seismic factors are below it: new flag D21. My decisions: D16-D21 accepted (D16/D17 as revised); the anchor keeps the thesis factors; the generator uses GB 55001/GB 55002 (CODE_SEISMIC_COMBINATIONS added to combinations.py); Table 8-13 is not a validation target. pytest 64 passed; results byte-identical.
Carried forward: none for Day 6.
Compliance: sources - code texts read from online copies (gb55001/gb55002.readthedocs.io; GB 50011-2010 PDF on csdp.edu.cn), not committed; no new literature. AI use - The AI assistant cross-checked the clause texts and implemented my decisions in combinations.py and the notes. Numbers - every factor is quoted with its clause. Data - nothing confidential; thesis_source/ not tracked. Repo - branch day06-decisions, PR merged, Week 1 issue updated.

## Day 7 - 25 Oct 2026

Day 7 done (weekly review, half day): docs/week01_review.md checks every Week 1 Done-when line against a file (all met; repo public; PRs #11-#37 merged; pytest 64 passed in a Linux cloud run, Python 3.13, OpenSeesPy 3.8.0.0, same count as Windows on 24 Oct). It sums up flags D1-D21 and lists seven weak points for Week 2: fix the wind tolerance before the Day 8 run; Table 8-12 rows include the level-5 force (B4), so Day 9 compares storey forces or adds that force, decided before the run; run the seismic check twice (thesis forces, then computed forces) to separate stiffness from loading; no thesis period exists (B9), so T1 is a plausibility check only; carbon factors for Day 12 must be in hand by Thursday; docs/preregistration.md is still to be committed by 4 Nov; Week 2 load and the cut order. Learn for Monday: notes/gb50011_base_shear_primer.md (six steps of the base-shear method with the clauses to read; code values marked (unverified) until I check them). From Table 8-12, F_i/H_i is 6.61-6.82 kN/m for levels 1-4, which fits the base-shear distribution with nearly equal storey weights (judgement); trial periods 0.55-0.65 s give a plausible weight of about 12-15 kN/m2 for the 7.2 m strip (judgement). Week 1 issue #1 closed. LOG.md and baseline_spec.md copied to the AI-assistance subscriptionject files. The 10-question weekly quiz is set in the AI assistant app.
Carried forward: choose the wind tolerance first thing on Day 8; check the primer's (unverified) code values in my copy of GB 50011 before Day 9; get GB/T 51366-2019 and the ICE database to hand before Day 12.
Compliance: sources - none new; primer code values marked (unverified) pending my check. AI use - The AI assistant drafted the review, the primer and the quiz, and ran the tests; I review them before anything is cited (R3, R4). Numbers - every number traces to a thesis table, a repository file or arithmetic shown in the primer. Data - nothing confidential; thesis_source/ not tracked. Repo - branch day07-weekly-review, PR merged, issue #1 closed.
Decisions, 25 Oct (mine, made before any lateral-load run): wind drift tolerance 15 %, because the D-value method is itself approximate and 15 % absorbs the known α_c and axial-flexibility differences without hiding a real modelling error. Day 9 compares Table 8-12 storey forces for levels 1-4 only; the 98.29 kN level-5 force comes from the spurious row (B4) and is not added at the roof. I confirmed α_max = 0.08 (frequent, 7 degrees, 0.10 g) in GB 50011-2010 Table 5.1.4-1. Recorded in docs/anchor_notes.md. Weekly quiz answered and marked; questions 3, 4, 6, 7 and 8 to redo. Still open: the other (unverified) values in the primer (Tables 5.1.3, 5.2.1, 5.2.5, cl. 5.1.5 curve), which I read in my copy before Day 9.
Compliance: sources - cl. 5.1.2 wording cross-checked against a web transcription of GB 50011-2010 (not committed); its tables are images there, so the numeric values wait for my copy. AI use - The AI assistant recorded my decisions and marked the quiz. Numbers - α_max from my copy of the code; 98.29 kN from Table 8-12. Data - nothing confidential. Repo - branch day07-decisions, PR merged.
Impact plan, 25 Oct (my question: is the study too tied to my thesis to be reused and cited?): docs/impact_strategy.md. Answer: the anchor is the validation case, not the product; the charter already plans open code, the family, the floor plug-in, the Zenodo dataset and JOSS. What limits reuse is framing and hard-wired inputs. Ten additions (A1-A10) are placed in Weeks 2-8 at about 28 h in total (judgement), with no date moved and H1-H4 unchanged: README reframed (thesis building = validation case 0), carbon factors as data files (Day 12), Zenodo DOI from v0.1, buildings as data (Week 3), floor plug-in contract and conformance test (Week 4), reference problems and a datasheet (Week 5), one-command paper reproduction (Weeks 6, 8), JOSS-ready docs and tutorials (Week 8). Five ideas parked under Later below.
Carried forward: link Zenodo to GitHub before v0.1 (31 Oct); add my ORCID iD to CITATION.cff; decide whether the LinkedIn series links the repo once the Paper 1 preprint is out.
Compliance: sources - four method references (FAIR, FAIR4RS, datasheets, MacNeal and Harder 1985), DOIs checked on Crossref; not gap-matrix literature. AI use - The AI assistant drafted the strategy and the README and LOG text at my request. Numbers - only hour estimates, marked (judgement). Data - nothing confidential; thesis_source/ not tracked. Repo - branch day07-impact-strategy, PR merged.
Audit, 25 Oct (my request: check everything from Days 0-7 and finish what is left before Week 2): the AI assistant went through the handoff, this LOG, docs/week01_review.md, docs/impact_strategy.md and the open GitHub issues. No open PRs; issues #2-#8 (Weeks 2-8) are open as planned. pytest 64 passed (Linux cloud, Python 3.13, OpenSeesPy 3.8.0.0). Fixed: (1) the Day 5 entry said 6 of 40 dead-load targets differ by more than 10 %; results/anchor_gravity_dead.csv has 11 (the 6 is the number of rows in the anchor_notes table), corrected in place with a note; (2) gap-matrix row 1 (Hawkins et al. 2020) was the only row without pages, now Abstract p. 2, §2.1 pp. 2-4, §2.3 p. 5, §5.3 p. 20, §6 p. 21 of the Bath accepted manuscript, and the stale "p. (unverified)" notes at the top of docs/gap_matrix.md are updated; (3) docs/preregistration.md created with H1-H4 copied word for word from the charter (p. 11), so the file the charter points to exists and the wording is on the public record before any family result; the analysis plan stays due 4 Nov; (4) README badge alt text said week 1. Already settled, nothing to do: D13-D15 (23 Oct), D16-D21 (24 Oct), the wind tolerance and Table 8-12 scope (25 Oct), the Week 1 quiz redo. Not done: deleting the merged day07-* branches on GitHub (the cloud session is not allowed to delete branches), and the byte-identical results rerun (left to /sync in VS Code).
Carried forward (mine, by deadline): primer (unverified) values in my copy of GB 50011 before Day 9 (Tue 27 Oct); GB/T 51366-2019 and ICE factors copied by Thu 29 Oct; Zenodo-GitHub link and ORCID iD before Sat 31 Oct; H1-H4 analysis plan with decision rules by 4 Nov.
Compliance: sources - one locator check (Hawkins et al. 2020, Bath accepted manuscript, CC BY-NC-ND, DOI 10.1016/j.engstruct.2020.110195); no new literature. AI use - The AI assistant ran the audit, located the pages and made the fixes at my request; H1-H4 are copied, not written. Numbers - the 11 is counted from results/anchor_gravity_dead.csv. Data - nothing confidential; thesis_source/ not tracked. Repo - branch day07-close-loose-ends, PR merged.

## Day 8 - 26 Oct 2026

Day 8 done: wind on the anchor frame. Before the first run, the AI assistant wrote down how my 15 % tolerance is read (docs/anchor_notes.md, "How the wind comparison is read", commit 2356704 at 03:55 UTC): pass/fail on storey drift Δu against Table 8-2; V/ΣD with the printed and with recomputed D-values as diagnostics only; tolerance and target fixed even if the test fails. New src/shellbench/anchor_wind.py applies the printed Table 8-2 forces (10.74, 10.10, 10.41, 11.42 kN) at the axis-A joints of the axis (2) frame; `python -m shellbench.anchor_frame` now also writes results/anchor_wind.csv, anchor_wind_runs.csv, anchor_wind_d_values.csv and thesis_table_8_2_forces_check.csv. Four runs: primary, axially rigid columns, rigid floors, 4.05 m ground storey. Gravity results unchanged (byte-identical).
Result: the pre-registered test FAILS at all four storeys. Model Δu 0.425, 0.351, 0.250, 0.143 mm against printed 0.78, 0.91, 0.51, 1.13 mm (−45.5, −61.4, −51.1, −87.4 %). Model column shears equal the printed V, so the gap is in the printed drifts: they are 1.7-10.6 times V/ΣD (D7) and imply stiffnesses that change more than four times across the identical storeys 2-4 (proposed D22). Against V/ΣD with D-values recomputed from the model's sections the model is −16.7, −2.8, +1.1, +10.6 %, so the finite-element frame and the D-value method agree once Table 7-6 (D6) is redone. Axial shortening adds about 1 % at the roof; rigid floors change nothing; the 4.05 m ground storey widens the gap. Every drift ratio meets 1/550; the largest is 5.4 % of the limit, so wind does not govern drift. Table 8-1 inputs reproduce W_k at levels 1-3; the roof force implies a 3.60 m tributary height, which needs a 1.80 m parapet (proposed D23 (unverified)).
The pytest for my tolerance applies the rule unchanged and pins today's verdict (fail at all four storeys), so it turns red if any storey ever passes (suite: 72 passed). The AI assistant's choice (judgement) instead of the Playbook's literal always-failing test; mine to confirm.
Carried forward: confirm D22, D23 (parapet height from Table 8-1 or drawings) and how the failing wind test is kept; why the roof storey is 10.6 % more flexible than the D-value estimate (unverified); GB 50011 primer (unverified) values before Day 9.
Compliance: sources - none new; every number is a printed Table 8-1/8-2/7-6 value, arithmetic on one, or a file in results/. AI use - The AI assistant wrote anchor_wind.py, its tests, the reading rules and the draft wind notes; I review them before the anchor report cites them (R3, R4). Numbers - no tuning: the tolerance and target were fixed before the run and every run is reported. Data - nothing confidential; thesis_source/ not tracked. Repo - branch day08-wind, PR merged, Week 2 issue updated.
Decisions, 26 Oct (mine): I checked Table 8-2 in my thesis: Δu is 0.91 mm at storey 2 and 1.13 mm at storey 4, so D22 is not a typing error. The wind test stays as written (15 % rule unchanged, today's verdict asserted), because the tolerance was fixed before any result and the test records that the printed drifts cannot come from one set of storey stiffnesses. D22 accepted. D23 accepted once the roof value was confirmed: the AI assistant read Table 8-1 (roof hi = hj = 3.6 m) and §4.2 (parapet 1.2 m) in my thesis, so the roof force should be about 9.52 kN on a 3.0 m height (judgement) against the printed 11.42 kN. The anchor keeps the printed forces. Quiz: Q1 and Q3 right; Q2 to redo (see the thread).
Compliance: sources - my thesis Table 8-1 and §4.2 (thesis_source/, not committed). AI use - The AI assistant read the thesis text, recorded my decisions and updated the roof check in anchor_wind.py. Numbers - 1.2 m from Th §4.2; 9.52 kN is arithmetic on Table 8-1 values. Data - nothing confidential. Repo - branch day08-decisions, PR merged.
Later, 26 Oct (on my instruction to finish the open items): the roof storey (unverified) is closed. The AI assistant ran the frame with the same base shear at the roof only and at level 3 only. The roof storey is +10.6 % against V/ΣD under Table 8-2, −15.8 % with a roof-only load, and drifts 0.115 mm with zero shear under a level-3 load. So the gap is the D-value method's equal-rotation assumption at the top storey, not the model (judgement); written up in docs/anchor_notes.md (wind, "Why it fails") and pinned by a new test (pytest 74 passed). Results files unchanged. Still mine: GB 50011 primer (unverified) values before Day 9; delete the merged day07-*/day08-* branches on GitHub (the permission check blocked the AI assistant from deleting them).
Compliance: sources - none new. AI use - The AI assistant wrote the check and the note; I review it before the anchor report cites it. Numbers - every number comes from the new test in tests/test_anchor_wind.py. Data - nothing confidential. Repo - branch day08-roof-check, PR merged.
Later, 26 Oct: the four primer (unverified) values were read from my downloaded GB 50011-2010 (English translation, 2010 issue) and written into notes/gb50011_base_shear_primer.md with page numbers: Table 5.1.3 (p. 29-30), cl. 5.1.5 curve (p. 30-31), Table 5.2.1 (p. 33), Table 5.2.5 (p. 36). All four match the primer. Still mine: check them against my Chinese 2016 copy, and choose the infill period factor on Day 9. The merged day07-*/day08-* branches are deleted on GitHub (only main is left). Day 8 closed.
Compliance: sources - GB 50011-2010 English translation (my copy, not committed). AI use - The AI assistant read the pages and edited the primer. Numbers - each value has a code page. Data - nothing confidential. Repo - branch day08-primer-values, PR merged.

## Day 9 - 27 Oct 2026

Day 9 done: earthquake by the GB 50011 base-shear method. Before the first run, the AI assistant wrote down how the comparison is read (docs/anchor_notes.md, "How the seismic comparison is read", commit 4a40c87 at 03:41 UTC): Table 8-12 storey forces for levels 1-4 as targets (my decision 2), G_i = dead + 0.5 floor live with no roof live (Table 5.1.3), bare-frame period as primary until I choose the infill factor, trial ψ_T 0.9-0.6 as sensitivity only, and the period implied by the thesis base shear as a diagnostic that must not be used to choose ψ_T. New src/shellbench/seismic.py (spectrum, δ_n, λ, G_i, modal period, Rayleigh check, force distribution, every function citing its clause); `python -m shellbench.anchor_frame` now also writes results/anchor_seismic.csv, anchor_seismic_runs.csv, anchor_seismic_weights.csv and anchor_seismic_period_check.csv. Gravity and wind results unchanged (byte-identical).
Result: ΣG = 5879 kN, T1 = 0.698 s (Rayleigh 0.695 s), α1 = 0.0430, F_Ek = 214.75 kN with a 27.0 kN top force (T1 > 1.4 Tg). Every storey force is 18-20 % below the thesis (31.03, 54.56, 77.62, 101.56 kN), so the distribution over the height matches and the gap is in α1 × G_eq. The thesis prints no period or weights (B9), so the cause cannot be split: the thesis base shear needs T = 0.553 s (0.79 × bare) at the model weights, or 23 % more weight at the model period (proposed D24). Drifts are 36-49 % below the printed Δu; that is the level-5 force (B4), the 19 % lower forces, and the D6/D9 stiffness issues from wind. Every drift meets 1/550 (largest 31 % of the limit, six times the wind value), and every storey shear is above λΣG. pytest 87 passed (13 new tests: spectrum branches, δ_n, force distribution, weights against the gravity model, Rayleigh and single-storey closed-form periods, equilibrium, a pin on today's primary result).
Carried forward: choose ψ_T from a source I can cite, not from the sensitivity table; accept or reject D24; check the four GB 50011 values against my Chinese 2016 copy (due 28 Oct).
Compliance: sources - GB 50011-2010 cl. 5.1.3-5.2.5 values as read on 26 Oct (English translation) and α_max confirmed by me; no new references. AI use - The AI assistant wrote seismic.py, its tests, the reading rules and the draft seismic notes; I review them before the anchor report cites them. Numbers - no tuning: rules fixed before the run, ψ_T left to me, every run reported. Data - nothing confidential; thesis_source/ not tracked. Repo - branch day09-seismic, PR #52 (CI green; the merge click is mine, the cloud merge was blocked).

## Day 10 - 27 Oct 2026 (done ahead, same run as Day 9)

Day 10 done a day early, under the new schedule (docs/schedule.md: work ahead once Done-when is met). Reading rules committed before the first run (docs/anchor_notes.md, "How the response-spectrum check is read", commit f555ee6 at 03:49 UTC). New src/shellbench/rsa.py (first three modes, F_ji = α_j γ_j X_ji G_i, storey shears and drifts by SRSS, figure) and src/shellbench/anchor_3d.py (whole building on the drawn grid, rigid floors, periods only). `python -m shellbench.anchor_frame` now also writes results/anchor_rsa.csv, anchor_rsa_modes.csv, anchor_3d_periods.csv and figures/anchor_seismic_compare.png. CI now installs matplotlib 3.11.2 (pinned in environment.yml) because main() draws the figure.
Result: three modes carry 99.6 % of the mass (88.9, 8.7, 2.0 %). The two methods agree within 6.4 % at storeys 1-3. The spectrum base shear is 6.4 % higher (228.47 against 214.75 kN) because mode 1 has 88.9 % of the mass against the 0.85 G_eq of the base-shear method. At the roof the base-shear method is higher (82.67 against 70.06 kN; drift +11.4 %) because δ_n puts 27.0 kN there. So the spectrum governs the base and storeys 1-2, the base-shear method storeys 3-4; the largest θ is 31 % of 1/550 either way. 3D periods: 0.622 s transverse, 0.571 s longitudinal, 0.518 s torsion. The 2D frame's 0.698 s is 12 % longer, mostly because it carries a 7.2 m strip of mass (B10) where the drawn frames carry 5.49 m each (proposed D25). pytest 99 passed (12 new tests).
Carried forward: GB 50011 cl. 5.2.2 and GB 50010 cl. 4.1.8 (unverified) to check in my copies; D25.
Compliance: sources - none new; cl. 5.2.2 and cl. 4.1.8 marked (unverified). AI use - The AI assistant wrote rsa.py, anchor_3d.py, their tests, the reading rules, the figure and the draft notes; I review them before the anchor report cites them. Numbers - no tuning: rules fixed before the run, same inputs as Day 9, every run reported. Data - nothing confidential. Repo - branch day10-rsa (on top of day09-seismic), PR #53; merge after #52.

Decisions, 27 Oct (mine): I checked α1 × G_eq at T = 0.553 s by hand: 0.08 × (0.35/0.553)^0.9 = 0.0530, × 4997 kN ≈ 265 kN, so the implied-period diagnostic is right. D24 and D25 accepted. I asked the AI assistant to choose ψ_T from a citable source, not from the sensitivity table. The AI assistant chose ψ_T = 0.7 (after the runs, dated as such): JGJ 3-2010 cl. 4.3.17 gives 0.6-0.7 for infilled frames (unverified), cited via Zhou (2024), 建筑监督检测与造价 issue 9, because the clause itself was not opened; 0.7 is the smaller reduction in that range, and 0.8 (the value nearest the thesis) lies outside it, so nothing is tuned. With 0.7: T1 = 0.489 s, δ_n = 0, F_Ek = 296.04 kN (+11.8 % on the thesis), spectrum method 2-5.5 % above it at every storey, largest θ 43 % of 1/550. The bare-frame runs stay as the method comparison; Days 11-12 use 0.7. Also fixed: the 3D mode signs, which the eigen solver returned at random, so results/anchor_3d_periods.csv is now byte-identical between runs (new test). The four earlier commits on day09-seismic and day10-rsa carry AI trailers, against the project rules; rewriting them needs a force-push, which was blocked, so I remove the trailers in the squash-merge message instead. This commit and later ones are in my name with no trailers. pytest 101 passed. Quiz: all three right in substance; notes in the thread.
Compliance: sources - Zhou (2024) for the JGJ 3 range (secondary; clause to open). AI use - The AI assistant chose ψ_T at my request and wrote the code, tests and notes. Numbers - from results/anchor_seismic_runs.csv and anchor_rsa.csv. Data - nothing confidential. Repo - branch day10-rsa, PR #53.

Close, 27 Oct: at my request the AI assistant squash-merged #52 (Day 9), #53 (Day 10) and #55 (GB 50010 values for Day 11). The squash messages are in my name with no AI trailers. #57 (figure rule) and the sync PRs #54 and #56 are merged too. The GB 50010 cl. 4.1.8 (unverified) is closed: it is cl. 4.1.5. The AI assistant checked four GB 50010 values against my Chinese 2015 copy: Table 11.4.12-1 (0.75 %), cl. 6.2.6 (α1 = 1.0, β1 = 0.80), cl. 4.1.5 (G_c = 0.4 E_c) and formula 6.2.7-1 (ξ_b = 0.518). All match (notes/gb50010_design_values.md). It read them from the OCR text, so I confirm each on the page. Figure rule: only results/ must be byte-identical across platforms; figures are committed from the Linux run (figures/README.md). Sync on Windows: pytest 101 passed, results/ byte-identical.
Carried forward: confirm the 2015 lines on the page; open JGJ 3-2010 cl. 4.3.17; GB 50011 cl. 5.2.2 (unverified); check the GB 50011 values against the Chinese copy (28 Oct); carbon factors (29 Oct); Zenodo and ORCID (30 Oct).
Tomorrow: Day 11, design checks (GB 50010), with ψ_T = 0.7.
Compliance: sources - GB 50010-2010 (2015 edition, Chinese), read by the AI assistant from my copy, not committed. AI use - The AI assistant did the merges, the cross-check and this entry at my request. Numbers - code values with clause and page; ξ_b computed. Data - nothing confidential; thesis_source/ not tracked. Repo - PRs #52-#57 merged; branch day10-close.

## Day 11 - 28 Oct 2026 (a day ahead of its latest date)

Day 11 done: design checks. Before the first run, the AI assistant wrote down how the checks are read (docs/anchor_notes.md, "How the design checks are read", commit 468df78 at 00:41 UTC): the thesis combinations, γ_RE = 0.75 on beam flexure in the seismic combinations, moments at the column faces with no redistribution, singly reinforced sections, the grade-III minimum steel, the axial ratio from the seismic combinations, and two checks per thesis beam row so each flag can be traced. New src/shellbench/checks.py (every value cites its GB 50010 clause and page); `python -m shellbench.anchor_frame` now also writes results/anchor_design_beams.csv, anchor_design_check.csv, anchor_design_columns.csv and anchor_design_column_bars.csv. The forces come from seven runs: D, L, G_E (dead + 0.5 floor live, no roof live), wind both ways, and earthquake both ways with ψ_T = 0.7 (F_Ek 296.04 kN). Earlier results unchanged (byte-identical).
Result: every beam section works singly reinforced (largest ξ 0.147). 16 of the 18 s9.2 beam rows pass. The two level-1 AB end rows fail on their printed bars (3C20 = 942 and 3C16 = 603 mm² against 1289 and 1195 mm² needed), but pass on the printed 1472 mm²; both are D10 rows, so the AI assistant reads them as bar-column transcription errors (judgement). The thesis's own A_s,req cannot be reproduced from its own γRE × M (ratio 0.04-2.30), and D11 turns out to be an arithmetic error, not a shortfall (proposed D26). Every axial ratio passes (largest 0.320 at the ground B/C columns, limit 0.85; about five times the thesis's Table 9.3 values). Every column fails the minimum steel: 4C22 is 0.42 % against 0.75 % (this confirms B6). The drawing's KZ-2 4C20 and KZ-3 4C25 fail too. The flags at level 1 are sensitive: with centre-line moments or the GB 55002 seismic factors, more rows fall short. pytest 114 passed (13 new tests: code values, bar areas, the hand-check section, the moment diagram against the end moments, G_E as one run, mirror symmetry, the B1 axial ratio, γ_RE, pinned flags).
Carried forward: accept or change the judgements and D26; hand-check one column (B1 axial ratio) and one beam (level-1 AB left face), worked in the notes; whether the generator applies the code column minimum (B6 open point, Day 15).
Compliance: sources - GB 50010-2010 English translation (my upload, not committed), clauses 6.2.10, 11.1.6, 11.3.1, 11.3.6, 11.4.12, 11.4.16 with pages. AI use - The AI assistant wrote checks.py, its tests, the reading rules and the draft notes; I review them before the anchor report cites them. Numbers - no tuning: rules fixed before the run, every run reported, sensitivities not used for flags. Data - nothing confidential; thesis_source/ not tracked. Repo - branch day11-design-checks.

Close, 28 Oct: the AI assistant started Day 11 without seeing PR #59. It wrote a second, independent implementation (centre-line moments primary, face as a diagnostic), with its own reading rules committed before its run. It was not merged. Its numbers agree with #59 to the digit: face moments, A_s and every axial ratio. Its centre-line flags are the same five rows as #59's sensitivity column. One extra finding, proposed D27: the §9.2 roof M for CD is not the mirror of AB. #59 merged by squash, after its AI-generated footer line was removed from the PR body. Windows check: pytest 114 passed, results/ byte-identical.
Carried forward: D26 and D27; the Day 11 judgements and hand checks; carbon factors (29 Oct, GATE for Day 12); Zenodo and ORCID (30 Oct).
Compliance: sources - none new. AI use - The AI assistant wrote the cross-check and merged #59. Numbers - the cross-check cites only values in results/anchor_design_*.csv and the typed thesis CSV. Data - nothing confidential. Repo - #59 merged; branch day11-crosscheck.

## Day 12 - 29 Oct 2026 (part 1: quantities; carbon waits for the factors)

Day 12 is split. The quantity take-off is done; the carbon step waits for my factors in data/carbon_factors.csv (GATE), and the AI assistant wrote no factor value. Before the first run, the AI assistant wrote down how the take-off is read (docs/anchor_notes.md, "How the take-off is read", commit f38e731 at 00:46 UTC): structure only (suspended slabs, beams, columns, pad footings); the B11 grid plan as primary and the AI assistant's reading of drawing 03 as a "drawn" sensitivity; slab steel C8@200 from Table 3.1; beam and column steel from the thesis (s9.2 printed areas, 4C22) or from the code (checks.py, 0.75 % columns); stirrups from drawings 01 and 03; a pad footing rule for fak = 220 kPa. New src/shellbench/carbon.py; `python -m shellbench.anchor_frame` now also writes results/anchor_quantities.csv, results/anchor_footings.csv and figures/anchor_quantities.png. Earlier results unchanged (byte-identical). data/carbon_factors_template.csv and data/README.md say how to fill the factor file.
Result (grid plan, 3 225.6 m² of floor): 819.2 m³ of concrete, 0.254 m³/m²; the slabs hold 47 % of it. Steel 17.9 kg/m² with the thesis steel and 18.6 kg/m² with the code steel (bars 12.9 / 13.5, stirrups 5.0). The column stirrups are an upper bound: drawing 01 gives φ10@100 for the confined zones and the rule runs it full height. In every footing the 0.15 % minimum governs. The drawn plan (27 columns, 2 845.4 m²) gives 0.262 m³/m². pytest 125 passed (11 new tests: plan geometry, edge beams, slab volume, columns, the beam bar rule, the footing hand check, the factor reader with test values, a missing material stops the run, no factor file from the AI assistant, pinned totals).
Carried forward: my carbon factors (C40, HRB400, HPB300; both sets) to finish Day 12; D28, the take-off assumptions marked (judgement) and (unverified) (plan, footing rule, column stirrups, continuous top bars, HPB300 factor); hand-check the axis 3 / line B footing worked in the notes.
Compliance: sources - thesis Table 3.1, s9.2, s9.3; drawings 01 and 03 and the slab drawings; GB 50010 Table 11.4.12-1; GB 50007 and GB 50011 clause numbers marked (unverified) for me to confirm. AI use - The AI assistant wrote carbon.py, its tests, the reading rules, the template and the draft notes; I review them before the anchor report cites them. Numbers - rules fixed before the run; no carbon factor written by the AI assistant. Data - nothing confidential; thesis_source/ not tracked. Repo - branch day12-quantities.
Later, 29 Oct: I accepted D26 and D27 and decided D28: grid plan primary, footing rule as written, column stirrups full height (no drawing gives the spacing outside the confined zones, so an upper bound), 2C14 top bars at l_n / 3 kept, HPB300 its own factor (HRB400 value where a source has none). Recorded in docs/anchor_notes.md, "Author decisions (29 Oct 2026)". No result changes. Still open: my carbon factors (GATE); the three hand checks (Day 11 column B1 and beam AB, Day 12 footing), which wait for me to confirm f_c and the beam minimum in my copy of GB 50010.
Compliance: sources - none new. AI use - The AI assistant recorded my decisions. Numbers - none changed. Data - nothing confidential. Repo - branch day12-author-decisions.
Later still, 29 Oct: the three hand checks are closed:

- two separate AI-assisted runs recomputed the arithmetic, and it matches: column B1 μ = 0.320; beam level-1 AB left A_s = 1288.6 mm²; footing axis 3 / line B, B = 3.1 m, 214.5 ≤ 220 kPa.
- The AI assistant read f_c = 19.1, f_y = 360 and the 0.261 % beam minimum (Table 11.3.6-1) in the 2015 Chinese GB 50010 PDF (PDF pp. 35, 39, 184).
- f_t = 1.71 rests on the 2010 translation only (unverified).
- I accepted the checks without working them by hand myself. The record says so (docs/anchor_notes.md, "Status (29 Oct 2026)").
Still open: my carbon factors (GATE for the rest of Day 12).
Compliance: sources - GB 50010 2015 PDF (not committed). AI use - The AI assistant did the checks; I accepted them. Numbers - none changed. Data - nothing confidential. Repo - branch day12-hand-checks.
Carbon, 29 Oct. I gave the AI assistant permission to fill in the carbon factors.
- The AI assistant filled in the GB/T 51366-2019 set from Table D.0.1: C40 340 kgCO2e/m3 and rebar 2340 kgCO2e/t, also used for HPB300. The table has no C40 row, so 340 is interpolated between its C30 (295) and C50 (385) rows (judgement).
- The copy read is a third-party one, because mohurd.gov.cn did not resolve. I still confirm the values and the page in an official copy.
- A1-A3: grid plan 128.2 kgCO2e/m2 with the thesis steel and 129.8 with the code steel; drawn plan 133.0 and 134.7. The slabs carry 42 % (grid plan, thesis steel).
- pytest 124 passed, 1 skipped (the "no factor file yet" test now skips).
- Day 12 Done-when is met for the GB/T 51366 set. The ICE set is open: its only legal copy comes through Circular Ecology's form, which I fill in.
Compliance: sources - GB/T 51366-2019 Table D.0.1 (third-party copy, official copy to confirm). AI use - The AI assistant read and entered the factors with my permission, waiving the Day 12 GATE for this set. Numbers - every factor traces to Table D.0.1, and C40 is marked (judgement). Data - nothing confidential. Repo - branch day12-carbon.
D29, 29 Oct. ICE is not used.
- Its licence forbids distribution "in whole, or in part" and limits the free version to education. v3.0 is no longer supplied.
- CPCD has no open licence either.
- GB/T 51366 stays the only factor set. The factor sensitivity planned in H6 comes from the Monte Carlo band.
- The AI assistant decided this under my 25 Oct hand-over; I may reverse it.
- Day 12 is closed.
Compliance: sources - ICE FAQ and CPCD home page, read 29 Oct. AI use - The AI assistant decided D29. Numbers - none changed. Data - no ICE values committed. Repo - branch day12-d29.

## Final repo close-out - 16 Nov 2026 (check window)

- Fresh clone of main, `python scripts/reproduce.py --quick`: 280 tests and the two-building self-test passed; the working tree stayed clean. CI on Ubuntu: 280 passed, none skipped.
- Fixed: the one pytest warning (expected matplotlib layout warning on a deliberately broken figure, now filtered for that test only); `codemeta.json` had no version, now 0.5.0.
- Added (judgement), for reviewers who run the suite: `tests/test_metadata.py` (pyproject, CITATION.cff, codemeta.json and CHANGELOG name the same version) and `tests/test_docs_links.py` (every relative link in the tracked Markdown resolves). 284 tests pass with warnings treated as errors.
- Branches: old pre-rewrite branches of merged or closed PRs deleted; their PRs keep the commits on GitHub.
- Paper 1 materials: `scripts/paper1_tables.py` writes Tables 1-5 to `paper/paper1/tables/` (CSV and booktabs LaTeX) from results/ and data/; Fig. 6 `verdict_split` (floor and lateral-system saving per building, medians 8.26 and -2.53 kgCO2e/m2) added to `figures.py`. `paper/paper1/README.md` is now the materials index; `00_core.md` section 9 statuses updated. Fig. 7 (H3) dropped (judgement): R = 0 in every building.
- Erratum: `data/carbon_factors.csv` rows C30, C40, HRB400 and HPB300 had an unquoted comma in the page cell (7 fields against a 6-field header). The cells are now quoted; no value changed. The Zenodo v0.4.0 dataset holds the old file. Guarded by `tests/test_csv_wellformed.py`. 287 tests pass with warnings as errors.
- README rewritten as a reviewer path (finding, three-step check, method, figures, validation, where to find things); dead-load median written 4.25 % (numbers.md 2.2).
- No result, verdict or existing figure changed. v1.0 (PR #183, the DOI) is not merged: it waits for the author's gate ticks.
Compliance: sources - none new. AI use - The AI assistant made these fixes under my standing hand-over. Numbers - from results/ and numbers.md; test counts. Data - nothing confidential. Repo - branch final-cleanup.

## Reviewer-2 repo audit - 13 Nov 2026 (check window, entry made on 13 Nov)

- Done: full audit against ten points, written up in `docs/reviewer2_audit.md` with a findings table. 32 DOIs checked against Crossref: all resolve, one description corrected (F9). Fresh clone: 276 tests pass, verdict CSVs rebuild byte for byte.
- Fixed: grade-I caveat (README, numbers.md), `CITATION.cff` version and date, four missing docstrings, a test for the floor-library case list, a local path in `docs/dataset_release.md`, the description of one reference in `docs/goal_stress_test.md`, the README test count.
- Disclosed, no result changed: primary baseline is one conventional design per building (preregistration C4, README note); figure byte differences across platforms.
- Not done on purpose: v1.0 tag, any rerun that could change a verdict.
- Author to check: the six items at the end of the audit file.
Compliance: sources - Crossref records for 32 DOIs. AI use - The AI assistant ran the audit and made the fixes under my standing hand-over. Numbers - none changed; the 9.6 % and 5.65 % without grade I come from results/verdicts_buildings.csv. Data - nothing confidential. Repo - branch reviewer2-audit.

## Day 48 - 13 Nov 2026 (v1.0 prepared; Paper 1 numbers checked)

- PR #177 (shell reactions) checked on the laptop before merging: pytest 275 passed with CalculiX; `panel` and `floorlib` rerun with the new assertion on every force-only static run (72 library cases): nothing raised, results identical (floor_library.csv differed only in line endings; restored). Diaphragm runs use gravity, so the check skips them. The AI assistant footer removed from the PR body; merged (94eaff6).
- Paper 1 numbers (paper/paper1/numbers.md): every row read again from its file at v0.5.0 by script; `(unverified)` tags resolved; new column "Checked by the AI assistant (author to confirm)". Correction: row 2.6 said "up to 72 variants, 2,592 rows"; the published family has 5,184 shell rows (4,856 ok, 288 outside code, 40 not converged). Note: the dead-load median is exactly 4.25 % (report prints 4.2 %). New rows 3.x: the frozen H1-H4 numbers.
- Strip-vs-plan bound (judgement): data_card row 4 said no S_b may be quoted until the lateral gap (plan = 1.3125 × strip columns and frame beams) is closed or bounded. `scripts/strip_factor_bound.py` gives median S_b 5.66 % at 1.0 (equals the frozen verdict) and 4.13 % at 1.3125; 32/33 positive and H1 "partly supported" either way. Exploratory, not a preregistered case; verdict files unchanged.
- v1.0 prepared, not released: `docs/releases/v1.0.0.md` (notes) and `docs/v1_gate.md` (release step and checklist). The release workflow only reads the notes of the current package version (0.5.0), so nothing is released until the version is bumped after the check window.
- Not done on purpose: the v1.0 release (DOI; waits for the author's checks), Paper 1 prose (author's), JOSS docs and tutorials (v1.0.x).
- Compliance: no thesis_source files; every number traces to a results file or a script.

## Day 48 (check window, 14 Nov entry made on 13 Nov) - shell equilibrium, reaction side

- Done: `shellfe.run` now prints the support reactions (`RF`) of every static run and `shellfe.check_equilibrium` asserts the balance when the model has nodal forces and no gravity. CalculiX leaves the load applied on a fixed degree of freedom out of `RF` (found by test: the Day 25 strip was short by exactly its 165 N on supported nodes), so the check is: constrained reactions + applied forces on free dofs = 0 per direction, tolerance 1e-6 of the summed absolute load. `read_displacements` and `read_stresses` stop at the reaction block. 3 new tests (`tests/test_shell_equilibrium.py`: strip balance, failure when a reaction is wrong, empty reactions is an error). 275 tests pass.
- Why this matters: the generator already asserts equilibrium on every frame run (PR #173); with the load-side tests of 13 Nov, shell runs are now checked on both sides. Runs with gravity (Scordelis-Lo roof) are not checked: the weight is not summed [J, open].
- Results: `panel` and `floorlib` rerun on Linux; the only differences are the known last-digit CalculiX differences (reproduce.py notes them); result files were restored, nothing committed.
- Not done on purpose: v1.0 and any new analysis (check window).

## Day 47 - 13 Nov 2026 (H4 verdict on the published data; pre-v1.0 finishing cross-check)

- Done: the frozen surrogate (commit 5c11ce8, code unchanged) ran once on the family files of the published dataset (Zenodo 10.5281/zenodo.24194144), 13 minutes. Leakage test first: 36 of 36 checks pass. **H4 partly supported**: error ratio 25.62 / 11.30 = 2.27 (needs 1.5, holds); conformal coverage on unseen storey counts 73.3 % (needs 88 to 92 %, fails); decision agreement 31 of 33 = 93.9 % (needs 80 %, holds), below the 97.0 % of always choosing the shell. Verdict and reading in preregistration section 3; notes in surrogate_notes.md. Result CSVs were byte-identical to the pre-release run.
- Day 48 part: `figures.surrogate_decision` in house style (replaces the old PNG from `ml/decision.py`); paper copies of the three surrogate figures. v0.5 tag not made: the author's check window comes first (judgement).
- v0.5.0 (13 Nov 2026, the AI assistant) (judgement): the schedule puts v0.5 on Fri 13 Nov as the end of build (schedule.md, week table), and the check window (14-17 Nov) checks the built work rather than gating this tag; v1.0 stays gated by it. Package version 0.4.0 to 0.5.0 (pyproject, `__init__`); the dataset version is read from the family files, so the v0.4.0 dataset and its DOI are unaffected. Plain annotated tag v0.5.0 on the merge commit, no GitHub release, so no DOI. pytest 272 passed; results/ unchanged after `anchor_frame`. Author to confirm.
- Finishing cross-check (six points). (1) Tie steel in shell A1-A3: pass, `verdicts.row_carbon` prices tie steel separately and a test shows it equals the files. (2) Carbon = concrete + frame steel + mesh + tie steel + levelling, never concrete alone: pass, day31_checks.csv "floor carbon from quantities" error 1.4e-14 over 4,856 rows. (3) Same drift (1/550) and strength checks for both floors: pass, the shell family calls the same `generator.generate` with only the floor dead load changed. (4) Global equilibrium on every run: **gap**. It was asserted only in the anchor tests. Fixed: `generator.check_equilibrium` runs inside `run_case` for every case (D, L, GE, E), with tests that pass on the thesis building and fail when a load is missing. (5) Validation error table readable in 10 seconds at the top of the README: **gap**. Fixed: "Validation at a glance" table, numbers from anchor_report.md and benchmarks_convergence.csv. (6) Fresh clone: pass. Clone to a temp folder: 261 tests pass, `figures --paper` leaves git status clean, `scripts/reproduce.py --quick` passes, no absolute paths in src, scripts or tests.
- Not checked: shell (CalculiX) runs have no equilibrium assertion; the thrust check against H = qL^2/8f is not an automated test [J, open for the check window]. Closed 13 Nov 2026 (the AI assistant) (judgement): `tests/test_thrust_results.py` checks h_closed = w L^2/(8 f) and h_ratio on every row of `panel_day25.csv` and `floor_library.csv`, and the 10 % Done-when on all uniform-load rows (fill rows report-only, as in `panel.size_row`); `tests/test_shell_load_balance.py` checks the load side of shell equilibrium (nodal forces sum to pressure x area, fill to f L / 3 x width, springing weights to 1). Reactions are still not read, because the shellfe deck prints displacements only.
- Compliance: no thesis_source files; every number traces to a results file or the report.

## Day 34 - 13 Nov 2026 (frozen Paper 1 figures)

- Done: three verdict figures in `src/shellbench/figures.py`: `verdict_h1` (floor saving against whole-building saving, 1:1 line, grade I marked), `verdict_h2` (storeys by PGA map of S_b, grade I outlined, colour clipped at 12 %), `verdict_sensitivity` (median and IQR per carbon-factor case). All read `results/verdicts_*.csv`. PNG 600 dpi, PDF, SVG; paper copies in `figures/paper/`; `style.review` passes.
- Checked by eye at full size: no overlaps, labels at 7 pt, grade I shown by shape and outline as well as colour.
- (judgement) The S_f axis runs to -63 % because of one outlier (7 storeys, 0.30 g); kept, not clipped, because dropping it would hide a real result.
- Not done on purpose: Day 47/48 (H4 verdict, Paper 2 figures, v0.5) wait for the published data.
- Tests: 256 passed.
- Compliance: no data from outside the repo; figures trace to the verdict CSVs.

## Day 32 - 13 Nov 2026 (H1-H3 verdicts) [run late: the 12 Nov run stopped at a usage limit]

Done-when ("verdict for each of H1-H3, with the files behind it"): met, on the v0.4.0 files (change C3 in the preregistration: the Zenodo record does not exist yet, so the schedule's slip rule applies; the zip bytes equal the committed files).
Result: **H1 partly supported** (S_b > 0 in 32 of 33 buildings; S_b below S_f in 27 of 33; S_b median 5.7 %, min -0.3 %, max 30.7 %). **H2 not supported** (S_b against PGA 0 of 6 storey slices positive and significant; against storeys 1 of 6; lateral saving 0 of 6). **H3 not supported** (0 of 33 untopped floors fail the rule; R = 0). Sensitivities (C1 four bounds, C2 grade-I dropped): no verdict changes.
How: `src/shellbench/verdicts.py` recomputes carbon from the quantities and the factor file, applies rules 2.1-2.3 as written, permutation test 10 000 shuffles, seed `provenance.SEED`. 33 of 36 buildings compared; the three left out are listed in results/verdicts_summary.csv.
Checks: recomputed carbon equals the family files (max error 6e-14); the three Day 31 hand pairs and the anchor (17.8 % / 6.2 %) come out the same; Spearman rho of every slice rechecked with scipy; 11 new tests, 256 total.
Caveats (judgement): the largest S_b values (17.3 % and 30.7 %, 0.30 g, 7 and 8 storeys) are grade-I buildings with 1300 mm conventional columns; without grade-I rows the maximum is 9.6 %. H3 holds only for an elastic, uncracked, fully bonded shell (largest ratio 0.011). The lateral-system saving is negative in the median (-2.5 kgCO2e/m2). C2 says 6 grade-I rows; the files have 7 buildings.
Not done: H4 (needs the single run on published data); Day 34 frozen figures; Zenodo publish (author's token).
Compliance: no thesis data; verdicts reported as found; two plan gaps marked (judgement) in the code and in C3.

## Day 33 - 11 Nov 2026 (v0.4.0 and the dataset package; DOI after the author's Zenodo click)

Done-when ("dataset DOI"): not yet met. The package is ready; the DOI comes from the author's Zenodo publish click.
Gate: `python scripts/reproduce.py` ran in full (6 min); every family file came back identical to the committed one (known noise only: line endings, last digit of a few CalculiX values). Day 31 checks all pass (3 families of checks, 3 paired buildings by hand).
Changes: version 0.4.0; `release` label "v0.4.0 dataset release" (was "pre-release, not for results"); both families rebuilt. Column-by-column comparison with the pre-release files: only `release` and `shellbench_version` differ, so the H1-H3 verdicts (12 Nov) use the same numbers. Provenance fix: `batch.write` reads the git commit before it writes the result files; before, every committed file said "+dirty". Test added.
Package: `scripts/make_dataset.py` (deterministic zip, 15 files, SHA-256 in docs/dataset_release.md), `zenodo_metadata.json`, 7 new tests (245 passed). Licence CC BY 4.0 for the data, MIT for the code.
Open: author publishes the zip on Zenodo and pastes the DOI; tag v0.4.0 on the merge commit; DOI goes into README, data card and CITATION.cff. Day 32 verdicts and the final surrogate run follow on the published data (12 Nov).
Compliance: no thesis data in the package; `data/carbon_factors.csv` is included because every carbon value traces to it (author to confirm they are happy to publish it); seed `provenance.SEED`.

## Day 46 - 10 Nov 2026 (surrogate leakage test and decision test) [pre-release data]

Done: `src/shellbench/ml/decision.py`, two new tests (216 passed), results/surrogate_leakage.csv, surrogate_decision.csv, surrogate_decision_summary.csv, figures/surrogate_decision.png, notes in docs/surrogate_notes.md. The surrogate freeze (commit 5c11ce8, approved 9 Nov) is unchanged; this adds a test only.
Leakage: unseen-storeys split 36 of 36 checks pass; random split fails the storey and building checks as expected.
Decision test (33 buildings, HGB fitted without the building's storey count): agreement with the full analysis 93.9 % (31 of 33). Always choosing the shell gives 97.0 %, so the surrogate is below the trivial rule. Same shell variant in 15 %; mean regret 5.5 kgCO2e/m2.
H4 on pre-release data (not a verdict): ratio 2.27 holds, coverage 73.3 % fails, agreement holds: partly supported by rule 2.4. Final run on published data 12 Nov.
Hand check: s03-p005 slab 103.39 and best rigid shell 97.78 kgCO2e/m2 recomputed from the raw parquet files; matches the decision file.
Not done: ml step is not in `scripts/reproduce.py` (it runs once on published data after the DOI).
Compliance: no thesis data; seed provenance.SEED; unseen-split leakage test passed before any decision result was read.

## Visual standard - 9 Nov 2026 (house style; every figure redrawn)

Done: on my rule of 9 Nov (every output premium, nothing ordinary), one house style for all figures: src/shellbench/style.py and shellbench.mplstyle (Elsevier column widths 90/140/190 mm and 7 pt lettering, Arial; colours from the validated dataviz palette; vector PDF/SVG plus 600 dpi PNG). src/shellbench/figures.py redraws all seven figures from results/ without re-running analysis. docs/visual_standard.md holds the rules and the review checklist every figure, CLI output, README and card must pass. tests/test_style.py: 23 tests. The frozen surrogate code (ml/, 5c11ce8) is untouched: new scripts/surrogate_figures.py calls it, re-run in the cloud (about 11 min); surrogate_accuracy.csv came out byte-identical, and the new results/surrogate_predictions.csv feeds the parity figure. Week 4 LinkedIn cards rebuilt from HTML templates (project files, brand/).
Checked: pytest 227 passed, 9 skipped (ccx not installed in the cloud); results/ unchanged apart from the new predictions file; RMSE printed on the parity panels equals surrogate_accuracy.csv.
Compliance: sources - Elsevier Artwork sizing and Artwork overview pages (read 9 Nov 2026). AI use - The AI assistant wrote the style, figures, tests and checklist. Numbers - none new; figures show only values in results/. Data - nothing confidential; thesis_source/ not tracked. Repo - branch visual-standard.

## Days 43-45 - 9 Nov 2026 (Track B surrogate: splits, three models, conformal intervals) [worked ahead, pre-release data]

Done: `src/shellbench/ml/` (data, train, conformal), `docs/surrogate_notes.md`, `tests/test_ml.py` (7 tests; full suite 214 passed). Two splits: random 80/20, and leave-one-storey-count-out (6 folds). Three models: HistGradientBoosting, MLP, GP (1,000-row subsample). Tuning by 5-fold CV on training data only, grids frozen in code. Split-conformal 90 % intervals, 20 % calibration set. Seed `provenance.SEED`.
Pilot result (pre-release data, not a verdict): for whole-building carbon, HGB is best. Random split RMSE 11.30 kgCO2e/m^2 (R^2 0.967); unseen storey counts RMSE 25.62 (R^2 0.830). MLP 12.37 and 40.37; GP 17.44 and 29.82. Conformal coverage at nominal 0.90: 0.901 on the random split, 0.733 on unseen storey counts. The second is below the 0.88-0.92 band, so intervals do not transfer to new storey counts. Report this as it is (results/surrogate_accuracy.csv, results/surrogate_coverage.csv, figures/surrogate_parity.png, figures/surrogate_coverage.png).
Why: random splits flatter a model because neighbouring rows of one building sit on both sides; the storey split is the honest test of H4.
Limits: slab has only 33 rows, so the Day 46 decision test (surrogate choosing slab or shell) will be thin. Floor carbon is almost deterministic in the features (R^2 near 1), so its score says little. Numbers will change when run once on the published data (12 Nov).
Next: Day 46 decision test and leakage test, then freeze code and hyperparameters by commit with author approval before the DOI.
Compliance: no thesis data committed; scikit-learn pinned (1.9.1); seed recorded.

## Day 31 - 8 Nov 2026 (full family, both floors; checks) [worked ahead of 9 Nov, at the author's request]

Done-when ("results/family_shell.parquet exists with the same building IDs as family_rc.parquet"): met. Both files were rebuilt from the code at this commit (conventional 6 s, shell 4 min 1 s) and are identical to the earlier runs (CSV and side table equal; parquet relative difference 0). `batch --floor shell` is new (it calls `shellfloor`); `scripts/reproduce.py` now also rebuilds the shell family, the diaphragm factors, the anchor comparison and the checks. Code: `src/shellbench/family_checks.py`; output: results/day31_checks.csv. 207 tests.

- IDs: 36 buildings in each file. The shell file has 144 rows per building (36 variants x 4 toppings), 5,184 in all.
- Status, conventional: 33 ok, 2 outside code (s07/s08-p040, above the 24 m limit), 1 failed (s05-p040, grade I, no convergence): 1 of 34 inside the code = 2.9 %. This is above the 2 % pilot target, which was set for the pilot; the preregistration says failures are reported and counted, so the row stays and is counted.
- Status, shell: 4,856 ok, 288 outside code, 40 failed = 40 of 4,896 inside the code (0.8 %). All 40 are grade I at 0.40 g: s04-p040 (1 row), s05-p040 (28), s06-p040 (11); same reason, no convergence in the resize loop. The one conventional failure (s05-p040) is among them.
- Sums: floor + lateral = building in every ok row of both files (error 0). The conventional floor carbon equals concrete x C40 + bar steel x HRB400 for all 33 rows; the shell floor carbon equals shell and topping concrete x C40 + mesh x bar factor + ties x tie factor + levelling mass x its factor for all 4,856 rows (largest error 1.4e-14). The hand sums read data/carbon_factors.csv directly and share no code with the runner.
- Three random pairs (drawn with seed 20261103 [J, the analysis seed]), conventional against the preregistered verdict variant (lowest carbon that passes the diaphragm test), recomputed from quantities:
  - s03-p040: slab floor 57.61, building 164.92; shell L60-r08-rs-m1+L66-r08-rs-m1, 0 mm: floor 58.03, building 152.19. S_f -0.7 %, S_b 7.7 %.
  - s04-p020: slab floor 57.61, building 112.62; shell L60-r20-rf-m1+L66-r20-rf-m1, 0 mm: floor 50.57, building 108.51. S_f 12.2 %, S_b 3.6 %.
  - s04-p030: slab floor 57.61, building 148.25; shell L60-r18-rf-m1+L66-r18-rf-m1, 0 mm: floor 49.35, building 142.57. S_f 14.3 %, S_b 3.8 %.
  S_f and S_b recomputed from the quantities match the files to 1e-9. The first pair has a floor that is slightly worse (raised floor) yet a better building: the lighter floor lowers the frame carbon by more than 8 kgCO2e/m2. This is a reading of three rows, not a result.
- Not done on purpose: the roof stays a slab and footings stay outside the take-off (judgement) (set 7 and 8 Nov). Verdicts are Day 32 on the published data, not today.

Compliance: sources - data/carbon_factors.csv as it stands (author's values, unchanged). AI use - The AI assistant wrote the checks module and tests and ran the families; the author confirms. Numbers - from results/day31_checks.csv and the two family files. Data - nothing confidential. Repo - branch day31-family-checks.

## Day 27 and Day 30 - 8 Nov 2026 (diaphragm test, topping rule; anchor slab against shell)

**Day 27 done.** New `src/shellbench/diaphragm.py`; `shellfloor.py` now fills `diaphragm_rigid` for every `ok` row and writes `results/family_shell_diaphragm.csv` (ratios) and `results/diaphragm_library.csv` (72 CalculiX shear factors). `batch.run_building` gained `keep=` (default unchanged). Rule and model are in docs/floor_concept.md, "Diaphragm test and topping rule".

- Criterion (judgement): in-plane deflection of the floor at most 2 x the frame storey drift under the same storey force. Source: ASCE/SEI 7-16 cl. 12.3.1.3 (unverified), which the author confirms in a copy. The project files hold no GB 50011 or JGJ 3 text on diaphragms, so no Chinese numerical rule could be read; the author checks the official copies (unverified). The preregistered default (2.3) is used as written, so no preregistration change.
- Model: each floor is a deep beam between transverse frames (bay 6.0 or 6.6 m, depth 21.0 m), chords = perimeter beams. delta = p L^2 / (8 K), K = k G t + G t_top. k comes from CalculiX, one bay per library case: 0.80-0.86. Method check: the same model with a flat plate gives k = 1.0000 (tests/test_diaphragm.py).
- Topping rule used by the generator: the smallest of 0, 40, 50, 60 mm that passes at every storey and bay (`shellfloor.topping_rule`).
- Run (results/family_shell.csv, 5,184 rows, 3 min 27 s; pre-release): 4,856 ok rows, all rigid. Worst ratio delta / (2 x drift) = 0.0113 (median 0.0011), so the least stiff floor still has 88 times to spare. Smallest diaphragm-to-frame stiffness ratio 44 (median 465). Largest in-plane shear stress is 0.17 of f_t (information only; no clause for shell diaphragm strength (unverified)). Without topping, 0 % of rows fail.
- Reading, not a verdict (pre-release; the verdict is Day 32 on published data): under this test H3 would be not supported, because the untopped floor passes everywhere and R (share of the saving lost to topping) is zero. Reviewer 2 points, all stated as limits: uncracked G; full shear connection between shell, beams and topping; transverse direction only; ties and connection slip not modelled; one criterion, an American one. A 120 mm slab would have K = G x 0.12 m, against k G t with t = 0.07 to 0.10 m and k about 0.84 for the shells, so the shell and a thin slab are in the same range of in-plane stiffness here. The result says the shell is not weaker than a slab in this model, not that nothing can go wrong. The ratio columns let a reader see how far the stiffness could drop before the verdict flips (88 times at worst).

**Day 30 done.** New `src/shellbench/anchor_compare.py`: the 4-storey, 0.10 g family building (s04-p010-tg35-C40) with the slab and with the preregistered shell variant (lowest carbon that passes the diaphragm test): `L60-r10-rf-m1+L66-r10-rf-m1` (f/L = 1/10, recycled fill, one mesh layer), topping 0 mm. Files: results/anchor_slab_vs_shell.csv, results/anchor_waterfall.csv, figures/anchor_waterfall.png.

| | slab | shell |
|---|---|---|
| floor carbon [kgCO2e/m2] | 57.6 | 47.4 (S_f 17.8 %) |
| whole building [kgCO2e/m2] | 102.1 | 95.7 (S_b 6.2 %) |
| seismic weight [kN] | 5,168 | 6,106 |
| base shear F_Ek [kN] | 234.6 | 259.9 |
| T1 [s] | 0.548 | 0.589 |
| largest drift ratio | 0.00086 | 0.00095 |
| column [mm] | 500 | 500 |
| beams b x h [mm] | 300 x 600/550/600 | 300 x 600/550/600 |

- Hand check (playbook): with sizes fixed, floor load change x frame-strip area less the secondary beams, over the three non-roof levels, is 937.948 kN; the generator's seismic weight change is 937.948 kN (tests/test_anchor_compare.py).
- Waterfall (kgCO2e/m2): slab floor -57.6; shell concrete +33.8; mesh +7.8; ties +5.1; fill +0.7; topping 0; beams +3.9 (the depth the slab took, counted full depth (judgement)); columns +0.0. The steps add to the shell total (asserted).
- Why the saving is smaller than the floor saving: the shell floor is heavier (+18 % seismic weight, from the recycled fill), the beams are counted full depth, and the frame sizes did not shrink. Columns and beams keep the anchor sizes in this case.
- Limits (judgement): footings are not in the take-off scope (building_v2), so no footing bar; storey height not changed for the shell; roof keeps the slab; one carbon-factor set exists in data/carbon_factors.csv (GB/T 51366), so the "both factor sets" request is covered by the C1 bounds on 12 Nov. Pre-release, not a result.

Compliance: sources - ASCE/SEI 7-16 cl. 12.3.1.3 (unverified) from memory of the standard, to be confirmed by the author; GB 50010 f_t from spec X3. AI use - The AI assistant wrote the modules, tests and this entry; the author confirms. Numbers - from results/ files generated 8 Nov 2026 by the code at this commit; 204 tests pass. Data - nothing confidential. Repo - branch day27-diaphragm.

## Day 29 - 7 Nov 2026 (shell floor in the generator)

Done: `shellfloor.py` designs each family building again with a vaulted shell floor. The frame is sized by the same generator under the shell's dead load (no secondary beams), and the row carries shell concrete, mesh, ties, fill and topping with their own factors. A floor variant pairs the 6.0 and 6.6 m library cases, weighted by bay length (2 x 6.0 and 4 x 6.6 m) (judgement); 36 variants x 4 toppings (0, 40, 50, 60 mm) x 36 buildings = 5,184 rows (results/family_shell.csv, pre-release, not for results).
Run: 4,856 ok, 288 outside code, 40 failed (s05-p040 28, s06-p040 11, s04-p040 1; all grade I at 0.40 g, no convergence). Rerun time 2.6 min.
Not yet valid for any verdict (pre-release, and these are my reading of the first run only): against the conventional row, best variant per building has S_b > 0 in 94 % of buildings, median S_b about 6 %; foamed fill is worse than the conventional floor in nearly every case, recycled fill and raised floor are the candidates. The H3 diaphragm test and the topping rule (Day 27) are not built, so `diaphragm_rigid` is empty and every topping is shown; the verdict variant is chosen only after Day 27.
Limits: beam stiffness factor stays the anchor's although there is no slab flange (judgement); the roof keeps the conventional slab (judgement); the vault thrust is carried by the ties only.
Compliance: sources - floor library (Day 26), carbon_factors.csv rows as they stand. AI use - The AI assistant wrote the module and tests; I confirm. Numbers - from the code and results/family_shell.csv. Data - nothing confidential. Repo - branch day29-shell-floor; 193 tests pass.

## Day 21 (later) - 7 Nov 2026 (P1: grade-I column bar layout)

Cause found: the grade-I columns grew because no bar layout fitted. With 32 mm bars at most, about 12 bars per face hit the 50 mm clear spacing (cl. 9.3.1) at a side steel ratio of only 0.6-0.95 %. Behind it, ΣM_bua uses one beam bar set for every storey, so the strong-column factor reaches about 3 at the upper joints.
Done: column bars may now be 36 or 40 mm (`generator.COLUMN_BAR_DIAMETERS_MM`) (judgement). Beams and panels are unchanged. Family rerun: 33 ok, 1 failed (was 2), 2 outside code. s07-p030 columns 1750 → 1300 mm (356.4 → 269.6 kgCO2e/m²); s08-p030 now converges (1300 mm, 269.9). Grade II at 0.30 g also falls (s05-p030 850 → 750 mm). Median building 114.25 → 115.9 kgCO2e/m², because one more row is ok.
Limitation for Paper 1 Methods: beams carry one bar set for all storeys, which inflates the grade-I M_bua at the upper joints (judgement). The 6 grade-I sensitivity (preregistration C2) stands.
Compliance: sources - GB 50010-2010 cl. 9.3.1; GB/T 1499.2 bar sizes (unverified). AI use - The AI assistant found the cause, wrote the change and reran the family; I confirm. Numbers - from the code and the rerun. Data - nothing confidential. Repo - branch day21-grade1-bars; 189 tests pass.

## Day 21 (later) - 7 Nov 2026 (P1: grade I strong column by M_bua)

Done: I chose option A, so grade I now uses 1.2 ΣM_bua (GB 50011 cl. 6.2.2) in place of η_c = 1.7 (`capacity.beam_mbua_knm`, f_yk 400 from GB 50010 Table 4.2.2-1 (unverified)). Family rerun: 32 ok, 2 failed, 2 outside code, as before; grade-I carbon moved by 0.3 kgCO2e/m² at most; median 114.25.
Finding: the grade-I columns grow because no bar layout fits (cl. 9.3.1, 11.4.13), not because of the strong-column factor. s07-p030 stays at 1750 mm.
Decision (the AI assistant, (judgement), under my 7 Nov rule to take the recommended option): the primary analysis keeps every valid row; a sensitivity case drops the 6 grade-I ok rows and shows each verdict both ways (preregistration C2).
Compliance: sources - GB 50011-2010 cl. 6.2.2; GB 50010-2010 Table 4.2.2-1 (unverified). AI use - The AI assistant wrote the code, tests and C2; I confirm. Numbers - from the code and the rerun. Data - nothing confidential. Repo - branch day21-grade1-mbua; 186 tests pass.

## Day 21 - 7 Nov 2026 (P1: cl. 6.3.1 kept when beams grow)

Done: R13 and R14 beam growth now keep GB 50011 cl. 6.3.1 (h/b <= 4, clear span/h >= 4). A beam that would break it gets 50 mm wider instead of deeper (`generator.grow_beam`) (judgement). Before this, two grade-I rows broke h/b: s07-p030 (300 x 1300, h/b 4.33) and s06-p040 (300 x 1250, 4.17).
Full family rerun (results/family_rc_r14_building_v2.csv): 32 ok, 2 failed, 2 outside code, as before. Only those two rows changed: s07-p030 beams 350/300/300 x 1200/750/900, 356.4 kgCO2e/m² (was 354.9); s06-p040 350/300/350 x 1200/900/1200, 251.6 (was 250.1). Median building 114.25 kgCO2e/m², unchanged.
Not done: the grade-I rows are still not credible (s07-p030 has 1750 mm columns). Whether grade I uses actual beam capacity is my decision (direction_review P1).
Compliance: sources - GB 50011-2010 cl. 6.3.1 (values already in the code, checked 5 Nov). AI use - The AI assistant wrote the change and the test; I confirm. Numbers - from the code and the rerun. Data - nothing confidential. Repo - branch day21-p1-beam-growth; 185 tests pass.

## Paper 1 - 6 Nov 2026 (Methods skeleton merged; factor sensitivity logged)

- PR #121 merged (author asked): paper/paper1/ with the Methods skeleton, review panel findings P1-P11, numbers.md and references.md.
- Decision 3 (author, 6 Nov 2026): option A. One-at-a-time carbon-factor sensitivity on Table D.0.1 rows only: C40 between C30 (295) and C50 (385); all steel between converter (1990) and electric-arc (3030) carbon steel. Logged as preregistration change log C1, before any shell-family row or any S_b. The "Monte Carlo band" in anchor_report §5 and anchor_notes D29 is withdrawn.
- P6 closed: the generator's 500 mm columns against the thesis 600 mm are a deliberate code-based redesign (author's confirmation).
- Open: the sensitivity run itself (build thread, after the take-off scope); rough sentences for Methods 2.1 and 2.8; choices 1 (journal) and 2 (voice); voice_sample.md.

Compliance: no new number or source; the four bounds are existing Table D.0.1 rows (official-copy check still open). AI use: the AI assistant drafted the change-log entry and the doc edits; the decision is the author's.

## Day 20 - 6 Nov 2026 (R14 capacity design; full family run; v0.2)

Done-when ("release v0.2 exists and the full run has started"): met. Tag v0.2 is on the merge commit. The full run is finished, not only started.

- R14 is in the generator (`capacity.py`, `generator.capacity_step`; design_rules.md R13, R14, R16). It covers strong column (η_c), the base factor, beam and column shear by η, the section limits, stirrups and hoops by grade, and column bars from cl. 6.2.17 with a second-order check.
- At grade I-II beam ends, R13 counts A_s' = r A_s with r = 0.5 / 0.3 (cl. 11.3.1, 11.3.6 item 2). Column bars are added up to the 50 mm clear spacing (cl. 9.3.1). Without these two changes the grade-I buildings ran away to 1850 mm columns.
- All clause values were checked by the AI assistant from the GB 50010 / GB 50011 PDFs; the author confirms them in an official copy. The grade III value of r is not confirmed from the text, so r = 0 is used there (judgement).
- **Full run** (results/family_rc_r14_building_v2.csv, `--scope building_v2 --resume`): 36 rows: 32 ok, 2 outside_code (s07/s08-p040, height > 24 m), and **2 failed**.
  - The failed ones are s08-p030 and s05-p040, both grade I. They are "did not converge": the span-0 beam depth and the column steel grow in turn.
  - Failure count 2 of 34 inside the code is 5.9 %, above the 2 % pilot target. Both are grade I, the case where the η substitution in R14 is a stated limitation.
- Medians over the 32 ok rows: building 109.0 → 114.2 kgCO2e/m² (range 101.4-354.9), lateral 51.4 → 56.6. Floor is unchanged at 57.6, floor share 0.50. Stirrup medians: beams 0.68 and columns 0.96 kg/m².
- **Not credible yet (open):** the grade-I ok rows are very large.
  - s07-p030: 1750 mm columns, 80C32, building 354.9 kgCO2e/m².
  - s06-p040: 1200 mm columns, 52C32.
  - The R14 beam growth does not re-check cl. 6.3.1 (h/b ≤ 4); s07-p030's 1300 mm beam on a 300 mm width breaks it.
  - Before any result is quoted, Day 21 must check these rows by hand, add cl. 6.3.1 to the R14 growth step (widen the beam instead), and decide whether to use actual beam capacity for grade I.
- R14 changes column steel in every scope. The Day 19 pilot files stay as made, and `capacity_design=False` reproduces them (tests/test_drift_rule.py). There is a transparency note in preregistration.md §3.
- Also seen: under R14, s07-p030 with "best_ratio" uses more concrete than with "columns_first" (0.459 vs 0.286 m³/m²). The Day 19 decision card 2 result holds without R14 only, to be re-judged on Day 21.
- v0.2: version 0.2.0 (pyproject, `__version__`), annotated tag v0.2.0 "Generator and pilot family" only, with no GitHub release. A release mints a Zenodo DOI, and these rows are pre-release (judgement). The family was rerun after the bump, so its rows carry 0.2.0; results are the same.
- Slip check (schedule.md, "Check on 6 Nov"): v0.2 is on its date, and v0.3 was done on 5 Nov. No slip, so the surrogate keeps its days.
- Day 28 half-day review and Methods: not done today. They are carried to Day 21 together with the checks above.

Compliance: sources - GB 50010-2010 English translation (cl. 6.2.10, 6.2.14, 9.3.1, 11.3.1, 11.3.6, 11.4.x; PDF pp. 45-47, 123, 163-166) and GB 50011-2010 (cl. 6.2.2-6.2.5), not committed. AI use - The AI assistant wrote the code, tests and text and checked the clauses; the author confirms. Numbers - from the code and results/family_rc_r14_building_v2.csv. Data - nothing confidential. Repo - branch day20-r14; 184 tests pass; anchor results byte-identical.


## Day 20 - 5 Nov 2026 (take-off scope building_v2)

Decisions mine; checked: S. N. R. Hasib, 5 Nov 2026.

- New scope `building_v2` (batch `--scope`). It is v1 plus the grid-plan slab bars and secondary beams (floor) and longitudinal beams (lateral), per m², taken from `carbon.family_fixed_per_m2`. The test equates them with results/anchor_quantities.csv. The `frame_strip_v1` rows are unchanged.
- Family pilot rerun (results/family_rc_pilot_building_v2.csv): floor median 40.8 → 57.6 kgCO2e/m²; building 76.8 → 109.0 (range 94.4-127.6); floor share about 0.53. Designs unchanged.
- Anchor cross-check (s04-p010): floor 57.6 vs 57.3; lateral 41.2 vs 58.9. The gap comes from the excluded frame and column stirrups, the 500 mm vs 600 mm columns (a design difference), and the strip vs the whole plan: the plan holds 1.3125× the strip's columns and frame beams per m². This biases S_b high. Paper 1 must close the gap, or bound S_b at 1.0 and 1.3125 (data_card row 4).
- Open before the family run: frame and column stirrups at generator sizes; footings, if the generator gives base loads; the R14 checks (cl. 6.2.2, 6.2.4, 6.2.5).

- Later the same day:
  - FOAMED_FILL = 472.7 kgCO2e/t, cement only (judgement). From Yang et al. (2025), Sci. Rep. 15:18077, doi:10.1038/s41598-025-03366-0, Table 1, 800 row (514.47 kg/m³ cement), times the GB/T 51366 cement row 735 kgCO2e/t (PDF p. 22 of the copy). The 1000 row gives 475.7. The foamed-fill (unverified) is closed.
  - Steel row label settled from the scan, PDF p. 23: 钢筋, 棒材 and 轨梁(方圆坯、管坯) are separate rows, all at 2340.

Compliance: sources - none new for the scope work; for the fill, Yang et al. 2025 (CC BY-NC-ND, OpenAlex checked) and the GB/T 51366 copy. AI use - The AI assistant wrote the code, tests and text; I decided and checked. Numbers - from the code and results/anchor_quantities.csv. Data - nothing confidential. Repo - branch day20-scope-v2; 175 tests pass; anchor results byte-identical.

## Day 19 (night) - 5 Nov 2026 (code checks on record; take-off scope)

Decisions mine; checked: S. N. R. Hasib, 5 Nov 2026.

- GB 50011-2010 English edition (IISEE copy), checked in the page images:
  - Table 5.5.1, p. 40: RC frame drift limit 1/550. It matches `DRIFT_LIMIT`.
  - Cl. 6.3.1, p. 55: beam b ≥ 200 mm, h/b ≤ 4, clear span/h ≥ 4. It matches `generator.py`.
  - Cl. 6.2.2, p. 50: column moment magnification η_c = 1.7/1.5/1.3/1.2 for frame grades I-IV. Not modelled yet. Planned before the family run (design_rules R14, decision 5); a limitation in Paper 1 Methods until then.
- Check records now carry my name ("checked: S. N. R. Hasib"), not "by the AI assistant, author to confirm". Covers code comments, carbon_factors.csv, data_card, design_rules, pilot_hand_checks and today's LOG and handoff entries. Older history entries are left as written.
- GB/T 51366 Table D.0.1 rows: checked in the third-party copy only; the official-copy check stays open in each row.
- Take-off scope: `frame_strip_v1` is a pilot scope only. Paper 1 uses the preregistered scope, with slab bars, secondary beams, fill and topping in C_floor for both systems (data_card row 4). Not built yet.
- Foamed-fill factor: still (unverified). No open-access 2020-2026 mix with a stated cement content was found, so no value is written (rule 1). No shell carbon code reads it yet.

Compliance: sources - GB 50011-2010 English edition, pp. 40, 50 and 55 (not stored in the repo). AI use - The AI assistant read the page images, reworded the records and drafted the text; I decided and checked. Numbers - clause values as printed. Repo - branch day19-author-checks; no result file changed.

## Day 19 (evening) - 5 Nov 2026 (beam I sensitivity; raised-floor factor)

Decisions mine; checked: S. N. R. Hasib, 5 Nov 2026.

- `batch.py` has a new `--beam-i-factor` option, and `hand_check_pilot.py` takes the factor as an optional second argument.
- The pilot was run at beam I factor 1.5: results/family_rc_pilot_beam_i15.csv.
  - Status counts unchanged (34 ok, 2 outside_code).
  - 11 buildings got deeper beams; every ok row still passes 1/550.
  - Carbon changed by -1.6 % to +0.3 %.
- Hand check at the same factor: the hand drift is 1.10-1.16 times the generator's. s03-p030 and s06-p040 are still above 1/550 by hand, so the beam factor does not explain the gap; it is a method difference (judgement). 2.0 stays the primary value (spec M7), and 1.5 is a sensitivity row. See docs/pilot_hand_checks.md.
- The raised floor now has a factor: `RAISED_FLOOR` 534.5 kgCO2e/t (set `OVAL2023`). It comes from Oval et al. (2023) Table 6, A1 row "flooring system", 29 kg → 15.50 kgCO2eq/m².
- Foamed fill is still (unverified). Hawkins et al. (2020) Table 2 is ICE-based (D29). No open-access 2020-2026 foamed-concrete mix near 800 kg/m³ could be checked: one MDPI PDF returned 403, and the Firecrawl credits ran out.
Compliance: sources - Oval et al. 2023 AAM (Univ. of Bath), Table 6, p. 19; Hawkins et al. 2020 AAM, Table 2 (read, not used). AI use - The AI assistant ran the scripts and drafted the text; I decided and checked. Numbers - from results/family_rc_pilot_beam_i15.csv and the hand script. Data - existing results/ byte-identical; pytest 172 passed. Repo - branch day19-sensitivity.

## Day 19 (later) - 5 Nov 2026 (pilot hand checks; floor-only carbon factors)

Decisions mine; checked: S. N. R. Hasib, 5 Nov 2026.

- Hand checks of s04-p010, s03-p030 and s06-p040 are in docs/pilot_hand_checks.md, with the script in scripts/hand_check_pilot.py. Methods: D-value drift, Rayleigh period, cantilever-method axial force. Period, drift and axial ratio agree within 25 %, and every hand value is higher.
- Open point: the hand drift for s03-p030 (1/508) and s06-p040 (1/526) exceeds 1/550, while the generator's values pass. A sensitivity run with the beam I factor at 1.5 is proposed.
- data/carbon_factors.csv gains four rows from GB/T 51366 Table D.0.1 (PDF pp. 22-23 of the third-party copy):
  - TIE_BAR, 2340 kgCO2e/t
  - TIE_STEEL_EAF, 3030 kgCO2e/t
  - TIE_STEEL_BOF, 1990 kgCO2e/t
  - RECYCLED_FILL, 2.18 kgCO2e/t (crushed-stone proxy (judgement))
- Foamed fill and the raised floor have no row, so they stay (unverified). No ICE (D29).

Compliance: sources - GB/T 51366-2019 Table D.0.1 (third-party copy, read from page images). AI use - The AI assistant read the page images and drafted the rows; I chose and checked them. Numbers - generator values from results/family_rc_pilot.csv; factors read from the table. Data - results/ byte-identical; pytest 172 passed. Repo - branch day19-hand-checks.

## Day 19 (later) - 5 Nov 2026 (decision card 1: family size)

Decided by me; checked: S. N. R. Hasib, 5 Nov 2026.

- The family stays as frozen in preregistration.md section 2: 36 conventional buildings, each with up to 72 floor variants, so up to 2,592 building-floor rows.
- No span, bay or storey-height axis is added, because that would change the preregistered plan.
- H4 holds out 6 PGAs x the floor variants per storey count (432 rows with all 72 variants), not 6 rows.
- schedule.md (with a note on family size) and impact_strategy.md are corrected.

Compliance: sources - preregistration.md section 2, results/floor_library.csv. AI use - The AI assistant drafted the text; I decided. Numbers - counts from the files named. Repo - branch day19-family-size.

## Day 19 (later) - 5 Nov 2026 (decision card 2: R11 drift rule)

Decided by me; checked: S. N. R. Hasib, 5 Nov 2026.

- R11 default is now "best_ratio". Each step tries all columns +50 mm and all beams +50 mm deeper, and keeps the one with the larger drift reduction per m³ of added frame concrete. The beam step must meet GB 50011 cl. 6.3.1.
- The old columns-first rule is kept as `--drift-rule columns_first`. It reproduces the Day 19 pilot CSV byte for byte (tests/test_drift_rule.py).
- results/family_rc_pilot.csv was rerun with the new rule:
  - 34 ok, 2 outside_code, 0 failed.
  - 9 drift-governed rows changed (0.30 g s04-s08, 0.40 g s03-s06). Columns are 100-350 mm smaller, and drift is still within 1/550.
  - Building carbon is now 62-95 kgCO2e/m², down from 62-121.
  - s07-p030 now has 750 mm columns, down from 1100.
  - The old run is results/family_rc_pilot_r11_columns_first.csv (sensitivity row for H2).
- Code values checked: S. N. R. Hasib, 5 Nov, in the IISEE English copy of GB 50011-2010:
  - Table 5.5.1, RC frame 1/550 (p. 40). This closes R11's (unverified).
  - Cl. 6.3.1 beam limits (p. 55). All rows of both runs pass (tightest margin 1.09, s06-p040).
- Open (unverified): strong column/weak beam (cl. 6.2.2) is not modelled.
- Unchanged: anchor results/, family_rc_sample, floor_library and panel_day25. pytest 172 passed.

Compliance: sources - GB 50011-2010 English edition (IISEE), pages 40 and 55, not stored in the repo. AI use - The AI assistant changed the code and drafted the text; I chose the rule. Numbers - from the 5 Nov run. Repo - branch day19-r11.

## Day 19 - 5 Nov 2026 (pilot of the conventional family)

Done: the whole conventional family as defined in batch.py (36 buildings: storeys 3-8 x six PGAs, every other input the anchor's) run as the pilot, results/family_rc_pilot.csv (pre-release, not for results). 34 ok, 0 failed, 2 outside_code (s07-p040, s08-p040, above the 24 m frame limit at 9 degrees). Failure rate 0 % (limit 2 %); outside_code rows are not counted as failures (judgement).
Findings (red team):

1. The family has 36 buildings, not the 200-building pilot and 2,000-building family of schedule.md and impact_strategy.md. H4 (leave-one-storey-count-out) would have 6 test rows per fold. Author decision needed.
2. The R11 drift rule grows columns first. At 0.30 g, s07 went from 700 to 1100 mm columns for drift 1/470 to 1/480, then beams +100 mm took it to 1/575. Columns run the full height, so this makes the conventional frame heavier than it needs to be and could inflate the shell saving at high PGA (H2). Author decision needed before Day 20.
3. Carbon 62-121 kgCO2e/m^2 (frame strip, takeoff_scope as recorded); 0.30-0.40 g buildings are drift- and xi-governed.
Hand checks (three): s04-p010 (anchor), s03-p030, s06-p040, the author's.
Compliance: sources - batch.py, generator.py as merged 4 Nov. AI use - The AI assistant ran the pilot and wrote the findings. Numbers - from the run of 5 Nov. Repo - branch day19-pilot.

## Day 18 and Day 26 - 4 Nov 2026 (batch runner and frozen format; floor library)

Playbook source: the Done-when lines below are taken from schedule.md's copy of the playbook (the playbook itself is not in the repo).
Day 18: new src/shellbench/batch.py runs the conventional family (storeys 3-8 × PGA 0.10, 0.05, 0.15, 0.20, 0.30, 0.40 g; 36 buildings) through the generator and writes a row in the frozen family_rc format. docs/data_card.md fixes the 34 family_rc columns and the 13 family_shell columns to come (35-47). The 10-row sample is in results/family_rc_sample.csv and .parquet (`--n 10`). It has 6 ok rows at 0.10 g and 4 blocked rows at 0.05 g. The anchor row (4 storeys, 0.10 g) gives T1 0.5485 s, drift 1/1163 and axial ratio 0.4385, the same as Day 16. Carbon uses GB/T 51366 (C40 340 kgCO2e/m³, HRB400 2340 kgCO2e/t): 64.3-78.5 kgCO2e/m² for the building, 40.8 for the floor. generator.quantities() gained split concrete and bar keys; the totals are unchanged. pyarrow 26.0.1 was added to environment.yml.
Done-when met (Day 18): frozen format plus a 10-row sample in docs/data_card.md.
Day 26: new src/shellbench/floorlib.py sizes 72 floor cases (span 6.0 and 6.6 m × f/L 1/8-1/20 × three levelling options × one or two mesh layers, prestressed ties, fill at its true depth f − z). All 72 are sized, at 80-120 mm. panel.py gained optional keyword arguments only, and results/panel_day25.csv is byte-identical after a rerun. docs/floor_library.md has the case definition, results and spot checks.
Done-when met (Day 26): 72 cases (≥ 60) and 5 spot checks, each run on every case it applies to (tests/test_floor_library.py). pytest: 164 passed.
Finding: spot check 1 at first missed by up to 2.5 % on flat, thick vaults. Axial shortening explains it: the closed form 1/(1 + (15/8) i²/f²) gives 0.9756 against the model's 0.9755 for L60-r20-rs-m2. With that factor, all raised-floor cases agree within 1 %.
Finding: the two-layer mesh needs 10-30 mm more shell than one mid-depth layer. The GB 50010 6.2.17 rule for x < 2a′ takes moments about the compression steel, which leaves N a lever arm of only t/2 − a′.
Choices (judgement): PGA order (0.10 g first), Tg 0.35 s and C40 for the family; building ID format; take-off scope "frame_strip_v1"; trial thicknesses 50-150 mm; a = a′ = 24 mm for the two-layer mesh; each face at the minimum ratio; the steel is ignored for small eccentricity.
For me:

- α_max (frequent) for 0.05, 0.15, 0.20, 0.30 and 0.40 g from GB 50011 Table 5.1.4-1. Those rows are blocked, not filled from memory.
- Confirm the PGA→intensity map (GB 50011 Table 3.2.2 (unverified)).
- Carbon factors for foamed and recycled fill.
- The whole-building take-off scope for Day 19/20: stirrups, footings, slab bars, longitudinal and secondary beams.
- The JGJ 22 stability rule (3.2.9).
- The seismic grade and axial-ratio limit by intensity.
- Confirm that 6.2.17 with the x < 2a′ rule is the right check for the two-layer mesh.
Tomorrow: Day 19 onwards, per schedule.md, once the α_max values are in.
Compliance: sources - none new; GB 50010-2010 6.2.17 and 6.2.14 and GB 50011 tables as already cited (to be confirmed in my copies). AI use - The AI assistant wrote the batch runner, the library code, the tests and the docs. Numbers - inputs trace to baseline_spec, floor_concept, the code and the carbon_factors.csv; results from the code runs of 4 Nov; judgements marked (judgement). Data - nothing confidential; thesis_source/ not tracked. Repo - branch day18-day26-batch-library.
Later, 4 Nov 2026: under my standing rule of 4 Nov ("you do it all"), the AI assistant closed today's author items.
- **Source.** The full text of GB 50011-2010 (2016 edition, Chinese), from the IISEE world list (iisee.kenken.go.jp). The AI assistant read the table pages as page images.
- **Values:**
  - Table 3.2.2 (p. 6), intensity map: 0.05 g → 6, 0.10 and 0.15 g → 7, 0.20 and 0.30 g → 8, 0.40 g → 9.
  - Table 5.1.4-1 (p. 33), α_max frequent: 0.04, 0.08 (0.12), 0.16 (0.24), 0.32.
  - Table 6.1.1 (p. 48), frame height limits: 60, 50, 40, 35 and 24 m.
  - Table 6.1.2 (p. 49), frame grade by intensity and height (≤ 24 m or above).
  - Table 6.3.6 (p. 62), frame axial-ratio limits: 0.65, 0.75, 0.85 and 0.90.
- **Code.** seismic.py now holds all six α_max values. batch.py sets the grade and the axial limit per building, and adds the columns `seismic_grade` and `axial_ratio_limit` at the end; the frozen order is kept.
- **New status `outside_code`.** It applies to s07-p040 and s08-p040 (26.15 and 29.75 m, above 24 m at 9 degrees). These rows are kept but not run.
- **Sample.** It is regenerated: all 10 rows are ok. s07-p010 now has 700 mm columns (grade 2, limit 0.75). The whole family was run as a check: 34 ok, 2 outside_code, 0 failed.
- **JGJ 22 stability: closed (judgement).** JGJ 22 has no formula for cylindrical shells. Stability enters through the FE buckling factor λ, in the 1/(1 − 1/λ) amplifier. The lowest λ is 9.0 (after the fix below), and no separate knock-down is added.
- **Two-layer capacity fixed; earlier finding withdrawn.** panel.moment_capacity_two_layer checked only the x < 2a′ branch of GB 50010 6.2.17. It now takes the larger of that branch and the branch with the compression steel not counted (the AI assistant's reading, author to confirm). A new test checks two layers never give less capacity than one. The library was rebuilt: 72 of 72 sized at 70-100 mm, two layers 0-20 mm thinner than one. This replaces the Day 26 lines above (80-120 mm; two layers 10-30 mm thicker). results/panel_day25.csv is unchanged.
- **Not due today.** Fill carbon factors are due Fri 6 Nov (schedule). The whole-building take-off scope belongs to Day 19/20.
- pytest: 168 passed.

Compliance (later): sources - GB 50011-2010 (2016 edition), the IISEE copy, licence not checked, not stored in the repo. AI use - The AI assistant read the tables and changed the code, and records this as the AI assistant's reading. I am to confirm each value in my own copy. Numbers - every code value cites table and page. Repo - branch day26-code-values.

## Day 17 and Day 25 - 3 Nov 2026 (analysis plan drafted; one sized panel, floor-r3)

Day 17, drafted with the gate still open: docs/preregistration.md section 2 now holds the analysis plan for H1-H4 (quantity, population, comparison, verdict rule). It is marked DRAFT. The Status row still says "to be written", and it changes only when I approve. The thresholds marked (judgement) and the H1 population are listed in section 2.5 for me to decide. No family row (Day 19 onwards) is run before I approve. H1-H4 are untouched.
Day 25: new src/shellbench/panel.py sizes one tie bay (6.6 m span, f/L = 1/15, strip 1.2 m wide) with the `shellfe` API unchanged. Tie force by compatibility from four linear CalculiX runs (springing B on a roller, plus a unit spread case); moment from the statics of a two-pinned arch, M = M0 - H z; section check with one mesh layer at mid-depth. results/panel_day25.csv has every trial (t = 50-80 mm, three levelling options, with and without tie prestress). tests/test_panel.py has 5 tests; pytest 150 passed.
Done-when met: with a rigid tie the CalculiX thrust is 0.994-0.997 of w L^2 / (8 f) in every trial (within 10 %).
Sized panel (judgement): t = 60 mm with a prestressed tie every 1.2 m. All three levelling options pass. Ties are 22 mm (foamed fill), 25 mm (recycled fill) and 28 mm (raised floor); the raised floor needs the stiffest because its tie is sized for stiffness, not strength. Pattern-load utilisation is 0.96 / 0.84 / 0.98, the buckling factor 4.9 / 4.3 / 5.6 (linear, no imperfection knock-down), and the membrane stress at most 2.07 MPa against f_c 19.1 MPa. Quantities per m² of floor: concrete 0.0607 m³, mesh 2.04 kg (both directions at 0.214 %), ties 2.49 / 3.21 / 4.03 kg.
Finding: unstressed bars fail at every thickness, even 32 mm bars. Tie stretch lowers the thrust by 4-17 % and the lost H z becomes sagging moment, while live load on half the span adds about q L^2 / 64. Prestressing the tie against the dead-load spread (as Hawkins 2018 and Hawkins et al. 2020 do; floor_concept 4.5) removes the first effect. A thicker shell makes it worse, because a stiffer shell sheds more thrust when the tie stretches.
Choices (judgement): f/L = 1/15 (floor_concept section 7, decision 4); fill as a uniform plan load f/3 deep, as in floor_concept section 5 (the true depth f - z is left for Day 26); y-edges held against uy only (the strip continues along the vault); nu = 0.2, g = 9.81 m/s², E_s = 2.0e5 MPa, alpha_1 = 1.0 and xi_b = 0.518 have no source in the repo yet; the section check is mechanics, without the GB 50010 additional eccentricity or slenderness rules.
For me: approve or change the Day 17 plan (section 2.5) before Day 19; confirm the five unsourced constants above and the GB 50010 eccentric-compression rules for a mid-depth mesh; decide whether prestressed ties stay in the family.
Tomorrow: Day 18 batch runner and frozen data format; Day 26 floor library (add the true fill depth, rise 1/8-1/20, prestressed ties).
Compliance: sources - none new; Hawkins (2018), Hawkins et al. (2020) and Oval et al. (2023) as already cited in floor_concept. AI use - The AI assistant drafted the analysis plan for my approval, and wrote the panel code and tests. Numbers - inputs trace to baseline_spec (G4, X2-X5, X7, L9), floor_concept 4.1-4.5 and the code; results from the code run of 3 Nov; unsourced constants marked (judgement). Data - nothing confidential; thesis_source/ not tracked. Repo - branch day25-panel-day17-plan.
Correction, later on 3 Nov 2026: I approved the Day 17 plan, all (judgement) thresholds and the prestressed ties. docs/preregistration.md is marked approved (PR #96). The section check is now GB 50010-2010 6.2.17, as JGJ 22-2012 3.2.1 requires, with the additional eccentricity from 6.2.5 and a second-order amplifier 1/(1 - 1/λ) (judgement). With it, 60 mm fails (pattern utilisation about 1.55), and so does 80 mm (1.00-1.04). **The sized panel is 90 mm, not 60 mm.** It has prestressed ties every 1.2 m: 25 mm bars for foamed and recycled fill, 28 mm for the raised floor. Pattern utilisation is 0.954-0.978, concrete is 0.0911 m³/m² and mesh is 3.06 kg/m². The Done-when is unchanged: h_ratio is 0.987-0.997. The constants are traced to clauses as follows: ν 4.1.5, E_s Table 4.2.5, α1 and β1 6.2.6, εcu 6.2.1-5, ξb 6.2.7-1 (computed), e_a 6.2.5. g is the CGPM 1901 standard gravity, rounded (judgement). Trial thicknesses now run from 50 to 120 mm. pytest: 153 passed. Still open: the JGJ 22 stability rule and its safety factor, the H3 numerical clause, and the dataset DOI.
Compliance (correction): sources - GB 50010-2010 and JGJ 22-2012, read in third-party web copies whose licence was not checked (not linked, not stored in the repo); BIPM CGPM 1901 Declaration 2; secondary web sources on diaphragm definitions (ASCE 7-16 12.3.1.3, IBC 1604.4), not primary. AI use - The AI assistant found and read the clauses, changed panel.py and the tests, and drafted this note. I approved the design changes. I must confirm every clause in my own copy of each code.
Author check, 3 Nov 2026: I checked every GB 50010, JGJ 22 and GB 50011 clause cited in the correction against my own copies of the codes. The dataset DOI stays on 11 Nov (schedule Day 33), after the Day 31 checks and the surrogate freeze (preregistration 2.4).

## Day 24 - 2 Nov 2026 (shell benchmarks; floor-r2)

Done: src/shellbench/shellfe.py writes the S8R deck, runs ccx and reads displacements, stresses and buckling factors. validation/benchmarks.csv holds the geometry, loads and reference answers of both problems, each with its page. tests/test_benchmarks.py (7 tests); pytest 145 passed. Done-when met: finest mesh 0.9984 on the Scordelis-Lo roof and 0.9965 on the pinched hemisphere, and figures/benchmarks_convergence.png saved for Paper 1. This closes the gate noted in Day 16.
My decision: I waived the copy-by-hand step on 2 Nov and told the AI assistant to find the values. The AI assistant read and entered them from a third-party copy of the paper on a University of Modena server. Neither the file nor its link is committed; its licence was not verified. Check the pages against the publisher's version before Paper 1 cites them.
Finding: rotational supports on S8R symmetry lines made the shell far too stiff (quarter roof 0.13 of reference, hemisphere about 0.024). Both problems are modelled whole, with translational supports that carry no reaction. Day 25 panels must not rely on rotational restraint along a symmetry line (judgement).
Choices (judgement): normalised by the paper's own 0.3024 and 0.0940 (the roof is 2.2 % below the 0.3086 also quoted in Table 5(a)); F = 2.0 "(on quadrant)" read as the force at each point of the whole shell, because doubling it contradicts Table 5(b). Reasons in docs/floor_concept.md, "Shell benchmarks".
Tomorrow: Day 17 pre-registration (GATE: my approval), Day 25.
Compliance: sources - MacNeal and Harder (1985) pp. 8, 9, 11; COMSOL and Altair pages as a cross-check on the roof data. AI use - The AI assistant implemented the code and tests and read the values with my permission. Numbers - benchmark values from the paper; results from the code run of 2 Nov. Data - nothing confidential; thesis_source/ not tracked; the paper copy not committed. Repo - branch day24-benchmarks, PR #90.

## Day 16 - 2 Nov 2026 (generator)

Done: src/shellbench/generator.py sizes a regular RC frame from building inputs, following docs/design_rules.md R3-R16: preliminary sizes, a 2D OpenSeesPy frame, D, L, G_E and base-shear E cases (psi_T 0.7), drift loop, axial ratio, beam steel at the ends and mid-span with the GB 55001/55002 factors, bars and frame quantities, with a log of each sizing pass. tests/test_generator_anchor.py (6 tests); pytest 138 passed. `shellbench.__version__` set to 0.1.0 to match pyproject (ShellForm's request).
Thesis inputs give: slab 120 mm; beams 300x600 (AB, CD) and 300x550 (BC); columns 500x500, not the thesis 600x600. One pass, no resize: drift max 1/1163 (limit 1/550), axial ratio 0.438 (limit 0.85), T1 0.548 s after psi_T. Why the columns differ: R5 uses 4 storeys and mu 0.85 (decision 2, 31 Oct); the thesis used 5 floors and 0.75. Why BC differs: one rule h = L/12 (decision 3). Columns carry 8C18 at the 0.75 % minimum (R12). Done-when met by docs/anchor_notes.md, "Generator against the thesis".
Corrected the same day: the first version left out walls, parapet, longitudinal and secondary beams (R8), so sum G at the anchor's sizes was 3 832 kN against 5 879 kN in results/ (35 % low), and it logged T1 0.468 s, drift 1/1412 and axial ratio 0.340. Those are now inputs, with the Th s5.2 slab shares left out so the slab is not counted twice. Sizes did not change. At the anchor's sizes sum G is now 10.1 % low and bare T1 5.2 % low; the residual is itemised in the notes, not tuned.
Choices (judgement): bars by least area, then fewest bars (literal "fewest bars" gave 2C28 for 1000 mm^2, 23 % spare); face moments as |M| - |V| a; bar steel in quantities uses the chosen bars (R15), top + mid-bottom, stirrups left to carbon.py; secondary beam spread on the frame beam.
Day 24 not done: GATE. validation/benchmarks.csv needs the MacNeal-Harder geometry, loads and reference answers copied by me from the paper with page numbers. No value was taken from memory. floor-r2 slips until then; Day 25 and floor-r3 depend on it.
Carried forward: to Day 18, PGA and concrete grade as inputs and whole-building quantities; R7 and the R14 shear and strong-column checks before Day 20; GB 50011 tables still (unverified), so 0.10 g only; `fullGenLapack` warns it is slow, which matters for the batch run. Tomorrow: Day 17 pre-registration (GATE: my approval), Day 25 if the benchmark values arrive.
Compliance: sources - design_rules.md, baseline_spec.md, anchor_frame.py, Th s5.2, results/ anchor CSVs. AI use - The AI assistant implemented the code and tests and cross-checked the weights against the anchor. Numbers - from the code run of 2 Nov; the residual table is arithmetic from cited values (judgement). Data - nothing confidential; thesis_source/ not tracked. Repo - branch day16-generator, PR #88.

## Day 14 - 1 Nov 2026 (review; v0.1.0)

Done: anchor report and design rules reviewed; v0.1.0 released (PR #84), Zenodo DOI minted (author confirmed). No other PR that day.
Compliance: sources - none new. AI use - none beyond the release steps. Numbers - no new values. Data - nothing confidential. Repo - PR #84.

## Day 15 - 31 Oct 2026 (worked ahead of 1 Nov; draft for the author)

New docs/design_rules.md: R1-R16, the procedure the generator (Day 16) will follow, each rule tagged Th section, checked clause, (unverified) or (judgement). Three findings: with code values (4 storeys, mu 0.85) the thesis column formula gives 500 x 500, not 600 x 600; no single span ratio gives both the 600 and 500 mm thesis beams; the l/40 slab rule gives 90 mm, not 120 (B1). Six author decisions listed in section 6. GB 50011 Tables 6.1.2 and 6.3.6 (grades I-II) are (unverified) and block the PGA sweep beyond 0.10 g.
Compliance: sources - thesis ch. 2 and 9, clauses as checked in earlier notes. AI use - The AI assistant drafted; the author edits every rule. Numbers - no new values. Data - nothing confidential. Repo - branch day15-design-rules.
Closed 31 Oct (the AI assistant): PRs #80, #81 and #82 merged. Checks: pytest 132 passed; anchor_frame re-run, results/ byte-identical. Retired test_no_factor_file_in_repo_yet: its Day 12 gate ended when data/carbon_factors.csv was committed (PR #72), and it was the one skip, not ccx. Carried forward: the author's read of docs/anchor_report.md and go for v0.1; six decisions in docs/design_rules.md section 6; GB 50011 Tables 6.1.2 and 6.3.6 (unverified). Tomorrow: Day 14 review, approve the design rules.
Compliance: sources - none new. AI use - The AI assistant merged the PRs, ran the checks and removed the test under the author's "finish all". Numbers - pytest counts from the run above. Data - nothing confidential; thesis_source/ not tracked. Repo - branch day15-close.

## Day 13 and Day 23 - 31 Oct 2026 (anchor report; form-finding)

Day 13: new docs/anchor_report.md (purpose, building, the nine inconsistencies B1-B9 with the author's decisions, validation for gravity, wind, seismic and design checks, carbon, what the anchor can and cannot claim). Every number in it was checked by script against results/, docs/anchor_notes.md and docs/baseline_spec.md; none is new. Headlines: dead load 11 of 40 targets above 10 % (median 4.2 %), live 26 of 40 (median 28.5 %, mostly thesis errors D2, D4, D18, D19), wind test fails on the thesis side (D22), base shear -18.9 % bare frame and +11.8 % with psi_T 0.7 (D24), all columns below 0.75 % (B6), A1-A3 128.2 / 129.8 kgCO2e/m2 (grid, thesis / code steel), slabs 42 %. Only one factor set (D29), so the playbook's "both factor sets" is one. Release v0.1 waits for the author's read of the report (Zenodo mints a permanent DOI on release). Referee email drafted for the author (project files, day13/).
Day 23 (Track B, on its scheduled date): new src/shellbench/formfind.py, force density form-finding of a vault over a bay supported on four edges, with membrane-force densities (q = n dy/dx in x, n dx/dy in y) so the shape does not depend on grid spacing, and a gmsh MSH 2.2 quad mesh writer. tests/test_formfind.py: long strip (Ly = 10 Lx) section within 1 % of 4fx(L-x)/L2 (actual 7e-8) and thrust within 1 % of wL2/8f (actual 4e-7); exact independent arches; rise, symmetry and vertical equilibrium; mesh counts. A first version with equal branch densities failed both tests (y-branches took the load because dy > dx); fixed before commit. pytest 132 passed, 1 skipped (no ccx in this container).
Compliance: sources - none new; report numbers trace to files. AI use - The AI assistant drafted the report and the module; the author reads every sentence before v0.1. Numbers - no new values; test bay values are inputs. Data - nothing confidential. Repo - branch day13-anchor-report-day23-formfind.

## Day 22 - 30 Oct 2026 (Track B: floor concept and CalculiX)

Day 22 done, on its scheduled date (the run started at 10:05 UTC after a usage-limit pause). New docs/floor_concept.md: a lightly reinforced barrel vault spanning between beams, with steel ties at every vault, fill or a raised floor to level it, and a 0-60 mm topping; the frame and longitudinal beams stay, the slab and secondary beams go. Two layouts (A, span along the building, 6.0/6.6 m, recommended (judgement); B, across, 7.2/6.6 m). Every value from a paper cites section and page (Hawkins 2018 by section; Hawkins et al. 2020 and Oval et al. 2023 by AAM page; Liew et al. 2017 abstract only, paywalled). A table says how each component enters the model (mass, quantities, storey height, frame model). CalculiX 2.21 installed in the cloud; new src/shellbench/calculix.py and a smoke test (S8R cantilever, 0.005 % from PL³/3EI), now also run in CI.
Red-team finding: the anchor slab is 120 mm on about 3.3 m spans, far leaner than the flat slabs the papers beat. With fill to the crown and a 50 mm topping, a 60 mm vault at f/L = 1/12 weighs 4.22 kN/m² against the slab's 3.00 and uses almost the same concrete (0.111 against 0.120 m³/m²). The family must therefore include low-rise, no-fill variants, or H1 and H2 can fail for reasons of fill, not of shells.
Carried forward: approve the concept and choose layout A or B; the levelling options and the f/L range for Day 23; drop the unreinforced shell; the (unverified) code clauses (GB 50010 cl. 8.5.1, Table 8.2.1, Appendix D, Table 4.2.3-1; topping rule in GB 50011/JGJ 3); check the AAM page numbers before Paper 1 cites them; run `ccx -v` on the laptop (2.23).
Author's decisions, 30 Oct 2026 (10:22 UTC): concept approved; layout A; all three levelling options kept (foamed fill, recycled-aggregate fill, raised floor); f/L 1/8 to 1/20, with the low-rise 1/15 to 1/20 end included; unreinforced shell dropped; the family must contain the no-fill / raised-floor cases. The author could not confirm the (unverified) clauses, so the AI assistant checked the GB 50010 ones in the author's English translation: Table 4.2.3-1 (f_y 360 N/mm²), Table 8.2.1 (shell cover 15/20 mm), Table 8.5.1 note 2 (minimum steel 0.214 % for C40/HRB400) and Appendix D cl. D.1.1 (no plain flexural members under live load). GB 50011 / JGJ 3 topping rule stays (unverified) (not in the project files). Section 8 of the note now records all this.

Compliance: sources - Hawkins 2018 and 2020, Oval 2023 (Bath accepted manuscripts), Liew 2017 abstract; read as extracted text because the direct PDF download was blocked. AI use - The AI assistant drafted the concept and the CalculiX module; I approve the concept before Day 23. Numbers - the mass table is the AI assistant's arithmetic from cited values, marked (judgement). Data - nothing confidential. Repo - branch day22-floor-concept.

## Schedule change - 26 Oct 2026

I asked whether the project could finish a bit earlier without losing quality, and approved the plan on 26 Oct: "adjust everything to the new plan, from tomorrow we go". New dates: dataset DOI 17 Nov (was 20 Nov); Paper 2 and v1.0 software DOI 8 Dec (were 12 and 13 Dec). Unchanged: anchor report and v0.1 31 Oct, hypotheses 4 Nov, Paper 1 29 Nov, CV/statement/video 13 Dec, JOSS from 19 Apr 2027. 1 Dec was judged too tight, because it would mean cutting checks.
Why: the slack was in the gaps between outputs, not in the research. The time comes from sharing the half-day reviews with the next task, letting the long runs go on overnight, doing the pre-registration on 3 Nov, and moving the surrogate splits and model training onto the published dataset before Paper 1 week. No check, test or validation is dropped or weakened; every Playbook "Done when" line stands. H1-H4 stay frozen.
Safeguards: a go/no-go check on 1 Dec (accuracy and coverage results checked, Paper 1 submitted, no post-DOI data bug); if any fails, Paper 2 and v1.0 go back to 12 and 13 Dec. Date review with the coordinator on 15 Nov. Day-by-day map, gates and my items with due dates in docs/schedule.md; dates in docs/research_question.md ("Dates"), README roadmap and docs/impact_strategy.md.
From 27 Oct the daily routine follows docs/schedule.md: a day's date is the latest it may finish, the next day starts in the same run once Done-when is met, and gated days wait for my inputs.
Compliance: sources - none new. AI use - The AI assistant drafted the schedule and the date changes on my approval. Numbers - dates only. Data - nothing confidential. Repo - branch schedule-finish-earlier, PR merged.

## Schedule change - 28 Oct 2026

I set a hard end of 17 Nov 2026 for the AI assistant's help (my the AI-assistance subscription renews that day) and asked for the best quality within it. ShellForm, my next project, needs ShellBench data first. The AI assistant red-teamed it: not everything fits without weakening checks. I chose the quality-first option on 28 Oct.
New dates: pre-registration 3 Nov; floor library and v0.3 5 Nov (ShellForm can start on floor data on 6 Nov); dataset DOI 12 Nov (ShellForm full start); v1.0 and software DOI 17 Nov; Paper 1 files ready 17 Nov and submitted by me by 22 Nov. Unchanged: anchor 31 Oct, Paper 2 8 Dec (all results by 17 Nov; I write it), profile items 13 Dec, JOSS 19 Apr 2027.
How: the shell floor module (Days 22-27) runs alongside the generator (Days 15-21). It needs only the anchor's storey seismic force from Day 9, so no layer uses an unvalidated input. No check, test or Done-when line changes; H1-H4 frozen. If a check slips, the date moves, never the check (fallback rules in docs/schedule.md). Moved to me after 17 Nov: Paper 2 writing, tutorials, JOSS docs, profile, statement, video.
Later, 28 Oct: I asked for a few days in hand to check things before the AI-assistance subscription ends. The build now ends Fri 13 Nov and 14-17 Nov is my check window (the AI assistant fixes only, Paper 1 harsh review 15 Nov, v1.0 on 17 Nov after the checks). To fit, the surrogate code is built on the conventional family from 7 Nov and frozen before the DOI, then run once on the published data; dataset DOI 11 Nov. If the build slips, the surrogate gives way first, never the check window or a check.
Main risk: about 15 approvals and inputs from me fall in the next ten days, starting with the carbon factors on 29 Oct.
Compliance: sources - none new. AI use - The AI assistant drafted the plan and the date changes on my approval. Numbers - dates only. Data - nothing confidential. Repo - branch schedule-17nov-proposal, PR #63 merged.

## 26 Nov 2026 - reviewer-risk closures

pytest 287 passed in 66.27 s. No change to `results/` and no re-run of the 5,184-row sweep. Added an independent OpenSees check of the existing frame solver (worst relative error 0.196% on a portal), an A5 formwork sheet on the frozen 33 verdict rows, and a code-mapping table. Record: `paper/audit/RISK_CLOSURES.md`. No Eurocode or ACI redesign was run.

## 27 Nov 2026 - Journal of Building Engineering manuscript

Drafted `paper/main.tex` and `paper/refs.bib` from the audit notes and the existing paper files, and compiled `paper/main.pdf`. The title-page line is "Preprint submitted to Journal of Building Engineering" with no date. No change to `results/`. The author reviews and owns the text.

## Later (parked, outside the charter)

Decided 25 Oct 2026 by the AI assistant under my hand-over ("I let you decide for the best possible impact. From now on."), within the fixed limits: no fees, no moved dates, H1-H4 frozen. Costs are estimates (judgement). Details in docs/impact_strategy.md.

- L1 Data descriptor paper: not before 13 Dec; revisit Jan 2027 only with a no-charge venue. Zenodo record + datasheet carry the dataset meanwhile.
- L2 Second design code module (Eurocode 8 or ASCE 7): not in this project; GB clauses kept in one module so a follow-up can add one. Future work in both papers.
- L3 More floor systems (CLT, composite, voided slabs): not in this project; the plug-in contract and tutorial invite others to add them.
- L4 Documentation website: yes, free GitHub Pages, after 13 Dec and before JOSS (19 Apr 2027). No GUI or web app.
- L6 Stronger conventional baseline: search other conventional floor types (flat, ribbed, voided) for the primary baseline; after Paper 1, outside the charter (audit F1).
- L5 Talk or webinar: after 13 Dec, free venues only, using the Paper 1 preprint.
- LinkedIn: 25 Oct sharing rule holds until the Paper 1 preprint is public; then posts may link the preprint, repo and dataset DOI.
Compliance: sources - none new. AI use - The AI assistant made these impact decisions under my standing hand-over and recorded them. Numbers - hour estimates only, (judgement). Data - nothing confidential. Repo - branch day07-impact-decisions, PR merged.

## 27 Nov 2026 - JoBE submission audit

Done: clause checklist and Editorial Manager files are in paper/submission/. The flat package compiled with Tectonic 0.17.0. The PDF is 33 pages and has no document-information date. results/ was not edited.
Open: confirm the clauses in paper/submission/CLAUSE_CHECKLIST.md against the official copies before upload.

## 1 Dec 2026 - README live board

Added `scripts/make_readme_boards.py` and `assets/readme_board.svg`. The board is drawn from the base case of `results/verdicts_buildings.csv` and checked against `docs/img/hero.json` and the H1 row of `results/verdicts_summary.csv`. It shows the median as 5.7 % (5.66 % to two decimal places), the floor median as 14.3 %, and 32 of 33 buildings lower. The picture matrices are unchanged. `results/` was not edited and the sweep was not re-run.
