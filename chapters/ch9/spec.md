# Chapter 9 specification list: Astrophysics (AQA 7408, section 3.9, option)

**Sources, read on 24 December 2026**
- AQA AS and A-level Physics specification, version 1.3 (1 June 2017): `https://filestore.aqa.org.uk/resources/physics/specifications/AQA-7407-7408-SP-2015.PDF`, pages 45-49 (content), 77-82 (mathematical requirements), 85 and 87-90 (practical skills).
- AQA A-level Physics data and formulae booklet, version 1.6, pages 1 and 4.

The wording of each bullet is the specification's. Each line has a code (S1 ...) so the coverage checklist in `build.py` can point at it.

Astrophysics is examined in Paper 3 Section B: 35 marks, taken with Section A in a 2 hour paper.

## 3.9.1 Telescopes

### 3.9.1.1 Astronomical telescope consisting of two converging lenses
| Code | Spec bullet |
|---|---|
| S1 | Ray diagram to show the image formation in normal adjustment. |
| S2 | Angular magnification in normal adjustment. M = (angle subtended by image at eye) ÷ (angle subtended by object at unaided eye). |
| S3 | Focal lengths of the lenses. M = f_o ÷ f_e. |

### 3.9.1.2 Reflecting telescopes
| Code | Spec bullet |
|---|---|
| S4 | Cassegrain arrangement using a parabolic concave primary mirror and convex secondary mirror. |
| S5 | Ray diagram to show path of rays through the telescope up to the eyepiece. |
| S6 | Relative merits of reflectors and refractors including a qualitative treatment of spherical and chromatic aberration. |

### 3.9.1.3 Single dish radio telescopes, I-R, U-V and X-ray telescopes
| Code | Spec bullet |
|---|---|
| S7 | Similarities and differences of radio telescopes compared to optical telescopes. Discussion should include structure, positioning and use, together with comparisons of resolving and collecting powers. |

The heading names infrared, ultraviolet and X-ray telescopes as well as radio telescopes, so the same comparison (structure, positioning, use, resolving power, collecting power) applies to each.

### 3.9.1.4 Advantages of large diameter telescopes
| Code | Spec bullet |
|---|---|
| S8 | Minimum angular resolution of telescope. |
| S9 | Rayleigh criterion, θ ≈ λ ÷ D. |
| S10 | Collecting power is proportional to diameter². |
| S11 | Students should be familiar with the rad as the unit of angle. |
| S12 | Comparison of the eye and CCD as detectors in terms of quantum efficiency, resolution, and convenience of use. |

Limit stated by the spec: no knowledge of the structure of the CCD is required.

## 3.9.2 Classification of stars

### 3.9.2.1 Classification by luminosity
| Code | Spec bullet |
|---|---|
| S13 | Apparent magnitude, m. |
| S14 | The Hipparcos scale. |
| S15 | Dimmest visible stars have a magnitude of 6. |
| S16 | Relation between brightness and apparent magnitude. Difference of 1 on magnitude scale is equal to an intensity ratio of 2.51. |
| S17 | Brightness is a subjective scale of measurement. |

### 3.9.2.2 Absolute magnitude, M
| Code | Spec bullet |
|---|---|
| S18 | Parsec and light year. |
| S19 | Definition of M, relation to m: m − M = 5 log (d ÷ 10). |

### 3.9.2.3 Classification by temperature, black-body radiation
| Code | Spec bullet |
|---|---|
| S20 | Stefan's law and Wien's displacement law. |
| S21 | General shape of black-body curves, use of Wien's displacement law to estimate black-body temperature of sources. λ_max T = constant = 2.9 × 10⁻³ m K. |
| S22 | Assumption that a star is a black body. |
| S23 | Inverse square law, assumptions in its application. |
| S24 | Use of Stefan's law to compare the power output, temperature and size of stars. P = σAT⁴. |

Limit stated by the spec: experimental verification is not required.

