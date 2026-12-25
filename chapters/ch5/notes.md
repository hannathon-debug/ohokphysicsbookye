# Notes for TODO.md from Chapter 5 (ready to paste)

## Table row

| 5 Electricity | 3 Jan | see "Chapter 5 notes" below | done 24 Dec (v1) |

## Chapter 5 notes
154 pages, 110 questions, 794 marks (60 A*, 50 E). Eight sections (5.1 Current, potential difference and resistance, 5.2 Current-voltage characteristics, 5.3 Resistivity, 5.4 Temperature, thermistors and superconductors, 5.5 Series and parallel circuits, 5.6 Energy and power, 5.7 The potential divider, 5.8 Emf and internal resistance), Exercises 5A to 5H (96 questions and 8 challenges) and a mixed exercise of 14. Required practical 5 is in 5.3 and required practical 6 is in 5.8. `python chapters/ch5/verify.py` recalculates every answer (1178 checks) and checks that every past paper question listed in `chapters/ch5/papers.md` is in exactly one row of the tables.

Decisions made while writing:
- Eight sections for six spec sections. 3.5.1.3 is split into resistivity with its practical (5.3) and temperature, thermistors and superconductors (5.4). 3.5.1.4 is split into circuits (5.5) and energy and power (5.6). The papers ask 23 parts on series and parallel circuits and 24 on emf and internal resistance, so one section each for 3.5.1.3 and 3.5.1.4 would have been too long to work through.
- Length: 154 pages. About 59 are teaching, 52 are section exercises, 8 are the mixed exercise, 26 are answers and 8 are the summary, checklist and tables. No question was dropped to save pages.
- The past paper tables list 179 question parts by number and skill only: 94 with Chapter 5 as the main physics, 79 from other chapters that need electricity (with the chapter to study first), and 6 general-skill parts set in electricity practicals. A small table says where four non-electricity skills inside electricity practical questions are taught.
- Boxes labelled Mark scheme and Examiner report follow Chapter 1's rule. Where a box reproduced the whole mark scheme of a question in a paper from 2019 onwards, it was cut to the one point about wording (Paper 3A June 2024 1.3, Paper 1 June 2024 6.3, Paper 1 June 2020 5.5), and one box was removed (beside the worked example on the conservation rules, Paper 1 June 2024 6.4).
- Closeness to the unseen papers. An independent checker compared every example and question in 5.1 to 5.8 with every electricity question from June 2019 to June 2025, and two more checkers did the same for the mixed exercise. Twenty-one items were judged too close and rewritten: Examples 8, 9, 19, 20, 35, 37, 41 and 42; 5B 11b; 5C 12d; 5D 8d and 9; 5E 9a and 13b; 5F 2; 5G 9d and 11; 5H 5b, 6d and 12c; and the list of track faults in 5.7. The checker read the rewritten versions again and passed them.
- These practise the same type of question as an unseen paper and were left alone, as the owner allowed for Chapter 1: 5E 9a to c (Paper 1 June 2021 Q29), 5A 8 (Paper 3A June 2021 3.1), 5H 12 (Paper 3A June 2020 3.3 to 3.7), 5H 9 (Paper 3A June 2020 3.1, 3.2: the core of required practical 6), 5C 5 and 11 (Paper 3A June 2024 1.1 to 1.6: the core of required practical 5), 5D 8a to c (Paper 3A June 2025 3.1), 5D 9f (Paper 1 June 2024 6.2: it finds the constant B from two resistances, added because nothing else practised that step), 5G 10 (Paper 1 June 2021 6.1, 6.2), 5F 11 (Paper 3A June 2023 2.4, 2.5), 5F 7 (Paper 1 June 2020 5.1, 5.2), 5H 6 (Paper 1 June 2022 4.2) and Example 42 (Paper 1 June 2019 Q26, June 2020 Q27).
- An equation that links resistance and temperature is always given in the question, because none is on the specification. The chapter teaches how to use one: kelvin, natural logs and base 10 logs, and the unit of a constant.
- The unit of a temperature coefficient is printed as °C⁻¹ where the question defines the temperature in °C and as K⁻¹ where it uses kelvin. A constant B in an exponent is in K.
- "Lost volts" and "the energy transferred per coulomb in the internal resistance" are the wordings taught for *Ir*. A superconductor is said to have zero resistivity, never "very low".
- These are taught because the specification names them, although no paper from the specimen to June 2025 has asked them: Ohm's law and "ohmic" by name, sketching a characteristic, the resistance-temperature graph of a thermistor, superconductors for strong magnetic fields, and designing a sensor circuit.
- Contact resistance and typical resistivities are general knowledge, not from an AQA document. The chapter says the student need not learn the resistivity values. The table of typical critical temperatures was cut in the trim pass (see below); a question that needs a critical temperature gives it.
- The vernier rule in 5.3 is stated for a vernier with 10 divisions on any main scale. Chapter 4 is where the micrometer and the vernier are first taught; 5.3 is a recap with a micrometer figure and a vernier figure to read.
- Control variables are named in the method for each practical (required practical 5, the thermistor investigation, required practical 6), to keep Chapter 1's promise.

