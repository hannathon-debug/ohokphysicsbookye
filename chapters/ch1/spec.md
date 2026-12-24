# Chapter 1 specification list: Measurements and their errors (AQA 7408, section 3.1)

**Sources, read on 24 December 2026**
- AQA AS and A-level Physics specification, version 1.3 (1 June 2017): `https://filestore.aqa.org.uk/resources/physics/specifications/AQA-7407-7408-SP-2015.PDF`, pages 11-12 (content), 77-82 (mathematical requirements), 87-90 (practical assessment).
- The live page `https://www.aqa.org.uk/subjects/physics/a-level/physics-7408/specification/subject-content/measurements-and-their-errors` has the same wording for 3.1.1 to 3.1.3.
- AQA Required practical handbook, version 2.1: `https://filestore.aqa.org.uk/resources/physics/AQA-7407-7408-PHBK.PDF`, pages 37-59. This is where AQA sets out how it treats uncertainties, graphs and the language of measurement. The spec gives the topics; the handbook gives the rules.

Each line has a code (S1 ...) so the coverage checklist in `build.py` can point at it.

## 3.1.1 Use of SI units and their prefixes
| Code | Spec bullet |
|---|---|
| S1 | Fundamental (base) units. |
| S2 | Use of mass, length, time, amount of substance, temperature, electric current and their associated SI units. |
| S3 | SI units derived. |
| S4 | Knowledge and use of the SI prefixes, values and standard form. Prefixes: T, G, M, k, c, m, μ, n, p, f. |
| S5 | Convert between different units of the same quantity, eg J and eV, J and kW h. |

Limits stated by the spec: the candela is excluded. Students are not expected to recall definitions of the fundamental quantities. Dimensional analysis is not required.

## 3.1.2 Limitation of physical measurements
| Code | Spec bullet |
|---|---|
| S6 | Random and systematic errors. |
| S7 | Precision, repeatability, reproducibility, resolution and accuracy. |
| S8 | Uncertainty: absolute, fractional and percentage uncertainties represent uncertainty in the final answer for a quantity. |
| S9 | Combination of absolute and percentage uncertainties. |
| S10 | Represent uncertainty in a data point on a graph using error bars. |
| S11 | Determine the uncertainties in the gradient and intercept of a straight-line graph. |
| S12 | Individual points on the graph may or may not have associated error bars. |

Skills named beside this section:
| Code | Skill |
|---|---|
| PS 2.3 | Identify random and systematic errors and suggest ways to reduce or remove them. |
| PS 3.3 | Understand the link between the number of significant figures in the value of a quantity and its associated uncertainty. |
| MS 1.5 | Combine uncertainties where the measurements are added, subtracted, multiplied, divided, or raised to powers. Combinations involving trigonometric or logarithmic functions will not be required. |

## 3.1.3 Estimation of physical quantities
| Code | Spec bullet |
|---|---|
| S13 | Orders of magnitude. |
| S14 | Estimation of approximate values of physical quantities. |

Skill named beside this section:
| Code | Skill |
|---|---|
| MS 1.4 | Estimate approximate values of physical quantities to the nearest order of magnitude, and use these estimates with knowledge of physics to produce further derived estimates, also to the nearest order of magnitude. |

## Mathematical skills this chapter teaches or relies on (spec section 6)
| Code | Skill | In this chapter |
|---|---|---|
| MS 0.1 | Recognise and make use of appropriate units in calculations (eg convert cm³ to m³) | taught |
| MS 0.2 | Recognise and use expressions in decimal and standard form | taught |
| MS 0.3 | Use ratios, fractions and percentages (eg percentage uncertainties) | taught |
| MS 0.4 | Estimate results | taught |
| MS 1.1 | Use an appropriate number of significant figures | taught |
| MS 1.2 | Find arithmetic means | taught |
| MS 1.4 | Make order of magnitude calculations | taught |
| MS 1.5 | Identify uncertainties in measurements and combine them | taught |
| MS 2.1 | Symbols =, <, <<, >>, >, ∝, ≈, Δ | used |
| MS 3.1 | Translate information between graphical, numerical and algebraic forms | used with S11 |
| MS 3.2 | Plot two variables from experimental or other data | used with S10 |
| MS 3.3 | Understand that y = mx + c represents a linear relationship | used with S11 |
| MS 3.4 | Determine the slope and intercept of a linear graph | taught with S11 |
| MS 4.3 | Areas and volumes (circles, cylinders, spheres) | used in estimates and unit conversions |

Left to later chapters, where the physics is taught: logarithmic plots for exponentials (MS 3.10, MS 3.11, with capacitors and radioactive decay), tangents and areas under curves (MS 3.6 to 3.8), trigonometry (MS 4.x).

