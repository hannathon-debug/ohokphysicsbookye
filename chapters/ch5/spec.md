# Chapter 5 specification list: Electricity (AQA 7408, section 3.5)

**Sources, read on 24 December 2026**
- AQA AS and A-level Physics specification, version 1.3 (1 June 2017): `https://filestore.aqa.org.uk/resources/physics/specifications/AQA-7407-7408-SP-2015.PDF`, pages 27-29 (content), 77-82 (mathematical requirements), 84-90 (practical assessment and required practicals).
- AQA A-level Physics data and formulae sheet, version 1.6, page 3 ("Electricity").
- AQA Required practical handbook, version 2.1: `https://filestore.aqa.org.uk/resources/physics/AQA-7407-7408-PHBK.PDF`, pages 86-93 (required practicals 5 and 6).

Each line has a code (S1 ...) so the coverage checklist in `build.py` can point at it. The wording is AQA's.

The spec introduces the section like this: it builds on and develops the study of electricity from GCSE, gives opportunities to develop practical skills early in the course, and lays the groundwork for later study of the electrical applications that are important to society.

## 3.5.1.1 Basics of electricity
| Code | Spec bullet |
|---|---|
| S1 | Electric current as the rate of flow of charge; potential difference as work done per unit charge. I = ΔQ/Δt, V = W/Q |
| S2 | Resistance defined as R = V/I |

Skills named beside this section: AT b, f. "Students can construct circuits from the range of components."

## 3.5.1.2 Current-voltage characteristics
| Code | Spec bullet |
|---|---|
| S3 | Current-voltage characteristics for an ohmic conductor, semiconductor diode, and filament lamp. |
| S4 | Ohm's law as a special case where I ∝ V under constant physical conditions. |
| S5 | Unless specifically stated in questions, ammeters and voltmeters should be treated as ideal (having zero and infinite resistance respectively). |
| S6 | Questions can be set where either I or V is on the horizontal axis of the characteristic graph. |

No skills are named beside this section.

## 3.5.1.3 Resistivity
| Code | Spec bullet |
|---|---|
| S7 | Resistivity, ρ = RA/L |
| S8 | Description of the qualitative effect of temperature on the resistance of metal conductors and thermistors. Only negative temperature coefficient (ntc) thermistors will be considered. |
| S9 | Applications of thermistors to include temperature sensors and resistance-temperature graphs. |
| S10 | Superconductivity as a property of certain materials which have zero resistivity at and below a critical temperature which depends on the material. |
| S11 | Applications of superconductors to include the production of strong magnetic fields and the reduction of energy loss in transmission of electric power. |

Limit stated by the spec: critical field will not be assessed.

Skills named beside this section: MS 3.2, 4.3 / PS 1.2 / AT a, b, f, g. "Investigation of the variation of resistance of a thermistor with temperature."

**Required practical 5:** Determination of resistivity of a wire using a micrometer, ammeter and voltmeter. (Apparatus and techniques a, b, e, f.)

## 3.5.1.4 Circuits
| Code | Spec bullet |
|---|---|
| S12 | Resistors in series, R_T = R1 + R2 + R3 + ...; in parallel, 1/R_T = 1/R1 + 1/R2 + 1/R3 + ... |
| S13 | Energy and power equations: E = IVt; P = IV = I²R = V²/R |
| S14 | The relationships between currents, voltages and resistances in series and parallel circuits, including cells in series and identical cells in parallel. |
| S15 | Conservation of charge and conservation of energy in dc circuits. |

Skills named beside this section: MS 0.3 / PS 4.1 / AT a, b, f, g. "Students can construct circuits with various component configurations and measure currents and potential differences."

## 3.5.1.5 Potential divider
| Code | Spec bullet |
|---|---|
| S16 | The potential divider used to supply constant or variable potential difference from a power supply. |
| S17 | Examples should include the use of variable resistors, thermistors, and light dependent resistors (LDR) in the potential divider. |

Limit stated by the spec: the use of the potentiometer as a measuring instrument is not required.

Skills named beside this section: MS 3.2 / PS 4.1 / AT f, "Students can investigate the behaviour of a potential divider circuit"; MS 3.2 / AT g, "Students should design and construct potential divider circuits to achieve various outcomes."