Uncertain points:
- AQA's documents disagree in eight places. The chapter teaches the wording that is safe in all of them, and the evidence is in `chapters/ch5/papers.md` under "Places where AQA documents disagree": "voltage across" the internal resistance, zero or very low resistance for a superconductor, °C⁻¹ in a unit, "clockwise" for a current direction, 2 or 3 significant figures for a resistivity from a graph, "the percentage uncertainty is smaller" as a reason, "human error", and two methods that only an examiner report credits.
- Seven things in mark schemes could not be settled, listed in `papers.md` under "What we could not settle". The two that touch the chapter most: we do not know where the lead resistance in the Paper 1 June 2020 5.4 mark scheme comes from, and the Paper 1 June 2024 6.2 mark scheme does not say whether base 10 logs can score.
- AQA has not published examiner reports for June 2024 or June 2025, so no box quotes one. The reports for the papers labelled June 2020 and June 2021 are for small autumn sittings: boxes cite them by the paper's label and quote no figures from them.
- Accept ranges for values read from a graph are our judgement (about one small square). Each was recalculated by an independent checker.
- Weaker matches in the past paper tables: Paper 3A June 2025 4.1 (a vernier with 0.1 mm main-scale divisions: the rule is taught with one worked reading, but no figure of that kind is here), Paper 1 June 2019 7.2 (explaining the effect of a cell in parallel is taught in the text; 5H 6 and 12 practise it as calculations), Paper 3A June 2024 1.8 (describing how error bars give the uncertainty in a gradient is practised in Chapter 1, 1E 6; 5C 12 calculates with given gradients), Paper 1 June 2023 Q29 (5F 2 and 10 practise square-law percentage changes with different quantities) and Paper 1 June 2024 6.2 (5D 9 and Mixed 6 together cover its steps).
- The method for required practical 6 reads the emf on open circuit only as a check on the graph, because the Paper 3A June 2020 3.2 mark scheme treats a direct reading as neutral.
- Mixed exercise question 12 is marked by levels, so `tools/check_marks.py` prints one expected `CHECK` line for it.

## Trim pass (25 December)
The owner asked for explanations that are not strictly necessary to be taken out, with no question dropped. Only the teaching text of Sections 5.1 to 5.8 changed. Every question, answer, mark, worked example, key point, side box, figure and practical box is as it was, and so are the mixed exercise, summary, checklist and past paper tables. The figures in this section are for the chapter alone, without Review exercise 1.