### 3.9.2.4 Principles of the use of stellar spectral classes
| Code | Spec bullet |
|---|---|
| S25 | Description of the main classes (the table below). |
| S26 | Temperature related to absorption spectra limited to Hydrogen Balmer absorption lines: requirement for atoms in an n = 2 state. |

The table in the specification:

| Spectral class | Intrinsic colour | Temperature / K | Prominent absorption lines |
|---|---|---|---|
| O | blue | 25 000 – 50 000 | He⁺, He, H |
| B | blue | 11 000 – 25 000 | He, H |
| A | blue-white | 7 500 – 11 000 | H (strongest), ionized metals |
| F | white | 6 000 – 7 500 | ionized metals |
| G | yellow-white | 5 000 – 6 000 | ionized & neutral metals |
| K | orange | 3 500 – 5 000 | neutral metals |
| M | red | < 3 500 | neutral atoms, TiO |

### 3.9.2.5 The Hertzsprung-Russell (HR) diagram
| Code | Spec bullet |
|---|---|
| S27 | General shape: main sequence, dwarfs and giants. |
| S28 | Axis scales range from −10 to +15 (absolute magnitude) and 50 000 K to 2 500 K (temperature) or OBAFGKM (spectral class). |
| S29 | Students should be familiar with the position of the Sun on the HR diagram. |
| S30 | Stellar evolution: path of a star similar to our Sun on the HR diagram from formation to white dwarf. |

### 3.9.2.6 Supernovae, neutron stars and black holes
| Code | Spec bullet |
|---|---|
| S31 | Defining properties: rapid increase in absolute magnitude of supernovae; composition and density of neutron stars; escape velocity > c for black holes. |
| S32 | Gamma ray bursts due to the collapse of supergiant stars to form neutron stars or black holes. |
| S33 | Comparison of energy output with total energy output of the Sun. |
| S34 | Use of type 1a supernovae as standard candles to determine distances. Controversy concerning accelerating Universe and dark energy. |
| S35 | Students should be familiar with the light curve of typical type 1a supernovae. |
| S36 | Supermassive black holes at the centre of galaxies. |
| S37 | Calculation of the radius of the event horizon for a black hole, Schwarzschild radius R_s, R_s ≈ 2GM ÷ c². |

Note on S31 (ours): a supernova gets brighter, so the number that is its absolute magnitude falls. The spec's phrase "increase in absolute magnitude" means an increase in brightness. `papers.md` records what the mark schemes accept.

## 3.9.3 Cosmology

### 3.9.3.1 Doppler effect
| Code | Spec bullet |
|---|---|
| S38 | Δf ÷ f = v ÷ c and z = Δλ ÷ λ = −v ÷ c for v ≪ c applied to optical and radio frequencies. |
| S39 | Calculations on binary stars viewed in the plane of orbit. |
| S40 | Galaxies and quasars. |

### 3.9.3.2 Hubble's law
| Code | Spec bullet |
|---|---|
| S41 | Red shift v = Hd. |
| S42 | Simple interpretation as expansion of universe; estimation of age of universe, assuming H is constant. |
| S43 | Qualitative treatment of Big Bang theory including evidence from cosmological microwave background radiation, and relative abundance of hydrogen and helium. |

### 3.9.3.3 Quasars
| Code | Spec bullet |
|---|---|
| S44 | Quasars as the most distant measurable objects. |
| S45 | Discovery of quasars as bright radio sources. |
| S46 | Quasars show large optical red shifts; estimation involving distance and power output. |
| S47 | Formation of quasars from active supermassive black holes. |

### 3.9.3.4 Detection of exoplanets
| Code | Spec bullet |
|---|---|
| S48 | Difficulties in the direct detection of exoplanets. |
| S49 | Detection techniques will be limited to variation in Doppler shift (radial velocity method) and the transit method. |
| S50 | Typical light curve. |

