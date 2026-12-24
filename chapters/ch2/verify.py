"""Separate solutions for Chapter 2.

Every worked example and every question with a number in its answer is
recalculated here from the data in the question, then compared with what
build.py prints. Run it after any change to build.py:

    python chapters/ch2/verify.py

A line that starts with DIFF means the calculation and the book disagree, or
the book no longer prints that value in that question.
"""
import math, pathlib, re
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
SRC = (pathlib.Path(__file__).parent/'build.py').read_text(encoding='utf-8')
total = 0

def norm(t):
    t = re.sub(r'\{x10\((-?\d+)\)\}', r'e\1', t)
    t = re.sub(r'(?:&nbsp;| )?×(?:&nbsp;| )?10<sup>([−-]?\d+)</sup>', r'e\1', t)
    return t.replace('−', '-').replace('&nbsp;', ' ')

def _between(a, b):
    i = SRC.index(a)
    return SRC[i:SRC.index(b, i)]

_ends = {'A': 'def x2B():', 'B': 'def x2C():', 'C': 'def x2D():', 'D': 'def x2E():', 'E': 'def x2F():',
         'F': 'def x2G():', 'G': 'def x2H():', 'H': '# ---------- opener'}
_ex = {k: [norm(c) for c in re.split(r'\n    q\(', _between(f'def x2{k}():', e))[1:]] for k, e in _ends.items()}
_teach = _between('# ---------- 2.1', '# ================= mixed')
_eg = [norm(c) for c in re.split(r'\nex\(', _teach)[1:]]
_chq = [norm(c) for c in re.split(r'\nchallenge\(', _teach)[1:]]
_mixq = [norm(c) for c in re.split(r'\n[Qq]\(', _between('# ================= mixed', '<div class="sum">'))[1:]]
_mixa = [norm(c) for c in re.split(r"\nf'", _between("A('Mixed exercise',[", '\nCSS='))[1:]]

def Q(ex, n):
    """Source of question n of Exercise 2<ex>, with its answer."""
    return _ex[ex][n-1]
def EG(n):
    """Source of worked example n. It ends where the next block of teaching starts."""
    return _eg[n-1].split('\nadd(')[0].split('\nkey(')[0].split('\np(')[0].split('\nx2')[0]
def CH(ex):
    """Source of the challenge of Exercise 2<ex>: the question, then its answer."""
    return _chq['ABCDEFGH'.index(ex)].split('\n')[0] + norm(_between(f"A('Exercise 2{ex}',", '\n'))
def MX(n):
    """Source of mixed exercise question n, with its answer."""
    return _mixq[n-1].split('\nadd(')[0] + (_mixa[n-1] if n <= len(_mixa) else '')
TEXT = norm(_teach)

def _sf(s):
    d = re.sub(r'e-?\d+$', '', s).lstrip('+-').replace('.', '').lstrip('0')
    return len(d)

def ck(name, calc, where, printed, sf=None):
    """calc is recalculated from the question's data; printed is the value as the book prints it
    (for example '2.45e6'), and must appear in the source text `where`."""
    global total
    n = sf or _sf(printed)
    found = re.search(rf'(?<![\d.]){re.escape(printed)}(?!\d)', where) is not None
    same = float(f'{calc:.{n-1}e}') == float(f'{float(printed):.{n-1}e}')
    total += not (found and same)
    print(f'{"ok  " if found and same else "DIFF"} {name:<46} calc {calc:.5g}   book {printed}' + ('' if found else '   (not printed in this question)'))

def true(name, cond):
    global total
    total += not cond
    print(f'{"ok  " if cond else "DIFF"} {name}')

def key(name, where, letter):
    """The multiple-choice answer printed for this question is `letter`."""
    true(f'{name}: key {letter}', f'<b>{letter}</b> {{M}}' in where)

def has(name, where, *strings):
    """Each string is printed in this question."""
    for s in strings:
        true(f'{name}: prints {s}', s in where)

e, h, c = 1.60e-19, 6.63e-34, 3.00e8
me, mp, mn = 9.11e-31, 1.673e-27, 1.675e-27
MeV = 1.60e-13
REST = {'e': 0.510999, 'mu': 105.659, 'pi+': 139.576, 'pi0': 134.972, 'K+': 493.821, 'K0': 497.762, 'p': 938.257, 'n': 939.551}

def a_mass(Z, A): return Z*mp + (A-Z)*mn
def a_sc(Z, A, ion=None):
    """Specific charge of a nucleus, or of an ion whose charge is ion × e."""
    return (Z if ion is None else ion)*e/a_mass(Z, A)

# (charge, baryon number, electron lepton number, muon lepton number)
a_NUM = {'p': (1, 1, 0, 0), 'n': (0, 1, 0, 0), 'γ': (0, 0, 0, 0), '{PI0}': (0, 0, 0, 0),
         '{EM}': (-1, 0, 1, 0), '{EP}': (1, 0, -1, 0), '{NE}': (0, 0, 1, 0), '{NEB}': (0, 0, -1, 0), '{NUBAR}': (0, 0, -1, 0),
         '{MUM}': (-1, 0, 0, 1), '{NM}': (0, 0, 0, 1), '{WP}': (1, 0, 0, 0), '{WM}': (-1, 0, 0, 0)}
a_NUC = r'nuc\((\d+),"?(-?\d+)"?,["\'](\w+)["\']\)'

def a_side(terms):
    rows = []
    for t in terms.split(' + '):
        m = re.fullmatch(r'\{'+a_NUC+r'\}', t)
        rows.append((int(m[2]), int(m[1]), int(m[3] == 'e'), 0) if m else a_NUM[t])
    return [sum(col) for col in zip(*rows)]

def a_eq(name, where, equation):
    """The equation is printed, and charge, nucleon number and each lepton number balance."""
    left, right = equation.split(' → ')
    true(f'{name}: printed and balanced', equation in where.replace(' {M}', '') and a_side(left) == a_side(right))

def a_only(name, where, options, value, letter):
    """Exactly one of the printed options agrees with the calculated value, and the key names it."""
    agree = [x for x, o in zip('ABCD', options) if abs(value/float(o)-1) < 0.05]
    true(f'{name}: only option {letter} agrees with {value:.4g}', agree == [letter] and all(o in where for o in options))
    key(name, where, letter)

a_fig = {'math': math}
exec(re.search(r'def st\(r\):.*\n.*\n', SRC)[0], a_fig)
a_strong = a_fig['st']
a_spectrum = eval(re.search(r'    N=(lambda e: .+)', SRC)[1], {'math': math})


print('\n===== 2.1 Constituents of the atom')
has('particle table', TEXT, '+1.60e-19', '1.673e-27', '1.675e-27', '-1.60e-19', '9.11e-31')
ck('particle table: proton mass / electron mass', mp/me, TEXT, '1800', sf=2)

true('Ex 1 neutrons and electrons', (27-13, 13-3) == (14, 10))
has('Ex 1', EG(1), '27 - 13 = 14', '13 - 3 = 10')
ck('Ex 2a electron', -e/me, EG(2), '-1.76e11')
ck('Ex 2b charge / C', 26*e, EG(2), '4.16e-18')
ck('Ex 2b mass / kg', a_mass(26, 56), EG(2), '9.37e-26')
ck('Ex 2b Fe-56 nucleus', a_sc(26, 56), EG(2), '4.44e7')
# The data sheet's 9.58e7 comes from unrounded constants; its own e and m_p give 9.56e7.
has('Ex 2b data sheet value for a proton', EG(2), '9.58e7')
ck('Ex 3 charge / C', 2*e, EG(3), '3.20e-19')
ck('Ex 3 mass / kg', a_mass(12, 24), EG(3), '4.02e-26')
ck('Ex 3 Mg ion', a_sc(12, 24, 2), EG(3), '7.96e6')

a_m = 17*e/4.64e7
ck('Ex 4 charge / C', 17*e, EG(4), '2.72e-18')
ck('Ex 4 mass / kg', a_m, EG(4), '5.86e-26')
ck('Ex 4 mass of protons / kg', 17*mp, EG(4), '2.84e-26')
ck('Ex 4 mass of neutrons / kg', a_m-17*mp, EG(4), '3.02e-26')
ck('Ex 4 neutrons', (a_m-17*mp)/mn, EG(4), '18')
ck('Ex 4 note: nucleons', a_m/1.67e-27, EG(4), '35')
true('Ex 5 C-12 has the greater specific charge', a_sc(6, 12) > a_sc(6, 14))
has('Ex 5', EG(5), 'so {nuc(12,6,"C")} has the greater specific charge')

a_q = Q('A', 1)
a_v = [a_sc(8, 16, -2), a_sc(3, 7, 1), a_sc(12, 24, 2), a_sc(4, 9, 2)]
for a_n, a_x, a_b in zip(('O 2-', 'Li +', 'Mg 2+', 'Be 2+'), a_v, ('1.19', '1.37', '0.80', '2.12')):
    ck(f'2A Q1 {a_n} / 1e7', abs(a_x)/1e7, a_q, a_b)
true('2A Q1 greatest is D', max(a_v, key=abs) == a_v[3])
key('2A Q1', a_q, 'D')

a_q = Q('A', 2)
a_m = e/4.0e7
ck('2A Q2 mass per proton / kg', a_m, a_q, '4.00e-27')
ck('2A Q2 neutrons per proton', (a_m-mp)/mn, a_q, '1.4')
a_only('2A Q2', a_q, ['0.42', '0.72', '1.4', '2.4'], (a_m-mp)/mn, 'C')
ck('2A Q2 option A: protons per nucleon', mp/a_m, a_q, '0.42')
ck('2A Q2 option B: protons per neutron', mn/(a_m-mp), a_q, '0.72')
ck('2A Q2 option D: nucleons per proton', a_m/mp, a_q, '2.4')

a_q = Q('A', 3)
a_m, a_c = 6.19e-26, 6.19e-26*4.39e7
ck('2A Q3a charge / C', a_c, a_q, '2.72e-18')
ck('2A Q3a protons', a_c/e, a_q, '17')
ck('2A Q3a mass of neutrons / kg', a_m-17*mp, a_q, '3.35e-26')
ck('2A Q3a neutrons', (a_m-17*mp)/mn, a_q, '20')
ck('2A Q3b ion charge / C', -2.58e6*a_m, a_q, '-1.60e-19')
ck('2A Q3b electrons', 17+2.58e6*a_m/e, a_q, '18')
ck('2A Q3c mass of the other isotope / 1e-26 kg', (17*mp+18*mn)/1e-26, a_q, '5.86')
ck('2A Q3c ratio', a_m/(17*mp+18*mn), a_q, '1.06')

a_q = Q('A', 4)
a_m = 2*3.0*MeV/1.2e7**2
ck('2A Q4 kinetic energy / J', 3.0*MeV, a_q, '4.8e-13')
ck('2A Q4 mass / kg', a_m, a_q, '6.7e-27')
ck('2A Q4 charge / C', 4.8e7*a_m, a_q, '3.2e-19')
true('2A Q4 four nucleons, charge +2e', (round(a_m/mp), round(4.8e7*a_m/e)) == (4, 2))

a_q = Q('A', 5)
a_m = a_mass(19, 39)
ck('2A Q5a mass / kg', a_m, a_q, '6.53e-26')
ck('2A Q5a ion', e/a_m, a_q, '2.45e6')
ck('2A Q5b with the charge of the nucleus', 19*e/a_m, a_q, '4.66e7')
ck('2A Q5c mass of 18 electrons / kg', 18*me, a_q, '1.64e-29')
ck('2A Q5c percentage', 100*18*me/a_m, a_q, '0.025')

a_q = Q('A', 6)
ck('2A Q6b C-14 at the start', 1.3e-12*4.0e22, a_q, '5.2e10')
ck('2A Q6b decayed', 1.3e-12*4.0e22-6.5e9, a_q, '4.55e10')
ck('2A Q6c ratio in the first tool', 6.5e9/4.0e22, a_q, '1.6e-13')
true('2A Q6c first tool is older', 6.5e9/4.0e22 < 3.9e-13 < 1.3e-12)

a_q = Q('A', 7)
ck('2A Q7 He-4', a_sc(2, 4), a_q, '4.78e7')
ck('2A Q7 O-16', a_sc(8, 16), a_q, '4.78e7')
ck('2A Q7 Cl-35 ion', a_sc(17, 35, -1), a_q, '-2.73e6')
ck('2A Q7 Cl-37 ion', a_sc(17, 37, -1), a_q, '-2.58e6')

