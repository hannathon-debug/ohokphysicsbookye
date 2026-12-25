# Notes for TODO.md from the Chapter 7 lead

Three parts, ready to paste: the chapter notes, the lines for other chapters, and the promises the chapter makes to the student about later chapters. Exercise sizes (questions, marks): 7A 17, 90; 7B 14, 80; 7C 15, 95; 7D 12, 63; 7E 13, 71; 7F 15, 99; 7G 18, 121; 7H 14, 84; 7I 16, 86; 7J 15, 86; 7K 12, 92; 7L 13, 81; 7M 12, 76; 7N 16, 96; 7O 11, 65; 7P 13, 80; 7Q 14, 82; Mixed 15, 135. The table row for Chapter 7 can read: `| 7 Fields and their consequences | 8 Jan | see "Chapter 7 notes" below | done 24 Dec (v1) |`.

## Chapter 7 notes
345 pages, 255 questions, 1582 marks (347 pages before the trim pass of 25 December, described at the end of this file). Seventeen sections and a mixed exercise of 15:

| Sections | Topic |
|---|---|
| 7.1 Gravitational fields, 7.2 Gravitational potential, 7.3 Orbits of planets and satellites, 7.4 Logarithmic graphs and power laws | Gravitational fields |
| 7.5 Coulomb's law, 7.6 Electric field strength, 7.7 Electric potential | Electric fields |
| 7.8 Capacitance and energy stored, 7.9 The parallel plate capacitor, 7.10 Capacitor charge and discharge, 7.11 Required practical 9: finding a time constant | Capacitors |
| 7.12 Magnetic flux density, 7.13 Moving charges in a magnetic field, 7.14 Magnetic flux and electromagnetic induction, 7.15 The rotating coil and the search coil | Magnetic fields |
| 7.16 Alternating currents and the oscilloscope, 7.17 The transformer | Alternating current |

Required practical 9 is Section 7.11, required practical 10 is in 7.12 and required practical 11 is in 7.15. Each has its method, how the results are processed, the uncertainties and Paper 3A style questions (mixed exercise questions 13, 14 and 15 are one for each). `python chapters/ch7/verify.py` recalculates every answer (2,066 checks; 2,075 before the trim pass). The main points of the checking are below, and `chapters/ch7/papers.md` holds everything found in the papers.

Main points:
- Checked by blind solving of every question (no wrong final answer or multiple-choice key was found in any round), a fact check of the Mark scheme and Examiner report boxes against the papers (about 130 boxes), a check of every changed item after each of two rounds of fixes, an independent check of the summary, checklist and past paper tables by four checkers, and a last check of every statement about the data sheet (65 statements).
- Closeness to real papers was by far the commonest fault. About 80 questions and worked examples followed a real question too closely and were replaced or rewritten, most of them near copies of June 2019 to June 2025 questions. Many questions still practise the same type of question as an unseen paper, which the owner allowed.
- The past paper tables list 358 question parts: all 322 with this chapter as the main physics (each exactly once, checked by script), 28 from other chapters whose marks need a skill taught here, and 8 Paper 2 nuclear questions that the student is told to leave until Chapter 8. Every oscilloscope question in Papers 1, 2 and 3A is listed (there is none in Paper 1).
- Chapter 1's promises are kept: the oscilloscope as a dc and ac voltmeter, peak, peak-to-peak and rms values and choosing settings (7.16); natural log graphs and time constants (7.10 and 7.11); log-log graphs and log scales (7.4); recaps of the tangent and of the area under a curve (7.2, 7.7, 7.10, 7.14); planning an experiment (7.4, 7.11, 7.12, 7.15). Paper 2 June 2025 4.3 is matched to 7B questions 5 and 13, and Paper 3A Specimen 2.2 to 7K questions 3 and 5. Chapter 5's promise that natural log and log-log graphs are taught here is true.
- Wording taught is the wording every mark scheme we read credits: "induced emf" (not induced current or voltage) in Lenz's law and Faraday's law; "fewer volts per division, so the trace is taller" in place of "increase the Y-gain"; the direction of a current as "from P to Q in the wire", not clockwise or positive to negative; the three credited features of a geostationary orbit (plane of the equator, west to east, 24 hours); the gradient of a ln V against t graph as −1/RC with its minus sign.
- A statement that an equation is not on the data sheet means not in the part of the data sheet for this topic. The data sheet's list for the Turning points option prints r = mv/Be and ½mv² = eV; Section 7.13 tells the student so.
- Length: the owner said length is fine. About 268 pages are teaching and exercises, 11 the mixed exercise, 15 the summary, checklist and tables, and 50 the answers.

