# Chapter 2: notes for TODO.md

Final, 24 December 2026. Branch `build/ch2`, last commit `3d9be22`. The list in TODO.md ("Chapter 2, still to do") is finished, so "Chapter 2 list finished" under "Whole book" can be ticked.

## Size
| | Before | After |
|---|---|---|
| Pages | 45 | 59 |
| Questions | 70 | 92 |
| Marks | 363 | 553 |
| Mixed exercise | 6 | 14 |
| Past paper questions in the tables | 121 (Paper 1 118, Paper 2 3) | 133 (Paper 1 123, Paper 2 9, Paper 3A 1) |

Pages 2 to 43 are teaching and exercises, 44 and 45 the summaries, 46 the checklist, 47 and 48 the past paper tables, 49 to 59 the answers. The PDF is v4 and the v3 file was removed in the same commit.

New files in `chapters/ch2/`:
- `verify.py`: `python chapters/ch2/verify.py` recalculates every numerical answer and worked example and checks every completed figure against its question (721 checks). It exits with 1 if anything differs. Twenty wrong values were put into a copy of `build.py`, one at a time, and it reported all twenty.
- `papers.md`: one line for each of the 133 past paper questions with the exercise questions that match it and how good the match is, the places where AQA's documents disagree, and three misprints in question papers. It describes unseen papers, so it is not for the student.

## The list
1. **Mixed exercise, 6 to 14 questions.** Questions 1 to 6 are unchanged. New: 7 to 9 are multiple choice; 10 finds the Planck constant from LED data and evaluates the method (AO3); 11 compares beta-minus decay with photoelectric emission; 12 tests a proportion with ring diameter data that have an uncertainty (AO3); 13 is on positronium; 14 follows a nucleus that absorbs a neutron and then decays. None says which equation to use.
2. **Partly completed diagrams.** Each answer shows the finished figure.
   - Interaction diagrams: 2D 8 (three diagrams with empty boxes) and 2D 9 (choose the W for an arrow drawn each way, then correct a faulty diagram). Section 2.4 gained a paragraph and a Mark scheme box on a printed arrow, because Paper 1 June 2025 Q1.1 marked the sign of the W against the arrow.
   - Photoelectric graphs: 2F 9 (current against pd on a scaled grid, add the curve for a second metal) and 2F 10 (kinetic energy against frequency with a negative axis, extend one line and draw another).
   - Energy levels and spectra: 2G 10 (two energies missing, two arrows to draw) and 2G 12 (emission strip given, absorption strip to complete).
   - Electron diffraction: 2H 9 (ring pattern to complete, and a photon momentum graph to draw).
3. **Data sheet or recall.** Said where each equation, constant or table is taught, and in a first line in each summary box.
4. **Question numbers on boxes.** Every box that cites a mark scheme or report names the paper and question (table below).
5. **Spec numbers in headings.** All eight sections, in Chapter 1's form.
6. **Recheck of Papers 1, 2 and 3A.** Four readers read every question paper from start to finish, with the mark scheme for each Chapter 2 question. The tables gained 12 questions and five rows, six questions moved to rows that fit them, and 14 exercise questions and 8 mixed questions were written for skills that had no practice (2B 9, 10; 2C 9; 2D 8, 9, 10; 2E 10, 11; 2F 9, 10; 2G 10, 11, 12; 2H 9; Mixed 7 to 14). New questions are at the end of each exercise, so no existing question number changed. Of the 133 matches, 126 are good, 6 are fair and 1 is weak (listed in `papers.md`).
7. **The three June 2024 report boxes.** The statistics went, because no report exists. Annihilation and exchange particles became Mark scheme boxes (Paper 1 June 2024 Q2.4 and Q1.4). The photoelectric one became a Watch out box with the physics only.