a_q = CH('A')
a_m = e/5.03e6
ck('2A challenge Z', 4.53e7/5.03e6, a_q, '9')
ck('2A challenge mass / kg', a_m, a_q, '3.18e-26')
ck('2A challenge mass of neutrons / kg', a_m-9*mp, a_q, '1.68e-26')
ck('2A challenge neutrons', (a_m-9*mp)/mn, a_q, '10')
true('2A challenge A', 9+round((a_m-9*mp)/mn) == 19 and '<i>A</i> = 19' in a_q)


print('\n===== 2.2 Stable and unstable nuclei')
true('force graph: repulsive below 0.5 fm, attractive above', a_strong(.45) > 0 and abs(a_strong(.5)) < 1e-9 and a_strong(.55) < 0)
a_peak = max(-a_strong(r/100) for r in range(50, 400))
true('force graph: under 5% of its peak at 3 fm', -a_strong(3) < 0.05*a_peak < -a_strong(2))

a_eq('Ex 7a', EG(7), '{nuc(210,84,"Po")} → {nuc(206,82,"Pb")} + {nuc(4,2,"α")}')
a_eq('Ex 7b', EG(7), '{nuc(60,27,"Co")} → {nuc(60,28,"Ni")} + {nuc(0,"-1","e")} + {NUBAR}')
a_al = (235-207)/4
true('Ex 8 alpha', a_al == 7)
true('Ex 8 Z after the alphas', 92-2*a_al == 78)
true('Ex 8 beta', 82-(92-2*a_al) == 4)
has('Ex 8', EG(8), '235 - 207 = 28', '28 ÷ 4 = 7', '92 - (7 × 2) = 78', '82 - 78 = 4')

a_X, a_Y = (3.6,), (3.6, 5.0)
true('2B Q1 only D is true', [min(a_Y) > max(a_X), max(a_Y) < 4.5, max(a_X) >= 4.5, len(set(a_Y)) == 2] == [False, False, False, True])
key('2B Q1', Q('B', 1), 'D')

a_q = Q('B', 2)
a_v = [a_sc(88, 228), a_sc(39, 90), a_sc(7, 14), a_sc(82, 206)]
for a_n, a_x, a_b in zip(('Ra-228', 'Y-90', 'N-14', 'Pb-206'), a_v, ('3.69', '4.14', '4.78', '3.80')):
    ck(f'2B Q2 {a_n} / 1e7', a_x/1e7, a_q, a_b)
true('2B Q2 greatest is C', max(a_v) == a_v[2])
key('2B Q2', a_q, 'C')

a_q = Q('B', 3)
a_r = {n: float(r) for r, n in re.findall(r"\(([\d.]+),'([PQRS])'\)", a_q)}
true('2B Q3 zero force at Q, which is at 0.5 fm', a_r['Q'] == .5 and abs(a_strong(a_r['Q'])) < 1e-9)
true('2B Q3 repulsive at P, attractive at R', a_strong(a_r['P']) > 0 > a_strong(a_r['R']))
true('2B Q3 negligible at S, which is beyond 3 fm', a_r['S'] > 3 and -a_strong(a_r['S']) < 0.01*a_peak)
has('2B Q3a', a_q, '0.5e-15', '3e-15')

true('2B Q4 Pb-208 has many more neutrons than protons', 208-82 > 1.5*82)

a_q = Q('B', 5)
a_al = (232-224)/4
true('2B Q5a two alpha, two beta', a_al == 2 and 88-(90-2*a_al) == 2)
has('2B Q5a', a_q, 'so 2 α', '90 - 4 = 86', '88 - 86 = 2')
true('2B Q5b thorium again, A lower by 4', (90-2+1+1, 232-4) == (90, 228))
a_eq('2B Q5c', a_q, '{nuc(228,88,"Ra")} → {nuc(228,89,"Ac")} + {nuc(0,"-1","e")} + {NUBAR}')

a_q = Q('B', 6)
a_top = max((i*1.7/80 for i in range(81)), key=a_spectrum)
true(f'2B Q6b graph peaks at {a_top:.3f} MeV, near 0.65', abs(a_top-0.65) < 0.05)
true('2B Q6b graph ends at 1.7 MeV', a_spectrum(1.7) == 0 < a_spectrum(1.65))
ck('2B Q6b antineutrino energy / MeV', 1.7-0.65, a_q, '1.05')
true('2B Q6b energy from the drawn peak is in the accepted range', 1.0 <= 1.7-a_top <= 1.1 and 'accept 1.0 to 1.1 MeV' in a_q)

a_q = Q('B', 7)
a_d, a_n = (1.0, 2.0, 3.0, 3.5, 4.0, 4.5, 5.0), (1208, 1158, 1073, 588, 30, 1, 0)
has('2B Q7 table', a_q, "'1.0','2.0','3.0','3.5','4.0','4.5','5.0'", "'1208','1158','1073','588','30','1','0'")
true('2B Q7a first reading below 1% of the start is at 4.5 cm', next(d for d, n in zip(a_d, a_n) if n < 12.08) == 4.5)
true('2B Q7b more than 80% of the counts are lost from 3.0 to 4.0 cm', a_n[2]-a_n[4] > 0.8*a_n[0])

a_q = Q('B', 8)
ck('2B Q8a U-238', a_sc(92, 238), a_q, '3.69e7')
ck('2B Q8a Th-234', a_sc(90, 234), a_q, '3.68e7')
true('2B Q8a thorium nucleus', (238-4, 92-2) == (234, 90) and '{nuc(234,90,"Th")}' in a_q)
true('2B Q8b beta emission increases it', a_sc(91, 234) > a_sc(90, 234))

true('2B challenge: same Z, A - 4, 4 fewer neutrons', (-2+1+1, -4, -4-(-2+1+1)) == (0, -4, -4))
true('2B challenge c: greater', a_sc(90, 228) > a_sc(90, 232))
has('2B challenge', CH('B'), '4 fewer neutrons', 'Greater')


print('\n===== 2.3 Particles, antiparticles and photons')
for a_n, a_b in (('e', '0.510999'), ('p', '938.257'), ('n', '939.551')):
    ck(f'rest energy table: {a_n} / MeV', REST[a_n], TEXT, a_b)
ck('1 MeV / J', 1e6*e, TEXT, '1.60e-13')
has('photon equation note', TEXT, '6.63e-34', '3.00e8')

a_E = h*c/450e-9
ck('Ex 10 energy / J', a_E, EG(10), '4.42e-19')
ck('Ex 10 energy / eV', a_E/e, EG(10), '2.76')
true('Ex 10 visible photons are about 2 to 3 eV', [round(h*c/x/e) for x in (700e-9, 400e-9)] == [2, 3])

a_E = REST['e']*MeV
ck('Ex 11 energy / J', a_E, EG(11), '8.18e-14')
ck('Ex 11 frequency / Hz', a_E/h, EG(11), '1.23e20')
ck('Ex 11 wavelength / m', h*c/a_E, EG(11), '2.43e-12')
ck('Ex 12 rest energy of the pair / MeV', 2*REST['e'], EG(12), '1.022')
ck('Ex 12 kinetic energy / MeV', 3.20-2*REST['e'], EG(12), '2.18')

a_q = Q('C', 1)
a_f = REST['p']*MeV/h
a_opt = ['1.13e23', '2.26e23', '4.53e23', '1.42e36']
a_only('2C Q1', a_q, a_opt, a_f, 'B')
ck('2C Q1 frequency / Hz', a_f, a_q, a_opt[1])
ck('2C Q1 option A: half the rest energy', a_f/2, a_q, a_opt[0])
ck('2C Q1 option C: both rest energies', 2*a_f, a_q, a_opt[2])
ck('2C Q1 option D: energy left in MeV', REST['p']/h, a_q, a_opt[3])

a_q = Q('C', 2)
a_E = REST['p']*MeV
a_opt = ['3.3e-16', '6.6e-16', '1.3e-15', '2.6e-15']
a_only('2C Q2', a_q, a_opt, h*c/(2*a_E), 'B')
ck('2C Q2 rest energy / J', a_E, a_q, '1.50e-10')
ck('2C Q2 wavelength / m', h*c/(2*a_E), a_q, a_opt[1])
ck('2C Q2 option A: four rest energies', h*c/(4*a_E), a_q, a_opt[0])
ck('2C Q2 option C: one rest energy', h*c/a_E, a_q, a_opt[2])
ck('2C Q2 option D: half a rest energy', h*c/(a_E/2), a_q, a_opt[3])

a_q = Q('C', 3)
ck('2C Q3a rest energy / J', REST['e']*MeV, a_q, '8.2e-14')
a_v = {'P': 7.1e-14, 'Q': 8.0e-14, 'R': 0.43*MeV, 'S': 0.60*MeV}
true('2C Q3a only S has at least the rest energy', [k for k, x in a_v.items() if x >= REST['e']*MeV] == ['S'] and 'only S' in a_q)

a_q = Q('C', 4)
ck('2C Q4a energy / J', 5.00*MeV, a_q, '8.0e-13')
ck('2C Q4a wavelength / m', h*c/(5.00*MeV), a_q, '2.49e-13')
ck('2C Q4b kinetic energy / MeV', 5.00-2*REST['e'], a_q, '3.98')
ck('2C Q4c each photon / MeV', REST['e'], a_q, '0.51')
ck('2C Q4d threshold / MeV', 2*REST['e'], a_q, '1.02')
true('2C Q4d 0.90 MeV is not enough', 0.90 < 2*REST['e'])

a_q = Q('C', 5)
a_E = h*c/650e-9
ck('2C Q5a photon energy / J', a_E, a_q, '3.06e-19')
ck('2C Q5a photons per second', 2.5e-3/a_E, a_q, '8.2e15')
ck('2C Q5b ratio of rates', a_E/(h*c/450e-9), a_q, '0.69')

a_q = Q('C', 6)
a_E = REST['pi0']/2
a_eq('2C Q6', a_q, '{PI0} → γ + γ')
ck('2C Q6a photon energy / MeV', a_E, a_q, '67.5')
ck('2C Q6a photon energy / J', a_E*MeV, a_q, '1.08e-11')
ck('2C Q6a wavelength / m', h*c/(a_E*MeV), a_q, '1.84e-14')

ck('2C Q7b path difference / m', c*0.40e-9, Q('C', 7), '0.12')
ck('2C Q7b distance from the midpoint / m', c*0.40e-9/2, Q('C', 7), '0.060')

a_q = Q('C', 8)
a_eq('2C Q8', a_q, '{PI0} → {EM} + {EP} + γ')
ck('2C Q8a kinetic energy / MeV', REST['pi0']-60.0-2*REST['e'], a_q, '74.0')
true('2C Q8 60.0 MeV is a possible photon energy', 60.0 < (REST['pi0']**2-(2*REST['e'])**2)/(2*REST['pi0']))

a_q = CH('C')
a_E = REST['e']+0.25
ck('2C challenge photon energy / MeV', a_E, a_q, '0.761')
ck('2C challenge photon energy / J', a_E*MeV, a_q, '1.22e-13')
ck('2C challenge wavelength / m', h*c/(a_E*MeV), a_q, '1.6e-12')


print('\n===== 2.4 Particle interactions')
a_eq('table: beta-minus', TEXT, 'n → p + {EM} + {NEB}')
a_eq('table: beta-plus', TEXT, 'p → n + {EP} + {NE}')
a_eq('table: electron capture and collision', TEXT, 'p + {EM} → n + {NE}')

a_ch = {k: v[0] for k, v in a_NUM.items()}
true('table: beta-minus boson is W-', a_ch['n']-a_ch['p'] == a_ch['{WM}'] == a_ch['{EM}']+a_ch['{NEB}'])
true('table: beta-plus boson is W+', a_ch['p']-a_ch['n'] == a_ch['{WP}'] == a_ch['{EP}']+a_ch['{NE}'])
true('table: capture, W+ from proton to electron', a_ch['p']-a_ch['n'] == a_ch['{WP}'] == a_ch['{NE}']-a_ch['{EM}'])
true('table: collision, W- from electron to proton', a_ch['{EM}']-a_ch['{NE}'] == a_ch['{WM}'] == a_ch['n']-a_ch['p'])
has('Ex 14', EG(14), 'The weak nuclear interaction', '(up to down)')
has('Ex 15', EG(15), '{EP} and {NE} both leaving', '{WP} joining the two sides')

# Labels as the drawing code spells them, with charges in units of e/3 so that quarks stay whole numbers.
a_lab = {"'n'": 0, "'p'": 3, "'u'": 2, "'d'": -1, "up('W','−')": -3, "up('W','+')": 3, 'E1': -3, 'E2': 3,
         "nu(0,'e')": 0, "nu(1,'e')": 0, "'γ'": 0}
