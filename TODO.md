# Chapters and deadlines

| Chapter | Ready by | Uncertain points | Status |
|---|---|---|---|
| 2 Particles and radiation | done | | usable now; finish the list below after Chapter 9 |
| 1 Measurements and their errors | 28 Dec | see "Chapter 1 notes" below | done 24 Dec (v1); the owner approved the standard |
| 3 Waves | 29 Dec | | |
| 4 Mechanics and materials | 31 Dec | | |
| 5 Electricity | 3 Jan | | |
| 6 Further mechanics and thermal physics | 5 Jan | | |
| 7 Fields and their consequences | 8 Jan | | |
| 8 Nuclear physics | 16 Jan | | |
| 9 Astrophysics | 20 Jan | | |

## Chapters 3 to 9: being written at the same time (started 24 December)
Each of these chapters is being written on its own branch, `build/ch3` to `build/ch9`, and is merged into `main` when it has passed every check. A chapter is finished only when its row in the table above says done. Until then its branch can hold unfinished work.

The branches are on the computer that started the build, not on GitHub. If a session ends before a chapter is merged, the next session should run `git branch --list "build/*"`, look at the newest commit on that chapter's branch, and carry on from there with the steps in `BUILD_BOOK.md`.

Before the chapters were started, one pass over Papers 1, 2 and 3A gave every question part to one chapter: 1,233 parts in 30 papers, and every paper's marks add up. Each chapter's `papers.md` starts from its share of that list, then reads each question and mark scheme in full. Paper 3B is all Chapter 9.

Decisions that cross chapters:
- Oscilloscope: the spec puts it in 3.7.5.5, so its questions are listed in Chapter 7. Chapter 3 teaches reading a trace as far as waves need it (period, frequency, amplitude, phase difference).
- Chapter 4 teaches how to read a micrometer and a vernier scale. Chapter 5 recaps the micrometer in the resistivity practical.
- Chapter 4 teaches the gradient of a curve from a tangent and the area under a curve. Chapters 6 and 7 recap them.

Whole book finished by the student: 27 January 2027. Papers from 2019 onwards are kept unseen for revision, so don't quote their questions to the student.

## Chapter 1 notes
77 pages, 71 questions, 463 marks. Six sections (1.1 SI units and prefixes, 1.2 Errors in measurements, 1.3 Uncertainty in a measurement, 1.4 Combining uncertainties, 1.5 Uncertainties and graphs, 1.6 Estimation and orders of magnitude) and a mixed exercise of 14. `python chapters/ch1/verify.py` recalculates every answer.

Decisions made while writing:
- Boxes labelled Mark scheme and Examiner report name the paper, year and question number, as AGENTS.md rule 9 asks, including papers from 2019 onwards. They say what earned or lost the mark and never quote the question. The owner confirmed this on 24 December ("do what Chapter 2 did", and Chapter 2 names the year of a report).
- The past paper tables list 187 questions by number and skill only.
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

## Saved for later chapters (found while writing Chapter 1)
- **Chapter 5 or 7:** Paper 2 June 2025 4.3 and Paper 3A Specimen 2.2 have no matching exercise question yet. Chapter 1 tells the student to leave them until after Chapter 7.
- **Chapter 6:** the printed key for Paper 2 Specimen Q21 looks wrong (see `chapters/ch1/papers.md`, "Mark scheme errors and oddities").
- **Chapter 8:** Paper 2 June 2023 6.1 is listed in Chapter 1's tables because one of its marks is for resolution, but it is a nuclear radius question. Chapter 1 tells the student to leave it until after Chapter 8. Match it to an exercise question there.
- **Chapter 8:** AGENTS.md rule 1 says mark schemes accept 1.67 × 10⁻²⁷ kg per nucleon. That is not safe for a mass defect: Paper 2 June 2022 6.2 does not accept it for the final marks.
- **All chapters:** the build needs the Fira Sans and Liberation Serif fonts installed on the computer (README step 2). Chapter 1's build prints `FONT MISSING` if one is absent. Chapter 2's build does not check.

## Chapter 2, still to do
- Expand the mixed exercise from 6 questions to 12-15.
- Add partly completed interaction diagrams.
- Say which equations are on the data sheet.
- Add question numbers to the examiner report boxes.
- Put spec numbers in the section headings.
- Recheck Papers 2 and 3A. Only Paper 2 June 2018 has been fully rechecked.
- Three Examiner report boxes quote June 2024 reports: annihilation ("fewer than 35%"), exchange particles ("most students named the virtual photon") and the photoelectric effect ("fewer than 12%"). AQA's website has no 2024 or 2025 reports, so these could not be checked on 24 December 2026. The owner left the choice to us. Decision: remove the three boxes when this list is done, unless the report has been published by then and they can be checked.

## Saved for Chapter 8 (nuclear)
Absorption of alpha, beta and gamma; safe handling; background count; half-life. Past paper questions: Paper 2 June 2019 Q18, Paper 3A June 2019 1.1.

## Whole book
- [ ] Review exercise after Chapter 5
- [ ] Review exercise after Chapter 9
- [ ] Chapter 2 list finished
- [ ] Merged PDF