## Boxes
| Where | Before | Now | Source checked |
|---|---|---|---|
| Example 4 | "AQA also accepts" 1.67 × 10⁻²⁷ kg, no source | names Paper 1 June 2021 Q1.1 and June 2025 Q1.3 | both mark schemes use or accept it for the number of nucleons |
| Example 9 | "In June 2022, AQA's mark scheme said this was not enough" | names Paper 1 June 2022 Q2.2 | conservation of energy on its own is not enough |
| Section 2.3 | Examiner report, June 2024, "fewer than 35%" | Mark scheme, Paper 1 June 2024 Q2.4: annihilation of a positron with an electron; "elimination" not allowed | mark scheme |
| Section 2.4, naming the interaction | "AQA's June 2024 mark scheme rejects both" | names Paper 1 June 2024 Q1.1 and Paper 2 June 2020 Q5.1, and says the rule is for naming a fundamental interaction | 2024 rejects "electrostatic" and "EM"; 2020 rejects "electrostatic" |
| Section 2.4, exchange particles | Examiner report, June 2024, "most students named the virtual photon" | Mark scheme, Paper 1 June 2024 Q1.4: separate marks for the virtual photon, its momentum and conservation of momentum | mark scheme |
| Section 2.4, arrow (new) | none | Mark scheme, Paper 1 June 2025 Q1.1: the W must fit the printed arrow; capital D and β⁻ for an electron not accepted | mark scheme |
| Example 14 (new) | none | Examiner report, Paper 1 June 2017 Q1.2 (over 80% named the interaction; leptons-only reasons lost the mark), and the mark scheme for June 2024 Q1.3, which did accept "it involves leptons" | report and both mark schemes |
| Section 2.6 | Examiner report, June 2024, "fewer than 12%" | Watch out, no statistic, with the assumption it needs | physics only |
| Section 2.8 | "In June 2023, fewer than 40% could say which change would produce a given new ring pattern" | Paper 1 June 2023 Q13, on electron diffraction, one of the five most demanding multiple-choice questions, fewer than 40% right | the report gives the figure for the five, not for Q13 alone |

## Fixes to the owner's existing content
1. **2A challenge answer.** The mass of the neutrons was 1.67 × 10⁻²⁶ kg. The working gives 1.6752 × 10⁻²⁶, so it is 1.68. Z = 9 and A = 19 do not change.
2. **2D 7b answer.** "Weak; leptons are involved" is now "hadrons and leptons are both involved, or an up quark changes to a down quark". Paper 1 June 2017 Q1.2 did not credit a reason that mentioned only leptons (mark scheme and report). Paper 1 June 2024 Q1.3 did accept it, so the old answer was not wrong in every year; the new one is safe in both.
3. **2D 3b answer.** Added "(A W⁻ from the electron to the proton is also correct.)". The Paper 1 June 2025 Q1.1 mark scheme takes the sign of the W from the direction drawn.
4. **2C 3.** Added "Assume that the two photons from an annihilation have equal energies." The answer to part a needs it.
5. **2E challenge b.** "before no strange particles are left" could include the kaons, which gives 5, not the printed 3. It now says "before the Ω⁻ and its decay products include no strange particles".
6. **2G 3.** "some energy levels of an atom" is now "the four lowest energy levels", which parts c and d need.
7. **Example 22 and 2F 5e.** Added "The same fraction of the photons releases electrons." Without it, fewer photons per second does not have to mean a smaller current.
8. **Mixed 5c.** Added "The ionisation energy of hydrogen is 13.6 eV." It is not on the data sheet and the question did not give it.
9. **Section 2.2.** "strong force" is "strong nuclear force" in two bullets (Paper 2 June 2018 Q7.2 penalises "strong force"). "Nuclei with too many neutrons" is now "Nuclei with a higher ratio of neutrons to protons than stable nuclei of a similar size (neutron-rich nuclei)" (Paper 2 June 2022 Q6.4 gives no mark for "too many neutrons").
10. **Past paper tables.** Two labels changed: "Evidence for the antineutrino" is "Antineutrino in beta-minus decay" (the row now holds a question on its properties), and "Photons emitted after electron capture" is "Effects of a decay on the atom" (the old label gave away the answer to Paper 2 June 2025 Q27, which joined the row). Paper 1 June 2018 Q12, June 2020 Q1.4, June 2020 Q2.1, June 2022 Q2.3, Specimen Q7 and June 2020 Q9 moved to rows that fit them.

