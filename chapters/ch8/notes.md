# Notes for TODO.md from Chapter 8 (Nuclear physics)

## Chapter 8 notes
197 pages, 122 questions, 840 marks, 78 worked examples (198 pages before the trim pass of 25 December; see "Trim pass" below). Nine sections (8.1 Rutherford scattering, 8.2 Alpha, beta and gamma radiation, 8.3 The inverse-square law for gamma radiation, 8.4 Radioactive decay, 8.5 Decay graphs, models and uses, 8.6 Nuclear instability, 8.7 Nuclear radius, 8.8 Mass and energy, 8.9 Induced fission and safety) and a mixed exercise of 15. `python chapters/ch8/verify.py` recalculates every answer and checks that every question in `papers.md` is in a past paper table.

Required practical 12 is in Section 8.3: method, corrected count rate, the 1/√C against x graph with the offset e, other ways to test the law, uncertainties, planning and control variables. Paper 3A style questions on it: 8C questions 7 to 12 and Mixed question 6.

Main points:
- Checked by blind solving of every question by six checkers (no wrong final answer found), two fact checks, a re-check by three more checkers of everything that changed, and two more checks, each of only what had changed since the one before. No checker found a wrong final answer, unit or mark count.
- Changed after the last independent check, and checked only by the lead and `verify.py`: the accept range for x in 8C 9b was removed (0.15 m is the only value that half a small square allows); one sentence on page 41 now says "is the log of the ratio"; the reason for viscosity in the answer to Mixed 13e was reworded so that it agrees with part d; the note in the answer to 8H 4b about working in kg was reworded; one table label became "Neutrons in a reactor". The last checker suggested the wording of all of these except the 8H 4b note.
- Closeness: two worked examples were near copies of unseen questions and were rewritten (Example 17 against Paper 3A June 2019 1.6 and 1.7; Example 55 against Paper 2 June 2020 5.4). Eleven questions were too close in one part, and that part was rewritten: 8G 12d (Paper 2 June 2021 6.4), 8H 4a (June 2022 6.1), 8H 6 (June 2024 Q18), Mixed 7d and 7e (June 2024 7.3), Mixed 10b (Paper 3A June 2019 1.3), 8E 1 (Paper 2 June 2024 Q7), 8I 10f (June 2019 6.2), 8C 5g (June 2020 Q28), 8F 7b (Paper 3A June 2019 1.2), 8C 9b (Paper 3A June 2021 1.5) and Mixed 13e (Paper 2 June 2024 4.2). The checkers disagreed about the last two (two called 8C 9b acceptable and one called it too close), so both were rewritten.
- These practise the same type of question as an unseen paper and were left, as the owner allowed for Chapter 1: the fission fragment example in 8.6 and 8F 5c to d (Paper 2 June 2022 6.4), 8I 8 and 10c (June 2023 7.3 to 7.5), 8E 8 (June 2023 Q32), 8B 8a (June 2024 7.1) and 8I 11a (June 2020 6.3). Two whole questions have the same setting and order of ideas as an unseen question, with different data and demands, and the last checker judged both acceptable: 8C 9 (Paper 3A June 2021 1.5 to 1.7, the required practical on a log–log graph) and Mixed 13 (Paper 2 June 2024 4.1 and 4.2, the coolant). Three bare items can't be varied much and were kept, because the spec names them: the ratio of two radii (Example 58, with a second part added), the proof that nuclear density is constant (Example 59, shown as a derivation with no marks) and 8G 11b and c (what constant density shows, and why it isn't exact).
- A mass difference is always worked in u with the data sheet values and converted once with 931.5 MeV. Answers also give the value that a student gets through kg and c², where the third figure differs. The chapter uses the data sheet's separate masses for the proton and the neutron (1.673 × 10⁻²⁷ kg and 1.675 × 10⁻²⁷ kg) everywhere, for a density and a total mass as well as for a mass difference. It never tells the student that 1.67 × 10⁻²⁷ kg per nucleon is acceptable (changed on 25 December, when the owner changed rule 1; see "Nucleon mass rule" below).
- Six past paper tables list 148 question parts by number and a skill label of two to five words. A seventh table lists 14 parts that belong to other chapters but need this one. A last table shows where each skill that Chapter 1 left for Chapter 8 is taught and practised.

