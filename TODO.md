# Chapters and deadlines

| Chapter | Ready by | Uncertain points | Status |
|---|---|---|---|
| 2 Particles and radiation | done | see "Chapter 2 notes" below | done; its list was finished on 24 Dec (v4) |
| 1 Measurements and their errors | 28 Dec | see "Chapter 1 notes" below | done 24 Dec (v1); the owner approved the standard |
| 3 Waves | 29 Dec | see "Chapter 3 notes" below | done 24 Dec (v1); teaching trimmed 25 Dec |
| 4 Mechanics and materials | 31 Dec | see "Chapter 4 notes" below | done 24 Dec (v1); teaching trimmed 25 Dec |
| 5 Electricity | 3 Jan | see "Chapter 5 notes" below | done 24 Dec (v1); teaching trimmed 25 Dec |
| 6 Further mechanics and thermal physics | 5 Jan | see "Chapter 6 notes" below | done 24 Dec (v1); teaching trimmed 25 Dec |
| 7 Fields and their consequences | 8 Jan | see "Chapter 7 notes" below | done 24 Dec (v1); teaching trimmed 25 Dec |
| 8 Nuclear physics | 16 Jan | see "Chapter 8 notes" below | done 24 Dec (v1); teaching trimmed 25 Dec |
| 9 Astrophysics | 20 Jan | see "Chapter 9 notes" below | done 24 Dec (v1); teaching trimmed 25 Dec |

## The whole book is built (24 December)
All nine chapters, the Chapter 2 list, both review exercises and the merged PDF are finished and on `main`. The book is 1,671 pages (1,680 before the trim pass of 25 December): Chapter 1 is 77, Chapter 2 is 59, Chapter 3 is 131, Chapter 4 is 238, Chapter 5 is 177, Chapter 6 is 223, Chapter 7 is 345, Chapter 8 is 197, Chapter 9 is 224. Chapter 5's PDF ends with Review exercise 1 and Chapter 9's with Review exercise 2. `AQA Physics textbook.pdf` is the nine PDFs joined, with a bookmark for each chapter; run `python tools/merge.py` again after any chapter is rebuilt.

**For the owner to decide.** None of these stops the student starting. The owner answered this list on 25 December, and each point now says what he answered. His messages that day also show that he is the student who will use the book, so nothing written to him should give away a question from a paper he has not sat.
1. **Length.** The owner was told "about 1,300 pages" on 24 December and accepted it ("i did not expect it to be that many but i guess alr"). The finished book was 1,680 pages. Nearly half is teaching, a third is exercise questions, and the rest is worked answers and tables. On 25 December the owner asked for explanations that are not really necessary to be removed. That is done (see "Trim pass" below) and the book is 1,671 pages. There is less to read, but the page count hardly moved, because the explanations are a small part of each chapter. To finish by 27 January the student still needs about 50 pages a day. No question has been cut, as the owner asked on 24 December. If it is still too long, the choices are his: remove worked examples that repeat a method another example already shows, or add a short list for each exercise of the questions to do first (nothing would be deleted). Both were put to him on GitHub issues 1 and 2.
2. **Paper 3B June 2025 question 3.3.** Settled. One point of its mark scheme is the wrong way round, and the chapter handles it with a note to read after sitting the paper. The owner said on 25 December that this is fine. See "Chapter 9 notes".
3. **Boxes that name unseen papers.** Chapter 6 used a stricter rule than the other chapters. See "Chapter 6 notes". The owner asked what this meant. It was explained on GitHub issue 1 on 25 December, with the recommendation to leave every box as it is. He has not answered, so nothing was changed.
4. **Chapter 2's own questions that are close to unseen papers.** Settled. The owner said on 25 December that it does not matter if questions are similar to those in unseen papers, because the book is there to train for the exam.
5. **`AGENTS.md` rule 1.** The owner said on 25 December that he has changed the rule to the specific proton and neutron masses, not a rounded nucleon mass. His edit has not reached GitHub (checked twice that day), so `AGENTS.md` here still has the old wording. It was not edited here, so that his copy does not clash when he pushes. The book follows his words: Chapter 8 and Review exercise 2 never use 1.67 × 10⁻²⁷ kg for every nucleon (see "Chapter 8 notes" and "Review exercise notes"). Two things for him to know. Chapter 2 still has two sentences that report AQA accepting 1.67 × 10⁻²⁷ kg in specific charge questions; they describe mark schemes and do not recommend the method. And the new rule has a cost in one real question: see the uncertain point on Paper 2 June 2023 6.5 in "Chapter 8 notes".
6. **The repository is public.** `BUILD_BOOK.md` says to keep it private. The owner said on 24 December that it does not matter.

How it was built: Chapters 3 to 9 were written at the same time, each on its own branch (`build/ch3` to `build/ch9`), and merged into `main` after passing every check. The branches are only on the computer that ran the build and are no longer needed.

Before the chapters were started, one pass over Papers 1, 2 and 3A gave every question part to one chapter: 1,233 parts in 30 papers, and every paper's marks add up. Each chapter's `papers.md` starts from its share of that list, then reads each question and mark scheme in full. Paper 3B is all Chapter 9.

Each finished chapter has a `notes.md` beside its `spec.md` and `papers.md`, with the full record of decisions, uncertain points and what it hands to other chapters. The sections below give the main points only.

Decisions that cross chapters:
- Oscilloscope: the spec puts it in 3.7.5.5, so its questions are listed in Chapter 7. Chapter 3 teaches reading a trace as far as waves need it (period, frequency, amplitude, phase difference).
- Chapter 4 teaches how to read a micrometer and a vernier scale. Chapter 5 recaps the micrometer in the resistivity practical.
- Chapter 4 teaches the gradient of a curve from a tangent and the area under a curve. Chapters 6 and 7 recap them.

Whole book finished by the student: 27 January 2027. Papers from 2019 onwards are kept unseen for revision, so don't quote their questions to the student.

## Trim pass (25 December)
On 25 December the owner asked for explanations that are not really necessary to be removed. The pass covers the teaching text of Chapters 3 to 9. Chapters 1 and 2 were already short and were left alone. The full-length book is kept under the tag `full-v1`.

