# Instructions for anyone (or any AI) writing a chapter

**Reader:** a Year 13 student taking AQA 7408 with the astrophysics option, aiming for A*, sitting exams in May-June 2027.
**Goal:** finishing the book should make past papers feel easy. Mistakes are worse than missing content.

## Content rules
1. Use AQA data sheet values: m_p = 1.673e-27 kg, m_n = 1.675e-27 kg, m_e = 9.11e-31 kg, e = 1.60e-19 C, h = 6.63e-34 J s, c = 3.00e8 m/s, and the data sheet rest energies. Nucleus mass = Z m_p + (A - Z) m_n. AQA mark schemes also accept 1.67e-27 kg per nucleon.
2. There is no periodic table in the exam. Give every symbol, proton number and value a question needs.
3. AQA 7408 content only. Unfamiliar contexts are fine if the physics is on the spec. Before calling something off-spec, search the past papers: photon momentum was wrongly removed once, and AQA asked it in June 2019 Q11 and June 2020 Q13.
4. Go through every spec bullet, including practical skills and how scientific ideas develop.
5. State every assumption a question needs. Don't present an exam shortcut as a law of physics.
6. Say which equations and constants are on the data sheet and which must be recalled.
7. No Hint or Problem-solving boxes and no warm-up questions. Every question is E (exam standard) or A* (hardest end).
8. Write original questions. Don't copy AQA questions or mark schemes. Use AQA's marking points and key terms where a real question matches.
9. Label what comes from a mark scheme or examiner report with the year and question number. Keep it separate from general advice and suggested answers.

## Chapter structure (copy Chapter 2)
Opener with objectives and prior knowledge check; sections with spec numbers in the headings; key points; annotated worked examples; an exercise and challenge per section; mixed exercise; summary; coverage checklist; past paper table; full answers with (1) at each mark.
- **Mixed exercise:** 12-15 questions that combine sections and don't say which equation to use.
- Include AO2 application, and AO3 analysis, evaluation and experimental data questions.
- For each diagram type AQA examines, include a complete one and a partly completed one.
- Group closely related spec points into one section.

## Checks before a chapter is finished
1. Solve every question separately in code and compare with the printed answers and units.
2. Marks in each question equal marks in its answer.
3. Read every past paper question on the topic (Papers 1, 2, 3A, 3B) with its mark scheme. Each must be in the table and matched to an exercise question.
4. Check each examiner report claim against the report.
5. Look at every page of the PDF. The build prints `OVER` when a page is too full.

## How the script works
`chapters/ch2/build.py` holds helpers first, then exercises (`x2A()` and so on), teaching pages, checklist, answers, then the CSS and PDF code. For a new chapter, copy it, keep the helpers, CSS and PDF code, and replace the content.
- `sec` section heading, `p` paragraph, `key` key point, `note` side box, `ex` worked example, `tb` table
- `q(question, answer, star, marks)` adds a question and its answer together. `star=True` means A*. `{M}` marks (1).
- `mcq`, `parts`, `challenge`, `nuc(A,Z,symbol)`, `fr` fraction, `x10` power of ten, `feyn` interaction diagram
- Change the chapter number and title in the page headers, the HTML title and the PDF name.
