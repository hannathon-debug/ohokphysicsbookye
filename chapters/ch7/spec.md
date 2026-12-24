# Chapter 7 specification list: Fields and their consequences (AQA 7408, section 3.7)

**Sources, read on 24 December 2026**
- AQA AS and A-level Physics specification, version 1.3 (1 June 2017): `https://filestore.aqa.org.uk/resources/physics/specifications/AQA-7407-7408-SP-2015.PDF`, pages 33-41 (content), 77-82 (mathematical requirements), 87-90 (practical assessment).
- AQA A-level Physics data and formulae sheet, version 1.6 (for the equations and constants the student is given).
- AQA Required practical handbook, version 2.1, pages 111-129 (required practicals 9, 10 and 11) and pages 37-59 (uncertainties, graphs and the tabulating of logarithms).

Each line has a code (S1 ...) so the coverage checklist in `build.py` can point at it. The wording is the specification's. Section 3.7 is A-level only. It names no "how scientific ideas develop" point of its own.

## 3.7.1 Fields
| Code | Spec bullet |
|---|---|
| S1 | Concept of a force field as a region in which a body experiences a non-contact force. |
| S2 | A force field can be represented as a vector, the direction of which must be determined by inspection. |
| S3 | Force fields arise from the interaction of mass, of static charge, and between moving charges. |
| S4 | Similarities between gravitational and electrostatic forces: both have inverse-square force laws that have many characteristics in common, eg use of field lines, use of potential concept, equipotential surfaces. |
| S5 | Differences: masses always attract, but charges may attract or repel. |

## 3.7.2 Gravitational fields
### 3.7.2.1 Newton's law
| Code | Spec bullet |
|---|---|
| S6 | Gravity as a universal attractive force acting between all matter. |
| S7 | Magnitude of force between point masses: F = Gm₁m₂/r², where G is the gravitational constant. |

Skill beside it: MS 0.4, estimate the gravitational force between a variety of objects.

### 3.7.2.2 Gravitational field strength
| Code | Spec bullet |
|---|---|
| S8 | Representation of a gravitational field by gravitational field lines. |
| S9 | g as force per unit mass, as defined by g = F/m. |
| S10 | Magnitude of g in a radial field given by g = GM/r². |

### 3.7.2.3 Gravitational potential
| Code | Spec bullet |
|---|---|
| S11 | Understanding of the definition of gravitational potential, including zero value at infinity. |
| S12 | Understanding of gravitational potential difference. |
| S13 | Work done in moving mass m given by ΔW = mΔV. |
| S14 | Equipotential surfaces. Idea that no work is done when moving along an equipotential surface. |
| S15 | V in a radial field given by V = −GM/r. Significance of the negative sign. |
| S16 | Graphical representations of variations of g and V with r. |
| S17 | V related to g by g = −ΔV/Δr. |
| S18 | ΔV from the area under a graph of g against r. |

Skills beside it: MS 3.8, MS 3.9, use graphical representations to investigate relationships between V, r and g.

### 3.7.2.4 Orbits of planets and satellites
| Code | Spec bullet |
|---|---|
| S19 | Orbital period and speed related to the radius of a circular orbit; derivation of T² ∝ r³. |
| S20 | Energy considerations for an orbiting satellite. Total energy of an orbiting satellite. |
| S21 | Escape velocity. |
| S22 | Synchronous orbits. |
| S23 | Use of satellites in low orbits and geostationary orbits, to include plane and radius of geostationary orbit. |

Skills beside it: MS 0.4, estimate parameters of planetary orbits, eg the kinetic energy of a planet in orbit. MS 3.11, use logarithmic plots to show relationships between T and r for given data.

## 3.7.3 Electric fields
### 3.7.3.1 Coulomb's law
| Code | Spec bullet |
|---|---|
| S24 | Force between point charges in a vacuum: F = (1/4πε₀) Q₁Q₂/r². Permittivity of free space, ε₀. |
| S25 | Air can be treated as a vacuum when calculating the force between charges. |
| S26 | For a charged sphere, charge may be considered to be at the centre. |
| S27 | Comparison of the magnitude of gravitational and electrostatic forces between subatomic particles. |