Decisions made while writing:
- Logarithmic graphs have their own section (7.4), placed after orbits so that T² ∝ r³ is the first power law tested. It teaches log scales, log-log graphs to find a power and a constant, and planning such a graph. Section 7.11 teaches ln graphs. Chapter 8 can refer to both.
- Required practical 9 has its own section (7.11), because Paper 3A asks more about it than about any other practical in this chapter.
- The comparison of gravitational and electric fields is at the end of 7.7, when the student has met both, with questions in 7G and the mixed exercise.
- The summary is ten boxes by topic, not one box for each section.
- An equation that links a quantity to something outside the specification is always given in the question.

Changed after the last independent check: two sentences that repeated AQA wording, reworded by the main session (the opening of 7G question 12 and one Examiner report box in Section 7.6), and five notes in `papers.md` paraphrased for the same reason. Five question parts were added late, to close gaps that the check of the past paper tables found (7P 5e, 7Q 8f, 7L 11e, 7N 13e and 7O 8e). Each was solved blind and checked for closeness by the checker of its section, and the three sentences changed after those checks were confirmed by a further checker on the final build.

Uncertain points:
- AQA's documents disagree with each other or contain faults in about 60 places, listed in `chapters/ch7/papers.md` under "Mark scheme errors and oddities" and "Schemes that differ from each other". The ones that matter most: Paper 2 June 2020 Q23 has two true options; the Paper 2 June 2020 2.3 scheme prints a wrong value of T² (its answer is right); the Paper 2 June 2022 4.6 scheme prints 3.91 for 3.19; the Paper 2 June 2025 4.4 scheme describes its subtraction backwards; the Paper 2 June 2024 3.2 scheme puts the greatest emf where it would be only at constant speed; Paper 2 June 2024 Q12 rewards an argument that is not a general law. The chapter teaches the answer that is right and safe in each case and never repeats the fault.
- AQA has not published examiner reports for June 2024 or June 2025, so nothing in the chapter quotes one. The 2020 and 2021 reports are for the autumn sittings and give no percentages.
- Weaker matches in the past paper tables. Each of these is taught in the text or a worked example, but the listed exercise questions practise only part of it or a neighbouring skill:
  - Gravitational and electric fields: Paper 2 June 2023 3.4 and 4.3; slightly weak, June 2023 4.2 and June 2024 5.1.
  - Capacitors: Paper 2 Specimen 2.4, June 2018 3.5, June 2021 1.2 and 1.5, June 2022 Q17, June 2024 2.4; Paper 3A Specimen 2.5, June 2017 2.5 and 2.6, June 2021 3.5.
  - Logarithmic graphs: Paper 3A June 2020 2.6 and June 2021 1.5.
  - Magnetic fields and induction: Paper 2 June 2021 5.4; Paper 3A June 2023 3.2, 3.4, 3.5 and 3.6.
  - Alternating current: Paper 2 June 2020 4.4 (the frequency of a square wave; the listed questions use sine waves or do not ask for the frequency).
