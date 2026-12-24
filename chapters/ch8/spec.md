# Chapter 8 specification list: Nuclear physics (AQA 7408, section 3.8)

**Sources, read on 24 December 2026**
- AQA AS and A-level Physics specification, version 1.3 (1 June 2017), from aqa.org.uk: pages 41-45 (content of section 3.8), 77-81 (mathematical requirements), 83-85 (apparatus, techniques and practical skills).
- AQA A-level Physics data and formulae sheet, version 1.6.
- AQA Required practical handbook, version 2.1: Practical 12 (pages 131-135).

Each line has a code (S1 ...) so the coverage checklist in `build.py` can point at it. The wording is the specification's.

The spec introduces the section like this: it builds on Particles and radiation to link the properties of the nucleus to the production of nuclear power, through the characteristics of the nucleus, the properties of unstable nuclei, and the link between energy and mass. Students should become aware of the physics that underpins nuclear energy production and of the impact that it can have on society.

## 3.8.1.1 Rutherford scattering
| Code | Spec bullet |
|---|---|
| S1 | Qualitative study of Rutherford scattering. |
| S2 | Appreciation of how knowledge and understanding of the structure of the nucleus has changed over time. |

## 3.8.1.2 α, β and γ radiation
| Code | Spec bullet |
|---|---|
| S3 | Their properties and experimental identification using simple absorption experiments; applications eg to relative hazards of exposure to humans. |
| S4 | Applications also include thickness measurements of aluminium foil, paper and steel. |
| S5 | Inverse-square law for γ radiation: I = k/x². |
| S6 | Experimental verification of inverse-square law. |
| S7 | Applications eg to safe handling of radioactive sources. |
| S8 | Background radiation; examples of its origins and experimental elimination from calculations. |
| S9 | Appreciation of balance between risk and benefits in the uses of radiation in medicine. |
| RP12 | **Required practical 12:** Investigation of the inverse-square law for gamma radiation. |

## 3.8.1.3 Radioactive decay
| Code | Spec bullet |
|---|---|
| S10 | Random nature of radioactive decay; constant decay probability of a given nucleus. |
| S11 | ΔN/Δt = −λN and N = N₀e^(−λt). |
| S12 | Use of activity, A = λN. |
| S13 | Modelling with constant decay probability. |
| S14 | Questions may be set which require students to use A = A₀e^(−λt). |
| S15 | Questions may also involve use of molar mass or the Avogadro constant. |
| S16 | Half-life equation: T½ = ln 2 / λ. |
| S17 | Determination of half-life from graphical decay data including decay curves and log graphs. |
| S18 | Applications eg relevance to storage of radioactive waste, radioactive dating etc. |

Skills named beside this section: MS 1.3, 3.10, 3.11 / PS 3.1, 3.2. "Investigate the decay equation using a variety of approaches (including the use of experimental data, dice simulations etc) and a variety of analytical methods."

## 3.8.1.4 Nuclear instability
| Code | Spec bullet |
|---|---|
| S19 | Graph of N against Z for stable nuclei. |
| S20 | Possible decay modes of unstable nuclei including α, β⁺, β⁻ and electron capture. |
| S21 | Changes in N and Z caused by radioactive decay and representation in simple decay equations. |
| S22 | Questions may use nuclear energy level diagrams. |
| S23 | Existence of nuclear excited states; γ ray emission; application eg use of technetium-99m as a γ source in medical diagnosis. |

## 3.8.1.5 Nuclear radius
| Code | Spec bullet |
|---|---|
| S24 | Estimate of radius from closest approach of alpha particles and determination of radius from electron diffraction. |
| S25 | Knowledge of typical values for nuclear radius. |
| S26 | Students will need to be familiar with the Coulomb equation for the closest approach estimate. |
| S27 | Dependence of radius on nucleon number: R = R₀A^(1/3) derived from experimental data. |
| S28 | Interpretation of equation as evidence for constant density of nuclear material. |
| S29 | Calculation of nuclear density. |
| S30 | Students should be familiar with the graph of intensity against angle for electron diffraction by a nucleus. |

Skill named beside this section: MS 1.4. "Make order of magnitude calculations of the radius of different atomic nuclei."

## 3.8.1.6 Mass and energy
| Code | Spec bullet |
|---|---|
| S31 | Appreciation that E = mc² applies to all energy changes. |
| S32 | Simple calculations involving mass difference and binding energy. |
| S33 | Atomic mass unit, u. |
| S34 | Conversion of units; 1 u = 931.5 MeV. |
| S35 | Fission and fusion processes. |
| S36 | Simple calculations from nuclear masses of energy released in fission and fusion reactions. |
| S37 | Graph of average binding energy per nucleon against nucleon number. |
| S38 | Students may be expected to identify, on the plot, the regions where nuclei will release energy when undergoing fission/fusion. |
| S39 | Appreciation that knowledge of the physics of nuclear energy allows society to use science to inform decision making. |