## Added to the teaching text
- 2.1: what the data sheet gives for the proton, neutron and electron.
- 2.3: a photon has no rest energy (the data sheet gives 0).
- 2.4: an arrow printed on the exchange particle fixes the sign of the W; quarks are written in lower case.
- 2.7: ionisation energy and ionisation potential (Paper 2 June 2019 Q17 uses the term); an atom absorbs a photon only if it is already in the lower of the two levels.
- 2.8: diffraction and interference are the evidence that light behaves as a wave.
- Answers page: "In specific charge questions, AQA has also accepted 1.67 × 10⁻²⁷ kg for every nucleon (see Example 4). The last figure can then differ by 1 or 2 from the answers here."

## Checks
- `chapters/ch2/build.py`: 59 pages, no `OVER`.
- `tools/check_marks.py`: 92 questions, 553 marks; only the three levels-marked questions and the two "2 marks for all four" answers are listed.
- `chapters/ch2/verify.py`: 721 ok, 0 differences.
- Blind check: four agents solved the whole chapter from the question pages (Sections 2.1 to 2.3; 2.4 and 2.5; 2.6 and 2.7; 2.8 and the mixed exercise) and then attacked the answer pages. No printed answer was wrong. A fifth agent did the same for everything changed after that, and a sixth for the four questions changed after the fact check.
- Fact check: one agent checked every box and every sentence that cites a paper, every row of both tables and the checklist, every data sheet statement, and each new question against the papers from 2019 onwards.
- Every page was looked at after the last change to the layout.

## Closeness of the new questions to unseen papers
Six new questions had parts rewritten because a checker judged them too close to a paper from 2019 onwards:
| Question | Was close to | Now |
|---|---|---|
| 2B 10a | Paper 2 June 2024 Q31 | works backwards from the final nuclide, with a different chain |
| 2D 9, diagrams X and Y | Paper 1 June 2025 Q1.1 | a neutrino interacting with a neutron |
| 2D 10a and 10d | Paper 1 June 2024 Q1.1 to Q1.3 | corrects a student's list; a faulty beta-plus statement |
| 2F 9d and 9e | Paper 1 June 2020 Q2.5 | a larger work function, and a student's claim to correct |
| 2H 9c | Paper 1 June 2020 Q13 | photon momentum against frequency |
| Mixed 7 | Paper 1 June 2019 Q22 | a different ion and pd, asking for the energy |

After the rewrites every new question is classed as "same type" or "distinct": 18 by the fact-checker, and 2D 9, 2D 10, 2H 9 and Mixed 7 by the last checker. 2D 9 uses an interaction that the specification does not name. The student needs only the charge at each junction, and the owner's 2D 2 and 2D 4 already do the same with an antineutrino and a proton.

## For the owner to decide (left as written)
**Existing questions that are close to an unseen paper.** The task was to leave the owner's content alone unless it is wrong, and the student has already worked through these. The checkers singled out the first five as closest.
- 2C 8 (Paper 1 June 2024 Q2.3 and Q2.4: same decay, and part b is almost the same question)
- 2G 6a and 6b (June 2025 Q8.1 and Q8.2)
- Example 16 and 2D 5a (June 2024 Q1.4)
- Example 9 and 2B 6a (June 2022 Q2.2). The Watch out box beside Example 9 now names that question, as the list asked.
- 2H 3 (three of the changes are options in June 2023 Q13)
- 2A 3a (June 2021 Q1.1, same value), 2B 5b (June 2020 Q10), 2C 3a (June 2022 Q2.4), 2D 3c (June 2025 Q1.2), 2E 3 (June 2023 Q1.1 and Q1.2, June 2024 Q2.1 and Q2.2), 2E 5 (June 2021 Q1.4 and Q1.5), 2F 5 (June 2020 Q2.2 to Q2.4), 2G 1 (June 2025 Q33), Mixed 2c and 2d (June 2023 Q1.2 and Q1.1)
- 2H 4 and 2H 5 follow Paper 1 June 2018 Q2.1 to Q2.4, which the student has seen.

**Labels and boxes that hint at an unseen question.** The fact-checker thought the row labels "Strangeness" and "Weak decays" give away a first mark (June 2024 Q2.2 and Q1.3), and that "Neutrons from specific charge" and "Changing a diffraction pattern" say what a question asks. They are the owner's labels and were kept. The Mark scheme boxes for June 2024 Q2.4 and Q1.4 and June 2025 Q1.1 say what earned or lost the marks, which is what the list allowed, but a reader can infer part of the question from them. Dropping the paper's name from a box would hide that and would break AGENTS.md rule 9.