a_term = r"('\w'|up\('W','.'\)|E\d|nu\(\d,'e'\))"
a_dia = re.findall(rf"^(f\w+)=lambda w=150:feyn\({a_term},{a_term},{a_term},\[{a_term},{a_term}\],'(\w+)',w\)", SRC, re.M)
true('diagrams: all six straight-through ones found', [d[0] for d in a_dia] == ['fbm', 'fbp', 'fec', 'fqm', 'fqp', 'fem'])
for a_n, *a_l, a_k in a_dia:
    a_i, a_o, a_x, a_r1, a_r2 = (a_lab[t] for t in a_l)
    true(f'diagram {a_n}: charge balances at both junctions', a_i == a_o+a_x and a_x+(a_r1 if a_k == 'sc' else -a_r1) == a_r2)
    if a_k == 'decay':
        true(f'diagram {a_n}: lepton with the opposite antilepton', (a_l[3], a_l[4]) in (('E1', "nu(1,'e')"), ('E2', "nu(0,'e')")))
true('quark content: uud has charge +1, udd has charge 0', 2*a_lab["'u'"]+a_lab["'d'"] == 3 and a_lab["'u'"]+2*a_lab["'d'"] == 0)

a_v = {'A': a_ch['p']-a_ch['n'], 'B': a_ch['n']-a_ch['p'], 'C': a_ch['{MUM}']-a_ch['{MUM}'], 'D': 2-1}
true('2D Q1 charge is transferred in every event but C', [k for k, x in a_v.items() if x == 0] == ['C'])
key('2D Q1', Q('D', 1), 'C')

a_eq('2D Q2', Q('D', 2), '{NEB} + p → n + {EP}')
true('2D Q2 boson from the proton carries +1', a_ch['p']-a_ch['n'] == a_ch['{EP}']-a_ch['{NEB}'] == a_ch['{WP}'])
true('2D Q2 option B is W+', 'mcq([WM,WP,' in Q('D', 2))
key('2D Q2', Q('D', 2), 'B')

a_eq('2D Q3a', Q('D', 3), '{nuc(55,26,"Fe")} + {nuc(0,"-1","e")} → {nuc(55,25,"Mn")} + {NE}')
has('2D Q3b', Q('D', 3), 'The exchange particle is a {WP}, which carries a charge of +1 from the proton to the electron')
a_eq('2D Q4', Q('D', 4), '{NEB} + p → n + {EP}')
has('2D Q4b', Q('D', 4), '+1 = 0 + 1', '0 + 1 = +1')
a_eq('2D Q6a beta-minus', Q('D', 6), '{nuc(40,19,"K")} → {nuc(40,20,"Ca")} + {nuc(0,"-1","e")} + {NEB}')
a_eq('2D Q6a electron capture', Q('D', 6), '{nuc(40,19,"K")} + {nuc(0,"-1","e")} → {nuc(40,18,"Ar")} + {NE}')

a_need = [i-j for i, j in zip(a_side('{MUM} + p'), a_side('n'))]
true('2D Q7a X is a muon neutrino', [k for k, v in a_NUM.items() if list(v) == a_need] == ['{NM}'] and 'muon neutrino, {NM}' in Q('D', 7))

a_q = CH('D')
a_E = REST['n']-REST['p']-REST['e']
true('2D challenge a: products have more rest energy', a_E > 0)
ck('2D challenge b kinetic energy / MeV', a_E, a_q, '0.783')

a_Z = dict(H=1, He=2, Li=3, Be=4, C=6, O=8, Ne=10, Na=11, Mg=12, Al=13, Cl=17, Ar=18, K=19, Ca=20, Mn=25, Fe=26, Co=27, Ni=28, Sr=38,
           Pb=82, Bi=83, Po=84, Rn=86, Ra=88, Ac=89, Th=90, U=92, α=2, e=-1)
a_all = ''.join(_eg + [q for k in 'ABCDEFGH' for q in _ex[k]] + [MX(n) for n in range(1, len(_mixq)+1)])
a_bad = {(s, z) for _, z, s in re.findall(a_NUC, a_all) if a_Z[s] != int(z)}
true('every nuclide in the chapter has the proton number of its element', not a_bad)

# (charge / e, baryon number, strangeness, electron lepton number, muon lepton number),
# keyed by the way build.py writes each particle. Kaon strangeness is +1 for K+ and K0;
# the values for the lambda and sigmas are the ones the questions give.
b_PART = {'p': (1, 1, 0, 0, 0), 'n': (0, 1, 0, 0, 0), '{PB}': (-1, -1, 0, 0, 0), '{ab("n")}': (0, -1, 0, 0, 0),
          '{PIP}': (1, 0, 0, 0, 0), '{PIM}': (-1, 0, 0, 0, 0), '{PI0}': (0, 0, 0, 0, 0),
          '{KP}': (1, 0, 1, 0, 0), '{KM}': (-1, 0, -1, 0, 0), '{K0}': (0, 0, 1, 0, 0), '{K0B}': (0, 0, -1, 0, 0),
          '{L0}': (0, 1, -1, 0, 0), 'Σ<sup>+</sup>': (1, 1, -1, 0, 0), 'Σ<sup>-</sup>': (-1, 1, -1, 0, 0),
          '{EM}': (-1, 0, 0, 1, 0), '{EP}': (1, 0, 0, -1, 0), '{NE}': (0, 0, 0, 1, 0), '{NEB}': (0, 0, 0, -1, 0),
          '{MUM}': (-1, 0, 0, 0, 1), '{MUP}': (1, 0, 0, 0, -1), '{NM}': (0, 0, 0, 0, 1), '{NMB}': (0, 0, 0, 0, -1),
          'γ': (0, 0, 0, 0, 0)}
b_QUARK = {'u': (Fraction(2, 3), Fraction(1, 3), 0), 'd': (Fraction(-1, 3), Fraction(1, 3), 0), 's': (Fraction(-1, 3), Fraction(1, 3), -1)}
b_QUARK |= {q.upper(): tuple(-x for x in v) for q, v in b_QUARK.items()}

def b_side(s):
    return [sum(v) for v in zip(*(b_PART[x] for x in s.split(' + ')))]
def b_change(eqn):
    """Every quantum number that differs between the two sides, as after - before."""
    a, b = map(b_side, eqn.split(' → '))
    return {k: y-x for k, x, y in zip(('Q', 'B', 'S', 'Le', 'Lm'), a, b) if x != y}
def b_eqn(name, where, eqn, **change):
    true(name, eqn in where and b_change(eqn) == change)
def b_missing(before, after):
    """(Q, B, S) of the one unknown product."""
    return tuple(x-y for x, y in zip(b_side(before), b_side(after)))[:3]
def b_made(quarks):
    """(Q, B, S) of a printed quark structure; {UB} is an anti-up quark."""
    s = re.sub(r'\{([UDS])B\}', r'\1', quarks)
    return tuple(sum(v) for v in zip(*(b_QUARK[x] for x in s)))
def b_structures(qbs):
    """Every baryon, antibaryon or meson structure with these quantum numbers. Antiquarks are capitals."""
    triples = [''.join(t) for q in ('uds', 'UDS') for t in combinations_with_replacement(q, 3)]
    return {s for s in triples+[a+b for a in 'uds' for b in 'UDS'] if b_made(s) == qbs}
def b_ck(name, calc, where, printed, unit, sf=None):
    """ck, with the unit required straight after the value."""
    found = re.search(r'(?<![\d.])'+re.escape(printed+unit), where)
    ck(name, calc, where if found else '', printed, sf)
def b_levels(name):
    """The labels a student reads on an energy level diagram: {level: energy / eV}."""
    row = re.search(rf'\b{name}=\[(.*?)\]\n', SRC)[1]
    return {n: float(norm(E)) for n, E in re.findall(r"\('([^']+)','([^']+)',\d+\)", row)}
def b_p(mass, Ek):
    return math.sqrt(2*mass*Ek)
def b_v(mass, Ek):
    return math.sqrt(2*Ek/mass)


print('\n===== 2.5 Classifying particles, quarks and conservation laws')
for b_q, b_name in zip('uds', ('up, u', 'down, d', 'strange, s')):
    b_row = re.search(rf"\['{b_name}',f?'(.)\{{fr\((\d),(\d)\)\}}',f?'(.)\{{fr\((\d),(\d)\)\}}','(-?\d)'\]", TEXT).groups()
    true(f'text: quark table row {b_name}', b_QUARK[b_q] == (Fraction(int(b_row[0]+b_row[1]), int(b_row[2])),
         Fraction(int(b_row[3]+b_row[4]), int(b_row[5])), int(b_row[6])))
true('text: anti-strange has strangeness +1', b_made('{SB}')[2] == 1 and "Antiquarks have the opposite sign for every value, so '+SB+' has strangeness <b>+1</b>" in TEXT)
for b_part, b_strs in {'p': ['uud'], 'n': ['udd'], '{PB}': ['{UB}{UB}{DB}'], '{ab("n")}': ['{UB}{DB}{DB}'],
                       '{PIP}': ['u{DB}'], '{PIM}': ['{UB}d'], '{PI0}': ['u{UB}', 'd{DB}'],
                       '{KP}': ['u{SB}'], '{KM}': ['{UB}s'], '{K0}': ['d{SB}'], '{K0B}': ['{DB}s']}.items():
    true(f'text: {b_part} = {" or ".join(b_strs)}', f'{b_part} = {" or ".join(b_strs)}' in TEXT
         and all(b_made(s) == b_PART[b_part][:3] for s in b_strs))
true('text: beta- is d to u, beta+ is u to d', b_made('u')[0]-b_made('d')[0] == 1
     and 'In {BM} decay a down quark changes to an up quark. In {BP} decay an up quark changes to a down quark.' in TEXT)
b_eqn('text: muon decay balances', TEXT, '{MUM} → {EM} + {NEB} + {NM}')
for b_i, b_sym, b_pos, b_neg in ((3, 'e', '{EM}, {NE}', '{EP}, {NEB}'), (4, 'μ', '{MUM}, {NM}', '{MUP}, {NMB}')):
    true(f'text: lepton number table, L{b_sym}', f"f'{b_pos}',f'{b_neg}'" in TEXT
         and all(b_PART[x][b_i] == 1 for x in b_pos.split(', ')) and all(b_PART[x][b_i] == -1 for x in b_neg.split(', ')))

b_eqn('Ex 17 only Le changes, by +2', EG(17), 'n → p + {EM} + {NE}', Le=2)
has('Ex 17', EG(17), '0 = 1 - 1 + 0', '1 = 1 + 0 + 0', '0 ≠ 0 + 1 + 1')
true('Ex 17 an antineutrino would make it work', b_change('n → p + {EM} + {NEB}') == {})
b_eqn('Ex 18 Q, B and S balance', EG(18), '{PIM} + p → {K0} + {L0}')
has('Ex 18', EG(18), '-1 + 1 = 0 + 0', '0 + 1 = 0 + 1', '0 + 0 = +1 + (-1)')
b_X = b_missing('p + p', 'p + {KP}')
has('Ex 19', EG(19), 'p + p → p + {KP} + X', '2 = 1 + 1 + 0', '2 = 1 + 0 + 1', '0 = 0 + 1 - 1')
true('Ex 19 X is Q 0, B 1, S -1: only uds', b_X == (0, 1, -1) and b_structures(b_X) == {'uds'} and 'X = uds' in EG(19))