Skills beside it: MS 0.3, MS 2.3, estimate the magnitude of the electrostatic force between various charge configurations.

### 3.7.3.2 Electric field strength
| Code | Spec bullet |
|---|---|
| S28 | Representation of electric fields by electric field lines. |
| S29 | Electric field strength. E as force per unit charge, defined by E = F/Q. |
| S30 | Magnitude of E in a uniform field given by E = V/d. Derivation from work done moving charge between plates: Fd = QΔV. |
| S31 | Trajectory of a moving charged particle entering a uniform electric field initially at right angles. |
| S32 | Magnitude of E in a radial field given by E = (1/4πε₀) Q/r². |

Skills beside it: PS 1.2, PS 2.2, AT b, investigate the patterns of various field configurations using conducting paper (2D) or an electrolytic tank (3D).

### 3.7.3.3 Electric potential
| Code | Spec bullet |
|---|---|
| S33 | Understanding of the definition of absolute electric potential, including zero value at infinity, and of electric potential difference. |
| S34 | Work done in moving charge Q given by ΔW = QΔV. |
| S35 | Equipotential surfaces. No work done moving charge along an equipotential surface. |
| S36 | Magnitude of V in a radial field given by V = (1/4πε₀) Q/r. |
| S37 | Graphical representations of variations of E and V with r. |
| S38 | V related to E by E = ΔV/Δr. |
| S39 | ΔV from the area under a graph of E against r. |

## 3.7.4 Capacitance
### 3.7.4.1 Capacitance
| Code | Spec bullet |
|---|---|
| S40 | Definition of capacitance: C = Q/V. |

### 3.7.4.2 Parallel plate capacitor
| Code | Spec bullet |
|---|---|
| S41 | Dielectric action in a capacitor: C = Aε₀εᵣ/d. |
| S42 | Relative permittivity and dielectric constant. |
| S43 | Describe the action of a simple polar molecule that rotates in the presence of an electric field. |

Skills beside it: PS 1.2, PS 2.2, PS 4.3, AT f, AT g, determine the relative permittivity of a dielectric using a parallel-plate capacitor; investigate the relationship between C and the dimensions of a parallel-plate capacitor, eg using a capacitance meter.

### 3.7.4.3 Energy stored by a capacitor
| Code | Spec bullet |
|---|---|
| S44 | Interpretation of the area under a graph of charge against pd. |
| S45 | E = ½QV = ½CV² = ½Q²/C. |

### 3.7.4.4 Capacitor charge and discharge
| Code | Spec bullet |
|---|---|
| S46 | Graphical representation of charging and discharging of capacitors through resistors. Corresponding graphs for Q, V and I against time for charging and discharging. |
| S47 | Interpretation of gradients and areas under graphs where appropriate. |
| S48 | Time constant RC. Calculation of time constants, including their determination from graphical data. |
| S49 | Time to halve, T½ = 0.69RC. |
| S50 | Quantitative treatment of capacitor discharge, Q = Q₀e^(−t/RC). Use of the corresponding equations for V and I. |
| S51 | Quantitative treatment of capacitor charge, Q = Q₀(1 − e^(−t/RC)). |
| S52 | **Required practical 9:** investigation of the charge and discharge of capacitors. Analysis techniques should include log-linear plotting leading to a determination of the time constant, RC. |

Skills beside it: MS 3.8, MS 3.10, MS 3.11, PS 2.2, PS 2.3, AT f, AT k.

## 3.7.5 Magnetic fields
### 3.7.5.1 Magnetic flux density
| Code | Spec bullet |
|---|---|
| S53 | Force on a current-carrying wire in a magnetic field: F = BIl when the field is perpendicular to the current. |
| S54 | Fleming's left hand rule. |
| S55 | Magnetic flux density B and the definition of the tesla. |
| S56 | **Required practical 10:** investigate how the force on a wire varies with flux density, current and length of wire using a top pan balance. |