## 3.8.1.7 Induced fission
| Code | Spec bullet |
|---|---|
| S40 | Fission induced by thermal neutrons; possibility of a chain reaction; critical mass. |
| S41 | The functions of the moderator, control rods, and coolant in a thermal nuclear reactor. |
| S42 | Students should have studied a simple mechanical model of moderation by elastic collisions. |
| S43 | Factors affecting the choice of materials for the moderator, control rods and coolant. Examples of materials used for these functions. |

Limit stated by the spec: details of particular reactors are not required.

## 3.8.1.8 Safety aspects
| Code | Spec bullet |
|---|---|
| S44 | Fuel used, remote handling of fuel, shielding, emergency shut-down. |
| S45 | Production, remote handling, and storage of radioactive waste materials. |
| S46 | Appreciation of balance between risk and benefits in the development of nuclear power. |

## What is on the data sheet for this chapter (version 1.6)
Equations, under "Nuclear physics":
| Name on the sheet | Equation |
|---|---|
| inverse square law for γ radiation | I = k/x² |
| radioactive decay | ΔN/Δt = −λN, N = N₀e^(−λt) |
| activity | A = λN |
| half-life | T½ = ln 2 / λ |
| nuclear radius | R = R₀A^(1/3) |
| energy-mass equation | E = mc² |

Used from other parts of the sheet: electric potential V = Q/(4πε₀r), force between two point charges F = Q₁Q₂/(4πε₀r²) and work done ΔW = QΔV (Electric fields); de Broglie wavelength λ = h/p = h/mv and photon energy E = hf = hc/λ (Photons and energy levels); kinetic energy of a gas molecule ½m(c_rms)² = (3/2)kT (Thermal physics); E_k = ½mv²; density ρ = m/V; volume of a sphere = (4/3)πr³; area of a sphere = 4πr².

Constants and values:
| Quantity | Value on the sheet |
|---|---|
| atomic mass unit, u | 1.661 × 10⁻²⁷ kg; 1 u is equivalent to 931.5 MeV |
| proton rest mass | 1.67(3) × 10⁻²⁷ kg, equivalent to 1.00728 u; rest energy 938.257 MeV |
| neutron rest mass | 1.67(5) × 10⁻²⁷ kg, equivalent to 1.00867 u; rest energy 939.551 MeV |
| electron rest mass | 9.11 × 10⁻³¹ kg, equivalent to 5.5 × 10⁻⁴ u; rest energy 0.510999 MeV |
| e, c, h, ε₀, N_A, k | 1.60 × 10⁻¹⁹ C; 3.00 × 10⁸ m s⁻¹; 6.63 × 10⁻³⁴ J s; 8.85 × 10⁻¹² F m⁻¹; 6.02 × 10²³ mol⁻¹; 1.38 × 10⁻²³ J K⁻¹ |

**Not on the data sheet, so must be recalled:** A = A₀e^(−λt) (the sheet gives the N form only) and the same form for count rate or mass; the fraction left after n half-lives, (½)ⁿ; corrected count rate = measured count rate − background count rate; number of nuclei = (mass ÷ molar mass) × N_A (N_A is given, the relation is not); the value of R₀ (about 1.2 fm; questions that need a value give it) and typical nuclear radii (10⁻¹⁵ to 10⁻¹⁴ m); the closest-approach energy equation, E_k = Qq/(4πε₀r) (it has to be built from the potential equation on the sheet and ΔW = QΔV); the first-minimum condition for electron diffraction, which is not required by the spec (a question that needs it gives it); mass difference Δm = Zm_p + (A − Z)m_n − m_nucleus; binding energy = Δm c²; 1 MeV = 1.60 × 10⁻¹³ J; all definitions and all descriptive content (properties of α, β and γ, reactor components and materials, safety).

## Mathematical skills this chapter teaches or relies on (spec section 6)
| Code | Skill | In this chapter |
|---|---|---|
| MS 0.1 | Recognise and make use of appropriate units in calculations | used: years to seconds, u to kg, MeV to J |
| MS 0.2 | Recognise and use expressions in decimal and standard form | used |
| MS 0.5 | Use calculators to find and use power, exponential and logarithmic functions; solve for unknowns in decay problems such as N = N₀e^(−λt) | taught |
| MS 1.1 | Use an appropriate number of significant figures | used |
| MS 1.3 | Understand simple probability; understand probability in the context of radioactive decay | taught |
| MS 1.4 | Make order of magnitude calculations (nuclear radius) | used |
| MS 2.2, 2.3 | Change the subject of an equation; substitute values | used |
| MS 2.5 | Use logarithms in relation to quantities that range over several orders of magnitude; recognise and interpret logarithmic scales | taught (log scales on decay and absorption graphs) |
| MS 3.1 to 3.4 | Graphs: translate between forms, plot, y = mx + c, slope and intercept | used |
| MS 3.9 | Apply the concepts underlying calculus by solving equations involving rates of change, eg Δx/Δt = −λx, using a graphical method or spreadsheet modelling | taught with S11 and S13 |
| MS 3.10 | Interpret logarithmic plots | taught (ln N against t) |
| MS 3.11 | Use logarithmic plots to test exponential and power law variations; use logarithmic plots with the decay law of radioactivity | taught |
| MS 3.12 | Sketch relationships modelled by y = k/x², y = e^(−x) and others | used |
| MS 4.3 | Calculate volumes of spheres (nuclear density) | used |