b_X = b_missing('{PIM} + p', 'n')
has('2E Q1', Q('E', 1), '{PIM} + p → n + X', "mcq([f'u{DB}',f'u{UB}',f'd{SB}','udd'])")
true('2E Q1 only option B fits X', [b_made(s) == b_X for s in ('u{DB}', 'u{UB}', 'd{SB}', 'udd')] == [False, True, False, False])
key('2E Q1', Q('E', 1), 'B')
b_eqn('2E Q2 A: strangeness changes', Q('E', 2), '{PIM} + p → {KM} + Σ<sup>+</sup>', S=-2)
b_eqn('2E Q2 B: everything balances', Q('E', 2), '{PIP} + n → {KP} + {L0}')
b_eqn('2E Q2 C: strangeness changes', Q('E', 2), '{PIM} + p → {PI0} + {L0}', S=-1)
b_eqn('2E Q2 D: baryon number changes', Q('E', 2), 'p + p → p + {PIP}', B=-1)
key('2E Q2', Q('E', 2), 'B')
b_eqn('2E Q3 interaction balances', Q('E', 3), '{PIM} + p → {K0} + {L0}')
b_X = b_missing('{PIM} + p', '{K0}')
true('2E Q3b lambda can only be uds', b_structures(b_X) == {'uds'} and 'u and d: uds' in Q('E', 3))
b_eqn('2E Q3c only strangeness fails, 0 to -1', Q('E', 3), '{PIM} + p → {PI0} + {L0}', S=-1)
b_eqn('2E Q3d strangeness -1 to 0', Q('E', 3), '{L0} → p + {PIM}', S=1)
b_X = b_missing('{KM} + p', '{KP}')
has('2E Q4a', Q('E', 4), '{KM} + p → {KP} + X', '-1 + 1 = 1 + <i>Q</i>, so -1', '0 + 1 = 0 + <i>B</i>, so +1', '-1 + 0 = 1 + <i>S</i>, so -2')
true('2E Q4a X is Q -1, B 1, S -2: only dss', b_X == (-1, 1, -2) and b_structures(b_X) == {'dss'} and 'structure dss' in Q('E', 4))
b_PART['X'] = b_X+(0, 0)
b_eqn('2E Q4b first decay changes S by 1', Q('E', 4), 'X → {L0} + {PIM}', S=1)
b_eqn('2E Q4b second decay changes S by 1', Q('E', 4), '{L0} → p + {PIM}', S=1)
b_eqn('2E Q5a decay 1: only S changes, by 1', Q('E', 5), '{KP} → {MUP} + {NM}', S=-1)
b_eqn('2E Q5a decay 2: only S changes, by 1', Q('E', 5), '{KP} → {PIP} + {PI0}', S=-1)
b_eqn('2E Q5a decay 3: only S changes, by 1', Q('E', 5), '{KP} → {PI0} + {EP} + {NE}', S=-1)
has('2E Q5a', Q('E', 5), '0 = -1 + 1', '0 = 0 - 1 + 1')
has('2E Q5c rest energies', Q('E', 5), f"{REST['K+']} - ({REST['pi+']} + {REST['pi0']})")
b_ck('2E Q5c KE of pions / MeV', REST['K+']-REST['pi+']-REST['pi0'], Q('E', 5), '219.3', ' MeV')
true('2E Q6 pi0 is its own antiparticle', all(b_made(s) == b_PART['{PI0}'][:3] and s in Q('E', 6) for s in ('u{UB}', 'd{DB}')))
true('2E Q6 K0 has S +1, its antiparticle -1', b_made('d{SB}') == (0, 0, 1) and b_made('{DB}s') == (0, 0, -1)
     and 'The {K0} is d{SB} and its antiparticle is {DB}s' in Q('E', 6))
true('2E Q6 neutron has B +1, antineutron -1', b_made('udd') == (0, 1, 0) and b_made('{UB}{DB}{DB}') == (0, -1, 0)
     and 'The neutron is udd and the antineutron is {UB}{DB}{DB}' in Q('E', 6))
true('2E Q7a completed decay balances', '{NEB} {M} and {NM} {M}' in Q('E', 7) and b_change('{MUM} → {EM} + {NEB} + {NM}') == {})
b_eqn('2E Q7b both lepton numbers change', Q('E', 7), '{MUM} → {EM} + γ', Le=1, Lm=-1)
b_eqn('2E Q8 decay: only S changes, -1 to 0', Q('E', 8), 'Σ<sup>-</sup> → n + {PIM}', S=1)
true('2E Q8a sigma- can only be dds', b_structures((-1, 1, -1)) == {'dds'} and 'both d: dds' in Q('E', 8))
true('2E Q8b products are a neutron and a pi-', '(dds → udd + {UB}d)' in Q('E', 8)
     and b_made('udd') == b_PART['n'][:3] and b_made('{UB}d') == b_PART['{PIM}'][:3])

b_X = b_missing('{KM} + p', '{K0} + {KP}')
has('2E challenge a', CH('E'), '{KM} + p → {K0} + {KP} + Ω<sup>-</sup>', '0 = 0 + 1 + <i>Q</i>, so -1', '-1 = 1 + 1 + <i>S</i>, so -3')
true('2E challenge a omega is Q -1, B 1, S -3: only sss', b_X == (-1, 1, -3) and b_structures(b_X) == {'sss'} and 'structure is sss' in CH('E'))
# Counts the decays of the omega and its products only, not those of the two kaons made with it.
true('2E challenge b three decays for the omega', abs(b_X[2]) == 3 and '<b>b</b> Three' in CH('E'))


print('\n===== 2.6 The photoelectric effect')
b_E, b_W = h*c/320e-9, 2.9*e
has('Ex 20 data', EG(20), '320 nm', '2.9 eV')
b_ck('Ex 20 photon energy / J', b_E, EG(20), '6.22e-19', ' J')
b_ck('Ex 20 work function / J', b_W, EG(20), '4.64e-19', ' J')
b_ck('Ex 20 KE / J', b_E-b_W, EG(20), '1.58e-19', ' J')
b_ck('Ex 20 speed / m s-1', b_v(me, b_E-b_W), EG(20), '5.9e5', '{ms}')
b_line = re.search(r'x1="\{X\(0\)\}" y1="\{Y\((-?[\d.]+)\)\}" x2="\{X\((\d+)\)\}" y2="\{Y\(0\)\}" stroke="\{C\}" stroke-width="1.6".*?x2="\{X\((\d+)\)\}" y2="\{Y\(([\d.]+)\)\}"', SRC)
b_phi, b_f0, b_f1, b_k1 = map(float, b_line.groups())
true('text figure: dashed and solid lines have one gradient', math.isclose(-b_phi/b_f0, b_k1/(b_f1-b_f0), rel_tol=0.005))

key('2F Q1', Q('F', 1), 'B')
b_I = (1/2)/2
true('2F Q2 half the power, twice the energy each: only A', [x == b_I for x in (1/4, 1/2, 1, 2)] == [True, False, False, False])
key('2F Q2', Q('F', 2), 'A')
b_grad = ((h*9e14-3e-19)/e-(h*8e14-3e-19)/e)/1e14
true('2F Q3 only option B is the gradient', [math.isclose(x, b_grad, rel_tol=1e-6) for x in (h, h/e, 3e-19/e, e/h)] == [False, True, False, False])
key('2F Q3', Q('F', 3), 'B')

# The grid on this graph has lines every 0.5e14 Hz and every 0.25e-19 J, so a reading is good to
# about half of that: the line is read as crossing at 6.0 and as reaching 5.3 at 14.0.
b_xy = re.search(r"o\+=f'<line x1=\"\{X\(([\d.]+)\)\}\" y1=\"\{Y\(0\)\}\" x2=\"\{X\(([\d.]+)\)\}\" y2=\"\{Y\(([\d.]+)\)\}\"", SRC)
b_f0, b_f1, b_k1 = (round(float(x), 1) for x in b_xy.groups())
b_h = b_k1*1e-19/((b_f1-b_f0)*1e14)
b_ck('2F Q4a rise read from the graph / J', b_k1*1e-19, Q('F', 4), '5.3e-19', ' ÷')
b_ck('2F Q4a run read from the graph / Hz', (b_f1-b_f0)*1e14, Q('F', 4), '8.0e14', ')')
b_ck('2F Q4a Planck constant / J s', b_h, Q('F', 4), '6.6e-34', ' J s')
b_ck('2F Q4b threshold frequency / Hz', b_f0*1e14, Q('F', 4), '6.0e14', ' =')
b_ck('2F Q4b work function / J', h*b_f0*1e14, Q('F', 4), '4.0e-19', ' J')
b_ck('2F Q4b work function / eV', h*b_f0*1e14/e, Q('F', 4), '2.5', ' eV')
has('2F Q4c data', Q('F', 4), '1.2e15 Hz')
b_ck('2F Q4c KE from the graph / J', b_k1*(12-b_f0)/(b_f1-b_f0)*1e-19, Q('F', 4), '4.0e-19', ' J, from the graph')
b_ck('2F Q4c KE from the equation / J', h*(1.2e15-b_f0*1e14), Q('F', 4), '4.0e-19', ' J, from the graph')
b_ck('2F Q4c stopping potential / V', h*(1.2e15-b_f0*1e14)/e, Q('F', 4), '2.5', ' V')
has('2F Q4d data', Q('F', 4), 'work function of 3.0 eV')
b_ck('2F Q4d threshold for Y / Hz', 3.0*e/h, Q('F', 4), '7.2e14', ' Hz')

b_n, b_N = 24e-6/e, 9.0e-3/5.0e-19
has('2F Q5 data', Q('F', 5), '5.0e-19 J', '9.0 mW', '24 μA')
b_ck('2F Q5a photoelectrons per second', b_n, Q('F', 5), '1.5e14', ' {M}')
b_ck('2F Q5b photons per second', b_N, Q('F', 5), '1.8e16', ' {M}')
b_ck('2F Q5b percentage', 100*b_n/b_N, Q('F', 5), '0.83', '%')

b_E, b_W = h*c/250e-9, 3.7*e
has('2F Q6 data', Q('F', 6), '250 nm', '3.7 eV')
b_ck('2F Q6a photon energy / J', b_E, Q('F', 6), '7.96e-19', ' J')
b_ck('2F Q6a work function / J', b_W, Q('F', 6), '5.92e-19', ' J')
b_ck('2F Q6a KE / J', b_E-b_W, Q('F', 6), '2.04e-19', ' J')
b_ck('2F Q6a speed / m s-1', b_v(me, b_E-b_W), Q('F', 6), '6.7e5', '{ms}')
b_ck('2F Q6b longest wavelength / m', h*c/b_W, Q('F', 6), '3.36e-7', ' m')

b_h = e*(2.34-1.10)/(1.10e15-8.0e14)
has('2F challenge data', CH('F'), '8.0e14 Hz', '1.10 V', '1.10e15 Hz', '2.34 V')
b_ck('2F challenge change in frequency / Hz', 1.10e15-8.0e14, CH('F'), '3.0e14', ')')
b_ck('2F challenge Planck constant / J s', b_h, CH('F'), '6.6e-34', ' J s')
b_ck('2F challenge photon energy / J', b_h*8.0e14, CH('F'), '5.29e-19', ' -')
b_ck('2F challenge eVs / J', e*1.10, CH('F'), '1.76e-19', ' =')
b_ck('2F challenge work function / J', b_h*8.0e14-e*1.10, CH('F'), '3.5e-19', ' J')
b_ck('2F challenge work function / eV', (b_h*8.0e14-e*1.10)/e, CH('F'), '2.2', ' eV')


print('\n===== 2.7 Electron collisions and energy levels')
b_H = b_levels('HL')
b_n = {i: b_H[f'n = {i}'] for i in range(1, 6)}
ck('text: 1 eV in J', e, TEXT, '1.60e-19')
true('text figure: hydrogen levels follow -13.6/n^2', all(abs(E+13.6/i**2) < 0.006 for i, E in b_n.items()) and b_H['ionised'] == 0)
b_y = {int(y): float(norm(E)) for E, y in re.findall(r"'([^']+)',(\d+)\)", re.search(r'\bHL=\[(.*?)\]\n', SRC)[1])}
b_arrows = re.findall(r'\(\d+,(\d+),(\d+),"([\d.]+)"\)', TEXT)
true('text figure: both arrows carry the right energy', len(b_arrows) == 2
     and all(math.isclose(b_y[int(y1)]-b_y[int(y2)], float(t), abs_tol=1e-6) for y1, y2, t in b_arrows))
def b_reach(E):
    """The highest level a ground-state hydrogen atom can reach with E eV or less."""
    return max(i for i in b_n if b_n[i]-b_n[1] <= E)
def b_lines(top):
    return len({round(b_n[j]-b_n[i], 2) for i, j in combinations(range(1, top+1), 2)})

b_E = b_n[3]-b_n[2]
has('Ex 24 levels', EG(24), '-1.51 - (-3.40)')
b_ck('Ex 24 energy / eV', b_E, EG(24), '1.89', ' eV')
b_ck('Ex 24 energy / J', b_E*e, EG(24), '3.02e-19', ' J')
b_ck('Ex 24 wavelength / m', h*c/(b_E*e), EG(24), '6.58e-7', ' m')
b_ck('Ex 24 wavelength / nm', h*c/(b_E*e)*1e9, EG(24), '658', ' nm')
has('Ex 25 data', EG(25), '12.5 eV')
b_ck('Ex 25 to n = 2 / eV', b_n[2]-b_n[1], EG(25), '10.2', ' eV')
b_ck('Ex 25 to n = 3 / eV', b_n[3]-b_n[1], EG(25), '12.09', ' eV')
b_ck('Ex 25 to n = 4 / eV', b_n[4]-b_n[1], EG(25), '12.75', ' eV')
true('Ex 25 reaches n = 3, 3 wavelengths', b_reach(12.5) == 3 and b_lines(3) == 3 and '3 wavelengths' in EG(25))
true('Ex 25 n = 4 gives 6 and n = 5 gives 10', b_lines(4) == 6 and b_lines(5) == 10
     and 'there would be 6, and from <i>n</i> = 5 there would be 10' in EG(25))