### 3.7.5.2 Moving charges in a magnetic field
| Code | Spec bullet |
|---|---|
| S57 | Force on charged particles moving in a magnetic field, F = BQv when the field is perpendicular to the velocity. |
| S58 | Direction of the force on positive and negative charged particles. |
| S59 | Circular path of particles; application in devices such as the cyclotron. |

Skill beside it: MS 4.3, convert between 2D representations and 3D situations.

### 3.7.5.3 Magnetic flux and flux linkage
| Code | Spec bullet |
|---|---|
| S60 | Magnetic flux defined by Φ = BA, where B is normal to A. |
| S61 | Flux linkage as NΦ, where N is the number of turns cutting the flux. |
| S62 | Flux and flux linkage passing through a rectangular coil rotated in a magnetic field: flux linkage NΦ = BAN cos θ. |
| S63 | **Required practical 11:** investigate, using a search coil and oscilloscope, the effect on magnetic flux linkage of varying the angle between a search coil and the magnetic field direction. |

### 3.7.5.4 Electromagnetic induction
| Code | Spec bullet |
|---|---|
| S64 | Simple experimental phenomena. |
| S65 | Faraday's and Lenz's laws. |
| S66 | Magnitude of induced emf = rate of change of flux linkage, ε = NΔΦ/Δt. |
| S67 | Applications such as a straight conductor moving in a magnetic field. |
| S68 | Emf induced in a coil rotating uniformly in a magnetic field: ε = BANω sin ωt. |

### 3.7.5.5 Alternating currents
| Code | Spec bullet |
|---|---|
| S69 | Sinusoidal voltages and currents only; root mean square, peak and peak-to-peak values for sinusoidal waveforms only. I_rms = I₀/√2, V_rms = V₀/√2. |
| S70 | Application to the calculation of mains electricity peak and peak-to-peak voltage values. |
| S71 | Use of an oscilloscope as a dc and ac voltmeter, to measure time intervals and frequencies, and to display ac waveforms. No details of the structure of the instrument are required, but familiarity with the operation of the controls is expected. |

### 3.7.5.6 The operation of a transformer
| Code | Spec bullet |
|---|---|
| S72 | The transformer equation: Nₛ/Nₚ = Vₛ/Vₚ. |
| S73 | Transformer efficiency = IₛVₛ/IₚVₚ. |
| S74 | Production of eddy currents. |
| S75 | Causes of inefficiencies in a transformer. |
| S76 | Transmission of electrical power at high voltage, including calculations of power loss in transmission lines. |

Skills beside it: MS 0.3, AT b, AT h, investigate relationships between currents, voltages and numbers of coils in transformers.

## What the data sheet gives, and what it does not

**Constants and data given:** G = 6.67 × 10⁻¹¹ N m² kg⁻², g = 9.81 N kg⁻¹ (also as 9.81 m s⁻²), ε₀ = 8.85 × 10⁻¹² F m⁻¹, μ₀ = 4π × 10⁻⁷ H m⁻¹ (not needed by anything in 3.7), e = 1.60 × 10⁻¹⁹ C, mₑ = 9.11 × 10⁻³¹ kg, e/mₑ = 1.76 × 10¹¹ C kg⁻¹, m_p = 1.67(3) × 10⁻²⁷ kg, e/m_p = 9.58 × 10⁷ C kg⁻¹, m_n = 1.67(5) × 10⁻²⁷ kg. Astronomical data: Sun, mass 1.99 × 10³⁰ kg, mean radius 6.96 × 10⁸ m; Earth, mass 5.97 × 10²⁴ kg, mean radius 6.37 × 10⁶ m. Geometry: circumference and area of a circle, area and volume of a sphere, arc length.