Decisions made while writing:
- Spec section 3.8.1.2 is split into 8.2 (properties, background, safety, uses) and 8.3 (inverse-square law and the practical). Spec section 3.8.1.3 is split into 8.4 (equations) and 8.5 (graphs, models, uses). Spec sections 3.8.1.7 and 3.8.1.8 are joined in 8.9.
- Length: 197 pages after the trim pass (198 before), because the content is new to the student and `BUILD_BOOK.md` asks for fuller teaching and more diagrams. About 106 pages are teaching, 55 are questions (with the mixed exercise), 25 are answers and 10 are the summary, checklist and tables. No question was cut.
- A year is 365 days throughout. "Electromagnetic" is used for the fundamental interaction.
- The uncertainty in a count, ±√N, is taught once and labelled as coming from AQA's practical handbook. No mark scheme uses it (a checker searched every Paper 1, 2 and 3A mark scheme), so any question that needs it states it.
- Cost is never credited as a property of a material (moderator, coolant), because Paper 2 June 2024 4.2 ignores it.
- Levels questions: 8I question 12 and Mixed question 11 (6 marks each). `check_marks.py` flags these two and nothing else.
- Boxes labelled Mark scheme and Examiner report follow Chapter 1's standard: paper, year and question number, what earned or lost the mark, never what the question asked.