Result:
- 154 pages before and 154 after. 110 questions and 794 marks, unchanged. `verify.py` still makes 1178 checks with no difference.
- The teaching source is 2.9% shorter (125,483 to 121,872 characters). Plain paragraphs are about a sixth of that source, and they are 14% shorter. The rest is worked examples, key points, boxes, tables and figures, which the pass was not allowed to change.
- No page was saved. The height saved adds up to less than one page, and a block is never split across pages, so it stays as white space.

What went:
- Opening sentences that say what the heading already says (5.3, 5.4, 5.5, 5.8).
- Derivations whose result is a key point or a data sheet equation: the series and parallel resistance rules in 5.5 (replaced by one sentence that states what is the same and what adds) and *E* = *IVt* in 5.6.
- Reasons and reminders that repeat a key point, a box or another section: why an ammeter goes in series and a voltmeter in parallel (5.1), "treat meters as ideal" (5.5, said in 5.1), a lamp connected straight across an ideal battery (5.5, said in 5.6), what a tangent means (5.2), "the pds are in the same ratio as the resistances" (5.7), the terminal pd falling as the current rises (5.8, said in the key point and table).
- General knowledge that no question or mark scheme uses: LED turn-on pds by colour, the table of typical critical temperatures, scanners and accelerators as examples of strong fields, power companies using a high pd (5.6 teaches this in full), resistors being sold in fixed values.
- Lead-in sentences ("Two situations are easy to confuse", "Decide what each reading tells you", "Check which one it is before you start").

Kept on purpose, although each looks as if it could go:
- 5.3: the micrometer recap and the vernier paragraph (promised to Chapter 4, and the only cover here for Paper 3A June 2025 4.1), and the table of typical resistivities (Example 15 asks whether a metal could be nichrome and its question does not give the value).
- 5.4: "Drawing and extending the curve", which repeats 5.2 but is named in the checklist and in Chapter 1's promise; the sentence that an equation linking resistance and temperature is always given; all of the teaching on using such an equation (Paper 1 June 2024 6.2).
- 5.5: the meter readings under the first circuit and the two sentences that split 0.75 A into 0.50 A and 0.25 A (`verify.py` checks both).
- 5.2: the sentence on the photocell (an examiner report point recorded in `papers.md` for Paper 1 June 2020 2.3 and 2.4).
- 5.6: "Choosing the right form" (Paper 1 June 2023 Q29), the power transmission table, the kilowatt-hour and working backwards from a rating.
- 5.7: logarithmic scales and the sensor circuits.
- 5.8: the explanation of cells in parallel (the only cover for Paper 1 June 2019 7.2 as an explanation), the "lost volts" wording and all of required practical 6.
- Every practical box and every table of precautions, in all sections.
- The wording that is safe in the eight places where AQA's documents disagree was not touched.

Checks:
- Three independent checkers read every changed sentence against the questions, `papers.md` and the specification, and one of them also worked through the mixed exercise and the checklist against the trimmed text. None found anything to restore.
- Before those checks the lead restored three things the first pass had cut or reworded: the table of typical resistivities (5.3), the two sentences on why an LDR graph has logarithmic scales (5.7) and the 0.50 A and 0.25 A sentences (5.5).
- Changed after those checks: the paragraph in 5.5 about lamp P connected straight across the battery was deleted (a checker had suggested it), and two lead-in paragraphs were marked to stay with the block after them (the lead-in to the four resistor networks in 5.5 and to the ratio table in 5.3). The two lead-ins are layout changes with no change of wording. A fourth checker checked all three changes and passed them.
- Review exercise 1 was written against the text before the trim, so a fifth checker read its 30 questions and answers against the full list of cuts. No review question is affected: the fifteen that use Chapter 5 content need nothing that was removed.
- Every page of the final PDF was looked at.