**Equations given**
| Topic | On the data sheet |
|---|---|
| Gravitational fields | F = Gm₁m₂/r²; g = F/m; g = GM/r²; ΔW = mΔV; V = −GM/r; g = −ΔV/Δr |
| Electric fields | F = (1/4πε₀)Q₁Q₂/r²; F = EQ; E = V/d; ΔW = QΔV; E = (1/4πε₀)Q/r²; V = (1/4πε₀)Q/r; E = ΔV/Δr |
| Capacitors | C = Q/V; C = Aε₀εᵣ/d; E = ½QV = ½CV² = ½Q²/C; Q = Q₀(1 − e^(−t/RC)); Q = Q₀e^(−t/RC); time constant RC |
| Magnetic fields | F = BIl; F = BQv; Φ = BA; NΦ = BAN cos θ; ε = NΔΦ/Δt; ε = BANω sin ωt; I_rms = I₀/√2; V_rms = V₀/√2; Nₛ/Nₚ = Vₛ/Vₚ; efficiency = IₛVₛ/IₚVₚ |
| From earlier chapters, used here | circular motion (ω = v/r = 2πf, a = v²/r = ω²r, F = mv²/r = mω²r); Eₖ = ½mv²; I = ΔQ/Δt; V = W/Q; P = VI = I²R = V²/R |

**Not given, so recalled or derived:**
- every definition in words (force field, field strength, potential, potential difference, equipotential, capacitance, relative permittivity, the tesla, magnetic flux, flux linkage, Faraday's law, Lenz's law, rms value, time constant);
- gravitational potential energy E_p = −GMm/r and electric potential energy E_p = (1/4πε₀)Qq/r (each is the potential multiplied by the mass or charge);
- orbital speed v = √(GM/r), T² = 4π²r³/GM, kinetic energy GMm/2r and total energy −GMm/2r of a satellite, escape velocity v = √(2GM/r) (each is derived, and a question can ask for the derivation);
- the radius and period of a geostationary orbit, and the plane of the orbit;
- the discharge equations for V and I (V = V₀e^(−t/RC), I = I₀e^(−t/RC)) and the charging equation for V; the charging current also decays as I = I₀e^(−t/RC);
- time to halve T½ = 0.69RC (in the specification, not on the data sheet; it is RC ln 2);
- the log form ln V = ln V₀ − t/RC and the meaning of its gradient;
- r = mv/BQ for a charge moving in a magnetic field, and the cyclotron frequency (derived from F = BQv and circular motion);
- QV = ½mv² for a charge accelerated from rest through a pd (built from ΔW = QΔV and Eₖ = ½mv²). The data sheet's list for the Turning points option, which this student does not take, prints r = mv/Be and ½mv² = eV for an electron, so the chapter says these two are not in the fields parts of the data sheet;
- ε = Blv for a straight conductor (derived from ε = NΔΦ/Δt);
- peak-to-peak value = 2 × peak value; the mains values are not on the data sheet;
- power loss in a cable P = I²R is on the data sheet as an electricity equation; its use for transmission lines is recalled.

## Mathematical skills this chapter teaches or relies on (spec section 6)
| Code | Skill | In this chapter |
|---|---|---|
| MS 0.3 | Use ratios, fractions and percentages | used throughout (ratio questions on g, F, C, transformers, efficiency) |
| MS 0.4 | Estimate results | estimates of gravitational and electrostatic forces and orbital quantities |
| MS 0.5 | Use calculators to find and use power, exponential and logarithmic functions | taught with capacitor discharge |
| MS 1.4 | Make order of magnitude calculations | ratio of electrostatic to gravitational force |
| MS 2.2, 2.3 | Change the subject of an equation, including non-linear equations; substitute values | used throughout |
| MS 2.5 | Use logarithms in relation to quantities that range over several orders of magnitude | taught: log scales |
| MS 3.1 to 3.5 | Translate between graphs, numbers and algebra; plot; y = mx + c; gradient and intercept | used (taught in Chapter 1) |
| MS 3.6, 3.7 | Tangent to a curve as a rate of change; instantaneous and average rates | recapped and practised (taught in Chapter 4): current from a charge-time graph, field strength from a potential graph, emf from a flux linkage graph |
| MS 3.8 | Physical significance of the area under a curve; estimating it | recapped and practised: ΔV from g-r and E-r graphs, energy from a Q-V graph, charge from an I-t graph |
| MS 3.9 | Rates of change without calculus, eg Δx/Δt = −λx by a graphical method | capacitor discharge: ΔQ/Δt = −Q/RC |
| MS 3.10 | Interpret logarithmic plots | taught: time constant from a plot of ln V against time |
| MS 3.11 | Use logarithmic plots to test exponential and power law variations | taught: ln-linear plots for exponentials, log-log plots for power laws (T and r) |
| MS 3.12 | Sketch y = k/x, y = k/x², y = kx, y = sin x, y = cos x, y = e^(±x) | field and potential graphs, discharge curves, flux linkage and emf graphs |
| MS 4.2 | Visualise and represent 2D and 3D forms | Fleming's left-hand rule, dot and cross notation |
| MS 4.4, 4.5 | Pythagoras; sin, cos and tan | resultant fields at right angles, flux linkage at an angle |
| MS 4.7 | Degrees and radians | ωt in ε = BANω sin ωt |