b_ck('2G Q1 to n = 4 / eV', b_n[4]-b_n[1], Q('G', 1), '12.75', ' eV')
b_ck('2G Q1 to n = 5 / eV', b_n[5]-b_n[1], Q('G', 1), '13.06', ' eV')
has('2G Q1 data', Q('G', 1), '12.9 eV', "mcq(['3','5','6','10'])")
true('2G Q1 reaches n = 4, 6 wavelengths', b_reach(12.9) == 4 and b_lines(4) == 6)
key('2G Q1', Q('G', 1), 'C')
b_ratio = (h*c/3)/(h*c/1)
true('2G Q2 only option B is the ratio', [math.isclose(x, b_ratio) for x in (1/9, 1/3, 3, 9)] == [False, True, False, False])
key('2G Q2', Q('G', 2), 'B')

b_G = b_levels('HG')
b_E = b_G['level 2']-b_G['ground']
b_ck('2G Q3a energy / eV', b_E, Q('G', 3), '4.9', ' eV')
b_ck('2G Q3a energy / J', b_E*e, Q('G', 3), '7.84e-19', ' J')
b_ck('2G Q3a wavelength / m', h*c/(b_E*e), Q('G', 3), '2.5e-7', ' m')
b_vis = {(a, b) for a in b_G for b in b_G if 1.7 <= b_G[a]-b_G[b] <= 3.1}
has('2G Q3b data', Q('G', 3), '1.7 eV to 3.1 eV')
true('2G Q3b only 4 to 3 and 3 to 2 are visible', b_vis == {('level 4', 'level 3'), ('level 3', 'level 2')})
b_ck('2G Q3b level 4 to level 3 / eV', b_G['level 4']-b_G['level 3'], Q('G', 3), '2.1', ' eV')
b_ck('2G Q3b level 3 to level 2 / eV', b_G['level 3']-b_G['level 2'], Q('G', 3), '1.8', ' eV')
b_up = {n: E-b_G['ground'] for n, E in b_G.items() if n != 'ground'}
has('2G Q3c data', Q('G', 3), 'kinetic energy 8.0 eV')
b_ck('2G Q3c to level 2 / eV', b_up['level 2'], Q('G', 3), '4.9', ' eV)')
b_ck('2G Q3c to level 3 / eV', b_up['level 3'], Q('G', 3), '6.7', ' eV)')
b_ck('2G Q3c to level 4 / eV', b_up['level 4'], Q('G', 3), '8.8', ' eV)')
true('2G Q3c level 4 is out of reach', {n for n, E in b_up.items() if E <= 8.0} == {'level 2', 'level 3'})
b_ck('2G Q3c KE left after level 2 / eV', 8.0-b_up['level 2'], Q('G', 3), '3.1', ' eV {M}')
b_ck('2G Q3c KE left after level 3 / eV', 8.0-b_up['level 3'], Q('G', 3), '1.3', ' eV {M}')
true('2G Q3d no level is 8.0 eV up, and 8.0 eV cannot ionise', all(abs(E-8.0) > 0.05 for E in b_up.values()) and -b_G['ground'] > 8.0)

b_E = b_n[3]-b_n[2]
b_ck('2G Q4 n = 1 to n = 3 / eV', b_n[3]-b_n[1], Q('G', 4), '12.09', ' eV')
b_ck('2G Q4 photon energy / eV', b_E, Q('G', 4), '1.89', ' eV')
b_ck('2G Q4 photon energy / J', b_E*e, Q('G', 4), '3.02e-19', ' J')
b_ck('2G Q4 wavelength / m', h*c/(b_E*e), Q('G', 4), '6.6e-7', ' m')
b_row = {k: set(v.split(', ')) for k, v in re.findall(r"\['(hydrogen|helium|star)','([\d, ]+)'\]", Q('G', 5))}
true('2G Q5a all hydrogen lines, one helium line (588)', b_row['hydrogen'] <= b_row['star'] and b_row['helium'] & b_row['star'] == {'588'}
     and b_row['helium']-b_row['star'] == {'447', '668'} and b_row['star'] <= b_row['hydrogen'] | b_row['helium'])

b_E, b_uv, b_red = 150*e, h*c/254e-9, h*c/610e-9
has('2G Q6 data', Q('G', 6), 'pd of 150 V', '254 nm', '610 nm')
b_ck('2G Q6a KE / J', b_E, Q('G', 6), '2.4e-17', ' J')
b_ck('2G Q6a speed / m s-1', b_v(me, b_E), Q('G', 6), '7.3e6', '{ms}')
b_ck('2G Q6d ultraviolet photon / J', b_uv, Q('G', 6), '7.83e-19', ' J')
b_ck('2G Q6d visible photon / J', b_red, Q('G', 6), '3.26e-19', ' J')
b_ck('2G Q6d difference / J', b_uv-b_red, Q('G', 6), '4.57e-19', ' J')
b_ck('2G Q6d difference / eV', (b_uv-b_red)/e, Q('G', 6), '2.9', ' eV')

b_ion = b_H['ionised']-b_n[1]
b_ck('2G Q7a ionisation energy / eV', b_ion, Q('G', 7), '13.6', ' eV')
b_ck('2G Q7a ionisation energy / J', b_ion*e, Q('G', 7), '2.18e-18', ' J')
b_ck('2G Q7a speed / m s-1', b_v(me, b_ion*e), Q('G', 7), '2.2e6', '{ms}')
has('2G Q7c data', Q('G', 7), 'kinetic energy of 20.0 eV')
b_ck('2G Q7c total KE / eV', 20.0-b_ion, Q('G', 7), '6.4', ' eV')
has('2G Q9 data', Q('G', 9), '5.9 keV')
b_ck('2G Q9b energy / J', 5.9e3*e, Q('G', 9), '9.44e-16', ' J')
b_ck('2G Q9b wavelength / m', h*c/(5.9e3*e), Q('G', 9), '2.1e-10', ' m')

b_steps = [b_n[i+1]-b_n[i] for i in (3, 2, 1)]
b_ck('2G challenge a n = 4 to 3 / eV', b_steps[0], CH('G'), '0.66', ' eV')
b_ck('2G challenge a n = 3 to 2 / eV', b_steps[1], CH('G'), '1.89', ' eV')
b_ck('2G challenge a n = 2 to 1 / eV', b_steps[2], CH('G'), '10.2', ' eV')
b_ck('2G challenge b ionising from n = 2 / eV', -b_n[2], CH('G'), '3.40', ' eV')
true('2G challenge b only the 10.2 eV photon ionises', [E >= -b_n[2] for E in b_steps] == [False, False, True])
b_ck('2G challenge b KE / eV', b_steps[2]+b_n[2], CH('G'), '6.8', ' eV')


print('\n===== 2.8 Wave-particle duality')
b_slow, b_fast = ([int(r) for r in s.split(',')] for s in re.findall(r"f_rings\(\[([\d,]+)\],120\),'(?:lower|higher) speed'", TEXT))
true('text figure: every ring is smaller at higher speed', all(f < s for f, s in zip(b_fast, b_slow)))
b_mom = b_p(me, 2500*e)
has('Ex 27 data', EG(27), '2.5 kV')
b_ck('Ex 27 KE / J', 2500*e, EG(27), '4.0e-16', ' J')
b_ck('Ex 27 momentum / kg m s-1', b_mom, EG(27), '2.70e-23', '{kgm}')
b_ck('Ex 27 wavelength / m', h/b_mom, EG(27), '2.5e-11', ' m')

b_ratio = b_p(me, e)/b_p(me, 4*e)
true('2H Q1 only option B is the ratio', [math.isclose(x, b_ratio) for x in (1/4, 1/2, 2, 4)] == [False, True, False, False])
key('2H Q1', Q('H', 1), 'B')
b_ratio = b_p(2*mp+2*mn, e)/b_p(mp, e)
true('2H Q2 only option C is the ratio', [math.isclose(x, b_ratio, rel_tol=0.01) for x in (1/2, 1, 2, 4)] == [False, False, True, False])
key('2H Q2', Q('H', 2), 'C')

has('2H Q4 data', Q('H', 4), "'2.0','3.0','4.5'", "'3.64','2.43','1.62'", '500 eV')
for b_vel, b_lam, b_prod in ((2.0e6, '3.64', '7.28e-4'), (3.0e6, '2.43', '7.29e-4'), (4.5e6, '1.62', '7.29e-4')):
    ck(f'2H Q4 table wavelength at {b_vel:.1e} / 1e-10 m', h/(me*b_vel)*1e10, Q('H', 4), b_lam)
    ck(f'2H Q4a product at {b_vel:.1e} / m2 s-1', b_vel*float(b_lam)*1e-10, Q('H', 4), b_prod)
b_ck('2H Q4b Planck constant / J s', me*(2.0*3.64+3.0*2.43+4.5*1.62)/3*1e-4, Q('H', 4), '6.6e-34', ' J s')
b_mom = b_p(me, 500*e)
b_ck('2H Q4d KE / J', 500*e, Q('H', 4), '8.0e-17', ' J')
b_ck('2H Q4d momentum / kg m s-1', b_mom, Q('H', 4), '1.21e-23', '{kgm}')
b_ck('2H Q4d wavelength / m', h/b_mom, Q('H', 4), '5.5e-11', ' m')

b_fig = SRC.split('def f_ringq')[1].split('\ndef ')[0]
b_rings = {int(r) for r in re.findall(r'r="(\d+)" fill="none" stroke="#7fe3ae" stroke-width="6"', b_fig)}
b_at = {t: abs(int(x)-75) for x, t in re.findall(r"\((\d+),'([RS])'\)", b_fig)}
true('2H Q5 R is on a ring', b_at['R'] in b_rings)
true('2H Q5 S is in the gap between the two rings', min(b_rings)+3 < b_at['S'] < max(b_rings)-3)

b_mom = h/0.10e-9
b_E = b_mom**2/(2*me)
has('2H Q6 data', Q('H', 6), 'wavelength is 0.10 nm')
b_ck('2H Q6a momentum / kg m s-1', b_mom, Q('H', 6), '6.63e-24', '{kgm}')
b_ck('2H Q6a KE / J', b_E, Q('H', 6), '2.41e-17', ' J')
b_ck('2H Q6a pd / V', b_E/e, Q('H', 6), '150', ' V', sf=2)
b_ck('2H Q6b neutron speed / m s-1', b_mom/mn, Q('H', 6), '4.0e3', '{ms}')

b_mom = h/250e-9
b_E, b_k = h*c/250e-9, b_mom**2/(2*me)
has('2H Q8 data', Q('H', 8), '250 nm')
b_ck('2H Q8a photon momentum / kg m s-1', b_mom, Q('H', 8), '2.65e-27', '{kgm}')
b_ck('2H Q8b electron speed / m s-1', b_mom/me, Q('H', 8), '2.9e3', '{ms}')
b_ck('2H Q8c photon energy / J', b_E, Q('H', 8), '7.96e-19', ' J')
b_ck('2H Q8c electron KE / J', b_k, Q('H', 8), '3.9e-24', ' J')
b_ck('2H Q8c ratio', b_E/b_k, Q('H', 8), '2e5', ' times')

b_mom = h/0.20e-9
b_E, b_k = h*c/0.20e-9, b_mom**2/(2*me)
has('2H challenge data', CH('H'), '0.20 nm')
# hc/λ is exactly 9.945e-16 and h/λ exactly 3.315e-24. Both are halfway cases that a binary
# float puts just below the half, so they are nudged to round up as they do by hand.
b_ck('2H challenge photon energy / J', b_E*(1+1e-12), CH('H'), '9.95e-16', ' J')
b_ck('2H challenge momentum / kg m s-1', b_mom*(1+1e-12), CH('H'), '3.32e-24', '{kgm}')
b_ck('2H challenge electron KE / J', b_k, CH('H'), '6.03e-18', ' J')
ck('2H challenge ratio', b_E/b_k, CH('H'), '165')