- Three checklist rows have no exercise question and say "Learn the definition" or "Learn the method": the definition of a force field, the three sources of fields, and plotting field patterns with conducting paper or an electrolytic tank.
- Closeness cases that were judged far enough from the source and left: 7F question 10a and the worked example before it (Paper 2 June 2018 2.2), 7F question 13d (June 2018 2.4), 7I question 15 (June 2024 2.4), 7J question 11 (June 2024 2.1), 7K question 12 (Paper 3A June 2024 2.7 and 2.8), 7L question 6a (Paper 3A June 2024 3.2), 7M question 6b to 6d (June 2020 3.3 and 3.4), 7N question 15 (June 2024 3.2), 7O question 8e (June 2020 Q25: the same single fact, a phase difference of π/2, but here it is worked out from a graph and the student's own sketch), mixed question 12 (June 2019 5.3 and 5.4). Inside the chapter, 7P question 12d and the 7P challenge part b practise the same step.
- Not checked against a published source, because the work was done without network access: the real-world values used as question data (planets, moons, satellites, particle accelerators, power lines). Every value a question needs is given in the question, so an answer does not depend on them.
- Accept ranges for values read from figures are ours, not AQA's.
- π, μ and other Greek letters in the handwritten working of worked examples print in a plain font, as in Chapter 3.

## For other chapters
- **Chapter 8:** eight Paper 2 questions on charges approaching a nucleus and on fusion are listed in Chapter 7 under "Questions to leave until Chapter 8": Specimen Q13, June 2020 5.2 and 5.4, June 2021 6.3, 6.4 and Q26, June 2023 Q19, June 2025 1.1. Chapter 7 says "Chapter 8 lists them again", so Chapter 8's tables must. Chapter 7 practises the physics in 7G question 17 and 7E question 8.
- **Chapter 8:** Chapter 7's general skills table tells the student to leave Paper 3A June 2019 1.5, 2.5 and 2.6 and June 2021 1.5 and 1.6 until after Chapter 8. The skills (log scales, exponential decay, log-log test of an inverse-square law) are taught in 7.4, 7.10 and 7.11; the contexts are Chapter 8's.
- **Chapter 8:** Paper 2 June 2022 Q26, June 2024 7.1 and 7.2 and June 2023 4.4 stay in Chapter 8's table. Chapter 8 can refer to Section 7.4 for log scales and log-log graphs, to 7.10 for the equal-ratios test of an exponential and to 7.11 for ln graphs.
- **Chapter 8:** `papers.md` notes an unresolved editor's note in the Paper 2 June 2022 6.2 mark scheme (two accepted answers).
- **Chapter 4:** Paper 3A June 2018 1.4 uses the apparatus of required practical 10, but its marks are for moments and the first pass gave it to Chapter 4. Chapter 7 lists parts 1.2, 1.3 and 1.6 of that question and not 1.4. Chapter 4's table has that row.
- **Chapter 3:** Chapter 7's table sends the student to Chapter 3, Exercise 3A questions 10 and 13 for Paper 2 June 2024 Q14 (phase difference between two traces), beside 7P question 9. If Chapter 3's question numbers change, that cell must change.
- **Chapter 6:** the printed key for Paper 2 Specimen Q21 looks wrong (already in TODO.md); `chapters/ch7/papers.md` gives the reasoning.
- **Chapter 1:** page 65 tells the student to leave Paper 2 June 2025 4.3 and Paper 3A Specimen 2.2 until after Chapter 7. Both are now matched here, so that advice is true.
- **Chapters 1, 4 and 5:** twenty-six question parts from other chapters' lists are set in this chapter's contexts (for example the uncertainty parts of the capacitor practical questions, Paper 3A June 2021 question 3 and June 2025 question 2). As the brief says, they are in their own chapters' tables and not in Chapter 7's. `chapters/ch7/papers.md` lists them under "Other chapters' questions that also need this chapter".
- **Review exercise 2:** question numbers in Chapter 7 are stable, but about 80 questions were replaced during checking. Take what each question asks from the built PDF, not from an earlier build.

## Promises to the student about later chapters
- Section 7.10: the equal-ratios test for an exponential change is "the same test for radioactive decay in Chapter 8".
- Section 7.11: a ln graph suits any quantity that changes exponentially, "so you will use it again in Chapter 8".
- Past paper tables: "Questions to leave until Chapter 8" says that Chapter 8 lists those eight questions again, and the general skills table says to leave five Paper 3A parts until Chapter 8 is finished.
- Nothing is promised about Chapter 9.

## Trim pass (25 December)
The owner asked for explanations that are not really needed to be taken out, and said that no question may be dropped. This pass shortened teaching prose only. The full-length version is the git tag `full-v1`.

Result: 347 pages before, 345 after. Still 255 questions and 1582 marks. Every question, answer, mark, worked example, key point, side box, practical box, figure, subheading and displayed equation is unchanged (checked by script for all 17 sections: 0 protected items changed, 0 practical boxes changed). The visible text of the 17 teaching files fell from 301,692 to 285,835 characters (5.3%). The page count hardly moved because most of the chapter is exercises, worked examples, figures and answers, and a block that will not split still starts a new page. The summary, checklist, past paper tables, mixed exercise and answers were not touched. Two tables went: the table of what each group of sections covers (7.1) and a four-value table of x and ln x (7.11).

What went:
- Second explanations of a point that a key point, worked example, figure label or box beside it still makes.
- Derivations and "why" arguments that the specification does not name and no question or paper asks for: for example why field lines cannot cross (7.1; 7.6 still gives the reason), the units working for RC, why the initial tangent meets the axis at t = RC, the symmetry argument for mean power = half peak power, the "suppose the current helped the motion" argument behind Lenz's law, the middle steps of the turns equation.
- Asides and extra cases: the name of Kepler's third law, the Earth's limiting rotation period (5060 s), the engine lifting a satellite to a higher orbit, launching at or above the escape velocity, the value of 1/4πε₀ (8.99 × 10⁹), the rms value of a square wave, why mains electricity is alternating, avoiding negative logarithms by changing the unit.
- Why gravity and not the electric force controls the planets (large bodies have almost no resultant charge). It was in 7.5 and in 7.7 and is now in neither. No question, specification point or paper row uses it; two checkers confirmed that. If it is wanted once, it belongs in 7.5 after "The ratio depends on the pair of particles".
- Sentences that only announced what the next paragraph would say.

Kept on purpose, although it looked cuttable:
- All of Section 7.4 except four sentences, and the ln graph teaching in 7.10 and 7.11: other chapters send the student here for log scales, log-log graphs, natural log graphs, negative ln values and a constant from a gradient.
- Each recap of the tangent method and of counting squares (7.2, 7.7, 7.10, 7.14), every step.
- All of required practicals 9, 10 and 11 and every Practical skills box, including conducting paper and the electrolytic tank in 7.6.
- The definition of a force field and the three sources of fields in 7.1 (checklist rows with no exercise question).
- Every statement of whether an equation is on the data sheet, including the Turning points option list in 7.13.
- The teaching behind the weaker table rows listed under "Uncertain points" above.
- The two sentences that point forward to Chapter 8 (7.10 and 7.11).
- About twenty single sentences that the checkers said could still go (lead-ins such as "Many questions give no value for one of the quantities", method tips such as "Large squares can be counted first"). Each is one line, none would save a page, and several give the reader the reason for the step that follows.

Checking. One trimmer for each section, then the lead read every removed and reworded sentence. Five independent checkers then read the original and the trimmed text of every section against its exercise, the mixed exercise, the specification list and `papers.md`; one of them also checked all 15 mixed questions, all 101 checklist rows and the summary against the trimmed teaching (no loss found). A sixth checker re-read the six places changed after that, and a seventh the one place changed after the sixth.

Restored:
- By the lead, before the checkers: in 7.14, why there is a force on the free electrons in a moving conductor (each feels a force BQv; the left-hand rule gives the direction).
- 7.2: "Move 1 kg a small distance Δr outwards … potential gradient." Without it Δr was used in g = −ΔV/Δr before it was defined.
- 7.3: "A satellite has no engine running and there is almost no air to resist it." The trimmed text said the only force on a satellite is gravity without the condition, and the same section later uses air resistance in a low orbit (7C question 9, mixed question 6).
- 7.3: the sentence on 24 hours, with "Measured against the stars it is 23 h 56 min, but exam answers use 24 h". The trimmed version gave the exam value as exact.
- 7.6: "The test charge must be small, so that it doesn't disturb the charges that produce the field." The answer to 7E question 6c credits this idea, and 7.6 and 7.7 had both cut it.
- 7.7: "Move a small charge Q a small distance Δr along a field line …" before E = ΔV/Δr, for the same reason as in 7.2.
- 7.16: "For a wave that repeats, you can also reduce the percentage uncertainty in the period without changing a setting, by measuring across more cycles." The trimmer had moved and shortened it, which dropped "without changing a setting"; 7P question 11e depends on that condition. Both paragraphs are now word for word the original.
- 7.14, reworded and not a restoration: "When a magnet moves towards a coil, the induced current repels the magnet." The trimmer's version ("the magnet is repelled") had lost the cause. The sixth checker confirmed the physics and the fit with 7N questions 7 and 13 and mixed question 8.

Changed after the last independent check: nothing in the chapter. (The seventh checker confirmed the last restoration; the build, `check_marks.py`, `verify.py` and the guard scripts were run again after it.)

`verify.py`: nine checks were removed, each because the sentence whose number it checked was cut: g = 9.81 N kg⁻¹ from GM/R² in the prose of 7.1; the 5060 s and 84 minutes of the Earth's limiting rotation period (7.3, two checks); 8.99 × 10⁹ (7.5); "only 14% of its initial value" (7.10); and the four values of the ln x table (7.11). No check of a question, an answer or a worked example was removed. 2,066 checks, no differences.

Found during the trim and not changed, because the pass may change teaching prose only:
- The "Questions to leave until Chapter 8" paragraph in the past paper tables says "question 17 of Exercise 7G and question 8 of Exercise 7E", and so does "For other chapters" above. 7E question 8 is a charged ball on a thread. The question about a nucleus is 7E question 13, and the section's own map matched Paper 2 Specimen Q13, June 2020 5.2 and June 2021 Q26 to it. The pointer should probably read question 13.
- Teaching that the weaker table rows suggest but that the original never had, so nothing was lost: what collisions in air do to a speed ratio (Paper 2 June 2023 4.3; the nearest cover is the answers to 7G question 14e and mixed question 9d); the percentage change (1 − cos θ) × 100 for a field component (Paper 3A June 2023 3.2; 7.12 gives B cos θ only); the number of readings in a constant-current charge (Paper 3A Specimen 2.5; practised in 7K question 5d, not taught in 7.8); "same amplitude, same period" when a resistance is halved (Paper 3A June 2017 2.5; the answer to 7J question 15c has it for a doubled capacitance); the period of a square wave by name (Paper 2 June 2020 4.4; the general whole-cycles method and 7P question 10b cover it); "lower input frequency" for Paper 2 June 2024 Q12; and three marking points of mixed questions 8 and 9 (the taller, narrower second pulse with equal areas; energy transferred to the air; a non-uniform field so the acceleration is not constant, which 7.2 teaches for gravity only).

Layout after the trim: no `OVER` and no `FONT MISSING`. Every page was looked at on contact sheets. Three teaching pages are under 60% full because the worked example that follows will not split: page 10 (55%), page 118 (40%: "Charging with a constant current" stands alone above a worked example with a graph) and page 153 (60%). Two side boxes now stand beside white space because the prose next to them went: the Examiner report box on reversed scales at the top of page 168 (7.11) and the Mark scheme box under the table of causes on page 263 (7.17). Neither overlaps anything.

Uncertain: the checkers took what each past paper asks from `papers.md`, not from the papers themselves. The judgement that a cut sentence is needed by no question rests on the exercises, the mixed exercise, the specification list and `papers.md`; a paper question worded very differently from its row in `papers.md` could depend on a sentence that went. Review exercise 2 was not checked against the trimmed teaching, except that one checker confirmed its first capacitor question can still be done.