The rule each chapter followed: a sentence of teaching stays only if something needs it. That means a specification bullet, a past paper question (from `papers.md`), an exercise question or worked example, a required practical, a statement about the data sheet, or a promise to another chapter. Scene-setting, derivations and reasons that the exam does not ask for, repeats and asides were cut. No question, answer, mark, worked example, key point or side box was changed. Each chapter's cuts were read by its lead and by independent checkers who saw the text before and after, and the main session rebuilt each chapter and reran every script.

| Chapter | Pages before | Pages after | Teaching text removed |
|---|---|---|---|
| 3 | 131 | 131 | 3.3% |
| 4 | 239 | 238 | 3.3% (7.7% of the plain paragraphs) |
| 5 | 154 | 154 | 2.9% |
| 6 | 227 | 223 | 8.4% (about 15% of the plain paragraphs) |
| 7 | 347 | 345 | 5.3% |
| 8 | 198 | 197 | 6.3% |
| 9 | 201 | 200 | 9.0% |

Chapters 5 and 9 are counted without their review exercises. The whole book went from 1,680 pages to 1,671.

The page count moves much less than the text. Nearly all of each chapter is questions, worked examples, key points, boxes, figures and answers, which the pass does not touch. A block never splits across pages, so a few lines saved usually become space at the foot of a page. The pass finished on 25 December and the merged PDF was rebuilt. A book that is shorter in pages has to come from the worked examples or the questions, which is the owner's choice: see point 1 of "For the owner to decide".

In Chapter 8 the pass also applied the owner's new rule on nucleon masses, which did change one worked example, one box and two questions. Small faults that the pass found in the full-length text and that are now gone or corrected: a mis-rounded value of Cx² in 8.3, two wrong cells of Chapter 5's checklist, and a sentence in 7.3 that gave 24 hours as exact. Gaps it found and left, because the pass adds nothing, are listed in each chapter's `notes.md` under "Trim pass (25 December)".

## Chapter 1 notes
77 pages, 71 questions, 463 marks. Six sections (1.1 SI units and prefixes, 1.2 Errors in measurements, 1.3 Uncertainty in a measurement, 1.4 Combining uncertainties, 1.5 Uncertainties and graphs, 1.6 Estimation and orders of magnitude) and a mixed exercise of 14. `python chapters/ch1/verify.py` recalculates every answer.

Decisions made while writing:
- Boxes labelled Mark scheme and Examiner report name the paper, year and question number, as AGENTS.md rule 9 asks, including papers from 2019 onwards. They say what earned or lost the mark and never quote the question. The owner confirmed this on 24 December ("do what Chapter 2 did", and Chapter 2 names the year of a report).
- The past paper tables list 188 questions by number and skill only. Paper 3A June 2023 1.1 was added to the Prefixes row on 24 December, after the whole-book check found it in no chapter's table.
- General skills that the papers test but that need later physics are not taught here. Page 66 tells the student where each one comes (for example oscilloscope traces in Chapters 3 and 7, planning experiments in Chapters 3 to 8). Later chapters must keep those promises, or page 66 must change. The full list is in `chapters/ch1/papers.md` under "General skills left for later chapters", so read that section when writing each later chapter.
- Length: 77 pages, against 45 for Chapter 2. About 32 pages are teaching, 30 are questions, 11 are answers and 6 are the summary, checklist and tables. The spec section is short, but 187 past paper questions test these skills, most of them in Paper 3A. The owner said on 24 December that the length is fine and that no question should be dropped. Do not cut questions from later chapters to save pages.
- A percentage uncertainty is quoted to 2 significant figures throughout, and answers do not say "accept 1%". Paper 3A June 2021 3.3, June 2022 3.3 and June 2025 2.3 demanded at least 2. June 2020 1.4 and June 2023 3.3 allowed 1, so 2 is the safe choice.
- Fractional uncertainty, repeatability and reproducibility by name, the uncertainty in an intercept and a worst line without error bars are practised only in the mixed exercise.

Uncertain points:
- AQA's mark schemes disagree with each other in a few places: "human error", whether resolution "increases" or gets "smaller", random error as a reason to repeat a reading, and the format of an order of magnitude. The chapter teaches the wording that is safe in all of them. The evidence is in `chapters/ch1/papers.md` under "Places where AQA documents disagree".
- Order of magnitude: the chapter says "the nearest power of ten" and does not say what to do with a value such as 4 × 10⁵, where the answer depends on the convention. No mark scheme we found settles it, so every question uses values that are clearly nearer one power.
- AQA has not published examiner reports for June 2024 or June 2025, so nothing in the chapter quotes one.
- Eight rows of the past paper tables are weaker matches than the rest: Paper 3A Specimen 1.1, June 2020 1.5, June 2020 2.7, June 2021 2.3, June 2021 3.6 and June 2023 2.1, and two plotting questions whose axes need negative values, which no exercise question uses (Paper 1 June 2025 3.1 and Paper 3A June 2020 1.6).
- Closeness to the unseen papers. Three items were too close to 2024 and 2025 questions and were rewritten (Example 11, Exercise 1C question 7, Exercise 1E question 11d). Example 11b still asks where to put a fiducial marker and why, which Paper 3A June 2020 1.1 and June 2025 4.3 also ask. It was kept because the spec names the technique. Five more practise the same type of question as an unseen paper and were left alone. The owner said on 24 December that this is not a problem, because the book is meant to train for the past papers. A near copy of an unseen question is still not allowed. The five are: 1A 3 (Paper 1 June 2023 Q7, June 2025 Q11), 1B 1 (Paper 3A June 2021 3.1), 1B 6b (Paper 3A June 2022 4.4), 1C 4a (Paper 3A June 2022 3.2) and 1E 2 (Paper 2 June 2025 Q10).