print('\n===== Mixed exercise')
has('Mixed Q1 data', MX(1), '{nuc(22,11,"Na")}')
b_ck('Mixed Q1a specific charge / C kg-1', 11*e/(11*mp+11*mn), MX(1), '4.78e7', '{CK}')
b_nuc = [(int(A), int(Z)) for A, Z in re.findall(r'nuc\((\d+),"?([+-]?\d+)"?,', MX(1).split('<b>b</b>')[1].split('<b>c</b>')[0])]
true('Mixed Q1b A and Z balance', len(b_nuc) == 3 and b_nuc[0] == tuple(map(sum, zip(*b_nuc[1:]))))
true('Mixed Q1b positron with a neutrino', b_change('p → n + {EP} + {NE}') == {} and '{nuc(0,"+1","e")} + {NE}' in MX(1))
true('Mixed Q1c u to d releases charge +1, so W+', b_made('u')[0]-b_made('d')[0] == 1 and 'An up quark changes to a down quark {M}; {WP}' in MX(1))
b_E = REST['e']*MeV
b_ck('Mixed Q1d photon energy / MeV', REST['e'], MX(1), '0.510999', ' MeV')
b_ck('Mixed Q1d photon energy / J', b_E, MX(1), '8.18e-14', ' J')
b_ck('Mixed Q1d wavelength / m', h*c/b_E, MX(1), '2.4e-12', ' m')
true('Mixed Q2a mesons have B = 0, baryons 1', 'Mesons: {KM}, {PIM}; baryons: n, {L0}' in MX(2)
     and [b_PART[x][1] for x in ('{KM}', '{PIM}', 'n', '{L0}')] == [0, 0, 1, 1])
b_eqn('Mixed Q2b Q, B and S balance', MX(2), '{KM} + n → {PIM} + {L0}')
has('Mixed Q2b', MX(2), '-1 + 0 = -1 + 0', '0 + 1 = 0 + 1', '-1 + 0 = 0 - 1')
b_eqn('Mixed Q2c only S changes, -1 to 0', MX(2), '{L0} → n + {PI0}', S=1)
true('Mixed Q2d lambda can only be uds', b_structures(b_missing('{KM} + n', '{PIM}')) == {'uds'} and '<b>d</b> uds' in MX(2))
b_eqn('Mixed Q3a decay balances', MX(3), '{PIP} → {MUP} + {NM}')
has('Mixed Q3a', MX(3), '1 = 1 + 0', '0 = 0 + 0', '0 = -1 + 1')
has('Mixed Q3b rest energies', MX(3), f"{REST['pi+']} - {REST['mu']}")
b_ck('Mixed Q3b energy released / MeV', REST['pi+']-REST['mu'], MX(3), '33.9', ' MeV')
true('Mixed Q3c completed decay balances', '<b>c</b> {NE} {M}; {NMB} {M}' in MX(3) and b_change('{MUP} → {EP} + {NE} + {NMB}') == {})
b_k = (4.9-4.3)*e
b_mom = b_p(me, b_k)
has('Mixed Q4 data', MX(4), 'energy 4.9 eV', 'work function 4.3 eV')
b_ck('Mixed Q4b stopping potential / V', 4.9-4.3, MX(4), '0.6', ' V')
b_ck('Mixed Q4c KE / J', b_k, MX(4), '9.6e-20', ' J')
b_ck('Mixed Q4c momentum / kg m s-1', b_mom, MX(4), '4.2e-25', '{kgm}')
b_ck('Mixed Q4c wavelength / m', h/b_mom, MX(4), '1.6e-9', ' m')
b_mom = b_p(me, 100*e)
has('Mixed Q5 data', MX(5), 'pd of 100 V')
b_ck('Mixed Q5a KE / J', 100*e, MX(5), '1.6e-17', ' J')
b_ck('Mixed Q5a momentum / kg m s-1', b_mom, MX(5), '5.4e-24', '{kgm}')
b_ck('Mixed Q5a wavelength / m', h/b_mom, MX(5), '1.2e-10', ' m')
true('Mixed Q5b protons have a shorter wavelength', b_p(mp, 100*e) > b_mom)
b_ck('Mixed Q5c ionisation energy / eV', b_ion, MX(5), '13.6', ' eV')
has('Mixed Q5c', MX(5), 'The ionisation energy of hydrogen is 13.6 eV.')
true('Mixed Q5c 100 eV can ionise more than one atom', 100-b_ion > b_ion)

# charge / e and electron lepton number, keyed by the way build.py writes each diagram label
d_LAB = {"'d'": (Fraction(-1, 3), 0), "'u'": (Fraction(2, 3), 0), "'p'": (1, 0), "'n'": (0, 0), 'E1': (-1, 1), 'E2': (1, -1),
         "nu(0,'e')": (0, 1), "nu(1,'e')": (0, -1), "up('W','-')": (-1, 0), "up('W','+')": (1, 0), "'γ'": (0, 0)}
d_ARG = r"(None|E[12]|'\w'|nu\(\d,'e'\)|up\('W','[-+]'\))"

def d_diagrams(src):
    """Each diagram as (in left, out left, exchange, in or out right, out right, is a collision, arrow)."""
    out = []
    for li, lo, x, r0, r1, rest in re.findall(rf"feynq\({d_ARG},{d_ARG},{d_ARG},\[{d_ARG},{d_ARG}\]([^)]*)\)", src):
        arrow = re.search(r',(?:arrow=|120,)(-?1)$', rest)
        out.append((li, lo, x, r0, r1, "'sc'" in rest, int(arrow.group(1)) if arrow else 0))
    return out

def d_balanced(d):
    """Charge and lepton number at both junctions. In a decay the exchange particle leaves the left junction.
    In a collision without an arrow it may travel either way."""
    li, lo, x, r0, r1, sc, arrow = d
    def ok(i):
        v = lambda k: d_LAB[k][i]
        if not sc: return v(li) == v(lo)+v(x) and v(x) == v(r0)+v(r1)
        right = v(li) == v(lo)+v(x) and v(r0)+v(x) == v(r1)
        left = v(li)+v(x) == v(lo) and v(r0) == v(r1)+v(x)
        return right if arrow > 0 else left if arrow < 0 else right or left
    return ok(0), ok(1)

def d_blanked(question, answer):
    return all(a == b or a == 'None' for a, b in zip(question[:5], answer[:5])) and question[5:] == answer[5:]

w = Q('D', 8); d = d_diagrams(w)
true('2D 8: three diagrams to complete and three completed', len(d) == 6 and all('None' in x for x in d[:3]) and not any('None' in x for x in d[3:]))
true('2D 8: each question diagram is its answer with labels removed', all(d_blanked(a, b) for a, b in zip(d[:3], d[3:])))
true('2D 8: completed diagrams conserve charge and lepton number at both junctions', all(d_balanced(x) == (True, True) for x in d[3:]))
true('2D 8: six boxes for six marks', sum(x.count('None') for x in d[:3]) == 6 and w.count('{M}') == 6)
true('2D 8: answers name the particles drawn', [x[2] for x in d[3:]] == ["up('W','-')", "up('W','+')", "'γ'"] and
     '<b>a</b> u {M}; {WM} {M}; {NEB}' in w and '<b>b</b> {WP} {M}; {EP} {M}' in w and 'virtual photon, γ {M}' in w)

w = Q('D', 9); d = d_diagrams(w)
X, Y, Z, Xa, Ya, Za = d
true('2D 9: X and Y differ only in the arrow', X[:6] == Y[:6] and (X[6], Y[6]) == (-1, 1))
true('2D 9: completed X and Y fit their questions', d_blanked(X, Xa) and d_blanked(Y, Ya))
true('2D 9: X shows the interaction in the stem', '{NE} + n → p + {EM}' in w and X[:2] == ("'d'", "'u'") and X[3:5] == ("nu(0,'e')", 'E1'))
true('2D 9a: W+ fits the arrow in X and W- does not', d_balanced(Xa) == (True, True) and Xa[2] == "up('W','+')" and
     d_balanced(Xa[:2]+("up('W','-')",)+Xa[3:])[0] is False and '<b>a</b> {WP} {M}' in w)
true('2D 9b: W- fits the arrow in Y and W+ does not', d_balanced(Ya) == (True, True) and Ya[2] == "up('W','-')" and
     d_balanced(Ya[:2]+("up('W','+')",)+Ya[3:])[0] is False and '<b>b</b> {WM} {M}' in w)
true('2D 9c: Z as printed breaks charge and lepton number', d_balanced(Z) == (False, False))
true('2D 9c: corrected Z balances, and changes two labels', d_balanced(Za) == (True, True) and sum(a != b for a, b in zip(Z, Za)) == 2
     and 'should be a {WP} {M}' in w and 'electron neutrino, {NE} {M}' in w)

def decay(A, Z, *steps):
    d = {'n+': (1, 0), 'a': (-4, -2), 'b-': (0, 1)}
    for s in steps: A, Z = A+d[s][0], Z+d[s][1]
    return A, Z

w = Q('B', 9)
A, Z = decay(222, 86, 'a')
true('2B 9a daughter', (A, Z) == (218, 84) and 'nuc(218,84,"Po")' in w)
true('2B 9b beta-minus', decay(214, 82, 'b-') == (214, 83) and 'β<sup>-</sup> decay {M}' in w)
ck('2B 9c neutrons, Rn-222', 222-86, w, '136'); ck('2B 9c neutrons, Rn-220', 220-86, w, '134')
true('2B 9c difference', (222-86)-(220-86) == 2 and '2 more neutrons' in w)
A2, Z2 = decay(220, 86, 'a')
true('2B 9d same element', Z2 == Z); ck('2B 9d nucleon number', A2, w, '216')

w = Q('B', 10)
true('2B 10a route ends on Pb-206', decay(209, 83, 'n+', 'b-', 'a') == (206, 82) and 'nuc(206,82,"Pb")' in w)
true('2B 10a steps', decay(209, 83, 'n+') == (210, 83) and decay(210, 83, 'b-') == (210, 84))
has('2B 10a', w, '<i>Z</i> = 84 - 1 = 83 {M}', '<i>A</i> = 210 - 1 = 209 {M}')
true('2B 10b proton', (23+4-26, 11+2-12) == (1, 1) and 'X is a proton' in w)
def dN(s):
    A, Z = decay(100, 40, s)
    return (A-Z)-60, Z-40
true('2B 10c alpha', dN('a') == (-2, -2) and '<i>N</i> decreases by 2 and <i>Z</i> decreases by 2' in w)
true('2B 10c beta-minus', dN('b-') == (-1, 1) and '<i>N</i> decreases by 1 and <i>Z</i> increases by 1' in w)
ratio = lambda A, Z: (A-Z)/Z
ck('2B 10d ratio, Na-25', ratio(25, 11), w, '1.27'); ck('2B 10d ratio, Na-23', ratio(23, 11), w, '1.09')
ck('2B 10d after beta-minus', ratio(*decay(25, 11, 'b-')), w, '1.08')
true('2B 10d alpha would raise the ratio', ratio(*decay(25, 11, 'a')) > ratio(25, 11) > ratio(*decay(25, 11, 'b-')))

w = Q('C', 9)
ck('2C 9a kaon', REST['K0'], w, '497.762'); ck('2C 9a three pions', 3*REST['pi0'], w, '404.916')
ck('2C 9b difference', REST['K0']-3*REST['pi0'], w, '92.8')
ck('2C 9c photons', 3*REST['pi0']+(REST['K0']-3*REST['pi0']), w, '498')
sym = {'K0': '{K0}', 'mu': '{MUM}', 'p': 'p', 'pi+': '{PIP}', 'pi0': '{PI0}'}
true('2C 9d order', ', '.join(sym[k] for k in sorted(sym, key=REST.get))+' {M}' in w)
ck('2C 9d ratio', REST['K0']/REST['e'], w, '974')

w = Q('D', 10)
has('2D 10a', w, 'gravity, electrostatic, magnetic, weak nuclear and strong nuclear', 'The four are gravity, electromagnetic, weak nuclear and strong nuclear {M}')
ck('2D 10b separation in fm', 2.0e-12/1e-15, w, '2000', sf=2)
true('2D 10b beyond the strong range', 2.0e-12 > 100*3e-15)
hadron = {'{EM}': 0, '{NM}': 0, 'n': 1, '{PIP}': 1}
charge = {'{EM}': -1, '{NM}': 0, 'n': 0, '{PIP}': 1}
words = {(0, 1): 'weak and electromagnetic', (0, 0): 'weak only', (1, 0): 'strong and weak', (1, 1): 'all three'}
for s in hadron: true(f'2D 10c row {s}', f'{s}: {words[hadron[s], abs(charge[s])]}' in w)