**Small points in existing content** (none is an error):
- Rounding in printed working: Example 11 (2.43 against 2.44 × 10⁻¹² m), Example 24 (3.02 and 6.58 against 3.024 and 6.59), 2H 4b (6.64 shown as 6.6), 2H 8c (3.9 against 3.8 × 10⁻²⁴ J from rounded working).
- No accepted range for the values read from the graph in 2B 3a and 2F 4a. The labels P and S on the 2B 3 graph are not used.
- 2D 3c depends on electron capture being the only way the nuclide decays, which the question does not say.
- The Watch out box on strangeness names no source. Paper 1 June 2024 Q2.2 wants the values; June 2023 Q1.2 gave the mark without them.
- 2E 8 is in the row "Beta-minus decay and quarks" but is a strange to up change. The checklist does not list Mixed 1, 2, 4, 5 or 6.
- Layout: the ∝ sign prints small in 2H 4a (and in the new Mixed 12a); the equation in Mixed 2 breaks across two lines; "Excitation:" and "Ionisation:" print in a heavier bold than the rest of their key point.
- Chapter 2's build still does not print `FONT MISSING` (TODO.md, "All chapters"). It was not on the list.

**Small points in new content** (left as they are):
- 2D 10c gives one mark for the two lepton rows and one for the two hadron rows. The owner's 2E 3a gives 2 for all four and 1 for two or three.
- 2H 9a has no printed tolerance for the drawing; the answer says each ring has about 0.63 of its original diameter and shows the figure at a smaller scale.
- 2G 10e asks what is meant by ionisation in the same words as Paper 1 Specimen Q1.4. It is one line of standard recall.

## Uncertain points
- AQA has published no report for June 2024 or June 2025, so nothing in the chapter quotes one. Claims about those papers rest on the mark schemes.
- Seven matches in the past paper tables are fair or weak: Paper 1 Specimen 1.5 (weak; the safety argument belongs to Chapter 8), June 2018 Q12, June 2019 Q1.4, June 2020 Q1.4, June 2024 Q2.5, June 2025 Q8.3 and Paper 2 June 2019 Q17. `papers.md` says what each lacks.
- Marking points in some new answers are ours, because the nearest AQA questions are multiple choice: 2H 9b and 9c, 2G 11a, 2G 12e, Mixed 10d and 10f, 2D 10c. The accepted ranges for values read from the new graphs are ours too.
- Data in new questions were recalled, not looked up (no network): lithium lines at 323, 460, 610 and 671 nm, argon's first excited level at 11.5 eV, positronium levels at −6.8 eV and −1.7 eV, maximum beta energies of 67 keV (nickel-63) and 1.39 MeV (sodium-24). The answers depend only on the values printed in the questions.
- AQA's documents disagree on five small points (reason for the weak interaction, an omitted antineutrino, strangeness values, cost as a reason, 1.67 × 10⁻²⁷ kg). The chapter teaches the wording that is safe in all of them. The evidence is in `chapters/ch2/papers.md`.
- The fact-checker searched Papers 2 and 3A by keyword only. The readers had read them in full, and neither found a question missing from the tables.

## For other chapters (also in the hand-over file)
- **Chapter 8:** Chapter 2 lists Paper 2 Specimen Q27, June 2018 Q7.2, Q7.3 and Q7.4 (source 1), June 2019 Q17 and Q30, June 2020 Q5.1, June 2024 Q31 and June 2025 Q27. It does not list Paper 2 June 2018 Q7.4 source 2, Paper 3A June 2019 Q1.2 and Q1.3, or the safety argument of Paper 1 Specimen 1.5. 1.67 × 10⁻²⁷ kg per nucleon is not safe for a mass defect. "Neutron-rich" is the credited term.
- **Chapter 9:** Chapter 2 does not list Paper 3B June 2019 Q2.2 or June 2021 Q3. Section 2.7 and 2G 11d and 12 cover absorption from the level an atom is in.
- **Chapters 3 and 5:** of Paper 3A June 2021 Q2, Chapter 2 lists only part 2.4 (Mixed 10).
- **All chapters:** three question papers print a wrong element for a proton number (Paper 1 June 2020 Q10, June 2021 Q10, June 2024 Q8). Found by Chapter 8 and confirmed here.