## 3.5.1.6 Electromotive force and internal resistance
| Code | Spec bullet |
|---|---|
| S18 | ε = E/Q, ε = I(R + r) |
| S19 | Terminal pd; emf |
| S20 | Students will be expected to understand and perform calculations for circuits in which the internal resistance of the supply is not negligible. |

Skills named beside this section: MS 3.1, 3.3 / PS 2.2, 3.1 / AT f.

**Required practical 6:** Investigation of the emf and internal resistance of electric cells and batteries by measuring the variation of the terminal pd of the cell with current in it. (Apparatus and techniques b, f, g.)

## What the data sheet gives, and what must be recalled
On the data sheet (version 1.6, page 3, under "Electricity"):

| Label on the sheet | Equation |
|---|---|
| current and pd | I = ΔQ/Δt, V = W/Q, R = V/I |
| resistivity | ρ = RA/L |
| resistors in series | R_T = R1 + R2 + R3 + ... |
| resistors in parallel | 1/R_T = 1/R1 + 1/R2 + 1/R3 + ... |
| power | P = VI = I²R = V²/R |
| emf | ε = E/Q, ε = I(R + r) |

Also on the sheet: the magnitude of the charge of the electron, e = 1.60 × 10⁻¹⁹ C; the area of a circle, πr²; and, under mechanics, P = ΔW/Δt and the efficiency equation.

Not on the data sheet, so they must be recalled or derived:
- E = IVt (the spec lists it, the sheet does not; it follows from P = VI and energy = power × time).
- The potential divider relationships: pd is shared in the ratio of the resistances, V1/V2 = R1/R2, and V_out = V_in × R2/(R1 + R2).
- Terminal pd V = ε − Ir, and "lost volts" = Ir (both follow from ε = I(R + r) with V = IR).
- The rules for current and pd in series and parallel circuits, and the two conservation statements (charge at a junction, energy round a loop).
- The combined emf and internal resistance of cells in series and of identical cells in parallel.
- Every circuit symbol.
- A = πd²/4 for a wire of diameter d (the sheet gives πr² only).
- The definitions: current, potential difference, resistance, emf, resistivity, Ohm's law, superconductor, critical temperature.

## Mathematical skills this chapter teaches or relies on (spec section 6)
| Code | Skill | In this chapter |
|---|---|---|
| MS 0.1 | Recognise and make use of appropriate units in calculations | mm² to m², mA, kΩ, μA throughout |
| MS 0.2 | Recognise and use expressions in decimal and standard form | resistivity values |
| MS 0.3 | Use ratios, fractions and percentages | named beside 3.5.1.4: sharing of pd and current, efficiency, percentage changes |
| MS 0.5 | Use calculators to find and use power, exponential and logarithmic functions | a thermistor equation given in a question (examined in Paper 1 June 2024 6.2) |
| MS 1.1 | Use an appropriate number of significant figures | used |
| MS 2.2 | Change the subject of an equation, including non-linear equations | ρ = RA/L, P = V²/R, ε = I(R + r) |
| MS 2.3 | Substitute numerical values into algebraic equations using appropriate units | used |
| MS 2.4 | Solve algebraic equations | simultaneous equations for ε and r |
| MS 2.5 | Use logarithms in relation to quantities that range over several orders of magnitude | reading a logarithmic axis on a sensor's resistance graph (examined in Paper 1 June 2021 6.1 and 6.2) |
| MS 3.1 | Translate information between graphical, numerical and algebraic forms | named beside 3.5.1.6: V = ε − Ir and its graph |
| MS 3.2 | Plot two variables from experimental or other data | named beside 3.5.1.3 and 3.5.1.5: characteristics, R against L, resistance against temperature |
| MS 3.3 | Understand that y = mx + c represents a linear relationship | named beside 3.5.1.6 |
| MS 3.4 | Determine the slope and intercept of a linear graph | gradient = −r, intercept = ε; gradient = ρ/A |
| MS 3.12 | Sketch relationships modelled by y = k/x, y = kx and others | sketching characteristics and output pd against position |
| MS 4.3 | Calculate areas of circles and volumes of cylinders | named beside 3.5.1.3: the spec's own example is the cross-sectional area of a conductor |