Uncertain points:
- **Facts from memory.** No published source was available for these, and network use was not allowed. Two independent checkers agreed with all of them from their own knowledge: the nuclear masses in u (the least sure is rubidium-95), the table of measured nuclear radii, the half-lives (including indium-113m 99.5 minutes, iridium-192 73.8 days, actinium-227 21.8 years, thorium-234 24.1 days, ruthenium-106 1.02 years, lead-210 22.3 years), the decay modes and branches, the activity of carbon-14 in living things (0.23 Bq per gram of carbon), the 1963 peak of caesium-137 in sediment, the dates of the Geiger and Marsden experiments (1909 to 1913), and the reactor and waste facts in 8.9.
- **Invented data.** Some question data are made up to give clean physics and are not real measurements: the radii in 8G question 9 (they follow R = R₀A^(1/3) exactly with R₀ = 1.2 fm, so they are about 15% below the measured radii of light nuclei in the chapter's own table), the calcium-40 radius of 4.0 fm in the electron diffraction example, the ratio of caesium activities in the 8.4 challenge (4.8, where real accidents gave about 0.5 to 1), the coolant table in Mixed question 13 and the uranium content of the granite in Mixed question 8.
- **Paper 2 June 2022 6.2.** The mark scheme prints two accepted ranges that are far apart, with a note beside the lower one saying that it was still to be confirmed. The lower range can only be reproduced by converting the two halves of the subtraction with different factors, so it is not a correct binding energy. The chapter never prints it. The mark scheme refuses equal masses for the proton and neutron for the last mark. When the chapter was written, `AGENTS.md` rule 1 said "AQA mark schemes also accept 1.67e-27 kg per nucleon", which is not true for a mass difference. The owner has since changed rule 1 to the separate proton and neutron masses, and the chapter now follows it in every calculation.
- **Other mark scheme faults.** Thirty-eight are listed in `chapters/ch8/papers.md` under "Mark scheme errors and oddities", fourteen disagreements between AQA documents under "Places where AQA documents disagree", and eleven points that could not be settled under "What we could not settle". The chapter teaches the wording that is safe in all of them.
- **No examiner reports** exist for the Specimen papers, June 2024 or June 2025. No percentage is quoted from the November 2020 or autumn 2021 reports.
- **Weaker matches and thin spots left.** Paper 2 June 2023 7.2 wants two benefits of slowing neutrons; the second is taught in 8.9 but no question asks for it. A tangent to a decay curve is calculated only in Example 37 (8E 7c describes the method). Required practical 12 has nothing on an uncertainty in x, error bars or the uncertainty in the gradient, because AQA's handbook does not ask for them in this practical. A log–log graph on a blank grid (choosing the scales) rests on Chapter 7. In the row for Paper 3A June 2025 3.4, 8E 11 practises only the table of logs and the plotting, because its graph is ln against time. No question asks for a speed from a distance of closest approach. For Paper 2 June 2023 4.3 (Chapter 7's), 8B 2 and 10 practise the idea that earns the mark but not its effect on a ratio of speeds. Two table labels say a little more than the rest about an unseen question: "Benefits of nuclear power" (Paper 2 June 2019 6.5) and "Energy when two nuclei touch" (June 2021 6.3).
- **Teaching beside a box.** On page 106 the key point and four bullets about the upper limit for the radius sit beside a box that names Paper 2 June 2025 Q1.2, and on page 21 the paragraph on stronger sources covers ground that Paper 2 June 2024 7.3 asks about (no paper is named there). Both are spec content, and the boxes say only what earned or lost a mark, so they were left.
- **Accept ranges** for values read from figures are ours, not AQA's. 8F 5d accepts 3 to 5 decays, where the grid gives 4.
- **Page gaps.** Seventeen pages are less than two-thirds full, because a worked example or a question with a graph would not split: 9, 19, 26, 38, 49, 73, 81, 84, 85, 89, 104, 105, 117, 126, 183, 189 and the last page (page numbers after the trim pass).
- **References to Chapter 7** (Coulomb's law and electric potential energy, capacitor discharge, log and ln graphs) and to Chapters 4 and 6 (elastic collisions, (3/2)kT, the equation of state) were written before those chapters existed. Recheck them against the finished chapters when the book is merged.
- `Paper 2 June 2018 7.6` does not exist. An early list named it; nothing in the chapter cites it.

## Trim pass (25 December)
The owner asked for explanations that are not really needed to be removed, with no question dropped. Only teaching prose was shortened. Every question, answer, mark, worked example, key point, side box and figure is still there, and the worked examples keep their numbers.

- **Pages:** 198 before, 197 after. 122 questions, 840 marks and 78 worked examples, as before. The teaching text is about 6% shorter. Section 8.8 lost a page. The other sections kept their page counts, because a worked example or a figure does not split across pages.
- **What went:**
  - scene-setting and history that no question uses (names and dates in 8.1, how the carbon-14 ratio has changed in 8.5)
  - sentences that repeated a key point, a table or a box beside them
  - second illustrations of a point already shown (the table of 10 s and 1000 s background counts in 8.2, gradients of −1 and −3 in 8.3, nuclear density compared with lead in 8.7, the kettle and the battery in 8.8)
  - the derivation of T½ = ln 2/λ in 8.4 (the equation is on the data sheet, and no question or past paper asks for the derivation)
  - limits of models that no question tests (most of the limits of the dice model in 8.5; absorbed neutrons and the number of collisions in hydrogen in 8.9)
  - detail of devices beyond what a mark scheme credits (how the alarm of a smoke detector is triggered in 8.2, the gamma camera in 8.6)
- **Kept on purpose, although it looked cuttable:**
  - 8.1: the table of how ideas about the atom changed, and the paragraph on "electromagnetic"
  - 8.3: the table of distances, dead time, and the sentence that no mark scheme uses ±√N
  - 8.4: the table that compares decay with capacitor discharge (8E question 9 needs it), the figure of 64 nuclei and the "Choosing a method" table
  - 8.5: "If the ln graph is curved" and the "Which graph to use" table
  - 8.7: the potential energy graph for lead-208 and its paragraph. No question uses it, and it is the one remaining cut that would save space.
  - 8.8: the table of iron, petrol and uranium, and the paragraph on the temperature needed for fusion
  - 8.9: the other benefits of slowing neutrons (the only teaching for Paper 2 June 2023 7.2), critical mass, the trolley model, low-level and intermediate-level waste, and the four steps for a 6-mark answer
  - everything promised to or by other chapters: absorption, safe handling and the background count (8.2), half-life (8.4), decay graphs (8.5), the pointer to Chapter 7 for log–log graphs (8.3) and the elastic collision model (8.9)
- **Checks:** the lead read every removed and changed sentence and ran the guard script on every section. Three independent checkers then read the trimmed sections against the exercises, the mixed exercise, the coverage checklist, `spec.md` and `papers.md`. None found a lost mark. Two further checks covered only what changed after each round. `verify.py` gives 0 differences, and `check_marks.py` gives 122 questions, 840 marks and the same two expected lines.
- **Put back by the lead before the checkers read the sections:**
  - 8.2: why β⁻ particles and γ photons ionise less than α particles
  - 8.3: "The difference between two logs is the log of the ratio of the distances."
  - 8.4: "So every nucleus of a nuclide has the same, constant probability of decaying in each second."
  - 8.8: "No protons or neutrons disappear. The mass of the whole system is less because the system has lost energy."
  - 8.9: a neutron has no charge, so the nucleus doesn't repel it
- **Put back because a checker asked:**
  - 8.5, dice model: "Why is it only close? Real nuclei decay at any moment, so N falls smoothly during each second. Dice 'decay' only at each throw."
  - 8.5, carbon dating: the limit that very recent samples are uncertain
  - 8.5: "There is a quick test, and you can use it on any curve in any context."
  - 8.6: "Light nuclides, up to about Z = 20, have about equal numbers of neutrons and protons."
  - 8.9: the nuclei of the moderator aren't stationary; they vibrate, because the moderator is hot
  - 8.8 (two words added, not a restoration): "The strong nuclear force holds the nucleons in a nucleus together", because the sentence that set the scene before it was cut
- **One sentence reworded, not restored.** In 8.3, the paragraph after the Cx² worked example used to give four figures for the practical's results (456 to 798, and 874 to 905 cm² s⁻¹). It now says "With the measured distance, Cx² rises as x increases, so the law seems to fail." The figures were left out because the first rounds to 457 and a student cannot reproduce any of them exactly from the printed table. A checker proposed the wording, and another confirmed that Cx² rises at every step.
- **Changed after the last independent check:** nothing in the chapter. This file and one cell of `papers.md` were edited afterwards.
- **Uncertain:**
  - The trimmers noticed four things that the teaching did not say before the trim either. Nothing was added, because this pass only removes: 8.3 does not teach dividing by the number of intervals (Paper 3A June 2021 1.5); the teaching of 8.5 does not say to round a number of steps up to a whole number (8E question 9c practises it; Paper 3A June 2024 2.8); 8.6 gives the 3 fm range of the strong nuclear force only inside a worked example, and never the 0.5 fm below which it repels; 8.2 has no pointer to Chapter 7 for logarithmic scales.
  - Mixed question 8e needs the fact that antineutrinos hardly interact with matter, which only Chapter 2 teaches. This was so before the trim.
  - The checkers also listed about a dozen single sentences that could still go. They were left, because none would save a page.
  - Page 112 is now three-quarters full: the longer Watch out box pushed the tin-120 example onto page 113.

## Nucleon mass rule (25 December)
The owner changed rule 1 of `AGENTS.md`: the book uses the data sheet masses of the proton and the neutron (1.673 × 10⁻²⁷ kg and 1.675 × 10⁻²⁷ kg) and never a rounded 1.67 × 10⁻²⁷ kg for every nucleon. The chapter used to teach that the rounded value was safe for a density or a total mass. What changed:

- **8.7, Watch out box beside the density key point.**
  - Old: "Use 1.67 × 10⁻²⁷ kg for a nucleon in a density calculation. Don't round R or R₀ early, because it is cubed."
  - New: "In a density calculation, find the mass of a named nucleus from the data sheet masses of the proton and the neutron: Z × 1.673 × 10⁻²⁷ + (A − Z) × 1.675 × 10⁻²⁷ kg. For one nucleon, use either mass: they differ by only 0.1%. Don't round R or R₀ early, because it is cubed."
- **8.7, Example 60 (density of tin-120).** The question now gives the nuclide symbol with proton number 50. The mass is (50 × 1.673 × 10⁻²⁷) + (70 × 1.675 × 10⁻²⁷) = 2.009 × 10⁻²⁵ kg, where it was 120 × 1.67 × 10⁻²⁷. The density is 2.21 × 10¹⁷ kg m⁻³, where it was 2.20 × 10¹⁷. Still 2 marks.
- **8.7, the sentence before the list of assumptions.** "because the calculation makes assumptions" is now "because the proof that it is constant makes assumptions", since the tin-120 calculation no longer assumes equal masses.
- **8G question 9e (density from R₀).**
  - Question: "Take the mass of a nucleon as 1.67 × 10⁻²⁷ kg" is now "Take the mass of a nucleon as the mass of a neutron, 1.675 × 10⁻²⁷ kg."
  - Answer: the working uses 3 × 1.675 × 10⁻²⁷. The value is still 2.31 × 10¹⁷ kg m⁻³ (2.314, where it was 2.307).
  - Accept range: "2.14 × 10¹⁷ to 2.49 × 10¹⁷" is now "2.1 × 10¹⁷ to 2.5 × 10¹⁷". The ends are the answers to 2 significant figures from R₀ = 1.23 × 10⁻¹⁵ m and 1.17 × 10⁻¹⁵ m. Two checkers asked for the range to take a 2 significant figure answer.
  - Added to the answer: "(With R₀ = 1.2 × 10⁻¹⁵ m, the mass of a proton, 1.673 × 10⁻²⁷ kg, also gives 2.31 × 10¹⁷ kg m⁻³.)" The two masses do not give the same answer to 2 significant figures for every possible R₀, so the sentence names the value.
  - Still 2 marks.
- **Mixed question 14 (titanium-48, which the question already gave with proton number 22).**
  - Part c, question: "Take the mass of a nucleon as 1.67 × 10⁻²⁷ kg" is now "Take the mass of the nucleus as the total mass of its 22 protons and 26 neutrons."
  - Part c, answer: mass = (22 × 1.673 × 10⁻²⁷) + (26 × 1.675 × 10⁻²⁷) = 8.036 × 10⁻²⁶ kg, where it was 48 × 1.67 × 10⁻²⁷. Density 9.45 × 10¹⁵ kg m⁻³, where it was 9.4 × 10¹⁵. Accept 8.7 × 10¹⁵ to 9.5 × 10¹⁵, where it was 8.7 × 10¹⁵ to 9.4 × 10¹⁵.
  - Part d, answer: 2.3 × 10¹⁷ ÷ (9.45 × 10¹⁵) = 24, accept 24 to 26 (the same values as before).
  - Part e, answer: R³ = 3 × 8.036 × 10⁻²⁶ ÷ (4π × 2.3 × 10¹⁷). R = 4.37 × 10⁻¹⁵ m, 6.27 × 10⁻¹⁵ m, 1.62 × 10⁻¹² J and 10 MeV are unchanged.
  - Marks unchanged: 2, 3, 2, 3, 4.
- **Left as they were:** in 8.8, the rule "Never use 1.67 × 10⁻²⁷ kg for every nucleon", the comparison table with its row marked wrong, the report box and the box on how the data sheet prints 1.67(3); and 8H question 5, in which a student takes 1.67 × 10⁻²⁷ kg and the answer shows the error. No other sentence in the chapter mentions the rounded value.
- **Checks:** `verify.py` recalculates every value above and checks that the old sentences are gone. A checker who had not seen the answers solved the example and the two questions from the question text alone and agreed with every printed value, unit and mark count. Two more checkers read the new wording.
- **Paper 2 June 2023 6.5, the one past paper question that calculates a density.** The lead worked it with the separate masses. To 3 significant figures the answer is one that the mark scheme accepts. Rounded to 2 significant figures it is the value that the mark scheme refuses. (With the rounded mass, the 2 significant figure answer was the accepted one.) So under the new rule the student must give 3 significant figures there. The chapter already teaches this (the tin-120 example gives 3, and the box says not to round R₀ early), and `papers.md` records it as a caution.
- **Paper 2 June 2023 6.3** accepts only 1.67 × 10⁻²⁷ kg if a number is used for the nucleon mass in the proof. The chapter's proof (Example 59) uses the symbol m, as the mark scheme does, so the rule change does not affect it.

## For other chapters
- **Chapter 2:** Paper 1 June 2020 Q10 was missing from Chapter 2's table; Chapter 2 has added it. Three Paper 1 question papers print a wrong element for a proton number (June 2020 Q10, June 2021 Q10, June 2024 Q8), so nobody should copy a nuclide label from them.
- **Chapter 5:** Paper 3A June 2024 2.4 is in Chapter 8's main tables. Paper 3A June 2025 3.4 is in "Questions from other chapters that use this chapter", matched to 8C 9, 8E 11 and 8G 10, and `papers.md` has a row for it.
- **Chapter 4:** the promise about moderation as an elastic collision is kept in 8.9 (8I 7, 8, 10). Paper 2 June 2020 Q31, June 2021 Q30 and June 2023 Q31 are matched to 8H 2.
- **Chapter 3:** Paper 3A Specimen 3.1 is matched to 8E 5 and 6 and Mixed 9.
- **Chapter 7:** Paper 2 June 2022 Q26, June 2024 7.1 and 7.2 and June 2023 4.4 are in Chapter 8's tables. Paper 2 June 2023 4.3 (Chapter 7's) is in Chapter 8's table of other chapters' questions, matched to 8B 2 and 10.
- **Chapter 9:** Chapter 8's last page tells the student that Chapter 9 uses the inverse-square law again, for the light from stars. Chapter 9 must keep that promise, or page 172 must change (it was page 173 before the trim pass).
- **Chapter 1:** Paper 2 June 2023 6.1 is matched to 8G question 6. Every skill that Chapter 1's page 66 promised for Chapter 8 is in the table on page 172.