## How scientific ideas develop
The introduction to section 3.9 says that students "discover the ways in which information from these objects can be gathered", that "some indication is given of the new information gained by the use of radio astronomy", and that "the discovery of exoplanets is an example of the way in which new information is gained by astronomers". Section 4.1 of the specification lists among its aims: know that scientific knowledge and understanding develops over time; evaluate methodology, evidence and data, and resolve conflicting evidence; evaluate the role of the scientific community in validating new knowledge.

| Code | Point | Spec bullets |
|---|---|---|
| W1 | New information from radio astronomy, including the discovery of quasars as radio sources | S7, S45 |
| W2 | Evidence for the Big Bang: Hubble's law, the cosmological microwave background, the relative abundance of hydrogen and helium | S42, S43 |
| W3 | Type 1a supernova data, the accelerating Universe and dark energy as a controversy: what the data showed, why it was unexpected, why it is debated | S34 |
| W4 | Detecting exoplanets: why direct detection is difficult and what each indirect method can and cannot show | S48, S49, S50 |
| W5 | Models and their assumptions: a star as a black body, the inverse square law, a constant H, brightness as a subjective scale | S17, S22, S23, S42 |

## Mathematical skills (spec section 6)
The specification attaches no MS codes to section 3.9. These are the general skills that the content and the Paper 3B questions need.

| Code | Skill | In this chapter |
|---|---|---|
| MS 0.1 | Recognise and make use of appropriate units in calculations | light year, parsec, AU, Mpc, km s⁻¹; converting H to s⁻¹ |
| MS 0.2 | Recognise and use expressions in decimal and standard form | throughout |
| MS 0.3 | Use ratios, fractions and percentages | collecting power, intensity and power ratios |
| MS 0.5 | Use calculators to find and use power, exponential and logarithmic functions | magnitude equation, 2.51ⁿ, T⁴ |
| MS 1.1 | Use an appropriate number of significant figures | throughout |
| MS 1.4 | Make order of magnitude calculations | comparing energy outputs; estimates with quasars |
| MS 2.1 | Understand and use the symbols =, <, ≪, ≫, >, ∝, ≈, Δ | θ ≈ λ ÷ D, v ≪ c, collecting power ∝ D² |
| MS 2.2 | Change the subject of an equation, including non-linear equations | the magnitude equation for d; Stefan's law for T or r |
| MS 2.3 | Substitute numerical values into algebraic equations using appropriate units | throughout |
| MS 2.5 | Use logarithms in relation to quantities that range over several orders of magnitude | the magnitude scale; the temperature axis of the HR diagram |
| MS 3.1 | Translate information between graphical, numerical and algebraic forms | black-body curves, light curves, velocity curves, HR diagram |
| MS 3.2 | Plot two variables from experimental or other data | velocity against distance for galaxies |
| MS 3.3 | Understand that y = mx + c represents a linear relationship | v = Hd |
| MS 3.4 | Determine the slope and intercept of a linear graph | H from a gradient |
| MS 3.12 | Sketch relationships modelled by y = k ÷ x² and others | inverse square law |
| MS 4.3 | Calculate circumferences and areas of circles, surface areas and volumes of spheres | A = 4πr² in Stefan's law and the inverse square law; orbit circumference; density of a neutron star |
| MS 4.6 | Use small angle approximations | angle subtended = size ÷ distance, in radians |
| MS 4.7 | Understand the relationship between degrees and radians and translate from one to the other | Rayleigh criterion, angular magnification |

## Practical skills (spec section 8)
There are no required practicals in section 3.9, and the specification attaches no PS or AT codes to it. Paper 3B questions do test these written-paper skills with astronomical data:

| Code | Skill | In this chapter |
|---|---|---|
| PS 1.2 | Apply scientific knowledge to practical contexts | choosing and comparing telescopes and detectors |
| PS 2.1 | Comment on experimental design and evaluate scientific methods | comparing methods of detection and of measuring distance |
| PS 2.3 | Evaluate results and draw conclusions with reference to measurement uncertainties and errors | whether data support a claim |
| PS 3.1 | Plot and interpret graphs | light curves, velocity curves, spectra, Hubble plots |
| PS 3.2 | Process and analyse data using appropriate mathematical skills | throughout |