## Practical skills and apparatus (spec sections 7 and 8)
| Code | Skill | In this chapter |
|---|---|---|
| PS 1.1, 1.2 | Solve problems set in practical contexts; apply scientific knowledge to practical contexts | RP12, absorption experiments |
| PS 2.1 | Comment on experimental design and evaluate scientific methods | RP12 |
| PS 2.2 | Present data in appropriate ways | RP12 tables and graphs |
| PS 2.3 | Evaluate results and draw conclusions with reference to measurement uncertainties and errors | RP12: background, the unknown distance offset, random scatter of counts |
| PS 2.4 | Identify variables including those that must be controlled | RP12, planning |
| PS 3.1 | Plot and interpret graphs | decay curves, ln graphs, log-log graphs, the 1/√C against x graph |
| PS 3.2 | Process and analyse data using appropriate mathematical skills | corrected count rate, half-life from data |
| PS 3.3 | Consider margins of error, accuracy and precision of data | counting uncertainty, longer counts |
| PS 4.1 | Know and understand how to use a wide range of instruments, equipment and techniques | Geiger-Müller tube, scaler or counter, absorbers |
| ATa | Analogue apparatus to record a range of measurements (length/distance) | RP12 |
| ATb | Digital instruments (scaler and stopclock) | RP12 |
| ATk | ICT: computer modelling, data logger, or software to process data | modelling decay (spreadsheet), RP12 |
| ATl | Use ionising radiation, including detectors | RP12 |

## Required practical 12 (handbook, pages 131-135, in our own words)
- **Apparatus:** sealed gamma source (cobalt-60 is usual), tongs to handle it, source holder, Geiger-Müller tube suitable for gamma radiation, scaler (counter), stopclock, metre ruler.
- **Background first.** Before the source is brought into the room, count the background for a long time (the handbook uses 20 minutes) and work out the background count rate.
- **Preliminary readings** find the largest distance at which the count is still clearly above background, and help to decide how long to count for at each distance.
- **Readings.** Measure the distance x from the front of the source to the front of the tube window. Count for a fixed time at each of several distances (the handbook uses 600 mm down to 100 mm, with 5 minutes a count, or 10 minutes if the total count is below 400). Shorter counting times are enough when the source is close.
- **Processing.** Count rate C = N/t. Corrected count rate C′ = C − background count rate. Plot 1/√C′ (y-axis) against x (x-axis).
- **Conclusion.** A straight line verifies the inverse-square law.
- **Why this graph.** The radioactive material is some way inside the source casing, and the place inside the tube where ionisation happens is not known. So the true distance is d = x + e, where e is a systematic error in the distance. Plotting 1/√C′ against x gives a straight line whatever e is, and e is found from the intercept on the x-axis. Plotting C′ against 1/x² does not allow for e.
- **Uncertainty in a count.** The handbook says the uncertainty in a total count N is ±√N, so a count of 400 has an uncertainty of ±20, or ±5%. A longer count gives a smaller percentage uncertainty. (Whether written papers expect √N is checked against the mark schemes in `papers.md`.)
- **Safety** is the centre's responsibility under the regulations for radioactive sources. What AQA's written papers credit as safety precautions is recorded in `papers.md`.

## Working scientifically in this chapter
- How ideas about the nucleus changed with evidence: from Thomson's model to Rutherford's nuclear model (S2).
- Using models: a constant decay probability, dice and water-flow analogies, spreadsheet steps (S13, MS 3.9); elastic collisions as a model of moderation (S42).
- Risk and benefit, and decisions by society: medical uses of radiation (S9), nuclear power and waste (S39, S46).

## Left to other chapters
- Chapter 2 teaches: nuclide notation, isotopes, specific charge, the strong nuclear force and its range, alpha and beta-minus decay equations, the neutrino, β⁺ decay and electron capture as weak interactions with their exchange particles, photons, annihilation, energy levels of atoms and line spectra, the de Broglie wavelength and electron diffraction by crystals.
- Chapter 6 teaches: the kinetic theory equation ½m(c_rms)² = (3/2)kT, molar mass and the Avogadro constant, specific heat capacity.
- Chapter 7 teaches: Coulomb's law and electric potential, capacitor discharge as an exponential decay, natural log graphs and log-log graphs.
- Chapter 4 teaches: momentum and elastic collisions.
