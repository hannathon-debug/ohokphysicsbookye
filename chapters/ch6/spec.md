# Chapter 6 specification list: Further mechanics and thermal physics (AQA 7408, section 3.6)

**Sources, read on 24 December 2026**
- AQA AS and A-level Physics specification, version 1.3 (1 June 2017): `https://filestore.aqa.org.uk/resources/physics/specifications/AQA-7407-7408-SP-2015.PDF`, pages 29-33 (content), 77-82 (mathematical requirements), 87-90 (practical assessment).
- AQA A-level Physics data and formulae sheet, version 1.6 (for use from June 2017), pages 1 and 3.
- AQA Required practical handbook, version 2.1: `https://filestore.aqa.org.uk/resources/physics/AQA-7407-7408-PHBK.PDF`, pages 94-111 (required practicals 7 and 8).

Section 3.6 is A-level only. 3.6.1 (periodic motion) is examined in Paper 1, 3.6.2 (thermal physics) in Paper 2, and both can appear in Paper 3A.

Each line has a code (S1 ...) so the coverage checklist in `build.py` can point at it.

## 3.6.1.1 Circular motion
| Code | Spec bullet |
|---|---|
| S1 | Motion in a circular path at constant speed implies there is an acceleration and requires a centripetal force. |
| S2 | Magnitude of angular speed ω = v/r = 2πf. |
| S3 | Radian measure of angle. |
| S4 | Centripetal acceleration a = v²/r = ω²r. |
| S5 | Centripetal force F = mv²/r = mω²r. |

Limits stated by the spec: the direction of angular velocity will not be considered. The derivation of the centripetal acceleration formula will not be examined.

Skill named beside this section: MS 0.4, estimate the acceleration and centripetal force in situations that involve rotation.

## 3.6.1.2 Simple harmonic motion (SHM)
| Code | Spec bullet |
|---|---|
| S6 | Analysis of characteristics of simple harmonic motion (SHM). |
| S7 | Condition for SHM: a ∝ −x. |
| S8 | Defining equation: a = −ω²x. |
| S9 | x = A cos ωt and v = ±ω√(A² − x²). |
| S10 | Graphical representations linking the variations of x, v and a with time. |
| S11 | Appreciation that the v-t graph is derived from the gradient of the x-t graph and that the a-t graph is derived from the gradient of the v-t graph. |
| S12 | Maximum speed = ωA. |
| S13 | Maximum acceleration = ω²A. |

Skills named beside this section: AT i, k (data loggers can be used to produce s-t, v-t and a-t graphs for SHM). MS 3.6, 3.8, 3.9, 3.12 (sketch relationships between x, v, a and t for simple harmonic oscillators).

## 3.6.1.3 Simple harmonic systems
| Code | Spec bullet |
|---|---|
| S14 | Study of mass-spring system: T = 2π√(m/k). |
| S15 | Study of simple pendulum: T = 2π√(l/g). |
| S16 | Questions may involve other harmonic oscillators (eg liquid in U-tube) but full information will be provided in questions where necessary. |
| S17 | Variation of E_k, E_p and total energy with both displacement and time. |
| S18 | Effects of damping on oscillations. |
| RP7 | Required practical 7: investigation into simple harmonic motion using a mass-spring system and a simple pendulum. |

Skills named beside this section: MS 4.6 / AT b, c (students should recognise the use of the small-angle approximation in the derivation of the time period for examples of approximate SHM).

## 3.6.1.4 Forced vibrations and resonance
| Code | Spec bullet |
|---|---|
| S19 | Qualitative treatment of free and forced vibrations. |
| S20 | Resonance and the effects of damping on the sharpness of resonance. |
| S21 | Examples of these effects in mechanical systems and situations involving stationary waves. |

Skills named beside this section: AT g, i, k (investigation of the factors that determine the resonant frequency of a driven system).

## 3.6.2.1 Thermal energy transfer
| Code | Spec bullet |
|---|---|
| S22 | Internal energy is the sum of the randomly distributed kinetic energies and potential energies of the particles in a body. |
| S23 | The internal energy of a system is increased when energy is transferred to it by heating or when work is done on it (and vice versa), eg a qualitative treatment of the first law of thermodynamics. |
| S24 | Appreciation that during a change of state the potential energies of the particle ensemble are changing but not the kinetic energies. |
| S25 | Calculations involving transfer of energy. For a change of temperature: Q = mcΔθ where c is specific heat capacity. |
| S26 | Calculations including continuous flow. |
| S27 | For a change of state Q = ml where l is the specific latent heat. |