# (charge, baryon number, electron lepton number, muon lepton number, strangeness, rest energy)
P = {'K0': (0, 0, 0, 0, 1, REST['K0']), 'K+': (1, 0, 0, 0, 1, REST['K+']),
     'pi+': (1, 0, 0, 0, 0, REST['pi+']), 'pi-': (-1, 0, 0, 0, 0, REST['pi+']), 'pi0': (0, 0, 0, 0, 0, REST['pi0']),
     'e-': (-1, 0, 1, 0, 0, REST['e']), 'e+': (1, 0, -1, 0, 0, REST['e']), 'nue': (0, 0, 1, 0, 0, 0), 'nueb': (0, 0, -1, 0, 0, 0),
     'mu+': (1, 0, 0, -1, 0, REST['mu']), 'p': (1, 1, 0, 0, 0, REST['p']), 'n': (0, 1, 0, 0, 0, REST['n']),
     'nb': (0, -1, 0, 0, 0, REST['n']), 'pb': (-1, -1, 0, 0, 0, REST['p'])}
tot = lambda *x: [sum(P[k][i] for k in x) for i in range(6)]
true('2D 10d beta-plus needs the positron, and the neutrino is then right', tot('p')[:4] == tot('n', 'e+', 'nue')[:4] and tot('p')[0] != tot('n', 'e-', 'nue')[0] and tot('p')[2] != tot('n', 'e+', 'nueb')[2])
has('2D 10d', w, 'p → n + {EM} + {NE}. This is the strong interaction', 'positron, {EP} {M}', '+1 = 0 + 1 + 0 {M}', '0 = -1 + 1, so {NE} is right', 'weak nuclear interaction {M}', 'an up quark changes to a down quark')
true('2D 10 marks', w.count('{M}') == 10)

w = Q('E', 10)
sets = {1: ('pi+', 'pi-'), 2: ('K+', 'pi-'), 3: ('pi-', 'e+', 'nue'), 4: ('mu+', 'e-'), 5: ('p', 'pi-')}
broken = {}
for i, s in sets.items():
    t = tot(*s)
    broken[i] = {n for n, a, b in zip(('Q', 'B', 'Le', 'Lmu'), t, tot('K0')) if a != b} | ({'E'} if t[5] > REST['K0'] else set())
    true(f'2E 10a set {i} verdict', f'<br>{i}: {"not " if broken[i] else ""}possible' in w)
    if i in (1, 3): true(f'2E 10a set {i} strangeness change', abs(t[4]-1) == 1)