Uncertain points:
- Page 67 (Exercise 5E question 11) is now under half full, and page 72 is a little emptier than it was. Question 12 will not fit under question 11, so nothing can be done without moving questions.
- The checkers read the source text and the sentence differences, not the built pages. The lead looked at the pages.
- 5.2 keeps the sentence that warns against explaining a photocell's characteristic with *V* = *IR*. `papers.md` records it as an examiner report point, and no such warning was found in Chapter 2. If Chapter 2 does give it, the sentence here could go.
- Two checklist rows were found slightly off and were left, because the pass could not change them: the first row says "first two key points" of 5.1, and potential difference is the third key point; the ratios row lists Example 25, which uses no ratio.

## For other chapters (found while writing Chapter 5)
- **TODO.md, "Saved for later chapters", first line ("Chapter 5 or 7"):** Paper 2 June 2025 4.3 is a gravitational fields question (field strength from the gradient of a potential-distance graph), so it belongs to Chapter 7 only. Paper 3A Specimen 2.2 and 2.3 need only Chapter 5 physics: they are practised in 5A question 7 and listed in Chapter 5's table. The rest of that specimen question is the capacitor practical and stays with Chapter 7.
- **Chapter 1:** page 65 tells the student to leave Paper 3A Specimen 2.2 until after Chapter 7; "after Chapter 5" is now true for 2.2 and 2.3. Chapter 1's table sends Paper 3A June 2023 2.1 (a rate found from readings logged at a stated sampling rate) to 1C questions 8 and 9, which use no sampling rate; Chapter 5 practises it in mixed exercise question 8f and lists it.
- **Chapter 1 (information):** the general-skill parts set in electricity practicals (Paper 3A June 2020 3.4, 3.6; June 2021 2.3; June 2022 3.1 to 3.3; June 2024 1.1 to 1.3, 1.5, 1.7, 1.8, 2.1, 2.5; June 2025 3.1) are listed in both chapters' tables.
- **Chapter 4:** Paper 3A June 2025 4.1 needs a vernier read against a main scale with 0.1 mm divisions. Chapter 4's lead replied that section 4.13 has such a figure and that the question is in Chapter 4's table against 4M questions 7, 9 and 10. Chapter 5's row for it points only to 5C question 8 and Chapter 1; once Chapter 4's numbering is final, "Chapter 4, 4M: 9" can be added to that row (page 127, "Reading a vernier scale"). Chapter 4 tells the student that the micrometer, the efficiency of a motor from pd and current, and curves of best fit come back in Chapter 5: they do (5.3; Example 33 and 5F question 9; 5.2, 5.4 and 5.6).
- **Chapter 2:** nothing to change. Chapter 2 lists Paper 3A June 2021 2.4 and Chapter 5 lists 2.3 and 2.5, as both chapters' hand-over lines say.
- **Chapter 7:** Paper 2 June 2019 Q15 and June 2025 Q13 need only *V* = *W*/*Q* and are listed in Chapter 5's table; Chapter 7 may list them too.
- **Chapters 7 and 8:** see the promises below.

## Promises Chapter 5 makes to the student about other chapters
- Past paper pages, small table under the required practicals table: testing a relationship and completing a table (Paper 3A June 2024 2.3, June 2025 3.3) are in Chapter 1; natural log graphs (Paper 3A June 2024 2.7) are taught in Chapter 7; log-log graphs (Paper 3A June 2025 3.4) in Chapters 7 and 8; the inverse-square law (Paper 3A June 2024 2.4) in Chapter 8. Chapter 8's lead replied that both of its questions are matched (the inverse-square law, and finding a power from a log-log graph that is already drawn) and that choosing the scales for a log-log graph rests on Chapter 7. Chapter 7 has not replied yet: it must match Paper 3A June 2024 2.7 and the log-log skill to exercise questions, or this table must change.
- Past paper pages, "Questions from other topics that use electricity": 79 question parts are assigned to Chapters 1, 2, 4, 6 and 7, with the Chapter 5 question that practises the electricity in each. Each of those chapters should list the same question in its own table.
- Section 5.3 calls its micrometer pages "a recap of Chapter 4", so Chapter 4 must teach the micrometer and the vernier scale first.