Skills named beside this section:
- MS 1.5 / PS 2.3 / AT a, b, d, f: investigate the factors that affect the change in temperature of a substance using an electrical method or the method of mixtures. Students should be able to identify random and systematic errors in the experiment and suggest ways to remove them.
- PS 1.1, 4.1 / AT k: investigate, with a data logger and temperature sensor, the change in temperature with time of a substance undergoing a phase change when energy is supplied at a constant rate.

## 3.6.2.2 Ideal gases
| Code | Spec bullet |
|---|---|
| S28 | Gas laws as experimental relationships between p, V, T and the mass of the gas. |
| S29 | Concept of absolute zero of temperature. |
| S30 | Ideal gas equation: pV = nRT for n moles and pV = NkT for N molecules. |
| S31 | Work done = pΔV. |
| S32 | Avogadro constant N_A, molar gas constant R, Boltzmann constant k. |
| S33 | Molar mass and molecular mass. |
| RP8 | Required practical 8: investigation of Boyle's law (constant temperature) and Charles's law (constant pressure) for a gas. |

Skills named beside this section: MS 3.3, 3.4, 3.14 / AT a. (The specification's own list of mathematical skills stops at MS 3.12, so MS 3.14 has no definition there. MS 3.3 and MS 3.4 are the straight-line skills used in both parts of required practical 8.)

## 3.6.2.3 Molecular kinetic theory model
| Code | Spec bullet |
|---|---|
| S34 | Brownian motion as evidence for existence of atoms. |
| S35 | Explanation of relationships between p, V and T in terms of a simple molecular model. |
| S36 | Students should understand that the gas laws are empirical in nature whereas the kinetic theory model arises from theory. |
| S37 | Assumptions leading to pV = ⅓Nm(c_rms)² including derivation of the equation and calculations. |
| S38 | A simple algebraic approach involving conservation of momentum is required. |
| S39 | Appreciation that for an ideal gas internal energy is kinetic energy of the atoms. |
| S40 | Use of average molecular kinetic energy = ½m(c_rms)² = (3/2)kT = 3RT/2N_A. |
| S41 | Appreciation of how knowledge and understanding of the behaviour of a gas has changed over time. |

S34, S36 and S41 are the "how scientific ideas develop" bullets of this chapter (AGENTS.md rule 4).

## Data sheet: what is given and what must be recalled
From the data and formulae sheet, version 1.6.

**Constants given (page 1):** Avogadro constant N_A = 6.02 × 10²³ mol⁻¹; molar gas constant R = 8.31 J K⁻¹ mol⁻¹; Boltzmann constant k = 1.38 × 10⁻²³ J K⁻¹; g = 9.81 N kg⁻¹ (= 9.81 m s⁻²); atomic mass unit u = 1.661 × 10⁻²⁷ kg. Geometrical equations given: arc length = rθ, circumference = 2πr, area of circle = πr², curved surface area of cylinder = 2πrh, area of sphere = 4πr², volume of sphere = (4/3)πr³.

**Equations given (page 3):**
| Heading on the sheet | Equations |
|---|---|
| Circular motion | ω = v/r; ω = 2πf; a = v²/r = ω²r; F = mv²/r = mω²r |
| Simple harmonic motion | a = −ω²x; x = A cos(ωt); v = ±ω√(A² − x²); v_max = ωA; a_max = ω²A; mass-spring T = 2π√(m/k); simple pendulum T = 2π√(l/g) |
| Thermal physics | Q = mcΔθ; Q = ml; pV = nRT; pV = NkT; pV = ⅓Nm(c_rms)²; ½m(c_rms)² = (3/2)kT = 3RT/2N_A |
| Waves (used here) | f = 1/T |
| Mechanics and materials (used here) | F = ma; E_k = ½mv²; ΔE_p = mgΔh; F = kΔL; energy stored E = ½FΔL; ρ = m/V; P = ΔW/Δt |

**Not on the sheet in the core sections, so recalled:**
- Work done by a gas = pΔV. It is printed only in the Engineering physics option block of the sheet, as W = pΔV. Teach it as an equation to recall.
- T = 2π/ω and ω = 2π/T (the sheet gives ω = 2πf and f = 1/T separately).
- T(K) = θ(°C) + 273.15 (273 is used in mark schemes), and that a temperature change is the same in K and °C.
- 2π radians = 360°.
- pressure = force ÷ area.
- n = N/N_A, and n = mass ÷ molar mass; mass of one molecule = molar mass ÷ N_A.
- R = N_A k (it follows from the two forms of the gas law on the sheet).
- Boyle's law, Charles's law and the pressure law as statements, with their conditions.
- The definitions: simple harmonic motion, specific heat capacity, specific latent heat, internal energy, resonance, free and forced vibrations, absolute zero, ideal gas.
- The assumptions of the kinetic theory and the steps of the derivation of pV = ⅓Nm(c_rms)².
- Energy stored in a spring as ½kx² and total energy of an oscillator ½mω²A² are not printed. They follow from E = ½FΔL with F = kΔL, and from E_k = ½mv² with v_max = ωA.
- The equation for continuous flow, P = (Δm/Δt)cΔθ, is not printed. It follows from Q = mcΔθ.

## Mathematical skills this chapter teaches or relies on (spec section 6)
| Code | Skill | In this chapter |
|---|---|---|
| MS 0.1 | Recognise and make use of appropriate units in calculations | used (cm³ to m³, °C to K, rev min⁻¹ to rad s⁻¹) |
| MS 0.4 | Estimate results | estimates of centripetal acceleration and force |
| MS 0.6 | Use calculators to handle sin x, cos x, tan x when x is in degrees or radians | taught: calculator in radians for x = A cos ωt |
| MS 1.5 | Identify uncertainties in measurements and combine them | used in both required practicals and the specific heat capacity experiments (taught in Chapter 1) |
| MS 2.2, 2.3, 2.4 | Change the subject, substitute, solve equations | used throughout |
| MS 3.1 | Translate information between graphical, numerical and algebraic forms | SHM graphs, gas law graphs |
| MS 3.2 | Plot two variables from experimental or other data | required practicals 7 and 8 |
| MS 3.3 | Understand that y = mx + c represents a linear relationship | T² against l, T² against m, 1/V against p, length against temperature |
| MS 3.4 | Determine the slope and intercept of a linear graph | g and k from gradients; absolute zero from an intercept |
| MS 3.6 | Draw and use the slope of a tangent to a curve as a measure of rate of change | recap of Chapter 4; velocity from a displacement-time graph of an oscillator |
| MS 3.7 | Distinguish between instantaneous and average rate of change | used with MS 3.6 |
| MS 3.8 | Physical significance of the area between a curve and the x axis; calculate or estimate it | recap of Chapter 4; work done from a pressure-volume graph |
| MS 3.9 | Apply the concepts underlying calculus without explicit derivatives or integrals | v from the gradient of x-t, a from the gradient of v-t |
| MS 3.11 | Use logarithmic plots to test exponential and power law variations | a log-log graph to test Boyle's law; Chapter 7 teaches logarithmic graphs in full |
| MS 3.12 | Sketch relationships modelled by y = k/x, y = kx, y = sin x, y = cos x, y = sin²x, y = cos²x | SHM graphs against time, energy against time, pressure against volume |
| MS 4.5 | Use sin, cos and tan in physical problems | components of forces on banked tracks and conical pendulums |
| MS 4.6 | Use of small angle approximations | the simple pendulum is SHM only for small angles |
| MS 4.7 | Relationship between degrees and radians | taught |

## Practical skills and apparatus (spec section 8)
| Code | Skill | In this chapter |
|---|---|---|
| PS 1.1 | Solve problems set in practical contexts | heating curve from a data logger |
| PS 2.1 | Comment on experimental design and evaluate scientific methods | planning and improving both required practicals |
| PS 2.3 | Evaluate results and draw conclusions with reference to measurement uncertainties and errors | energy losses in specific heat capacity experiments; uncertainty in g and k |
| PS 2.4 | Identify variables including those that must be controlled | constant temperature in Boyle's law, constant pressure in Charles's law, fixed mass of gas |
| PS 3.1 | Plot and interpret graphs | both required practicals |
| PS 3.2 | Process and analyse data | both required practicals |
| PS 4.1 | Know and understand how to use instruments, equipment and techniques | fiducial marker, timing many oscillations, reading a volume scale |
| ATa | Analogue apparatus: length, temperature, pressure, volume | both required practicals |
| ATb | Digital instruments: time, mass | required practical 7 |
| ATc | Methods to increase accuracy: timing over multiple oscillations, fiducial marker | required practical 7 |
| ATd | Stopwatch or light gates for timing | required practical 7 |
| ATh, ATi | Signal generator; vibration generator | driving an oscillator to find its resonant frequency |
| ATk | Data logger with sensors | displacement, velocity and acceleration graphs for SHM; temperature against time through a change of state |

The specification lists apparatus and techniques a, b, c, h, i for required practical 7 and a for required practical 8.

## Required practical 7 (handbook pages 94-101, in our own words)
**Simple pendulum: how the period depends on length, and a value for g.**
1. Clamp the string between two small blocks so the point of suspension is fixed. Measure the length l from the point of suspension to the centre of mass of the bob (measure to the top of the bob and add its radius).
2. Put a fiducial marker (a pin in Blu-Tack) directly below the bob at rest. That is the centre of the oscillation.
3. Release the bob from a small displacement so that it swings with small amplitude in a straight line. Restart it if the swing is not in a straight line.
4. Time 10 complete oscillations. Repeat and find the mean. Divide by 10 for T.
5. Repeat for at least seven lengths.
6. Table columns: l, T₁₀, repeats of T₁₀, mean T₁₀, T, T².
7. Plot T² (y) against l (x). A straight line through the origin shows T² ∝ l. Since T² = 4π²l/g, g = 4π² ÷ gradient.
8. Estimate the uncertainties in l and T, and from them the uncertainty in g.

**Mass-spring system: how the period depends on mass, and a value for k.**
1. Hang the spring from a clamp with a 100 g mass hanger. Put a fiducial marker level with the bottom of the mass at rest.
2. Pull the hanger down a few centimetres and release it so that it oscillates vertically.
3. Time 10 complete oscillations, repeat, and find T.
4. Add 100 g at a time and repeat for a range of masses m.
5. Plot T² (y) against m (x). A straight line through the origin confirms T² = 4π²m/k, so k = 4π² ÷ gradient.
6. Estimate the uncertainties in T and m, and from them the uncertainty in k.

The handbook's example of multiple instances (page 42): the absolute uncertainty in the time for many swings is the same as for one, so the uncertainty in one period is the uncertainty in the total divided by the number of swings.

## Required practical 8 (handbook pages 102-111, in our own words)
**Boyle's law: volume of a fixed mass of air against pressure, at constant temperature.**
1. Measure the diameter d of the syringe plunger's seal with a micrometer and calculate its area A = πd²/4.
2. Draw a known volume of air into the syringe and seal the nozzle with tubing folded over and held by a pinch clip, as close to the nozzle as possible.
3. Clamp the syringe vertically with the plunger pointing down, and hang a mass holder from a loop of string on the plunger. Clamp above the region where the plunger moves, because squeezing the barrel makes the plunger stick.
4. Move the plunger gently up and down a few millimetres to check that it is not sticking. Read the volume, estimating fractions of a division.
5. Add masses in equal steps and read the volume each time. Repeat the whole experiment and find the mean volume for each load.
6. Force from the masses F = mg. The masses pull the plunger out, so the pressure of the trapped air is atmospheric pressure minus F/A. The handbook uses 101 kPa for atmospheric pressure.
7. Plot 1/V against p. A straight line through the origin shows p ∝ 1/V. A sticking plunger gives a line that curves or misses the origin.

**Charles's law: length of an air column against temperature, at constant pressure, and absolute zero.**
1. The air is trapped in a capillary tube, sealed at the bottom, by a short thread of concentrated sulfuric acid, which also dries the air. The tube is fixed to a 30 cm ruler with its sealed end at zero and its open end at the top. The open end keeps the pressure of the trapped air constant.
2. Stand the tube in a deep beaker of hot water that covers the whole air column. Stir, then read the temperature θ and the length l of the air column.
3. Let the water cool by about 5 °C at a time and repeat down to room temperature.
4. The tube has a uniform bore, so the volume is proportional to l. Plot l against θ and draw the best straight line.
5. The line is l = mθ + c. Find the gradient m, then c from a point on the line (c = l₁ − mθ₁). Absolute zero is the temperature at which l would be zero: θ₀ = −c/m.
6. Safety: the tube contains concentrated sulfuric acid, so eye protection is worn and a breakage is reported; hot water is poured from a kettle and allowed to cool a little first.

Alternative Boyle's law apparatus named by the handbook: a wide glass tube with air trapped by coloured oil, a scale beside the tube, a Bourdon gauge and a pump.