## Chapter 3 notes
131 pages, 113 questions, 740 marks. Eight sections (3.1 Progressive waves, 3.2 Longitudinal and transverse waves, 3.3 Superposition and stationary waves, 3.4 Stationary waves on strings, 3.5 Interference, 3.6 Diffraction, 3.7 Refraction and total internal reflection, 3.8 Optical fibres) and a mixed exercise of 13. Required practical 1 is in 3.4. Required practical 2 is in 3.5 (Young's slits) and 3.6 (the grating). `python chapters/ch3/verify.py` recalculates every answer. The full record is in `chapters/ch3/notes.md`.

Main points:
- Checked by blind solving of every question, a fact check of all 46 Mark scheme and Examiner report boxes, three passes for closeness to past papers, and a final check of everything changed. Nothing was changed after the last independent check.
- Trim pass (25 December): about 55 sentences of teaching went (3.3% of the teaching text). The chapter is still 131 pages, because the text was already tight. No question, answer, worked example, key point, box, figure or table changed. Three independent checkers found nothing to restore. Three more sentences were cut after that check, from the checkers' own lists, and a fresh checker passed them. Five cuts removed a small fact that no specification bullet, exercise answer or `papers.md` row uses: diffraction leaves wavelength, frequency and speed unchanged; sound needs a medium; a grating's maxima are sharper and brighter than a double slit's; X-ray crystallography; a mirror absorbs some light where total internal reflection does not. The main session searched every mark scheme for the first three and found none credited.
- Closeness: two near copies of June 2025 questions and about ten borderline items were found and replaced or rewritten. The last pass found none. Many questions still practise the same type of question as an unseen paper, which the owner allowed.
- The oscilloscope is taught in 3.1 as far as waves need it. The tables list seven oscilloscope questions and tell the student the others are in Chapter 7.
- Wording taught is the wording that every mark scheme we read credits: "superpose", "antiphase", "direction of energy transfer", "volts per division".

Uncertain points:
- Three rows of the past paper tables are weaker matches: Paper 1 June 2018 3.1, Paper 1 June 2025 2.4 and Paper 3A June 2022 1.3.
- Not checked against a published source, because the work was done without network access: the fibre constants in 3H 10, the honey figures in 3G 6 (both are given in the questions) and the spectral lines in 3F 12.
- π and μ in the handwritten working of worked examples print in a plain font, because the handwriting font has no Greek letters.
- Accept ranges for values read from figures are ours, not AQA's.

## Chapter 4 notes
238 pages (239 before the trim pass of 25 December), 180 questions, 1165 marks, 69 worked examples. Thirteen sections (4.1 Scalars and vectors, 4.2 Moments, 4.3 Motion graphs, 4.4 Uniform acceleration and free fall, 4.5 Projectile motion, 4.6 Newton's laws of motion, 4.7 Friction, drag and terminal speed, 4.8 Momentum, 4.9 Work, energy and power, 4.10 Conservation of energy, 4.11 Density, springs and elastic strain energy, 4.12 Stress, strain and how materials behave, 4.13 The Young modulus) and a mixed exercise of 15. Required practical 3 is in 4.4 and required practical 4 is in 4.13. `python chapters/ch4/verify.py` recalculates every answer and every printed line of working, and checks that every past paper question in `papers.md` is in exactly one table row. The full record is in `chapters/ch4/notes.md`.

Main points:
- Checked by blind solving of every question in two stages, a re-check of each fix by the same checker, a fact check of all 92 Mark scheme and Examiner report boxes, and three rounds for closeness to the June 2019 to June 2025 papers. No wrong final answer was left, and the last round found nothing.
- Closeness: ten near copies of unseen questions, about nine close items and two worked examples were found and rewritten. No question was dropped. Thirteen boxes and three teaching passages were reworded or cut for the same reason.
- Changed after the last independent check: the opening sentence of 4E question 5, which shared a run of 14 words with Paper 1 June 2024 Q21 (the numbers and the answer are the same), and one note in `papers.md`. The main session made both changes and reran the build and every script.
- Trim pass (25 December): the teaching text is 3.3% shorter (7.7% of the plain paragraphs) and the chapter is 238 pages, not 239. No question, answer, mark, worked example, key point, box or practical block changed. Two figures went (a tilted block toppling, which is not on the specification) and one table (tension against angle in 4.1). Four independent checkers had three sentences put back (one in 4.5, two in 4.4). A fifth passed everything changed after them, and nothing changed after that. Three groups of checks in `verify.py` that looked only for cut text were removed.
- The past paper tables list 276 question parts: 168 with this chapter as the main physics and 108 from other chapters that use it.
- This chapter teaches the micrometer and the vernier scale, the gradient of a curve from a tangent, the area under a curve and the curve of best fit in full. Later chapters recap them.

Uncertain points:
- Four items are still close to an unseen question without being near copies: 4H 14 (Paper 1 June 2025 6.2), 4I 9 (June 2023 2.3), 4M 11b and Example 69 (both Paper 3A June 2022 2.2). About 20 more practise the same type of question as an unseen paper, which the owner allowed. The list is in `notes.md`.
- Six rows of the past paper tables became weaker matches because of the closeness rewrites: Paper 1 June 2020 4.2 and 4.4, June 2021 4.4, June 2021 5.5, June 2022 3.3 and June 2025 6.2. The exact demand is now taught but not asked. For June 2025 6.2 that is only partly true: the teaching covers finding the scale of the axis, and labelling the axis is shown only in the answer figure to 4H 14b. Other weak rows are listed in `notes.md`.
- The closeness searches were by keyword, so a question worded very differently could have been missed.
- Ethical transport design: AQA has never set a "discuss the ethics" question, so the marking of 4H 13e and 4L 9e is our reading of the specification.
- Accept ranges for values read from graphs and drawings are ours, not AQA's.
- After the trim, page 70 (Exercise 4E, questions 11 and 12) is about 37% full, because question 13 will not fit under it.

## Chapter 5 notes
154 pages, 110 questions, 794 marks (the PDF is 177 pages, because Review exercise 1 follows the chapter's answers). Eight sections (5.1 Current, potential difference and resistance, 5.2 Current-voltage characteristics, 5.3 Resistivity, 5.4 Temperature, thermistors and superconductors, 5.5 Series and parallel circuits, 5.6 Energy and power, 5.7 The potential divider, 5.8 Emf and internal resistance) and a mixed exercise of 14. Required practical 5 is in 5.3 and required practical 6 is in 5.8. `python chapters/ch5/verify.py` recalculates every answer and checks that every past paper question in `papers.md` is in exactly one table row. The full record is in `chapters/ch5/notes.md`.

Main points:
- Checked by blind solving of every question (no wrong final answer found), two fact checks, two passes for closeness to the June 2019 to June 2025 papers, and a blind re-solve after each of three rounds of fixes. The last came back clean.
- Closeness: 21 items were judged too close to an unseen question and rewritten, and boxes that reproduced a whole mark scheme were cut to one point. Twelve items practise the same type of question as an unseen paper and were left, as the owner allowed.
- Changed after the last independent check: the first sentence of 5D 9f, a line break in the answer to 5H 12d, and one table row. 5D 9f (a constant from two resistances) was added late. The main session compared it with Paper 1 June 2024 6.2: the same type of step, with a different equation, context and numbers.
- The past paper tables list 179 question parts: 94 with electricity as the main physics, 79 from other chapters that need electricity, and 6 general-skill parts.
- An equation that links resistance and temperature is always given in the question, because none is on the specification.
- Trim pass (25 December): the teaching text is 2.9% shorter and the chapter is still 154 pages. No question, answer, worked example, key point, box or figure changed. One table went (typical critical temperatures in 5.4). Three independent checkers found nothing to restore, a fourth passed the three small changes made after them, and a fifth checked that Review exercise 1 needs nothing that was cut. Page 67 is now under half full, because the next question will not fit under it. Changed after the last independent check, by the main session: two cells of the coverage checklist that were wrong before the trim (the 5.1 row now names the first three key points, and Example 25 is no longer listed for ratios, because it uses none).

Uncertain points:
- AQA's documents disagree in eight places (listed in `chapters/ch5/papers.md`). The chapter teaches the wording that is safe in all of them.
- Five rows of the past paper tables are weaker matches: Paper 3A June 2025 4.1, Paper 1 June 2019 7.2, Paper 3A June 2024 1.8, Paper 1 June 2023 Q29 and Paper 1 June 2024 6.2.
- Chapter 5's tables promise that natural log graphs and log-log graphs are taught in Chapter 7. Checked when Chapter 7 was finished: they are in 7.4, 7.10 and 7.11.

## Chapter 6 notes
223 pages (227 before the trim pass of 25 December), 164 questions, 1064 marks, 77 worked examples. Ten sections (6.1 Circular motion, 6.2 Simple harmonic motion, 6.3 Mass-spring systems and the simple pendulum, 6.4 Energy and damping in oscillations, 6.5 Forced vibrations and resonance, 6.6 Thermal energy transfer, 6.7 The gas laws and absolute zero, 6.8 The ideal gas equation, 6.9 The kinetic theory model, 6.10 Molecular speeds, kinetic energy and temperature) and a mixed exercise of 15. Required practical 7 is in 6.3 and required practical 8 is in 6.7. `python chapters/ch6/verify.py` recalculates every answer (1165 checks; three that looked only for a sentence cut in the trim pass were removed) and checks that every past paper question in `papers.md` is in exactly one table row. The full record is in `chapters/ch6/notes.md`.

Main points:
- Checked by blind solving of every question in two stages (no wrong final answer), three fact checks of every Mark scheme and Examiner report box and every data sheet claim, and further checks by fresh checkers of everything changed after each round. The last checker compared the whole text of the final full-length PDF with the one it had judged.
- Closeness: one question that was a near copy in context, about ten parts that repeated an unseen part and three worked examples were rewritten. 42 questions and three worked examples practise the same type of question as an unseen paper and were left, as the owner allowed. The list is in `notes.md`.
- **Boxes, and a point for the owner.** Chapter 6 applied a stricter rule than the other chapters to boxes that name a paper from June 2019 onwards: such a box may not show what the question asked or hand over any creditworthy piece of its answer, and gives one marking point only. 32 of its 78 boxes were deleted or became Watch out boxes that name no paper. The other chapters follow the rule the owner chose on 24 December ("do what Chapter 2 did": name the paper, say what earned or lost the mark, never quote the question), so they may hold boxes that Chapter 6's pass would have cut. The rule is written out in `chapters/ch6/notes.md` in case the owner wants it applied to the whole book.
- Changed after the last independent check: one Examiner report box in 6.10 and eight notes in `papers.md`, which quoted AQA's reports word for word and were paraphrased by the main session.
- Trim pass (25 December): the teaching text is 8.4% shorter (about 15% of the plain paragraphs) and the chapter is 223 pages, not 227. No question, answer, mark, worked example, key point or box changed. Three figures and three tables that no question uses are no longer shown: the change-in-velocity diagram in 6.1, Barton's pendulums in 6.5 and the particles in three states in 6.6; the table of the three states and the list of specific heat capacities in 6.6, and the gas laws as special cases of pV = nRT in 6.8. Three checkers read the shortened text and had seven sentences put back, a fourth confirmed those, and a fifth looked at every page. The only change after the last check of the text was one layout setting in 6.5 (no word changed).
- The past paper tables list 166 question parts with Chapter 6 as the main physics and 44 from other chapters. The main session checked by script that all 164 first-pass questions for this chapter are in its tables.
- Chapter 1's promises that name Chapter 6 are kept: the tangent and the area under a curve are recapped in 6.2 and 6.8, and a curve of best fit is drawn and extended in 6.4 and 6.7.
- Damping as "the same fraction each cycle" is taught as a model that a question must give. The phase difference between a driver and a driven oscillator takes half a page of 6.5 and is labelled as not listed in the specification.

Uncertain points:
- The printed key for Paper 2 Specimen Q21 is wrong (it prints C; the physics gives D). The past paper page tells the student so.
- AQA's documents disagree in 13 places, and 43 mark scheme errors or oddities are listed in `chapters/ch6/papers.md`. The chapter teaches the wording that is safe in all of them.
- Weaker table rows: Paper 2 June 2023 2.2, June 2025 2.4, June 2019 Q10, June 2022 Q12, June 2024 5.3 and June 2019 2.2; Paper 3A June 2018 3.3 and June 2022 4.6; Paper 1 June 2024 6.2. Paper 3A June 2025 4.1 and 4.2 have no exercise question here; the chapter sends the student to Chapter 4 section 4.13. No chapter has an exercise question on 4.2 (the circumference of a circle from a measured diameter).
- Not checked against a published source, because there was no network access: the values given in questions for real materials and gases, and the names and dates in the history tables of 6.9. Every such value is given in its question.
- Accept ranges for values read from figures are ours, not AQA's.
- 18 teaching and question pages and two answer pages are less than two-thirds full, because a block would not split. Pages 35, 144, 171 and 211 are under half full.

## Chapter 7 notes
345 pages (347 before the trim pass of 25 December), 255 questions, 1582 marks. Seventeen sections (7.1 Gravitational fields, 7.2 Gravitational potential, 7.3 Orbits of planets and satellites, 7.4 Logarithmic graphs and power laws, 7.5 Coulomb's law, 7.6 Electric field strength, 7.7 Electric potential, 7.8 Capacitance and energy stored, 7.9 The parallel plate capacitor, 7.10 Capacitor charge and discharge, 7.11 Required practical 9: finding a time constant, 7.12 Magnetic flux density, 7.13 Moving charges in a magnetic field, 7.14 Magnetic flux and electromagnetic induction, 7.15 The rotating coil and the search coil, 7.16 Alternating currents and the oscilloscope, 7.17 The transformer) and a mixed exercise of 15. Required practical 9 is Section 7.11, required practical 10 is in 7.12 and required practical 11 is in 7.15. `python chapters/ch7/verify.py` recalculates every answer (2,066 checks; nine that tested a number in a cut sentence were removed). The full record is in `chapters/ch7/notes.md`.

Main points:
- Checked by blind solving of every question (no wrong final answer or multiple-choice key was found in any round), a fact check of about 130 Mark scheme and Examiner report boxes, a check of every changed item after each of two rounds of fixes, a check of the summary, checklist and tables by four checkers, and a check of all 65 statements about the data sheet.
- Closeness was by far the commonest fault. About 80 questions and worked examples followed a real question too closely, most of them June 2019 to June 2025 questions, and were replaced or rewritten. No question was dropped. Ten cases were judged far enough from the source and left; they are listed in `notes.md`.
- Changed after the last independent check: two sentences that repeated AQA wording, reworded by the main session (the opening of 7G question 12 and one Examiner report box in Section 7.6), and five notes in `papers.md` paraphrased for the same reason.
- The past paper tables list 358 question parts: all 322 with this chapter as the main physics, 28 from other chapters whose marks need a skill taught here, and 8 Paper 2 nuclear questions that the student is told to leave until Chapter 8. Chapter 8's tables list those eight.
- Promises from other chapters are kept. The oscilloscope as a voltmeter, peak, peak-to-peak and rms values are in 7.16, and the oscilloscope questions Chapter 3 left are in the tables. Log scales and log-log graphs are in 7.4, natural log graphs in 7.10 and 7.11. The tangent and the area under a curve are recapped in 7.2, 7.7, 7.10 and 7.14. The main session checked by script that every past paper question one chapter sends to another is in that chapter's tables.
- Wording taught is the wording every mark scheme we read credits, for example "induced emf" in Lenz's law and Faraday's law, and "fewer volts per division" in place of "increase the Y-gain".
- "Not on the data sheet" means not in the part of the data sheet for this topic. The Turning points option list prints r = mv/Be and ½mv² = eV, and Section 7.13 says so.
- Trim pass (25 December): the teaching text is 5.3% shorter and the chapter is 345 pages, not 347. No question, answer, worked example, key point, box, figure or practical changed. Two small tables went (the section plan in 7.1 and four values of ln x in 7.11). Five checkers read every section against its exercise, the mixed exercise, the checklist and `papers.md`, and seven sentences were put back. A sixth re-read the places changed after that and found one fault (the 24-hour period in 7.3), and a seventh confirmed the fix. Nothing was changed after the last check. The passage on why gravity and not the electric force controls the planets is no longer in the chapter; no question, specification point or paper row needs it. Found and left: the paragraph "Questions to leave until Chapter 8" sends the student to 7E question 8 (a charged ball on a thread) to practise the force between two charges. 7E question 13, about a nucleus, is the closer match.

Uncertain points:
- AQA's documents disagree or contain faults in about 60 places (listed in `chapters/ch7/papers.md`). The chapter teaches the answer that is right and safe in each case and never repeats the fault.
- Weaker table matches, where the skill is taught but the listed questions practise only part of it: Paper 2 June 2023 3.4 and 4.3, Specimen 2.4, June 2018 3.5, June 2021 1.2, 1.5 and 5.4, June 2022 Q17, June 2024 2.4 and June 2020 4.4; Paper 3A Specimen 2.5, June 2017 2.5 and 2.6, June 2020 2.6, June 2021 1.5 and 3.5, June 2023 3.2, 3.4, 3.5 and 3.6.
- Three checklist rows have no exercise question (the definition of a force field, the three sources of fields, plotting field patterns with conducting paper).
- Not checked against a published source, because there was no network access: the real-world values used as question data (planets, satellites, accelerators, power lines). Every value a question needs is given in the question.
- Accept ranges for values read from figures are ours, not AQA's.

## Chapter 8 notes
197 pages (198 before the trim pass of 25 December), 122 questions, 840 marks, 78 worked examples. Nine sections (8.1 Rutherford scattering, 8.2 Alpha, beta and gamma radiation, 8.3 The inverse-square law for gamma radiation, 8.4 Radioactive decay, 8.5 Decay graphs, models and uses, 8.6 Nuclear instability, 8.7 Nuclear radius, 8.8 Mass and energy, 8.9 Induced fission and safety) and a mixed exercise of 15. Required practical 12 is in 8.3. `python chapters/ch8/verify.py` recalculates every answer and checks that every question in `papers.md` is in a past paper table. The full record is in `chapters/ch8/notes.md`.

Main points:
- Checked by blind solving of every question by six checkers, two fact checks, a re-check of everything that changed, and two more checks of only what had changed since the one before. No checker found a wrong final answer, unit or mark count at any stage.
- Closeness: two worked examples were near copies of unseen questions and eleven questions were too close in one part. All were rewritten. Two whole questions (8C 9 and Mixed 13) share a setting and order of ideas with an unseen question, with different data and demands; the last checker judged both acceptable.
- Changed after the last independent check: five small wording changes (the accept range in 8C 9b, one sentence on page 41, one reason in the answer to Mixed 13e, a note in the answer to 8H 4b, one table label), and two notes in `papers.md` that the main session paraphrased because they repeated an examiner report's wording.
- A mass difference is always worked in u and converted once with 931.5 MeV. Every density and total mass uses the data sheet's separate proton and neutron masses (1.673 × 10⁻²⁷ kg and 1.675 × 10⁻²⁷ kg), and the chapter never recommends 1.67 × 10⁻²⁷ kg per nucleon. This was changed on 25 December for the owner's new rule 1: the Watch out box and Example 60 in 8.7 (tin-120, now 2.21 × 10¹⁷ kg m⁻³), 8G question 9e and Mixed question 14. A fresh checker solved all three from the question text alone and agreed with every value, unit and mark.
- The uncertainty in a count, ±√N, is taught once and labelled as from AQA's practical handbook. No mark scheme uses it, so a question that needs it states it.
- Trim pass (25 December): the teaching text is 6.3% shorter and the chapter is 197 pages, not 198. Apart from the nucleon mass change above, no question, answer, mark, worked example, key point or box changed. One table went (illustrative background counts in 8.2). Three checkers found no lost mark and had seven passages put back. Two narrower checks followed the two rounds of fixes, and the lead changed nothing after the last. One sentence in 8.3 was reworded, not restored: four values of Cx² printed there before the trim are gone, because one was mis-rounded and none could be reproduced from the printed table. Changed by the main session after the last independent check: one sentence added to the Watch out box in 8.7 (give a density to 3 significant figures), for the reason in the uncertain point on Paper 2 June 2023 6.5.

Uncertain points:
- Facts from memory, not checked against a published source because there was no network access: the nuclear masses, the table of measured radii, half-lives, decay modes, the carbon-14 activity of living things and the reactor facts in 8.9. Two checkers agreed with them, and the main session checked five of the masses and six of the half-lives from its own knowledge.
- Some question data are invented to give clean physics, for example the radii in 8G 9 and the caesium ratio in the 8.4 challenge. The list is in `notes.md`.
- Paper 2 June 2022 6.2: the mark scheme prints two accepted ranges far apart, one marked as still to be confirmed. The chapter never prints the lower one. The owner said on 25 December that he has changed `AGENTS.md` rule 1 to the separate proton and neutron masses, and the chapter follows that. His edit has not reached GitHub, so `AGENTS.md` here still has the old wording.
- Paper 2 June 2023 6.5 is the one past paper question that calculates a nuclear density, and its mark scheme uses 1.67 × 10⁻²⁷ kg for every nucleon. With the separate masses the answer is accepted to 3 significant figures, and its rounding to 2 significant figures is the value the mark scheme refuses. With the rounded mass the 2 significant figure answer was the accepted one. This is a cost of the new rule 1. The Watch out box in 8.7 now tells the student to give 3 significant figures. The main session read the mark scheme and worked the question both ways.
- Weaker table matches: Paper 2 June 2023 7.2, Paper 3A June 2025 3.4 and Paper 2 June 2023 4.3.
- Choosing the scales for a log-log graph on a blank grid rests on Chapter 7. References to Chapters 4, 6 and 7 were checked against the finished chapters in the whole-book pass and are right.
- Seventeen pages are less than two-thirds full, because a worked example or a graph question would not split.
- The Chapter 8 lead wrote a script that finds worked examples where two pointer lines run together (it found five in Chapter 8, all fixed). A check of the same kind was then run on every chapter: see "Whole book".

## Chapter 9 notes
200 pages (201 before the trim pass of 25 December), 145 questions, 1077 marks, 69 worked examples (the PDF is 224 pages, because Review exercise 2 follows the chapter's answers). Twelve sections (9.1 The refracting telescope, 9.2 Reflecting telescopes and aberrations, 9.3 Resolving power, collecting power and detectors, 9.4 Telescopes for other wavelengths, 9.5 Magnitudes and distances, 9.6 Black-body radiation and stars, 9.7 Spectral classes, 9.8 The Hertzsprung-Russell diagram, 9.9 Supernovae, neutron stars and black holes, 9.10 The Doppler effect and binary stars, 9.11 Hubble's law, the Big Bang and quasars, 9.12 Exoplanets) and a mixed exercise of 14. The option has no required practicals. `python chapters/ch9/verify.py` recalculates every answer and checks that every Paper 3B question part in `papers.md` is in exactly one table row. The full record is in `chapters/ch9/notes.md`.

**Settled by the owner on 25 December ("thats fine"): Paper 3B June 2025 question 3.3.** One point of its mark scheme is the wrong way round, and the chapter teaches the accepted physics. The main session read the question paper and the mark scheme and confirms it. The detail is left out here, because the owner is the student and has not sat the paper; it is in the note itself. What the chapter does now: a three-sentence note at the end of the chapter's own answers (page 200, just before Review exercise 2), headed "A note to read only after you have sat Paper 3B June 2025", and a sentence under the past paper tables (page 166) that sends the student there before marking the question. The other choices were to take both out and tell the student in person, or to leave them. The owner said to leave them as they are.

Main points:
- Checked by blind solving of every question in two stages, a fact check, two checks of every row of the checklist and tables, and five passes for closeness to the June 2019 to June 2025 papers. No blind check found a wrong final answer in a section. The mixed exercise, summary and checklist had five errors at first; all were fixed and checked again.
- The past paper tables list all 141 question parts of the ten Paper 3B papers (350 marks).
- Closeness: 14 near copies of unseen questions and about 30 close items were found and rewritten. No question was dropped. The last pass found no near copy.
- Changed after the last independent check: the wording and position of the June 2025 note, an accept note in the answer to 9H 4d and one sentence in the answer to 9F 13b (by the chapter's lead); and three sentences that repeated AQA wording, reworded by the main session: the opening of the worked example on the path of a star like the Sun in 9.8 (Paper 3B June 2019 3.3), one Examiner report box in 9.2 and one note in `papers.md`.
- Lenses are taught from nothing in 9.1, because no other chapter teaches them.
- Nine questions are marked by levels, so `tools/check_marks.py` prints nine expected `CHECK` lines (eleven with Review exercise 2 attached).
- Trim pass (25 December): the teaching text of all twelve sections is 9.0% shorter and the chapter is 200 pages, not 201. No question, answer, worked example, key point or box changed. Two figures (the far point in 9.1, collecting areas in 9.3) and the escape velocity table in 9.9 went with their paragraphs. Four checkers read every cut and had the sentences they asked for put back. A fifth read the changes made after that, and nothing in the chapter changed afterwards. Twelve checks in `verify.py` that tested cut sentences were removed. Two mismatches that were there before the trim were left, because the pass adds nothing: 9.5 does not say that the parallax angle is half the whole shift (the answer to Mixed 10 does), and the answer to Mixed 6 credits a massive star's path to the supergiant region, which 9.8 does not describe.

Uncertain points:
- AQA's documents are wrong or disagree in many places (listed in `chapters/ch9/papers.md`). The chapter teaches the wording that is safe in all of them. The ones that matter most: normal adjustment, the Cassegrain mirrors, "brightness", and the sign of z.
- Weaker table matches, mostly made weaker by the closeness rewrites: Paper 3B June 2018 2.3 and June 2023 question 4 (deciding whether two stars are a binary: taught in Example 36, not asked), June 2017 4.1 and June 2020 3.2 (choosing both scales for a type 1a light curve), June 2024 1.2, 1.3, 2.2 and 4.1, June 2025 4.1, June 2019 3.5 and June 2020 3.3.
- Not checked against a published source, because there was no network access: the sizes and distances of real objects in questions, and the history in Mixed question 12.
- Accept ranges for values read from graphs are ours.
- Seven pages are well under two-thirds full (19, 77, 91, 118, 122, 159, 167) and five more are just under (18, 40, 75, 124, 164), because a block would not split. The trim shortened the text by about four pages of height but saved one page, so more pages end with a gap.

## Saved for later chapters (found while writing Chapter 1)
- **Chapter 5 or 7:** settled. Paper 3A Specimen 2.2 and 2.3 need only Chapter 5 physics and are practised in 5A question 7. Paper 2 June 2025 4.3 is a gravitational fields question and belongs to Chapter 7. Chapter 1 still tells the student to leave both until after Chapter 7, which is safe but later than needed for the specimen question.
- **Chapter 6:** settled. The printed key for Paper 2 Specimen Q21 is wrong (it prints C and the physics gives D). Chapter 6's past paper page tells the student so in one sentence.
- **Chapter 8:** settled. Paper 2 June 2023 6.1 is in Chapter 8's tables, matched to 8G question 6.
- **Chapter 8:** AGENTS.md rule 1 says mark schemes accept 1.67 × 10⁻²⁷ kg per nucleon. That is not safe for a mass defect: Paper 2 June 2022 6.2 does not accept it for the final marks. Chapter 8 teaches this. Since 25 December Chapter 8 uses the separate proton and neutron masses everywhere, as the owner's new rule 1 asks. His edit to `AGENTS.md` has not reached GitHub.
- **All chapters:** the build needs the Fira Sans and Liberation Serif fonts installed on the computer (README step 2). Chapter 1's build prints `FONT MISSING` if one is absent. Chapter 2's build does not check.

## Chapter 2 notes
The list that was here is finished (24 December). The chapter is now 59 pages, 92 questions, 553 marks (it was 45 pages, 70 questions, 363 marks), and the PDF is v4. `python chapters/ch2/verify.py` recalculates every answer (721 checks). The full record is in `chapters/ch2/notes.md`.

What was done:
- Mixed exercise: 14 questions (was 6). The first six are unchanged.
- Partly completed diagrams: interaction diagrams (2D 8, 9), photoelectric graphs (2F 9, 10), energy levels and spectra (2G 10, 12) and electron diffraction (2H 9). Each answer shows the finished figure.
- Every equation, constant and table says whether it is on the data sheet. Every box that cites a mark scheme or report names the paper and question. Every section heading has its spec number.
- Papers 1, 2 and 3A were read again in full. The tables now list 133 questions (12 more). 22 questions were added for skills with no practice, at the end of each exercise, so no existing question number changed.
- The three boxes that quoted June 2024 examiner reports: the statistics were removed, because AQA has published no 2024 or 2025 report. Two became Mark scheme boxes (Paper 1 June 2024 2.4 and 1.4) and one became a Watch out box.

Changes to the pages that were already there:
- The whole chapter had a blind check for the first time. No printed final answer was wrong.
- Ten small changes were made, each listed with its evidence in `notes.md`: a missing assumption or value added (2C 3, Example 22, 2F 5e, Mixed 5c); an ambiguity removed (2E challenge b, 2G 3); wording made safe against the mark schemes (answers to 2D 3b and 2D 7b, "strong nuclear force", "neutron-rich"); two table labels changed; and one intermediate value in the 2A challenge answer (1.67 is now 1.68 × 10⁻²⁶ kg, from unrounded working; the final answer is the same).

For the owner to decide (left as written):
- Some existing questions are close to a question in an unseen paper. The closest are 2C 8 (Paper 1 June 2024 2.3, 2.4), 2G 6a and 6b (June 2025 8.1, 8.2), Example 16 with 2D 5a (June 2024 1.4), Example 9 with 2B 6a (June 2022 2.2) and 2H 3 (June 2023 Q13). The full list is in `notes.md`.
- The row labels "Strangeness" and "Weak decays" in the past paper tables hint at the first mark of an unseen question.

Uncertain points:
- Seven rows of the past paper tables are fair or weak matches (listed in `chapters/ch2/papers.md`). Paper 1 Specimen 1.5 is the weak one: its safety argument belongs to Chapter 8.
- Six new questions were rewritten because a checker judged them too close to an unseen paper. After that every new question was classed as the same type or distinct.
- 2D 9 uses an interaction the specification does not name (a neutrino and a neutron). The student needs only the charge at each junction.
- Data in the new questions were recalled, not looked up (lithium lines, positronium levels, beta energies). The answers depend only on the values printed in the questions.
- Some marking points and accept ranges in new answers are ours, where AQA's nearest questions are multiple choice.
- Changed after the last independent check: one sentence on the answers page about 1.67 × 10⁻²⁷ kg, one sentence in the answer to 2F 9d, two table cells and the position of one empty box in the 2D 8a figure.
- Chapter 2's build still does not print `FONT MISSING`.

## Saved for Chapter 8 (nuclear)
Done. Absorption of alpha, beta and gamma, safe handling and the background count are in 8.2, and half-life is in 8.4. Paper 2 June 2019 Q18 and Paper 3A June 2019 1.1 are in Chapter 8's tables.

## Whole book
- [x] Review exercise after Chapter 5
- [x] Review exercise after Chapter 9
- [x] Chapter 2 list finished
- [x] Notation, colours and headings match in every chapter
- [x] Merged PDF

### Whole-book checks (24 December)
Run by script from the main session on the finished book:
- Every one of the 1,233 question parts of Papers 1, 2 and 3A is in at least one chapter's past paper tables, and all 141 parts of Paper 3B are in Chapter 9's. One part was in none (Paper 3A June 2023 1.1) and was added to Chapter 1.
- Every past paper question that one chapter sends the student to another chapter for is in that chapter's tables (12 groups of questions).
- Every skill that Chapter 1 page 66 promises for a later chapter is taught there.
- Every section or exercise of another chapter that a chapter names exists.
- The stylesheet is the same in all nine chapters, every chapter has the same standard headings, and every section heading carries its spec number. Notation matches (× 10 for powers of ten, "pd", "(1)" for a mark). Chapter 4 had "p.d." in six places and was changed. Chapter 9 keeps "ionized" in one table, which is the specification's own spelling.
- `verify.py` gives 0 differences for all nine chapters, and `tools/check_marks.py` gave only the expected lines for levels-marked questions at each chapter's last build.
- All of the checks above were run again on 25 December on the trimmed book, with the same results.

Known and left:
- **Pointer lines in worked examples.** In some worked examples two of the red pointer lines run close together or share a short stretch, which makes them a little harder to follow. Nothing is hidden or wrong. It comes from the helper that draws them, which Chapter 2 also uses, and it was not changed. The examples are: Chapter 1: 2, 25, 28, 30. Chapter 2: 19. Chapter 3: 1, 13, 32. Chapter 4: 1, 5, 9, 10, 13, 27, 29, 34, 38, 39, 44, 64. Chapter 5: 9, 13, 49. Chapter 6: 7, 8, 15, 17, 27, 35, 58, 64. Chapter 7: 28, 40, 43, 76, 77, 78, 79. Chapter 8: 16, 66. Chapter 9: 28, 40, 67.
- The whole-book checks are by script and by keyword. They show that a named section or table entry exists, not that every sentence about another chapter is right. The main session read Chapter 8's sentences about Chapters 4, 6 and 7 and found them right.

### Review exercise notes
Both exercises sit after the answers of their chapter, with their own answers after them, and are recalculated by that chapter's `verify.py`. Neither names a past paper or says what a mark scheme credits.

**Review exercise 1 (end of Chapter 5; Chapters 1 to 5):** 30 questions, 210 marks (10 multiple choice, 16 structured, 2 in the style of Paper 3A, 2 marked by levels). With it Chapter 5 is 177 pages, 140 questions and 1,004 marks.
- Checked by blind solving in six rounds, a fact check, and a comparison with the final text of Chapters 1 to 5. The last check found nothing, and nothing was changed after it.
- The comparison with the chapters found seven questions or parts that repeated a chapter question (two of them created by the questions added to Chapter 2 on the same day). All were replaced.
- It is more mixed than a real paper. A study of Papers 1 and 3A found that a question joining two physics chapters is uncommon, so the introduction says so.
- Not checked against a published source, because there was no network access: curium-244 as an alpha source and its alpha energy, antiprotons stopping in liquid hydrogen, and the two graphite spacings. Every value is given in its question.

**Review exercise 2 (end of Chapter 9; Chapters 1 to 9):** 30 questions, 241 marks (10 multiple choice, 16 structured, 2 in the style of Paper 3A on required practicals 7 and 9, 2 marked by levels). Most of the weight is on Chapters 6 to 9. With it Chapter 9 is 224 pages (225 before the trim pass), 175 questions and 1,318 marks.
- Checked by blind solving in four rounds, an arithmetic check of all 30 answers, a fact check against every paper from June 2019, and a comparison with the final text of all nine chapters. Every fix had its own independent check, and nothing in the exercise was changed after the last one.
- One wrong value was found and corrected along the way (the energy released in question 13e). No blind check found another wrong final answer.
- Closeness: one multiple-choice question was too close to two unseen papers and was replaced. Twelve questions or parts repeated a chapter question, worked example or challenge (three of them from Chapter 6) and were rewritten or replaced, and question 8 was given new data.
- Partial overlaps with chapter questions were judged acceptable and kept: 25a and 25b (Chapter 7 mixed question 10), 23 (9I question 3), 21a and 21b (7C question 9), 24a and 24b (8B question 10) and 11a to 11c (6A question 10). The first mark of 15c is the same demand as Paper 2 June 2019 2.4, in a different setting.
- Not confirmed: the searches for repeats and near copies of the three questions written last (1, 7 and 15) were by keyword. The nuclear data in question 13 are from memory. Every value is given in its question.
- Changed by the main session after the exercise was attached: one sentence on Chapter 9's past paper page, which now says the June 2025 note is at the end of the chapter's own answers, just before Review exercise 2.
- Changed on 25 December for the owner's new rule 1 (separate proton and neutron masses, never 1.67 × 10⁻²⁷ kg for every nucleon): the answers to questions 13 and 23d. In 13b the total kinetic energy is now 3.02 × 10⁻¹¹ J and 189 MeV (was 3.01 and 188). The accepted range and every other final answer are the same, and no question text or mark changed. One agent made the change and reran the exercise's checks (0 differences). The main session checked the arithmetic by hand. No independent checker has seen it.