Taught in Chapter 1 and used here without re-teaching: uncertainties and their combination (MS 1.5), error bars, best and worst straight lines, the gradient from a large triangle, units of a gradient.

## Practical skills and apparatus this chapter teaches (spec section 8)
| Code | Skill | In this chapter |
|---|---|---|
| PS 1.1 | Solve problems set in practical contexts | both required practicals |
| PS 1.2 | Apply scientific knowledge to practical contexts | named beside 3.5.1.3 |
| PS 2.1 | Comment on experimental design and evaluate scientific methods | heating of the wire, contact resistance, running a cell down |
| PS 2.2 | Present data in appropriate ways | named beside 3.5.1.6 |
| PS 2.3 | Evaluate results and draw conclusions with reference to measurement uncertainties and errors | both required practicals |
| PS 2.4 | Identify variables including those that must be controlled | planning each practical |
| PS 3.1 | Plot and interpret graphs | named beside 3.5.1.6; curves of best fit for characteristics |
| PS 3.2 | Process and analyse data using appropriate mathematical skills | both required practicals |
| PS 4.1 | Know and understand how to use a wide range of instruments, equipment and techniques | named beside 3.5.1.4 and 3.5.1.5 |
| ATa | Analogue apparatus; interpolate between scale markings | metre ruler for the length of the wire; analogue meters |
| ATb | Digital instruments, including electrical multimeters, for current, voltage and resistance | digital ammeter and voltmeter, choosing a range |
| ATe | Calipers and micrometers, digital or vernier scales | reading a micrometer, the ratchet, zero error (taught in Chapter 4; recapped and practised here) |
| ATf | Correctly construct circuits from circuit diagrams, including components where polarity is important | circuit symbols and diagrams; diode and LED direction |
| ATg | Design, construct and check circuits | designing circuits for a characteristic, a potential divider and a sensor |

## AQA's method for the two required practicals (handbook pages 86-93, in our own words)
**Required practical 5, resistivity of a wire.**
- Apparatus the handbook lists: dc supply or cells, a rheostat or potential divider to adjust the current, leads, crocodile clips, micrometer screw gauge, metre ruler, ammeter, voltmeter, resistance wire such as constantan.
- Measure the diameter with the micrometer in at least three places and find the mean. The wire must be free of kinks and held straight along the ruler.
- For each length (the handbook uses 0.100 m to 0.800 m) record V and I and calculate R = V/I. Keep the current small (the handbook suggests about 0.5 A) so that the wire is not warmed, which may change its resistance, and switch off between readings.
- Repeat the whole set and find the mean R for each length.
- Plot mean R against length. The best straight line should pass through the origin. Gradient = R/L, so ρ = gradient × A, with A = πd²/4.

**Required practical 6, emf and internal resistance.**
- Apparatus the handbook lists: cell or battery in a holder, variable resistor (or a set of fixed resistors), digital voltmeter, digital ammeter, switch, leads.
- The voltmeter is across the cell's terminals. With the switch open, record the voltmeter reading. Close the switch and record V and I. Change the variable resistor to get pairs of readings over the widest possible range.
- Open the switch after each pair of readings, and close it only long enough to take them, so that the cell does not run down. The handbook says the emf and internal resistance of a run-down cell change during the experiment, that rechargeable cells are best avoided because their very low internal resistance is hard to measure and they can deliver high currents, and that the variable resistor's power rating must be adequate.
- Plot V on the y-axis against I. From ε = I(R + r) and V = IR, V = ε − Ir: the gradient is −r and the y-intercept is ε.

## Left to other chapters
- Capacitors, alternating current (rms values), transformers and the oscilloscope: Chapter 7.
- How to read a micrometer and a vernier scale from first principles: Chapter 4. This chapter recaps the micrometer and practises reading it.
- Uncertainty rules, error bars and straight-line graphs: Chapter 1.
- Logarithmic graphs as a way of testing power laws and exponentials: Chapters 7 and 8. This chapter only reads values from a logarithmic axis.
- Electron volts and the energy of a charge accelerated through a pd: Chapter 2 (W = QV is defined here).