## Practical skills and apparatus this chapter teaches (spec section 8)
| Code | Skill | In this chapter |
|---|---|---|
| PS 2.1 | Comment on experimental design and evaluate scientific methods | evaluating how a measurement is made |
| PS 2.2 | Present data in appropriate ways | tables, significant figures |
| PS 2.3 | Evaluate results and draw conclusions with reference to measurement uncertainties and errors | taught |
| PS 3.1 | Plot and interpret graphs | error bars, best and worst lines |
| PS 3.2 | Process and analyse data using appropriate mathematical skills | taught |
| PS 3.3 | Consider margins of error, accuracy and precision of data | taught |
| ATa | Analogue apparatus; interpolate between scale markings | reading scales, resolution |
| ATb | Digital instruments | resolution of a digital reading |
| ATc | Methods to increase accuracy: timing over multiple oscillations, fiducial marker, set square, plumb line | taught |
| ATd | Stopwatch or light gates for timing | reaction time as a source of uncertainty |
| ATe | Calipers and micrometers, digital or vernier scales | resolution and zero error; reading the scales is practised with the Young modulus and resistivity practicals in Chapters 4 and 5 |

There are no required practicals in section 3.1.

## AQA's rules for uncertainties (Required practical handbook, pages 38-46, in our own words)
1. A **reading** needs one judgement (thermometer, top pan balance, measuring cylinder, digital voltmeter). Its uncertainty is at least ± half the smallest division.
2. A **measurement** needs two judgements, one at each end (ruler, vernier calliper, micrometer, protractor, stopwatch, analogue meter). Its uncertainty is at least ± one smallest division. For a ruler with millimetre divisions this is ±1 mm.
3. These are minimum values. The handbook says there are no hard and fast rules, and that mark schemes allow sensible alternatives where a question is ambiguous. The real uncertainty can be larger (a kinked wire, reaction time with a stopwatch).
4. Digital meters: unless told otherwise, the uncertainty is quoted as ±1 in the last digit shown.
5. A given value with no stated uncertainty (a constant on the data sheet, a number of lines per metre) is taken to have an uncertainty of ±1 in its last significant figure.
6. Multiple instances (thickness of many sheets, time for many swings): the uncertainty in one instance is the uncertainty in the whole measurement divided by the number of instances. The absolute uncertainty in the whole is unchanged, so its percentage uncertainty is smaller.
7. Repeated readings: uncertainty = half the range. Anomalies are left out of the mean when a reason can be found or the results are expected to be the same.
8. Percentage uncertainty = uncertainty ÷ value × 100 (use the mean for repeated readings).
9. Combining: add absolute uncertainties when values are added or subtracted. Add percentage uncertainties when values are multiplied or divided. Multiply the percentage uncertainty by the power when a value is raised to a power. A pure number such as π has no uncertainty.
10. An uncertainty is quoted to the same number of decimal places as the value. Results in a table are given to the same number of decimal places, set by the resolution. A calculated value is given to the number of significant figures of the data with the fewest.
11. Error bars: plot the mean, with a bar of half the range on each side.
12. Gradient: draw the best line and the worst acceptable line (steepest or shallowest). Percentage uncertainty = |best gradient − worst gradient| ÷ best gradient × 100. The same method gives the uncertainty in the y-intercept.
13. A gradient triangle should have a hypotenuse at least half the length of the line.
14. Uncertainties in trigonometric and logarithmic functions are not tested.

## AQA's language of measurement (handbook pages 57-59, in our own words)
- **Accuracy:** a result is accurate if it is judged to be close to the true value.
- **Precision:** precise measurements have very little spread about the mean. Precision depends only on random errors and says nothing about closeness to the true value.
- **Repeatable:** the same experimenter, with the same method and equipment, gets the same results.
- **Reproducible:** another person, or a different method or equipment, gets the same results.
- **Resolution:** the smallest change in the quantity being measured that gives a perceptible change in the reading.
- **Random error:** makes readings scatter about the true value unpredictably. It cannot be corrected, but its effect is reduced by taking more readings and finding a mean.
- **Systematic error:** makes every reading differ from the true value by the same amount. Repeats do not help. Use a different technique or equipment and compare.
- **Zero error:** an instrument gives a non-zero reading when the true value is zero. It can cause a systematic error.
- **Uncertainty:** the interval within which the true value can be expected to lie.
- **Anomaly:** a value judged not to be part of the variation caused by random uncertainty.
- **True value:** the value that would be obtained in an ideal measurement.
- **Measurement error:** the difference between a measured value and the true value.