## The data sheet (AGENTS rule 6)

### Given on the data sheet
Page 4, under "Astrophysics":

| Item | As printed |
|---|---|
| Astronomical unit | 1 astronomical unit = 1.50 × 10¹¹ m |
| Light year | 1 light year = 9.46 × 10¹⁵ m |
| Parsec | 1 parsec = 2.06 × 10⁵ AU = 3.08 × 10¹⁶ m = 3.26 ly |
| Hubble constant | H = 65 km s⁻¹ Mpc⁻¹ |
| Angular magnification | M = (angle subtended by image at eye) ÷ (angle subtended by object at unaided eye) |
| Telescope in normal adjustment | M = f_o ÷ f_e |
| Rayleigh criterion | θ ≈ λ ÷ D |
| Magnitude equation | m − M = 5 log (d ÷ 10) |
| Wien's law | λ_max T = 2.9 × 10⁻³ m K |
| Stefan's law | P = σAT⁴ |
| Schwarzschild radius | R_s ≈ 2GM ÷ c² |
| Doppler shift for v ≪ c | Δf ÷ f = −Δλ ÷ λ = v ÷ c |
| Red shift | z = −v ÷ c |
| Hubble's law | v = Hd |

Page 1:

| Item | As printed |
|---|---|
| Speed of light in vacuo | c = 3.00 × 10⁸ m s⁻¹ |
| Gravitational constant | G = 6.67 × 10⁻¹¹ N m² kg⁻² |
| The Stefan constant | σ = 5.67 × 10⁻⁸ W m⁻² K⁻⁴ |
| The Wien constant | α = 2.90 × 10⁻³ m K |
| The Planck constant | h = 6.63 × 10⁻³⁴ J s |
| Sun | mass 1.99 × 10³⁰ kg, mean radius 6.96 × 10⁸ m |
| Earth | mass 5.97 × 10²⁴ kg, mean radius 6.37 × 10⁶ m |
| Geometry | arc length = rθ, circumference of circle = 2πr, area of circle = πr², area of sphere = 4πr², volume of sphere = (4 ÷ 3)πr³ |

Other parts of the data sheet that astrophysics questions use: E = hf and the photon equations (Chapter 2), the circular motion equations (Chapter 6), the gravitational field equations (Chapter 7), E = mc² (Chapter 8).

### Not on the data sheet: must be recalled
- The data sheet does not say what d, m, M, f_o, f_e, D, A, z or the units in the magnitude equation stand for. d is in parsecs. A is the surface area of the star. D is the diameter of the aperture. θ is in radians.
- The definition of absolute magnitude: the apparent magnitude at a distance of 10 pc.
- The definitions of the parsec, the light year and the astronomical unit (only their values are given).
- The intensity ratio of 2.51 for a difference of 1 magnitude, and magnitude 6 for the dimmest visible stars.
- Collecting power ∝ (diameter)².
- The inverse square law for light, I = P ÷ (4πd²), and its assumptions.
- The spectral class table (class, colour, temperature, prominent absorption lines) and the Balmer series requirement.
- The HR diagram: axes, scale values, regions, the Sun's position and its path.
- The properties of supernovae, neutron stars and black holes; the type 1a light curve.
- Age of the Universe ≈ 1 ÷ H, and that H must first be converted to s⁻¹.
- The sign convention: the data sheet prints z = −v ÷ c and Δf ÷ f = −Δλ ÷ λ = v ÷ c without saying which direction of v is positive.
- The Sun's luminosity and the Sun's absolute magnitude are not on the data sheet. The absolute magnitude (about +5; 4.8) must be recalled: Paper 3B June 2019 3.2 and June 2025 1.2 needed it. A question usually gives the luminosity; it can also be calculated from the Sun's radius, which is on the data sheet, and its surface temperature.