true('2E 10a reasons', broken == {1: set(), 2: {'E'}, 3: set(), 4: {'Le', 'Lmu'}, 5: {'B', 'E'}})
for i, s in ((1, '279.152'), (2, '633.397'), (3, '140.087'), (5, '1077.833')): ck(f'2E 10a set {i} rest energy', tot(*sets[i])[5], w, s)
ck('2E 10b four pions', 4*REST['pi0'], w, '539.888'); ck('2E 10b three pions', 3*REST['pi0'], w, '404.916')
true('2E 10b greatest number', int(REST['K0']//REST['pi0']) == 3 and 'greatest number is three' in w)

w = Q('E', 11)
x = [a-b for a, b in zip(tot('nb'), tot('e+', 'nue'))]
true('2E 11a X is the antiproton', x[:4] == list(P['pb'][:4]) and 'X is an antiproton' in w)
true('2E 11a energy allows it', P['nb'][5] > tot('pb', 'e+', 'nue')[5])
qk = {'u': (2, 1, 0), 'd': (-1, 1, 0), 's': (-1, 1, -1)}
qk.update({k.upper(): tuple(-v for v in t) for k, t in list(qk.items())})
def hq(s):
    c, b, st = (sum(qk[k][i] for k in s) for i in range(3))
    return c/3, b/3, st
true('2E 11b antineutron and antiproton quarks', hq('UDD') == (0, -1, 0) and hq('UUD') == (-1, -1, 0) and 'Antineutron {UB}{DB}{DB} and antiproton {UB}{UB}{DB}' in w)
true('2E 11b quark change', '({DB} → {UB})' in w and 'antidown quark changes to an antiup' in w)
true('2E 11c sigma-plus', hq('uus') == (1, 1, -1))
ok = [(b, m) for b in ('n', 'p') for m in ('pi+', 'pi-') if tot(b, m)[:2] == [1, 1]]
true('2E 11c only one equation fits', ok == [('n', 'pi+')] and '→ n + {PIP} {M}' in w)
true('2E 11d strangeness', hq('uus')[2] == -1 and tot('n', 'pi+')[4] == 0 and 'Strangeness is -1 before' in w)

ff_ns = {'math': math, 'C': '#0f7173'}
exec(re.search(r'^def sv\(.*\n', SRC, re.M).group(0), ff_ns)
for _d in re.findall(r'^def ff_\w+\(.*?(?=^\S)', SRC, re.M | re.S): exec(_d, ff_ns)

def ff_scale(svg):
    """Pixel-to-value functions fitted to the printed axis numbers, so a figure is read as the student reads it."""
    num = [(float(x), float(y), a, float(t.replace('−', '-'))) for x, y, a, t in
           re.findall(r'<text x="([\d.]+)" y="([\d.]+)" text-anchor="(\w+)" class="">([−\d.]+)</text>', svg)]
    xs = sorted((x, v) for x, y, a, v in num if a == 'middle')
    ys = sorted((y - 4, v) for x, y, a, v in num if a == 'end')
    fit = lambda s: lambda z: s[0][1] + (z - s[0][0]) * (s[-1][1] - s[0][1]) / (s[-1][0] - s[0][0])
    true('axis numbers are evenly spaced', all(abs(fit(s)(z) - v) < 0.01 * abs(s[-1][1] - s[0][1]) for s in (xs, ys) for z, v in s))
    return fit(xs), fit(ys)
def ff_path(svg, name):
    fx, fy = ff_scale(svg)
    d = re.search(rf'id="{name}" d="M([^"]+)"', svg).group(1)
    return [(fx(float(a)), fy(float(b))) for a, b in (t.split() for t in d.split(' L'))]
def ff_seg(svg, name):
    fx, fy = ff_scale(svg)
    a, b, c_, d = map(float, re.search(rf'id="{name}" x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"', svg).groups())
    return (fx(a), fy(b)), (fx(c_), fy(d))

w = Q('F', 9)
P = ff_path(ff_ns['ff_iv'](), 'ivP')
Vs, Imax = -P[0][0], P[-1][1]
true('2F Q9 question figure has no line for Q', 'ivQ' not in ff_ns['ff_iv']())
true('2F Q9 P leaves the pd axis at -0.70 V', abs(P[0][1]) < 0.05 and abs(Vs - 0.70) < 0.01)
ck('2F Q9a stopping potential', Vs, w, '0.70')
ck('2F Q9a maximum current / nA', Imax, w, '38')
true('2F Q9a current is constant at the right', abs(P[-2][1] - P[-1][1]) < 0.05)
true('2F Q9 current never falls as pd rises', all(b[1] >= a[1] - 1e-6 for a, b in zip(P, P[1:])))
E = h*c/260e-9
ck('2F Q9b photon energy / J', E, w, '7.65e-19'); ck('2F Q9b photon energy / eV', E/e, w, '4.78')
ck('2F Q9b Ek(max) / J', 0.70*e, w, '1.12e-19')
ck('2F Q9b work function', E/e - 0.70, w, '4.1')
has('2F Q9b', w, '= 4.1 eV (accept 4.0 to 4.1)')
ck('2F Q9b lower limit', E/e - 0.75, w, '4.0'); ck('2F Q9b upper limit', E/e - 0.65, w, '4.1')
ck('2F Q9c photoelectrons per second', 38e-9/e, w, '2.4e11')
ck('2F Q9c lower limit', 37e-9/e, w, '2.3e11'); ck('2F Q9c upper limit', 39e-9/e, w, '2.4e11')
VQ = E/e - 4.4
ck('2F Q9d Ek(max) for Q', VQ, w, '0.38'); has('2F Q9d', w, 'work function of 4.4 eV', '= 0.38 eV, so {VS} = 0.38 V {M}', 'about -0.4 V (between -0.3 V and -0.5 V)')
D = ff_path(ff_ns['ff_iv'](True), 'ivQ')
true('2F Q9d Q drawn from the calculated pd', abs(D[0][0] + VQ) < 0.01 and abs(D[0][1]) < 0.05)
true('2F Q9d Q drawn to the same maximum', abs(D[-1][1] - 38) < 0.05)
true('2F Q9d Q has the smaller stopping potential', VQ < 0.70)
has('2F Q9e', w, 'so a larger pd is needed to stop them', 'so the stopping potential is smaller, not larger {M}')

w = Q('F', 10)
R = ff_seg(ff_ns['ff_ek'](), 'ekR')
true('2F Q10 question figure has neither answer line', not re.search('ekRback|ekS', ff_ns['ff_ek']()))
m = (R[1][1] - R[0][1])/(R[1][0] - R[0][0])
f0, icpt = R[0][0], R[0][1] - m*R[0][0]
true('2F Q10 R starts on the frequency axis', abs(R[0][1]) < 0.01)
true('2F Q10 gradient of R is h', abs(m*1e-33/h - 1) < 0.005)
ck('2F Q10a energy intercept', icpt*1e-19, w, '-3.2e-19'); ck('2F Q10a frequency intercept', f0*1e14, w, '4.8e14')
ck('2F Q10b Planck constant', 3.2e-19/4.8e14, w, '6.7e-34')
ck('2F Q10b h lower limit', 3.1/4.9*10, w, '6.3'); ck('2F Q10b h upper limit', 3.3/4.7*10, w, '7.0')
ck('2F Q10b work function', 3.2e-19/e, w, '2.0')
ck('2F Q10b lower limit', 3.1e-19/e, w, '1.9'); ck('2F Q10b upper limit', 3.3e-19/e, w, '2.1')
phiS = 2.8*e
ck('2F Q10c threshold frequency of S', phiS/h, w, '6.8e14'); ck('2F Q10c energy intercept of S', -phiS, w, '-4.5e-19')
S = ff_seg(ff_ns['ff_ek'](True), 'ekS'); mS = (S[1][1] - S[0][1])/(S[1][0] - S[0][0])
true('2F Q10c S drawn from its threshold frequency', abs(S[0][0] - phiS/h/1e14) < 0.02 and abs(S[0][1]) < 0.01)
true('2F Q10c S drawn parallel to R', abs(mS/m - 1) < 0.005)
bk = ff_seg(ff_ns['ff_ek'](True), 'ekRback')
true('2F Q10a dashed line continues R', abs(bk[0][0]) < 0.01 and abs(bk[0][1] - icpt) < 0.02 and abs(bk[1][0] - f0) < 0.01)
Ek = 0.5*me*6.1e5**2
ck('2F Q10d Ek(max)', Ek, w, '1.7e-19'); ck('2F Q10d work function', 6.2e-19 - Ek, w, '4.5e-19'); ck('2F Q10d in eV', (6.2e-19 - Ek)/e, w, '2.8')
true('2F Q10d sample is S, not R', abs(6.2e-19 - Ek - phiS) < 0.05e-19 < abs(6.2e-19 - Ek - 3.2e-19))

w = Q('H', 9)
lam = lambda V: h/math.sqrt(2*me*e*V)
ck('2H Q9a ratio of wavelengths', lam(5000)/lam(2000), w, '0.63')
has('2H Q9a', w, 'directly proportional to the wavelength of the electrons', 'ratio = √(2.0 ÷ 5.0) = 0.63 {M}', 'about 0.63 of its original diameter')
rr = lambda s: [float(r) for r in re.findall(r'r="([\d.]+)" fill="none"', s)]
a, b = rr(ff_ns['ff_screen'](2)), rr(ff_ns['ff_screen'](5))
true('2H Q9a second screen is blank in the question', rr(ff_ns['ff_screen'](5, False)) == [])
true('2H Q9a three rings, each scaled by the ratio', len(a) == len(b) == 3 and all(abs(y/x - lam(5000)/lam(2000)) < 0.001 for x, y in zip(a, b)))
true('2H Q9a rings closer together', all(b[i+1]-b[i] < a[i+1]-a[i] for i in range(2)))
g = ff_ns['ff_pl'](True)
true('2H Q9c curve is not in the question figure', 'id="pl"' not in ff_ns['ff_pl']())
dot = tuple(map(float, re.search(r'<circle cx="([\d.]+)" cy="([\d.]+)"', g).groups()))
o = tuple(map(float, re.search(r'd="M([\d.]+) [\d.]+ V([\d.]+)', g).groups()))
x1, y1, x2, y2 = map(float, re.search(r'id="pl" x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"', g).groups())
pl = [((x-o[0])/(dot[0]-o[0]), (o[1]-y)/(o[1]-dot[1])) for x, y in ((x1, y1), (x2, y2))]
true('2H Q9c line starts at the origin and has momentum proportional to frequency', pl[0] == (0, 0) and abs(pl[1][0]-pl[1][1]) < 0.001 and pl[1][0] >= 2)
has('2H Q9c', w, 'graph of photon momentum against frequency', 'A straight line {M} through the origin and the marked point {M}', '<i>p</i> = <i>hf</i>/<i>c</i>')
true('2H Q9c axes are frequency and momentum', "z(t,'f')" in SRC and "'frequency','end'" in SRC)

fig = {'math': math}
exec("C='#0f7173'\n" + ''.join(re.findall(r'^def (?:sv|fg_\w+)\(.*\n(?:[ \t].*\n)*', SRC, re.M)), fig)
eV = lambda nm: h*c/(nm*1e-9)/e

g = Q('G', 10)
ph = [210, 336, 560]
has('G10 data', g, '210 nm, 336 nm and 560 nm', '2.98 eV')
for nm, j, v in zip(ph, ('9.47e-19', '5.92e-19', '3.55e-19'), ('5.92', '3.70', '2.22')):
    ck(f'G10a photon {nm} nm / J', h*c/(nm*1e-9), g, j)
    ck(f'G10a photon {nm} nm / eV', eV(nm), g, v)
L4, L3 = -0.96, -1.72
ground = L3 - eV(210); L2 = L3 - eV(560)
ck('G10a ground state', ground, g, '-7.64')
ck('G10a level 2', L2, g, '-3.94')
has('G10a working', g, '= -7.64 eV {M}', '= -3.94 eV {M}')
true('G10a level 2 found from the 336 nm line agrees', abs(ground + eV(336) - L2) < 0.005)
true('G10 level 2 is closer to level 3 than to the ground state', L3 - L2 < L2 - ground)
true('G10b largest photon energy is the sum', abs(eV(210) - eV(336) - eV(560)) < 0.005)
true('G10c 2.98 eV takes level 2 to level 4', abs(L2 + 2.98 - L4) < 0.005)
levels = {'level 4': L4, 'level 3': L3, 'level 2': L2, 'ground': ground}
gaps = sorted((levels[a] - levels[b], a, b) for a in levels for b in levels if levels[a] > levels[b])
true('G10d smallest gap is level 4 to level 3', gaps[0][1:] == ('level 4', 'level 3'))
ck('G10d gap / eV', gaps[0][0], g, '0.76')
ck('G10d gap / J', gaps[0][0]*e, g, '1.22e-19')
ck('G10d wavelength', h*c/(gaps[0][0]*e), g, '1.6e-6')
ck('G10f ionisation energy', -ground, g, '7.64')
has('G10f smallest pd', g, f'smallest pd is {-ground:.2f} V')

blank, done = norm(fig['fg_levels']()), norm(fig['fg_levels'](235, True))
true('G10 diagram: two empty boxes, no missing value printed',
     blank.count('<rect') == 2 and '-7.64' not in blank and '-3.94' not in blank and '-0.96' in blank and '-1.72' in blank)
true('G10 completed figure prints both energies', '>-7.64<' in done and '>-3.94<' in done)
ys = {n: float(y) - 4 for y, n in re.findall(r'y="([\d.]+)" text-anchor="end" class="">(level \d|ground)<', done)}
arrows = [(float(a), float(b)) for a, b in re.findall(r'y1="([\d.]+)" x2="\d+" y2="([\d.]+)" stroke="#b3322e"', done)]
true('G10c X drawn from level 2 down to the ground state', arrows[0][0] == ys['level 2'] and 0 < ys['ground'] - arrows[0][1] < 10)
true('G10c Y drawn from level 2 up to level 4', arrows[1][0] == ys['level 2'] and 0 < arrows[1][1] - ys['level 4'] < 10)

def scale(svg, a, b):
    """Wavelength at a horizontal position, from where the printed numbers a and b sit."""
    xa, xb = (float(re.search(rf'<text x="([\d.]+)"[^>]*>{n}</text>', svg)[1]) for n in (a, b))
    return lambda x: a + (float(x) - xa)*(b - a)/(xb - xa)

g = Q('G', 11)
svg = fig['fg_lamp']()
at = scale(svg, 300, 700)
pts = [tuple(map(float, s.split(','))) for s in re.search(r'<polyline points="([^"]+)"', svg)[1].split()]
base = max(y for _, y in pts)
peaks = [at(pts[i][0]) for i in range(1, len(pts)-1) if pts[i][1] < pts[i-1][1] and pts[i][1] < pts[i+1][1] and pts[i][1] < base - 5]
true('G11 the graph has four peaks', len(peaks) == 4)
P, Qk, R, S = (round(x) for x in peaks)
has('G11 readings', g, f'Q is at {Qk} nm (accept 455 to 465)', f'R is at {R} nm (accept 605 to 615)', f'S is at {S} nm (accept 665 to 675)')
ck('G11a photon energy Q', eV(Qk), g, '2.70')
ck('G11a photon energy R', eV(R), g, '2.04')
d = eV(Qk) - eV(R)
ck('G11a difference', d, g, '0.66')
ck('G11a lowest accepted', eV(465) - eV(605), g, '0.62')
ck('G11a highest accepted', eV(455) - eV(615), g, '0.71')
ck('G11b wavelength', h*c/(d*e), g, '1.9e-6')
has('G11b accepted range', g, f'accept {h*c/((eV(455) - eV(615))*e)*1e6:.1f} to {h*c/((eV(465) - eV(605))*e)*1e6:.1f})')
true('G11b off the graph for every accepted reading', h*c/(0.71*e) > 700e-9)
ck('G11c photon energy S / J', h*c/(S*1e-9), g, '2.96e-19')
ck('G11c photon energy S / eV', eV(S), g, '1.85')
ck('G11c lowest accepted', eV(675), g, '1.84')
ck('G11c highest accepted', eV(665), g, '1.87')

g = Q('G', 12)
blank, done = fig['fg_strips'](), fig['fg_strips'](500, True)
at = scale(blank, 400, 700)
lines = lambda s, col: [round(at(x)) for x in re.findall(rf'<line x1="([\d.]+)"[^>]*stroke="{col}"', s)]
bright = lines(blank, '#fff')
true('G12 lower strip is blank in the question', len(bright) == 4 and lines(blank, '#111') == [])
true('G12a dark lines match the bright lines', lines(done, '#111') == bright == lines(done, '#fff'))
has('G12d reading', g, f'{max(bright)} nm (accept {max(bright)-5} to {max(bright)+5})')
ck('G12d energy / J', h*c/(max(bright)*1e-9), g, '3.10e-19')
ck('G12d energy / eV', eV(max(bright)), g, '1.94')
ck('G12d lowest accepted', eV(max(bright)+5), g, '1.92')
ck('G12d highest accepted', eV(max(bright)-5), g, '1.95')
ck('G12e 400 nm photon / J', h*c/400e-9, g, '4.97e-19')
ck('G12e 400 nm photon / eV', eV(400), g, '3.1')
true('G12e no visible photon reaches 11.5 eV', eV(400) < 11.5)

w = MX(7)
keV = [f'{q*2.4:.2g} keV' for q in (1, 3, 13, 27)]
true('Mixed 7: options are e, 3e, 13e and A times 2.4 kV', keV == ['2.4 keV', '7.2 keV', '31 keV', '65 keV'] and all(f"'{x}'" in w for x in keV))
has('Mixed 7', w, 'nuc(27,13,"Al")', 'loses three electrons', 'pd of 2.4 kV', '3 × 2.4 keV', '(13<i>e</i>)')
key('Mixed 7', w, 'B')

w = MX(8)
v = 2.5e6; lam = h/(me*v); ratio = (h*c/lam)/(0.5*me*v**2)
opts = {'A': v/(2*c), 'B': c/v, 'C': 2*c/v, 'D': 2*c**2/v**2}
true('Mixed 8: only one option equals the ratio', [k for k, x in opts.items() if math.isclose(x, ratio, rel_tol=1e-9)] == ['C'])
key('Mixed 8', w, 'C')

w = MX(9)
hadron = {'A': REST['p'], 'B': REST['K+'], 'D': REST['pi+']}
best = min(hadron, key=hadron.get)
true('Mixed 9: the lightest hadron is D, and the muon is lighter', best == 'D' and REST['mu'] < hadron['D'])
key('Mixed 9', w, best)
has('Mixed 9', w, '105.659', '139.576')

w = MX(10)
led = [(630, 1.84), (590, 2.03), (525, 2.28), (470, 2.49)]
hs = [e*V*nm*1e-9/c for nm, V in led]
for (nm, V), x, s in zip(led, hs, ('6.18', '6.39', '6.38', '6.24')):
    ck(f'Mixed 10b h from {nm} nm / 1e-34', x/1e-34, w, s)
    has('Mixed 10', w, f"'{nm}'", f"'{V}'")
mean = sum(hs)/4
ck('Mixed 10b mean h', mean, w, '6.30e-34')
ck('Mixed 10c percentage difference', (h-mean)/h*100, w, '5.0', 2)
true('Mixed 10b mean of rounded values agrees', round((6.18+6.39+6.38+6.24)/4, 2) == 6.30)
true('Mixed 10d wasted energy makes eV lam/c larger than h', (lambda V: e*V*590e-9/c)((h*c/590e-9*1.05)/e) > h and mean < h)

w = MX(11)
E = h*c/180e-9
ck('Mixed 11c photon energy J', E, w, '1.105e-18')
ck('Mixed 11c photon energy eV', E/e, w, '6.9')
ck('Mixed 11c stopping pd, photoelectrons', E/e-5.0, w, '1.9')
ck('Mixed 11c stopping pd, beta', 67e3*e/e, w, '6.7e4')

w = MX(12)
rings = [(2.0, 35), (3.0, 28), (4.0, 25), (5.0, 22)]
prod = [D*V**.5 for V, D in rings]
for x, s in zip(prod, ('49.5', '48.5', '50.0', '49.2')):
    ck('Mixed 12a D root V', x, w, s)
pm = sum(prod)/4
ck('Mixed 12c mean product', pm, w, '49.3')
true('Mixed 12a all within 2% of the mean', all(abs(x-pm)/pm < 0.02 for x in prod))
true('Mixed 12a uncertainty in D is 3% to 5%', all(2.5 < 100/D < 5 for V, D in rings) and round(100/35) == 3 and round(100/22) == 5)
ck('Mixed 12c pd for 30 mm', (pm/30)**2, w, '2.7')
true('Mixed 12c every row gives 2.6 to 2.8 kV', all(2.6 <= round((x/30)**2, 1) <= 2.8 for x in prod))
ck('Mixed 12d ratio of diameters', 25/35, w, '0.71')
true('Mixed 12d ratio agrees with 1/root 2', round(25/35, 2) == round(2**-.5, 2))

w = MX(13)
dE = (-1.7+6.8)*e
ck('Mixed 13b energy', dE, w, '8.16e-19')
ck('Mixed 13b energy eV', dE/e, w, '5.1')
ck('Mixed 13b wavelength', h*c/dE, w, '2.4e-7')
true('Mixed 13b shorter than visible light, longer than X-rays', 1e-8 < h*c/dE < 380e-9)
E = h*c/150e-9; k = (E-6.8*e)/2; p = math.sqrt(2*me*k)
ck('Mixed 13c photon energy J', E, w, '1.326e-18')
ck('Mixed 13c photon energy eV', E/e, w, '8.29')
ck('Mixed 13c energy left', E/e-6.8, w, '1.49')
ck('Mixed 13c energy each eV', k/e, w, '0.744')
ck('Mixed 13c energy each J', k, w, '1.19e-19')
ck('Mixed 13c momentum', p, w, '4.66e-25')
ck('Mixed 13c de Broglie wavelength', h/p, w, '1.4e-9')
ck('Mixed 13d ratio', REST['e']*1e6/5.1, w, '1.0e5')
third = 2*REST['e']-0.42-0.35
ck('Mixed 13e third photon', third, w, '0.25')
true('Mixed 13e three photons can have zero total momentum', 0.42 < 0.35+third)

w = MX(14)
true('Mixed 14a X is 4,2', (27+1-24, 13+0-11) == (4, 2))
has('Mixed 14a', w, '27 + 1 - 24 = 4', '13 + 0 - 11 = 2')
true('Mixed 14b balances', 24 == 24+0 and 11 == 12-1 and '{nuc(24,12,"Mg")} + {nuc(0,"-1","e")}' in w)
al, na = 13*e/(13*mp+14*mn), 11*e/(11*mp+13*mn)
ck('Mixed 14d Al', al, w, '4.60e7')
ck('Mixed 14d Na', na, w, '4.38e7')
ck('Mixed 14d percentage decrease', (al-na)/al*100, w, '4.8')
ck('Mixed 14e antineutrino', 1.39-0.55, w, '0.84')

print(f'\n{total} differences')
raise SystemExit(1 if total else 0)
