# Build the whole book

Start or resume by typing `/build-book` in Claude Code. The job spans many sessions. `TODO.md` is the record of progress, so update it and commit after every section.

## 0. Setup (once)
1. `npm install`, then `pip install playwright pypdf`.
2. If `papers/` has no PDFs, run `papers/download.bat` (on a Mac or Linux, download the same links another way). The PDFs may land in a subfolder. That's fine.
3. `python tools/papers_to_text.py` makes searchable text in `papers/txt/`. Open the PDF itself when a question has a diagram, or when symbols look wrong in the text.
4. Build Chapter 2 (`python chapters/ch2/build.py`) and look at the PDF. This is the standard to match.

## 1. Order
1, 3, 4, 5, 6, 7, 8, 9, then the Chapter 2 list in `TODO.md`, then the whole-book steps below. The student reaches the chapters in that order.

## 2. For each chapter
1. **Spec:** get the exact wording for the chapter from AQA's 7408 specification on aqa.org.uk. List every bullet, maths skill and practical skill in `chapters/chN/spec.md`. Don't write from memory.
2. **Papers:** find every question on the chapter in Papers 1, 2, 3A and 3B, with its mark scheme. List them in `chapters/chN/papers.md` with the skill tested and the marking points in your own words. Read AQA's reports on the examination for common errors.
3. **Plan:** group related spec points into sections.
4. **Write:** copy `chapters/ch2/build.py` to `chapters/chN/build.py`, keep the helpers, CSS and PDF code, and replace the content. Work one section at a time, build, look at the pages, commit.
5. **Check yourself:** do every check in `AGENTS.md`. Put the separate solutions in `chapters/chN/verify.py`. Run `python tools/check_marks.py` straight after a build.
6. **Independent check:** start a new subagent that has not seen the writing. Give it the PDF, `spec.md`, `papers.md` and the mark schemes. It must solve every question before looking at the answers, then report wrong answers, missing assumptions, off-spec content, spec gaps, wrong wording and layout faults.
7. **Fix** everything it finds, rebuild, and repeat step 6 until it finds no errors.
8. Mark the chapter done in `TODO.md`, record anything uncertain there, commit and push. The student uses it straight away.

## 3. Spec map (confirm against the live spec)
| Chapter | Spec | Required practicals |
|---|---|---|
| 1 Measurements and their errors | 3.1.1-3.1.3 | |
| 2 Particles and radiation | 3.2.1.1-3.2.1.7, 3.2.2.1-3.2.2.4 | |
| 3 Waves | 3.3.1.1-3.3.1.3, 3.3.2.1-3.3.2.3 | 1 stationary waves on a string; 2 Young's slits and diffraction grating |
| 4 Mechanics and materials | 3.4.1.1-3.4.1.8, 3.4.2.1-3.4.2.2 | 3 g by free fall; 4 Young modulus |
| 5 Electricity | 3.5.1.1-3.5.1.6 | 5 resistivity; 6 emf and internal resistance |
| 6 Further mechanics and thermal physics | 3.6.1.1-3.6.1.4, 3.6.2.1-3.6.2.3 | 7 simple harmonic motion; 8 Boyle's and Charles's laws |
| 7 Fields and their consequences | 3.7.1-3.7.5 | 9 capacitor charge and discharge; 10 force on a wire; 11 search coil |
| 8 Nuclear physics | 3.8.1.1-3.8.1.8 | 12 inverse-square law for gamma |
| 9 Astrophysics (option) | 3.9.1-3.9.3 | |

Each required practical needs its method, how to process the results, uncertainties, and at least one Paper 3A style question. Chapters 6-9 are new to the student, so explain ideas more fully there and use more diagrams.

## 4. Whole book, at the end
1. Add **review exercises** that mix chapters: one after Chapter 5 and one after Chapter 9.
2. Finish the Chapter 2 list in `TODO.md`.
3. Check that notation, colours and headings match in every chapter.
4. `python tools/merge.py` makes `AQA Physics textbook.pdf` with a bookmark for each chapter. Commit and push.

## Limits
- Never commit AQA papers, mark schemes or their text. Keep the repo private.
- Never mark a chapter done with a known error or an unchecked answer. If something can't be confirmed, leave it out and say so in `TODO.md`.
- If usage runs out, commit first. The next session carries on from `TODO.md`.