## Practical skills and apparatus this chapter teaches (spec section 8)
| Code | Skill | In this chapter |
|---|---|---|
| PS 1.1, 1.2 | Solve problems set in practical contexts; apply scientific knowledge to practical contexts | questions set in the three required practicals and their variants |
| PS 2.1 | Comment on experimental design and evaluate scientific methods | choice of meter, sampling rate, settings |
| PS 2.2 | Present data in appropriate ways | ln column, log axes, table headings |
| PS 2.3 | Evaluate results and draw conclusions with reference to measurement uncertainties and errors | time constant, flux density |
| PS 2.4 | Identify variables including those that must be controlled | planning each practical |
| PS 3.1, 3.2 | Plot and interpret graphs; process and analyse data | log-linear and log-log plots, tangents, areas |
| PS 4.1 | Know how to use instruments and techniques | oscilloscope, data logger, top pan balance, search coil |
| AT b | Digital instruments, including multimeters | voltmeter and ammeter in the capacitor practical, top pan balance |
| AT f, g | Construct, design and check circuits, including those where polarity is important | electrolytic capacitors, charge and discharge circuits |
| AT h | Signal generator and oscilloscope, including volts/division and time-base | taught |
| AT k | Data logger with sensors, software to process data | capacitor discharge with a data logger |

## Required practicals in this chapter
| No. | Title (specification wording) | Handbook method, in our own words |
|---|---|---|
| 9 | Investigation of the charge and discharge of capacitors. Analysis techniques should include log-linear plotting leading to a determination of the time constant, RC. | A capacitor is charged from a battery through a two-way switch, then discharged through a known resistor. The pd across it is read from a digital voltmeter at fixed time intervals from the moment of switching (a trial discharge first, to choose the interval). V against t gives a decay curve. ln V against t gives a straight line of gradient −1/RC, so RC comes from the gradient, and C if R is known. It is repeated with other resistors and capacitors. For charging, the pd is recorded at fixed intervals after the switch is closed, starting from an uncharged capacitor; V = V₀(1 − e^(−t/RC)). Electrolytic capacitors must be connected with the right polarity and rated above the supply pd. Suggested values give RC between 10 s and 500 s. |
| 10 | Investigate how the force on a wire varies with flux density, current and length of wire using a top pan balance. | A straight wire is clamped between the poles of magnets that sit in a cradle on a top pan balance. The balance is zeroed with no current. The current is set (up to about 6 A, read on an ammeter) and the balance reading m recorded for a range of currents, then repeated and averaged. The force on the wire equals the change in balance reading × g, and acts on the magnets in the opposite direction to the force on the wire. m against I is a straight line through the origin; B = gradient × g ÷ L, with L the length of wire in the field (the length of the magnets, ignoring edge effects) and m in kg. Other lengths: turn or add magnets. The wire gets warm at high current. |
| 11 | Investigate, using a search coil and oscilloscope, the effect on magnetic flux linkage of varying the angle between a search coil and magnetic field direction. | A large circular coil carries an alternating current (50 Hz, or a higher frequency from a signal generator for a larger emf), so its field alternates. A small search coil at its centre is connected to an oscilloscope. The peak emf induced in the search coil is proportional to the peak flux linkage. The search coil is turned through measured angles (protractor) and the peak emf read from the trace each time. The emf is greatest when the field is along the axis of the search coil and varies as the cosine of the angle between the field and the normal to the coil. |
