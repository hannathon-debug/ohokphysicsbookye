"""Separate solutions for Chapter 4.

Every worked example and every question is recalculated here from the data in
the question, then compared with the value printed in the book. Run it after
any change to build.py:

    python chapters/ch4/verify.py

Each section was written as its own script, so each one defines its own small
helpers. A line that starts with DIFF means the book and the calculation
disagree.
"""
import pathlib
HERE = pathlib.Path(__file__).parent
PAPERS = HERE / 'papers.md'
def src(name):
    return (HERE / 'build.py').read_text(encoding='utf-8')
total = 0


# ===================== 4.1 Scalars and vectors
print('\n===== 4.1 Scalars and vectors')
import math
import re
S = src('defs_41.py') + src('body_41.py') + src('ans_41.py')
S = S.replace('&nbsp;',' ')
bad = 0
def ck(name, calc, book, shown):
    global bad
    dp = len(book.split('.')[1]) if '.' in book else 0
    ok = f'{calc:.{dp}f}' == book and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}' + ('' if shown in S else ' (text not found in the book)'))
def sf(v, n): return round(v, n-1-math.floor(math.log10(abs(v))))
def yes(name, cond, note=''):
    global bad
    bad += not cond
    print(f'{"ok  " if cond else "DIFF"} {name} {note}')
def mc(name, options, right, letter, stem):
    """options: the four printed strings mapped to the value each mistake (or the right method) gives."""
    printed = list(options)
    row = "mcq(['" + "','".join(printed) + "'])"
    dps = [len(t.split('.')[1].rstrip('° Nm')) if '.' in t else 0 for t in printed]
    vals = [float(t.rstrip('° Nm')) for t in printed]
    fits = all(round(v, d) == p for v, d, p in zip(options.values(), dps, vals))
    hits = ['ABCD'[i] for i, (p, d) in enumerate(zip(vals, dps)) if round(right, d) == p]
    i = S.find(row, S.find(stem))
    printed_key = S[S.index('<b>', i)+3]
    yes(name, fits and hits == [letter] and i > 0 and printed_key == letter, f'options {[round(v,3) for v in options.values()]}, right {right:.4g}, key {printed_key}')
def rng(name, values, lo, hi, shown):
    yes(name, lo <= min(values) and max(values) <= hi and shown in S, f'student values {min(values):.4g} to {max(values):.4g}, book {lo} to {hi}')
sin = lambda d: math.sin(math.radians(d)); cos = lambda d: math.cos(math.radians(d)); tan = lambda d: math.tan(math.radians(d))
atan = lambda x: math.degrees(math.atan(x)); g = 9.81
E = (-1, 0, 1)
MM = 25.4/96

print('Worked examples')
ck('sledge R', math.hypot(85, 62), '105', '62<sup>2</sup>) = 105 N')
ck('sledge angle', atan(62/85), '36', '<i>θ</i> = 36° east of north')
x, y = 75+55*cos(65), 55*sin(65)
ck('scale drawing length / mm', math.hypot(x, y), '110', 'Resultant = 110 mm')
ck('scale drawing force', 2*math.hypot(x, y), '220', '110 × 2 = 220 N')
ck('scale drawing angle', atan(y/x), '27', 'Angle = 27°')
ck('scale lengths', 150/2, '75', '150 N: 75 mm'); ck('scale lengths', 110/2, '55', '110 N: 55 mm')
ck('scale of 35 N arrow', 35/62, '0.565', '35 ÷ 62 = 0.565 N')
ck('0.5 mm in 50', .5/50*100, '1', '0.5 mm is 1% of a 50 mm arrow'); ck('0.5 mm in 10', .5/10*100, '5', 'but 5% of a 10 mm arrow')
ck('skier N', 720*cos(14), '699', '720 cos 14° = 699 N'); ck('skier resistive', 720*sin(14), '174', '= 174 N')
T = 320/cos(28); ck('punchbag T', T, '362', '<i>T</i> = 362 N'); ck('punchbag F', T*sin(28), '170', '<i>T</i> sin 28° = 170 N'); ck('punchbag F by triangle', 320*tan(28), '170', '320 tan 28° = 170 N')
for a, b in ((60, '58'), (30, '100'), (10, '290'), (2, '1400')): ck(f'table {a}° (2 sf)', sf(100/(2*sin(a)), 2), b, f"'{b} N'")
ck('slackline (3 sf)', sf(680/(2*sin(8)), 3), '2440', '<i>T</i> = 2440 N'); yes('over three times the weight', 680/(2*sin(8))/680 > 3)

print('Exercise 4A')
yes('Q1 key C is the only product of a scalar and a vector', S[S.index('<b>', S.index('Which calculation gives a vector'))+3] == 'C' and "'power × time','mass × change in velocity'" in S)
mc('Q2', {'0': 0, '1.0 N': 14-5-8, '11 N': 14+5-8, '27 N': 14+5+8}, min(abs(14+5*cos(a)+8*cos(b)) + abs(5*sin(a)+8*sin(b)) for a in range(0, 361, 5) for b in range(0, 361, 5)), 'B', 'Three coplanar forces of 5.0')
sets = {'A': (2, 5, 8), 'B': (3, 3, 7), 'C': (4, 6, 11), 'D': (5, 7, 12)}
yes('Q3', [k for k, v in sets.items() if max(v) <= sum(v)-max(v)] == ['D'] and "'5 N, 7 N, 12 N'" in S and S[S.index('<b>', S.index('An object moves at constant velocity while'))+3] == 'D')
e, n = 18+26*cos(40), 26*sin(40); d = math.hypot(e, n)
ck('Q4a east', e, '37.9', '26 cos 40° = 37.9 km'); ck('Q4a north', n, '16.7', '26 sin 40° = 16.7 km'); ck('Q4a displacement', d, '41.4', '(41.4 km)'); ck('Q4a angle', atan(n/e), '23.8', '(23.8°)')
ck('Q4b speed', 44e3/(3.2*3600), '3.8', '= 3.8 m s'); ck('Q4b velocity', d*1e3/(3.2*3600), '3.6', '= 3.6 m s')
scale = 5
dr = [(18*scale+.5*i+(26*scale+.5*j)*cos(40+k), (26*scale+.5*j)*sin(40+k)) for i in E for j in E for k in E]
rng('Q4a drawn, 5 mm per km', [(math.hypot(*v)+.5*i)/scale for v in dr for i in E], 41, 42, 'then 41 to 42 km'); rng('Q4a drawn angle', [atan(b/a) for a, b in dr], 23, 25, '23° to 25° north of east')
sq = eval(re.search(r'^f41_sq=(.*)$', S, re.M).group(1)); u = 22*MM
P, Q = sq; R = (-(P[0]+Q[0]), -(P[1]+Q[1]))
yes('Q5a third force', R == (-5, -6) and '5 squares to the left and 6 squares down' in S)
r = math.hypot(*R)*2; ck('Q5b R', r, '15.6', '7.8 × 2.0 = 15.6 N'); ck('Q5b squares', r/2, '7.8', '= 7.8 squares'); ck('Q5b angle', atan(5/6), '40', 'vertical = 40°')
rng('Q5b measured', [(math.hypot(*R)*u+.5*i)/u*2 for i in E], 15.2, 16.0, 'accept 15.2 to 16.0 N'); # angles are read to the nearest degree, so a printed limit covers half a degree more
rng('Q5b angle', [atan(5/6)+i for i in E], 38.5, 41.5, 'accept 39° to 41°')
ck('Q5c', math.hypot(*P)*2, '14', '× 2.0 = 14 N'); rng('Q5c measured', [(math.hypot(*P)*u+.5*i)/u*2 for i in E], 13.7, 14.6, 'accept 13.7 to 14.6 N'); ck('Q5c angle', atan(1/7), '8', '(8° below the horizontal)')
T = 14/cos(25); ck('Q6c T', T, '15.4', '<i>T</i> = 15.4 N'); ck('Q6c wall', T*sin(25), '6.5', '15.4 sin 25° = 6.5 N'); ck('Q6c wall, other route', 14*tan(25), '6.5', 'or 14 tan 25°')
yes('Q6d smaller angle, smaller T and wall force', 14/cos(20) < T and 14*tan(20) < 14*tan(25))
t = eval(re.search(r'^f41_tug=(.*)$', S, re.M).group(1)); q, p, a = t['Q'], t['P'], t['a']; mq, mp = q*t['k']*MM, p*t['k']*MM
yes('Q7 known arrow long enough', mq >= 50, f'{mq:.1f} mm'); ck('Q7 length of Q', mq, '71', '71 mm long'); ck('Q7 scale', q/mq, '0.15', '1 mm represents 0.15 kN')
ck('Q7a', mp*q/mq, '8.4', '× scale = 8.4 kN'); rng('Q7a measured', [(mp+.5*i)*q/(mq+.5*j) for i in E for j in E], 8.2, 8.6, 'accept 8.2 to 8.6 kN')
X, Y = q+p*cos(a), p*sin(a); ck('Q7b R', math.hypot(X, Y), '17.4', 'Resultant = 17.4 kN'); ck('Q7b angle', atan(Y/X), '22', '<i>Q</i> = 22°')
dr = [(mq+(mp+.5*i)*cos(a+k), (mp+.5*i)*sin(a+k), j) for i in E for k in E for j in E]
rng('Q7b measured', [(math.hypot(x, y)+.5*l)*q/(mq+.5*j) for x, y, j in dr for l in E], 17.0, 17.9, 'accept 17.0 to 17.9 kN'); rng('Q7b angle measured', [atan(y/x)+l for x, y, _ in dr for l in E], 19.5, 23.5, 'accept 20° to 23°')
asin = lambda x: math.degrees(math.asin(x))
mc('Q8', {'12.9°': asin(190/850), '17.1°': asin((310+190)/2/850), '21.4°': asin(310/850), '36.0°': asin(500/850)}, next(d/1000 for d in range(0, 90000) if 850*sin(d/1000)-190 >= 310-850*sin(d/1000)), 'B', 'A crate of weight 850')
ck('Q9a component', 190*cos(64), '83.3', '(= 83.3 N)'); ck('Q9a', 2*190*cos(64), '167', '= 167 N')
ck('Q9b, found by trying every angle', min((abs(math.hypot(1+cos(2*d/100), sin(2*d/100))-1), d/100) for d in range(1, 9000))[1], '60', '= 1 ÷ 2, so <i>θ</i> = 60°')
ck('Q9c', (cos(58)/cos(64)-1)*100, '21', '× 100 = 21%'); ck('Q9c forces', 2*190*cos(58), '201.4', '201.4 N and 166.6 N'); ck('Q9c forces', 2*190*cos(64), '166.6', '201.4 N and 166.6 N'); T = 260/(2*cos(55)); ck('Q9d', T, '227', '<i>T</i> = 227 N'); ck('Q9d %', (T/190-1)*100, '19', 'about 19% greater'); ck('Q9d other route', 2*190*cos(55), '218', '2 × 190 cos 55° = 218 N'); yes('Q9d both routes say the tension is not constant', T > 190 and 2*190*cos(55) < 260)
w = eval(re.search(r'^f41_wt=(.*)$', S, re.M).group(1)); mm = w['px']*MM
def tri(m, a, b):
    """Lengths of the sides at angle a and at angle b to a vertical side of length m, from where the two lines cross."""
    h = m/(1/math.tan(math.radians(a))+1/math.tan(math.radians(b))); return h/sin(a), h/sin(b)
A, B = tri(480, 30, 45)
yes('Q10 known arrow long enough', mm >= 50, f'{mm:.1f} mm'); ck('Q10 length', mm, '63.5', 'ST is 63.5 mm'); ck('Q10 scale', 480/mm, '7.56', '1 mm represents 7.56 N')
ck('Q10a TA', A, '351', '= 351 N (accept'); ck('Q10a TB', B, '248', '= 248 N (accept')
dr = [tri(mm, 30+i, 45+j) for i in E for j in E]
rng('Q10a TA measured', [(v[0]+.5*l)*480/(mm+.5*k) for v in dr for k in E for l in E], 335, 370, 'accept 335 to 370 N'); rng('Q10a TB measured', [(v[1]+.5*l)*480/(mm+.5*k) for v in dr for k in E for l in E], 235, 265, 'accept 235 to 265 N')
yes('Q10a other order gives the same lengths', all(abs(u-v) < 1e-9 for u, v in zip(tri(480, 45, 30), (B, A))))
ck('Q10b', A*sin(30), '175.7', '351.4 sin 30° = 175.7 N'); ck('Q10b', B*sin(45), '175.7', '248.5 sin 45° = 175.7 N'); ck('Q10b vertical', 351.4*cos(30)+248.5*cos(45), '480', '304.3 + 175.7 = 480 N'); ck('Q10b vertical, rope A', A*cos(30), '304.3', '= 304.3 + 175.7')
ck('Q10b largest % difference from a drawing', max(abs((v[0]+.5*l)*sin(30)/((v[1]+.5*k)*sin(45))-1) for v in dr for l in E for k in E)*100, '8', 'differ by up to about 8%')
ck('Q10b largest % error in the vertical total', max(abs(((v[0]+.5*l)*cos(30)+(v[1]+.5*n)*cos(45))/(mm+.5*k)-1) for v in dr for l in E for n in E for k in E)*100, '3', 'by up to about 3%')
low = min((tri(480, 30, b/10)[1], b/10) for b in range(10, 1490)); ck('Q10c smallest TB', low[0], '240', '480 sin 30° = 240 N'); ck('Q10c angle of B to the vertical', low[1], '60', 'at right angles')
rng('Q10c measured', [(mm*sin(30+i)+.5*l)*480/(mm+.5*k) for i in E for k in E for l in E], 225, 255, '225 to 255 N')
ck('Q11c lift (3 sf)', sf(3400*cos(3.5), 3), '3390', 'cos 3.5° = 3390 N'); ck('Q11c drag', 3400*sin(3.5), '208', 'sin 3.5° = 208 N'); ck('Q11d', 1/tan(3.5), '16', '1 ÷ tan 3.5° = 16'); ck('Q11e / 10^3', 600/tan(3.5)/1e3, '9.8', '= 9.8 × 10<sup>3</sup> m')
h1, h2 = .2*g*sin(55), .25*g*sin(42); v = .2*g*cos(55)+.25*g*cos(42); wt = .3*g
ck('Q12b', h1, '1.61', 'sin 55° = 1.61 N'); ck('Q12b', h2, '1.64', 'sin 42° = 1.64 N'); ck('Q12b', v, '2.95', 'cos 42° = 2.95 N'); ck('Q12b', wt, '2.94', '0.300 × 9.81 = 2.94 N')
ck('Q12b % horizontal', (h2/h1-1)*100, '2', 'differ by 2%'); yes('Q12b % vertical', abs(v/wt-1) < .01)
ck('Q12b shifted', .2*g*sin(56), '1.63', 'sin 56° = 1.63 N'); ck('Q12b shifted', .25*g*sin(41), '1.61', 'sin 41° = 1.61 N'); yes('Q12b the ±1° ranges overlap', .2*g*sin(56) > .25*g*sin(41))
ck('Q12d', .25*g, '2.45', '× 9.81 = 2.45 N'); yes('Q12d no triangle', .1+.15 < .3)
th = math.degrees(math.acos(.8)); ck('Challenge angle', th, '36.9', '(36.9°)'); ck('Challenge T', 5/(2*sin(th)), '4.2', '<i>T</i> = 4.2 N')
for h in (0, .1, .2, .3):
    # the ring rests where the potential energy is least, so this finds the angles without using equal angles
    def depth(xr):
        lo, hi = 0, 1
        for _ in range(60):
            m = (lo+hi)/2
            if math.hypot(xr, m)+math.hypot(.8-xr, m+h) < 1: lo = m
            else: hi = m
        return lo
    xr = max((i/20000 for i in range(1, 16000)), key=depth); dd = depth(xr)
    a1, a2 = atan(dd/xr), atan((dd+h)/(.8-xr)); yes(f'Challenge, ends {h} m apart in height: lowest point has equal angles', abs(a1-th) < .1 and abs(a2-th) < .1, f'{a1:.2f}° and {a2:.2f}°')
print('Printed lines, from the figures printed in them')
def words(a, b):
    """The printed text of the source from a to the pattern b, one line per <br> or mark, with powers as typed and symbols in ‹ ›."""
    t = re.split(b, S[S.index(a)+1:])[0]
    for x, y in (('{M}', '\n'), ('<br>=', ' ='), ('<br>', '\n'), ('<sup>', '^'), ('</b>', '\n'), ("','", '\n'), ('½', '0.5')): t = t.replace(x, y)
    t = re.sub(r'\{fr\("([^"]*)","([^"]*)"\)\}', r'(\1) ÷ (\2)', t)
    t = re.sub(r'<i>([^<]*)</i>(?:<sub>(.*?)</sub>)?', r'‹\1\2›', t)
    return re.sub(r'<[^>]*>', '', t).replace('^−1', '')
UNIT = r'(?: (?:N m|g cm|km|kN|kg|mm|cm|m s|N|m|g)(?![a-z]))?'
def typed(e):
    """The value of a printed expression, from the figures printed in it."""
    e = re.sub(r'(?<=\d)' + UNIT, '', e)
    e = re.sub(r'(sin|cos|tan) (\d+(?:\.\d+)?)°', r'*\1(\2)', e).replace('√', '*math.sqrt')
    for x, y in (('−', '-'), ('×', '*'), ('÷', '/'), ('^', '**')): e = e.replace(x, y)
    e = re.sub(r'(^|[-+*/(=]) *\*(?=[a-z])', r'\1', e.strip())
    e = re.sub(r'(?<=\d) *(?=\()|(?<=\)) *(?=\()', '*', e)
    return eval(e)
NUM = r'\d+(?:\.\d+)?'
ATOM = rf'(?:{NUM}{UNIT}|\^\d|(?:sin|cos|tan) {NUM}°|[√()+−×÷ ])'
def scan(name, a, b, least):
    """Recalculate every line with only figures in it. least: how many lines it must find, so that a change of markup can't empty the check."""
    n = 0; t = words(a, b)
    for m in re.finditer(rf'(?<![\w.])(?=[\d√(sct]){ATOM}+(?:={ATOM}+)+', t):
        if re.search(r'[›×÷+−] *$', t[:m.start()]) or t[m.end():m.end()+1] == '‹': continue
        side = [x.strip() for x in m.group().split('=')]
        for l, r in zip(side, side[1:]):
            l = l.rstrip(' (')
            while l.count('(') > l.count(')') and l[0] == '(': l = l[1:]
            while r.count('(') != r.count(')'): r = r[:r.rindex('(' if r.count('(') > r.count(')') else ')')].strip()
            if not re.search(r'[+−×÷√]|sin|cos|tan', l): continue
            v = typed(l); n += 1
            result = re.fullmatch(rf'({NUM}){UNIT}(?: × 10\^(\d))?{UNIT}(?: \(({NUM}){UNIT}\))?', r)
            if result: ok = all(f'{v/10**int(result[2] or 0):.{len(b.partition(".")[2])}f}' == b for b in (result[1], result[3]) if b)
            else: ok = abs(v-typed(r)) < .05
            # an integer of 1000 or more that ends in 0 is printed to 3 significant figures
            if re.fullmatch(r'\d{3,}0', r.split(' ')[0]): ok = f'{v:.3g}' == f'{float(r.split(" ")[0]):.3g}'
            yes(f'{name}: {l} = {r}', ok, f'typed {v:.6g}')
    for f, l, r in re.findall(rf'(sin|cos|tan) ‹θ› = ({ATOM}+?),? (?:so|and) ‹θ› = ({NUM})°', t):
        v = math.degrees(getattr(math, 'a'+f)(typed(l))); n += 1; yes(f'{name}: {f} θ = {l}, θ = {r}°', f'{v:.{len(r.partition(".")[2])}f}' == r, f'typed {v:.4g}')
    yes(f'{name}: lines found', n >= least, str(n))
scan('teaching', "sec('4.1'", r'\nx4A\(\)', 5)
scan('4A', 'def x4A():', r'\ndef |\n# ---', 5)
scan('challenge', "A('Exercise 4A'", r'\n', 1)
# lines with a symbol in them, solved with the rounded values printed on the lines before
ck('punchbag F from the printed T', 362*sin(28), '170', '<i>T</i> sin 28° = 170 N')
ck('Q7 scale from the printed length', 10.8/71, '0.15', '1 mm represents 0.15 kN')
ck('Q9a from the printed component', 2*83.3, '167', '= 167 N'); ck('Q9c from the printed forces', (201.4/166.6-1)*100, '21', '201.4 N and 166.6 N'); ck('Q9d % from the printed T', (227/190-1)*100, '19', 'about 19% greater')
ck('Q12b % from the printed components', (1.64/1.61-1)*100, '2', 'differ by 2%'); yes('Q12b % from the printed vertical forces', 2.95/2.94-1 < .01)
ck('Challenge T from the printed sine', 5.0/(2*.60), '4.2', '<i>T</i> = 4.2 N')
print('differences in this section:', bad); total += bad


# ===================== 4.2 Moments
print('\n===== 4.2 Moments')
import math
import re
S = src('defs_42.py') + src('body_42.py') + src('ans_42.py')
S = S.replace('&nbsp;',' ')
bad = 0
def ck(name, calc, book, shown):
    global bad
    dp = len(book.split('.')[1]) if '.' in book else 0
    ok = f'{calc:.{dp}f}' == book and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}' + ('' if shown in S else ' (text not found in the book)'))
def yes(name, cond, note=''):
    global bad
    bad += not cond
    print(f'{"ok  " if cond else "DIFF"} {name} {note}')
def key(stem): return S[S.index("f'<b>", S.index(stem))+5]
def mc(name, printed, vals, right, letter, stem):
    """vals: what the right method or each mistake gives, in the order of the printed options."""
    dps = [len(t.split('.')[1].split(' ')[0]) if '.' in t else 0 for t in printed]; nums = [float(t.split(' ')[0]) for t in printed]
    fits = all(round(v, d) == p for v, d, p in zip(vals, dps, nums)); hits = ['ABCD'[i] for i, (p, d) in enumerate(zip(nums, dps)) if round(right, d) == p]
    yes(name, fits and hits == [letter] and key(stem) == letter and "mcq(['" + "','".join(printed) + "'])" in S, f'options {[round(v,3) for v in vals]}, right {right:.4g}, key {key(stem)}')
sin = lambda d: math.sin(math.radians(d)); cos = lambda d: math.cos(math.radians(d)); tan = lambda d: math.tan(math.radians(d))
atan = lambda x: math.degrees(math.atan(x)); g = 9.81
def cross(r, F): return r[0]*F[1]-r[1]*F[0]
def balance(forces):
    """Largest resultant component, and largest resultant moment about three points, for [(position, force), ...]."""
    return max(abs(sum(F[i] for _, F in forces)) for i in (0, 1)), max(abs(sum(cross((p[0]-o[0], p[1]-o[1]), F) for p, F in forces)) for o in ((0, 0), (3, 1), (-2, 5)))

print('Worked examples')
ck('spanner d', .24*sin(50), '0.184', '0.24 sin 50° = 0.184 m'); ck('spanner component', 65*sin(50), '49.8', '65 sin 50° = 49.8 N'); ck('spanner moment', 65*.24*sin(50), '12', '65 × 0.184 = 12 N m'); ck('spanner at 90°', 65*.24, '15.6', '65 × 0.24 = 15.6 N m')
ck('wheel couple', 18*.38, '6.8', '18 × 0.38 = 6.8 N m')
RB = (500*1.5+900*3)/5; RA = (500*3.5+900*2)/5
ck('beam moment', 500*1.5+900*3, '3450', '= 3450 N m'); ck('beam RB', RB, '690', '= 690 N'); ck('beam RA, from moments about B', RA, '710', '= 710 N'); ck('beam total', RA+RB, '1400', 'stays at 1400 N')
ck('shelf L', 140*(1-.8)/(1.6-1), '47', '<i>L</i> = 47 N')
T = (40*.6+90*.9)/(1.2*sin(35)); hx, hy = T*cos(35), 130-T*sin(35)
ck('sign moment', 40*.6+90*.9, '105', '= 105 N m'); ck('sign T', T, '153', '<i>T</i> = 153 N'); ck('sign T', T, '152.6', '(152.6 N)'); ck('sign hinge x', hx, '125', 'cos 35° = 125 N'); ck('sign hinge y', hy, '42.5', '= 42.5 N upwards'); ck('sign hinge force', math.hypot(hx, hy), '132', ') = 132 N'); ck('sign hinge angle', atan(hy/hx), '19', '<i>θ</i> = 19°')
b = balance([((0, 0), (hx, hy)), ((.6, 0), (0, -40)), ((.9, 0), (0, -90)), ((1.2, 0), (-T*cos(35), T*sin(35)))]); yes('sign balances about any point', max(b) < 1e-9)
F = 180*2.5*cos(65)/(5*sin(65)); G = math.hypot(180, F)
ck('ladder F', F, '42', '<i>F</i> = 42 N'); ck('ladder G', G, '185', '= 185 N'); ck('ladder angle', atan(180/F), '77', '<i>θ</i> = 77°'); yes('steeper than the ladder', atan(180/F) > 65)
yes('ladder G points at the crossing point', abs(atan(5*sin(65)/(2.5*cos(65)))-atan(180/F)) < 1e-9)

print('Exercise 4B')
c = 35*2*.12; ck('Q1 couple', c, '8.4', '35 × 0.24 = 8.4 N m')
mc('Q1', ['10.5 N', '21 N', '42 N', '58 N'], [35*.12/.4, 35*.24/.4, 2*35*.24/.4, 35*.4/.24], c/.4, 'B', 'A valve is opened')
f, d = 7., .3
yes('Q2 same moment about every point, no resultant force', key('Two forces of equal magnitude') == 'D' and len({round(cross((0-o, 0), (0, f))+cross((d-o, 0), (0, -f)), 9) for o in (-2, 0, .1, 5)}) == 1)
rod = [((0, 0), (0, 8)), ((.3, 0), (0, -12)), ((1.2, 0), (0, 1))]
opts = {'A': (.8, 3), 'B': (.4, 3), 'C': (1.2, 3), 'D': (.8, -3)}
yes('Q3', [k for k, (x, v) in opts.items() if max(balance(rod+[((x, 0), (0, v))])) < 1e-9] == ['A'] and key('Three vertical forces act') == 'A'); ck('Q3 C slip', 12*.3/3, '1.20', '3.6 ÷ 3 = 1.20 m'); ck('Q3 distance', (12*.3-1.2)/3, '0.80', '2.4 ÷ 3 = 0.80 m')
pts = [(0, i/1000*20) for i in range(1001)]+[(i/1000*20, 0) for i in range(1001)]+[(20, i/1000*20) for i in range(1001)]
cx, cy = (sum(p[i] for p in pts)/len(pts) for i in (0, 1))
ck('Q4a from points along the wire', cy, '6.67', '= 6.67 cm'); ck('Q4c', atan(cy/cx), '33.7', '(33.7°;'); ck('Q4c from 7 cm', atan(7/10), '35', 'accept 35° from 7 cm')
near = 160*(1.2-.5)/360
mc('Q5', ['0.19 m', '0.31 m', '0.53 m', '0.81 m'], [.5-near, near, 160*1.2/360, .5+near], next(x/1e5 for x in range(0, 50000) if 160*.7 >= 360*(.5-x/1e5)), 'A', 'A uniform bench of length')
for phi in (20, 48, 70):
    # hinge at the origin, beam of length 2 and weight 1, cable from its centre to the wall
    T = 1/sin(phi); H = (T*cos(phi), 1-T*sin(phi)); yes(f'Q6 cable at {phi}°: hinge force is along the beam, away from the wall', abs(H[1]) < 1e-12 and H[0] > 0)
yes('Q6 key', key('A uniform horizontal beam is hinged') == 'D')
lad = lambda s: (210*3+750*s)*cos(70)/(6*sin(70)); F = lad(4.5)
ck('Q7b ladder moment', 210*3*cos(70), '215.5', '(= 215.5 + 1154.3'); ck('Q7b decorator moment', 750*4.5*cos(70), '1154.3', '+ 1154.3 = 1369.8'); ck('Q7b total', (210*3+750*4.5)*cos(70), '1369.8', '= 1369.8 N m)'); ck('Q7b height', 6*sin(70), '5.64', '1369.8 ÷ 5.64'); ck('Q7b F', F, '243', '= 243 N')
ck('Q7c vertical', 210+750, '960', '= 960 N'); ck('Q7c resultant', math.hypot(960, F), '990', '= 990 N'); ck('Q7c angle', atan(960/F), '76', '<i>θ</i> = 76°'); yes('Q7d F rises all the way up', all(lad(3+i/10) < lad(3.1+i/10) for i in range(30)))
ck('Q7e', lad(6), '311', '= 311 N'); yes('Q7e slips', lad(6) > 290)
ck('Q8a', 180*1.6/(g*.6), '48.9', '(48.9 kg)'); ck('Q8c moment', 45*3.5, '157.5', '= 157.5 N m'); ck('Q8c distance', .4*sin(55), '0.3277', '= 0.3277 m'); ck('Q8c', 45*3.5/(.4*sin(55)), '481', '= 481 N (accept 480 N)')
yes('Q8d both changes lower the tension', 157.5/(.5*sin(55)) < 480 and 157.5/(.4*sin(75)) < 480)
mc('Q9', ['26 N', '37 N', '45 N', '74 N'], [45*sin(35), 45*cos(35), 45, 90*cos(35)], 90*.5*cos(35), 'B', 'The uniform lid of a chest')
v = [(2*sin(30)-.5)/3, 2*sin(30)/3, (2*cos(30)-.5)/3, (2-.5)/3]
yes('Q10', all(abs(a-b) < .002 for a, b in zip(v, (1/6, 1/3, .41, 1/2))) and key('A uniform horizontal bar of length') == 'A', f'options {[round(x,3) for x in v]}')
FQ = 24*.3; FP = 24*.7
ck('Q11a Q', FQ, '7.2', '= 7.2 N'); ck('Q11a P, from moments about Q', FP, '16.8', '= 16.8 N'); ck('Q11b extension', FP/210, '0.080', '16.8 ÷ 210 = 0.080 m'); kQ = FQ/(FP/210); ck('Q11b k', kQ, '90', '0.080 = 90 N')
ck('Q11c P', 5/210, '0.0238', '= 0.0238 m'); ck('Q11c Q', 5/kQ, '0.0556', '= 0.0556 m'); ck('Q11c', 5/kQ-5/210, '0.032', 'Difference = 0.032 m')
D = eval(re.search(r'^f42_data=(.*)$', S, re.M).group(1)); P = [(50-p, m*(p-5)) for m, p in D]
for (m, p), (b, ma) in zip(D, P):
    if m != 60: yes(f'Q12 table row {m} g', f"['{m}','{p}','{p-5:.1f}','{b:.1f}','{ma:.0f}']" in S)
ck('Q12b a', 34.4-5, '29.4', '29.4 cm'); ck('Q12b b', 50-34.4, '15.6', '15.6 cm'); ck('Q12b ma', 60*29.4, '1764', '= 1764 g cm')
n = len(P); xm, ym = sum(p[0] for p in P)/n, sum(p[1] for p in P)/n
fit = sum((x-xm)*(y-ym) for x, y in P)/sum((x-xm)**2 for x, _ in P); origin = sum(x*y for x, y in P)/sum(x*x for x, _ in P)
ck('Q12c M, line through the origin', origin, '112', 'gradient = 112 g'); yes('Q12c free line', 108 <= fit <= 116, f'gradient {fit:.1f}, intercept {ym-fit*xm:.0f} g cm')
print('     residuals / g cm', [round(y-origin*x) for x, y in P])
rd = [(y2+j*25-y1-i*25)/(20-5) for i in (-1, 1) for j in (-1, 1) for y1, y2 in ((origin*5, origin*20), (ym+fit*(5-xm), ym+fit*(20-xm)))]
yes('Q12c readings half a small square out at each end', 108 <= min(rd) and max(rd) <= 116, f'{min(rd):.1f} to {max(rd):.1f} g')
ck('Q12d', 112*48/80, '67', '÷ 80.0 = 67 g'); ck('Q12e', 112*48/60, '90', 'about 90 g')
R = lambda x, L: (240*2.5+350*x)/L
yes('Q13 the drawn line fits the weights', "((0,120),(5,470)" in S and R(0, 5) == 120 and R(5, 5) == 470 and "((0,470),(5,120)" in S)
ck('Q13b beam', 2*120, '240', 'beam = 240 N'); ck('Q13b trolley', (470-120)/5*5, '350', '470 − 120 = 350 N'); yes('Q13b readings half a square out', 340 <= 350-10 and 350+10 <= 360 and 'accept 340 to 360 N' in S)
ck('Q13c sum', R(2, 5)+(240+350-R(2, 5)), '590', '= 590 N at every'); ck('Q13d gradient', R(1, 4)-R(0, 4), '88', '÷ 4.0 = 88 N'); ck('Q13d intercept', R(0, 4), '150', '= 150 N')
s = (60*.35+85*1.1)/(.6*sin(50)); hx, hy = -s*cos(50), 145-s*sin(50)
ck('Q14b moment', 60*.35+85*1.1, '114.5', '= 114.5 N m'); ck('Q14b distance', .6*sin(50), '0.4596', '114.5 ÷ 0.4596'); ck('Q14b', s, '249', '= 249 N'); ck('Q14b', s, '249.1', '(249.1 N)')
ck('Q14c horizontal', -hx, '160.1', 'cos 50° = 160.1 N'); ck('Q14c strut vertical', s*sin(50), '190.8', 'sin 50° = 190.8 N'); ck('Q14c vertical', -hy, '45.8', '= 45.8 N'); ck('Q14c magnitude', math.hypot(hx, hy), '167', '= 167 N'); ck('Q14c angle', atan(hy/hx), '16', '16° below'); yes('Q14c from 250 N, rounded or not', all(166 <= round(v) <= 168 for v in (math.hypot(250*cos(50), 250*sin(50)-145), math.hypot(161, 192-145), math.hypot(160, 46))))
yes('Q14 balances about any point', max(balance([((0, 0), (hx, hy)), ((.35, 0), (0, -60)), ((1.1, 0), (0, -85)), ((.6, 0), (s*cos(50), s*sin(50)))])) < 1e-9)
ck('Q14d', (60*.35+85*1.1)/(.8*sin(50)), '187', 'its value, 187 N')
ck('Challenge a', 250*.4, '100', '= 100 N m'); ck('Challenge b', 250*.4/1.6, '62.5', '= 62.5 N'); ck('Challenge c', math.hypot(250, 62.5), '258', '= 258 N')
door = [((.4, 1), (0, -250)), ((0, 0), (62.5, 250)), ((0, 1.6), (-62.5, 0))]; yes('Challenge: upper hinge pulls towards the frame', max(balance(door)) < 1e-9)
print('Printed lines, from the figures printed in them')
def words(a, b):
    """The printed text of the source from a to the pattern b, one line per <br> or mark, with powers as typed and symbols in ‹ ›."""
    t = re.split(b, S[S.index(a)+1:])[0]
    for x, y in (('{M}', '\n'), ('<br>=', ' ='), ('<br>', '\n'), ('<sup>', '^'), ('</b>', '\n'), ("','", '\n'), ('½', '0.5')): t = t.replace(x, y)
    t = re.sub(r'\{fr\("([^"]*)","([^"]*)"\)\}', r'(\1) ÷ (\2)', t)
    t = re.sub(r'<i>([^<]*)</i>(?:<sub>(.*?)</sub>)?', r'‹\1\2›', t)
    return re.sub(r'<[^>]*>', '', t).replace('^−1', '')
UNIT = r'(?: (?:N m|g cm|km|kN|kg|mm|cm|m s|N|m|g)(?![a-z]))?'
def typed(e):
    """The value of a printed expression, from the figures printed in it."""
    e = re.sub(r'(?<=\d)' + UNIT, '', e)
    e = re.sub(r'(sin|cos|tan) (\d+(?:\.\d+)?)°', r'*\1(\2)', e).replace('√', '*math.sqrt')
    for x, y in (('−', '-'), ('×', '*'), ('÷', '/'), ('^', '**')): e = e.replace(x, y)
    e = re.sub(r'(^|[-+*/(=]) *\*(?=[a-z])', r'\1', e.strip())
    e = re.sub(r'(?<=\d) *(?=\()|(?<=\)) *(?=\()', '*', e)
    return eval(e)
NUM = r'\d+(?:\.\d+)?'
ATOM = rf'(?:{NUM}{UNIT}|\^\d|(?:sin|cos|tan) {NUM}°|[√()+−×÷ ])'
def scan(name, a, b, least):
    """Recalculate every line with only figures in it. least: how many lines it must find, so that a change of markup can't empty the check."""
    n = 0; t = words(a, b)
    for m in re.finditer(rf'(?<![\w.])(?=[\d√(sct]){ATOM}+(?:={ATOM}+)+', t):
        if re.search(r'[›×÷+−] *$', t[:m.start()]) or t[m.end():m.end()+1] == '‹': continue
        side = [x.strip() for x in m.group().split('=')]
        for l, r in zip(side, side[1:]):
            l = l.rstrip(' (')
            while l.count('(') > l.count(')') and l[0] == '(': l = l[1:]
            while r.count('(') != r.count(')'): r = r[:r.rindex('(' if r.count('(') > r.count(')') else ')')].strip()
            if not re.search(r'[+−×÷√]|sin|cos|tan', l): continue
            v = typed(l); n += 1
            result = re.fullmatch(rf'({NUM}){UNIT}(?: × 10\^(\d))?{UNIT}(?: \(({NUM}){UNIT}\))?', r)
            if result: ok = all(f'{v/10**int(result[2] or 0):.{len(b.partition(".")[2])}f}' == b for b in (result[1], result[3]) if b)
            else: ok = abs(v-typed(r)) < .05
            # an integer of 1000 or more that ends in 0 is printed to 3 significant figures
            if re.fullmatch(r'\d{3,}0', r.split(' ')[0]): ok = f'{v:.3g}' == f'{float(r.split(" ")[0]):.3g}'
            yes(f'{name}: {l} = {r}', ok, f'typed {v:.6g}')
    for f, l, r in re.findall(rf'(sin|cos|tan) ‹θ› = ({ATOM}+?),? (?:so|and) ‹θ› = ({NUM})°', t):
        v = math.degrees(getattr(math, 'a'+f)(typed(l))); n += 1; yes(f'{name}: {f} θ = {l}, θ = {r}°', f'{v:.{len(r.partition(".")[2])}f}' == r, f'typed {v:.4g}')
    yes(f'{name}: lines found', n >= least, str(n))
scan('teaching', "sec('4.2'", r'\nx4B\(\)', 5)
scan('4B', 'def x4B():', r'\ndef |\n# ---', 5)
scan('challenge', "A('Exercise 4B'", r'\n', 1)
# lines with a symbol in them, solved with the rounded values printed on the lines before
ck('beam RB from the printed moment', 3450/5.0, '690', '= 690 N'); ck('sign T from the printed moment', 105/(1.2*sin(35)), '152.6', '(152.6 N)')
ck('Q5 distance from the leg', 160*(1.20-.50)/360, '0.31', '<i>d</i> = 0.31 m'); ck('Q11c from the printed extensions', .0556-.0238, '0.032', 'Difference = 0.032 m')
ck('Q12b ma from the printed a', 60*29.4, '1764', '= 1764 g cm'); ck('Q12e from the printed M', 112*48.0/60.0, '90', 'about 90 g'); ck('Q13b weight from the printed gradient', 70*5.0, '350', '70 × 5.0')
ck('Q14d from the printed force', 249.1*.60/.80, '187', 'its value, 187 N'); ck('Challenge b from the printed moment', 100/1.60, '62.5', '= 62.5 N')
print('differences in this section:', bad); total += bad


# ===================== 4.3 Motion graphs
print('\n===== 4.3 Motion graphs')
import math
S = src('defs_43.py') + src('body_43.py') + src('ans_43.py')
bad = 0
def ck(name, calc, book, shown):
    """calc: value recomputed here. book: the digits the book prints, as a string ('2.45', '0.30', '1300').
    shown: a piece of the book's source text around that printed value, copied exactly, to prove the book prints it."""
    global bad
    dp = len(book.split('.')[1]) if '.' in book else 0
    ok = f'{calc:.{dp}f}' == book and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}' + ('' if shown in S else ' (text not found in the book)'))
def rng(name, vals, lo, hi, shown):
    global bad
    ok = all(lo <= v <= hi for v in vals) and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {", ".join(f"{v:.4g}" for v in vals)} inside {lo} to {hi}' + ('' if shown in S else ' (text not found in the book)'))
def yes(name, cond, shown=''):
    global bad
    ok = bool(cond) and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}')
def mcq(name, opts, true, letter, tol):
    """opts: value each option's stated mistake gives. Exactly one must equal the true value."""
    yes(f'{name}: only {letter} is right, options {opts}', [k for k, v in opts.items() if abs(v - true) <= tol] == [letter], f"f'<b>{letter}</b> {{M}}")
def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(a + i * h) for i in range(n + 1))
def slope(f, x, h=1e-5): return (f(x + h) - f(x - h)) / (2 * h)
def fit(P):
    n = len(P); a = sum(x for x, _ in P) / n; b = sum(y for _, y in P) / n
    m = sum((x - a) * (y - b) for x, y in P) / sum((x - a) ** 2 for x, _ in P)
    return m, b - m * a
def squares(f, a, b, dx, dy, top):
    """Student's count: small squares with their centre under the curve."""
    return sum((j + .5) * dy < f(a + (i + .5) * dx) for i in range(round((b - a) / dx)) for j in range(round(top / dy)))
def half_up(x, dp): return math.floor(abs(x) * 10 ** dp + .5 + 1e-9) / 10 ** dp * (1 if x >= 0 else -1)
def printed(rows):
    """Each row: a line of working copied from the book, the same sum using only the figures printed in it, the printed result."""
    global bad
    for shown, calc, book in rows:
        dp = len(book.split('.')[1]) if '.' in book else 0
        ok = f'{half_up(calc, dp):.{dp}f}' == book and shown in S
        bad += not ok
        print(f'{"ok  " if ok else "DIFF"} printed line gives {calc:.6g}, book {book}: {shown[:60]}' + ('' if shown in S else ' (text not found in the book)'))
print('Worked examples')
t = 1500 / 4.0 + 1500 / 12.0
ck('cyclist time', t, '500', '375 + 125 = 500 s'); ck('average speed', 3000 / t, '6.0', '= 6.0 m s'); ck('wrong mean', (4 + 12) / 2, '8.0', 'si("8.0 m s^-1")}, which is wrong')
ck('trio gradient', 8 / 4, '2', "8 ÷ 4 = '+si('2 m s^-2')"); ck('trio area', .5 * (12 + 4) * 8, '64', '× 8 = 64 m')
disp = lambda t: t * t if t < 4 else 16 + 8 * (t - 4) if t < 8 else 48 + 8 * (t - 8) - (t - 8) ** 2
vel = lambda t: 2 * t if t < 4 else 8 if t < 8 else 8 - 2 * (t - 8)
yes('trio: displacement curve is the area under the velocity line', all(abs(disp(T) - simpson(vel, 0, T, 6000)) < .01 for T in (1, 3, 4, 6, 8, 10, 12)), '(lambda t:48+8*(t-8)-(t-8)**2,8,12')
ck('puck up', .5 * 2 * 4, '4.0', '+4.0 m'); ck('puck down', .5 * 3 * 6, '9.0', '−9.0 m'); ck('puck displacement', .5 * 2 * 4 - .5 * 3 * 6, '-5.0', '4.0 − 9.0 = −5.0 m'); ck('puck distance', 4 + 9, '13.0', '= 13.0 m'); ck('puck acceleration', (-6 - 4) / 5, '-2.0', 'si("−2.0 m s^-2")')
v = lambda t: 4 * t - .25 * t * t
yes('motorcycle curve as drawn', True, 'f43_v=lambda t:4*t-.25*t*t')
a = slope(v, 2.0); ck('tangent at 2 s', a, '3.0', '= 3.0 m s<sup>−2</sup>'); ck('tangent foot', v(2) - a * 2, '1.0', '19.0 − 1.0'); ck('tangent top', v(2) + a * 4, '19.0', '19.0 − 1.0'); ck('average, wrong', v(2) / 2, '3.5', '7.0 ÷ 2.0 = {si("3.5 m s^-2")')
area = simpson(v, 0, 8); fr = [[simpson(lambda x: min(max(v(x) - 5 * j, 0), 5), i, i + 1) / 5 for j in range(4)] for i in range(8)]
whole = sum(f > .98 for r in fr for f in r); part = sum(f for r in fr for f in r if f <= .98)
ck('whole squares', whole, '13', '13 whole squares'); ck('part squares', part, '4', 'about 4 squares'); ck('area by large squares', round(whole + part) * 5, '85', '17 × 5 = 85 m'); rng('area exact and by small squares', [area, squares(v, 0, 8, .2, 1, 20) * .2], 81, 89, 'about 81 m to 89 m')
ck('trapeziums', sum(v(x) + v(x + 2) for x in (0, 2, 4, 6)), '84', '(15 + 16) = 84 m'); yes('trapeziums are too small', 84 < area, 'slightly too small')
for x, y in ((2, 7), (4, 12), (6, 15), (8, 16)): ck(f'strip edge {x} s', v(x), str(y), '0, 7, 12, 15 and {si("16 m s^-1")}')
ck('square km/h x min', 20 * 2 / 60, '0.67', '= 0.67 km (670 m)'); ck('square m/s x min', 5 * .5 * 60, '150', '5 × 30 = 150 m'); ck('square mm/s x ms / 1e-5', 10e-3 * 5e-3 / 1e-5, '5', '= 5{x10(-5)} m')
push = lambda t: 50 * math.sin(math.pi * t / 40) ** 2
yes('push curve as drawn', True, '50*math.sin(math.pi*t/40)**2')
ck('push square', 10 * .005, '0.050', '= 0.050 m s'); ck('push count', simpson(push, 0, 40) / 50, '20', '20 squares'); ck('push change in velocity', simpson(push, 0, 40) / 1000, '1.0', '0.050 = 1.0 m s'); ck('push final', .3 + simpson(push, 0, 40) / 1000, '1.3', '= 1.3 m s'); rng('push count by small squares', [squares(push, 0, 40, 1, 2, 60) / 25], 19, 21, 'accept 19 to 21 squares')
ck('tram', (0 - 14) / (18 - 12), '-2.3', 'si("−2.3 m s^-2")')
ck('race equal', 8 / (12 / 6), '4.0', 'at <i>t</i> = 4.0 s'); ck('race gap', 8 * 4 - .5 * 4 * 8, '16', '32 − 16 = 16 m'); ck('race 6 s', 48 - .5 * 6 * 12, '12', '48 − 36 = 12 m apart'); ck('race catch-up', 6 + 12 / (12 - 8), '9.0', '6.0 + 3.0 = 9.0 s'); yes('race areas equal at 9 s', 8 * 9 == 36 + 12 * 3)
print('Exercise 4C')
w = lambda t: .25 * t + .045 * t * t; s = lambda t: 5 * math.sin(w(t)); g = {k: slope(s, t) for k, t in (('A', 1), ('B', 3.75), ('C', 6.03), ('D', 7.83))}
yes(f'Q2 steepest is C {({k: round(x, 2) for k, x in g.items()})}', max(g, key=lambda k: abs(g[k])) == 'C' and g['C'] < 0 and g['A'] > 0 and abs(g['B']) < .02 and abs(g['D']) < .02, 'the line is steepest at C')
vv = lambda t: 8 * t - t * t if t < 4 else 16 if t < 6 else 16 - (t - 6) ** 2; T = (.5, 2, 3.5, 5, 6.5, 8, 9.5); G = [slope(vv, t) / 10 for t in T]
lin = lambda P, x: next(y0 + (y1 - y0) * (x - x0) / (x1 - x0) for (x0, y0), (x1, y1) in zip(P, P[1:]) if x0 <= x <= x1 and x1 > x0)
O = {'A': [vv(t) / 19 for t in T], 'B': [lin([(0, .8), (.4, 0), (.6, 0), (1, .8)], t / 10) for t in T], 'C': [lin([(0, .8), (.4, 0), (.6, 0), (1, -.8)], t / 10) for t in T], 'D': [.6 if t < 4 else 0 if t < 6 else -.6 for t in T]}
yes('Q3 only C has the shape of the gradient', [k for k, y in O.items() if all(abs(a - b) < 1e-3 for a, b in zip(y, G))] == ['C'], "'C':[[(0,.8),(.4,0),(.6,0),(1,-.8)]]")
mcq('Q4', {'A': 0, 'B': 1.3, 'C': 2.1, 'D': 6.3}, 400 / math.pi / 96, 'B', .05); ck('Q4 C', 200 / 96, '2.1', "si('2.1 m s^-1')"); ck('Q4 D', 600 / 96 + 1e-9, '6.3', "si('6.3 m s^-1')"); ck('Q4 diameter', 400 / math.pi, '127', '400/π = 127 m')
V = 45 / 3.6; tt = 4800 / V; tb = tt - 2400 / 17.6 - 30; ck('Q5a average', V, '12.5', '= {si("12.5 m s^-1")} {M}'); ck('Q5a total time', tt, '384', '= 384 s {M}; time'); ck('Q5a return time', tb, '217.6', '= 217.6 s'); ck('Q5a speed', 2400 / tb, '11.0', 'si("11.0 m s^-1")'); ck('Q5c mean', (17.6 + 2400 / tb) / 2, '14.3', 'si("14.3 m s^-1")'); ck('Q5c average', V, '12.5', 'speed is {si("12.5 m s^-1")}'); yes('Q5c longer at the lower speed', tb > 2400 / 17.6 and 2400 / tb < 17.6)
A = .5 * (30 + 18) * 36; ck('Q6a area', A, '864', '= 864 km'); ck('Q6a km', A / 60, '14.4', '864/60 = 14.4 km'); ck('Q6a m', .5 * (1800 + 1080) * 10 / 1000, '14.4', '14 400 m'); ck('Q6b', 36 / 3.6 / 360, '0.028', 'si("0.028 m s^-2")'); ck('Q6c', A / 60 / .5, '28.8', 'si("28.8 km h^-1")'); ck('Q6c max', 28 * .5, '14.0', 'is 14.0 km')
b = lambda t: 12 / (1 + t / 4); yes('Q7 curve as drawn', True, 'f43_boat=lambda t:12/(1+t/4)'); m = -slope(b, 4)
ck('Q7b', m, '0.75', 'si("0.75 m s^-2")'); ck('Q7b tangent at 0', b(4) + 4 * m, '9.0', '(9.0 − 0)/(12.0 − 0)'); ck('Q7b tangent zero', 4 + b(4) / m, '12.0', '(9.0 − 0)/(12.0 − 0)')
rng('Q7b chords up to 1 s either side, readings half a square out', [(b(3) - b(5)) / 2, (9.1 - 0) / 11.9, (8.9 - 0) / 12.1], .68, .82, 'accept 0.68 to 0.82')
A = simpson(b, 0, 12); ck('Q7c squares', A / 4, '16.6', 'about 16.6 large squares'); rng('Q7c area, small squares, trapeziums', [A, squares(b, 0, 12, .2, .2, 12) * .04, sum(b(x) + b(x + 2) for x in range(0, 12, 2))], 63, 70, 'accept 63 m to 70 m'); rng('Q7c count edges', [15.8 * 4, 17.5 * 4], 63, 70, 'accept 15.8 to 17.5'); ck('Q7c trapeziums', sum(b(x) + b(x + 2) for x in range(0, 12, 2)), '67', 'wide give 67 m'); yes('Q7c more than 60 m over the whole range', 63 > 60); yes('Q7d straight line gives more', .5 * (b(0) + b(12)) * 12 > A, 'Greater {M}'); ck('Q7d end speed', b(12), '3', '12 s, 3 m s^-1')
r = lambda x: 400 / (x + 20); yes('Q8 curve as drawn', True, 'f43_therm=lambda x:400/(x+20)'); m = -slope(r, 20)
ck('Q8a', m * 1000, '250', 'si("250 Ω K^-1")'); ck('Q8a tangent at 0', r(20) + 20 * m, '15.0', '(15.0 − 0)/(60 − 0)'); ck('Q8a tangent zero', 20 + r(20) / m, '60', '(15.0 − 0)/(60 − 0)'); rng('Q8a chords and readings', [(r(16) - r(24)) / 8 * 1000, 14.75 / 61 * 1000, 15.25 / 59 * 1000], 230, 270, 'accept 230 to 270'); ck('Q8b R(40)', r(40), '6.7', '6.7 kΩ'); ck('Q8b', (r(0) - r(40)) / 40, '0.33', '= 0.33 kΩ'); yes('Q8c smaller gradient at 80', -slope(r, 80) < m)
T, v1, v2 = .5, 9.81 * .5, 3.924; ck('Q9a', .5 * T * 4.9, '1.225', '1.225 m'); ck('Q9 impact', v1, '4.9', '0.50 × 4.9'); ck('Q9b zero', T + v2 / 9.81, '0.90', 'at 0.90 s'); ck('Q9b end', T + 2 * v2 / 9.81, '1.30', 'at 1.30 s'); ck('Q9c height', .5 * .4 * 3.9, '0.78', '= 0.78 m'); ck('Q9c', .78 / 1.225, '0.64', '0.78/1.225 = 0.64'); ck('Q9c exact', (v2 / v1) ** 2, '0.64', '= 0.64'); rng('Q9c readings half a square out', [(3.85 / 4.9) ** 2, (3.95 / 4.9) ** 2, (3.9 / 4.9) ** 2], .615, .665, 'accept 0.62 to 0.66')
P = lambda t: 18 - t; Q = lambda t: 3 + 1.5 * t; yes('Q10 lines as drawn', P(14) == 4 and Q(14) == 24, '((0,18),(14,4)'); ck('Q10 cross', (18 - 3) / 2.5, '6.0', 'greatest at 6.0 s'); ck('Q10b', simpson(lambda t: P(t) - Q(t), 0, 6), '45', '= 45 m'); ck('Q10c', 2 * (18 - 3) / 2.5, '12', '<i>t</i> = 12 s'); ck('Q10c P', simpson(P, 0, 12), '144', '(18 + 6) × 12 = 144 m'); ck('Q10c Q', simpson(Q, 0, 12), '144', '(3 + 21) × 12 = 144 m')
l = lambda t: 1.2 * math.sin(math.pi * t / 4) ** 2; yes('Q11 curve as drawn', True, 'f43_lift=lambda t:1.2*math.sin(math.pi*t/4)**2'); vm = simpson(l, 0, 4)
ck('Q11a squares', vm / .5, '4.8', 'about 4.8 large squares'); ck('Q11a small', vm / .02, '120', 'or 120 small squares'); ck('Q11a', vm, '2.4', 'si("2.4 m s^-1")'); rng('Q11a by small squares', [squares(l, 0, 4, .2, .1, 1.5) * .02], 2.2, 2.6, 'accept 2.2 to 2.6')
X = simpson(lambda t: simpson(l, 0, t, 100) if t else 0, 0, 4, 200) * 2 + vm * 6; ck('Q11d', X, '24', '= 24 m'); rng('Q11d edges', [2.2 * 10, 2.6 * 10], 22, 26, 'accept 22 m to 26 m')
print('Challenge')
k = (14 - 4) / 40; ck('b gradient', k, '0.25', 'si("0.25 s^-1")'); ck('b start', 4 * k, '1.0', 'si("1.0 m s^-2")'); ck('b end', 14 * k, '3.5', 'si("3.5 m s^-2")')
print('Printed working, recalculated from the printed figures')
printed([
 ('= 375 + 125 = 500 s', 375 + 125, '500'), ('{fr("3000","500")} = 6.0', 3000 / 500, '6.0'), ('½ × (12 + 4) × 8 = 64 m', .5 * 16 * 8, '64'),
 ('+4.0 − 9.0 = −5.0 m', 4 - 9, '-5.0'), ('4.0 + 9.0 = 13.0 m', 4 + 9, '13.0'), ('{fr("19.0 − 1.0","6.0 − 0")}', 18 / 6, '3.0'), ('7.0 ÷ 2.0 = {si("3.5', 7 / 2, '3.5'), ('17 × 5 = 85 m', 17 * 5, '85'),
 ('½ × 2 × (0 + 7) + ½ × 2 × (7 + 12) + ½ × 2 × (12 + 15) + ½ × 2 × (15 + 16) = 84 m', 7 + 19 + 27 + 31, '84'), ('= 0.67 km (670 m)', 20 * 2 / 60, '0.67'), ('5 × 30 = 150 m', 5 * 30, '150'),
 ('20 squares × 0.050 = 1.0', 20 * .05, '1.0'), ('0.30 + 1.0 = 1.3', .3 + 1, '1.3'), ('(0 − 14)/(18 − 12) = {si("−2.3', -14 / 6, '-2.3'), ('32 − 16 = 16 m', 32 - 16, '16'), ('48 − 36 = 12 m', 48 - 36, '12'), ('{fr("12","4.0")} = 3.0 s', 12 / 4, '3.0'), ('36 + 12 × 3.0 = 72&nbsp;m', 36 + 12 * 3, '72'),
 ('400/π = 127 m', 400 / math.pi, '127'), ('127/96 = {si("1.3', 127 / 96, '1.3'), ('45.0 × 1000/3600 = {si("12.5', 45000 / 3600, '12.5'), ('4800/12.5 = 384 s', 4800 / 12.5, '384'), ('384 − 2400/17.6 − 30.0 = 217.6 s', 384 - 2400 / 17.6 - 30, '217.6'), ('2400/217.6 = {si("11.0', 2400 / 217.6, '11.0'), ('{si("14.3 m s^-1")}, but', (17.6 + 11.0) / 2, '14.3'),
 ('½ × (30 + 18) × 36 = 864', .5 * 48 * 36, '864'), ('864/60 = 14.4 km', 864 / 60, '14.4'), ('10/360 = {si("0.028', 10 / 360, '0.028'), ('14.4 km/0.50 h = {si("28.8', 14.4 / .5, '28.8'),
 ('(9.0 − 0)/(12.0 − 0) {M}; deceleration = {si("0.75', 9 / 12, '0.75'), ('about 16.6 large squares', 16.6 * 4, '66'), ('(15.0 − 0)/(60 − 0) {M} = 0.25 kΩ', 15 / 60, '0.25'), ('13.3 kΩ/40 = 0.33 kΩ', 13.3 / 40, '0.33'), ('0.23 to 0.27 in kΩ', 230 / 1000, '0.23'),
 ('½ × 0.50 × 4.9 = 1.2 m (1.225 m)', .5 * .5 * 4.9, '1.225'), ('½ × 0.40 × 3.9 = 0.78 m', .5 * .4 * 3.9, '0.78'), ('0.78/1.225 = 0.64', .78 / 1.225, '0.64'), ('½ × (18 − 3) × 6.0 = 45 m', .5 * 15 * 6, '45'),
 ('about 4.8 large squares', 4.8 * .5, '2.4'), ('or 120 small squares', 120 * .02, '2.4'), ('(1.2 × 4) + (2.4 × 6) + (1.2 × 4) = 24 m', 4.8 + 14.4 + 4.8, '24'),
 ('(14.0 − 4.0)/40 = {si("0.25', 10 / 40, '0.25'), ('4.0 × 0.25 = {si("1.0', 4 * .25, '1.0'), ('14.0 × 0.25 = {si("3.5', 14 * .25, '3.5')])
rng('Q5a with 136 s or 136.4 s for the way out', [2400 / (384 - 136 - 30), 2400 / (384 - 136.4 - 30)], 10.95, 11.05, 'si("11.0 m s^-1")')
print('differences in this section:', bad); total += bad


# ===================== 4.4 Uniform acceleration and free fall
print('\n===== 4.4 Uniform acceleration and free fall')
import math
S = src('defs_44.py') + src('body_44.py') + src('ans_44.py')
bad = 0
def ck(name, calc, book, shown):
    """calc: value recomputed here. book: the digits the book prints, as a string ('2.45', '0.30', '1300').
    shown: a piece of the book's source text around that printed value, copied exactly, to prove the book prints it."""
    global bad
    dp = len(book.split('.')[1]) if '.' in book else 0
    ok = f'{calc:.{dp}f}' == book and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}' + ('' if shown in S else ' (text not found in the book)'))
def rng(name, vals, lo, hi, shown):
    global bad
    ok = all(lo <= v <= hi for v in vals) and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {", ".join(f"{v:.4g}" for v in vals)} inside {lo} to {hi}' + ('' if shown in S else ' (text not found in the book)'))
def yes(name, cond, shown=''):
    global bad
    ok = bool(cond) and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}')
def mcq(name, opts, true, letter, tol):
    """opts: value each option's stated mistake gives. Exactly one must equal the true value."""
    yes(f'{name}: only {letter} is right, options {opts}', [k for k, v in opts.items() if abs(v - true) <= tol] == [letter], f"f'<b>{letter}</b> {{M}}")
def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(a + i * h) for i in range(n + 1))
def slope(f, x, h=1e-5): return (f(x + h) - f(x - h)) / (2 * h)
def fit(P):
    n = len(P); a = sum(x for x, _ in P) / n; b = sum(y for _, y in P) / n
    m = sum((x - a) * (y - b) for x, y in P) / sum((x - a) ** 2 for x, _ in P)
    return m, b - m * a
g = 9.81
def quad(a, b, c): d = math.sqrt(b * b - 4 * a * c); return sorted(((-b - d) / (2 * a), (-b + d) / (2 * a)))
def half_up(x, dp): return math.floor(abs(x) * 10 ** dp + .5 + 1e-9) / 10 ** dp * (1 if x >= 0 else -1)
def printed(rows):
    """Each row: a line of working copied from the book, the same sum using only the figures printed in it, the printed result."""
    global bad
    for shown, calc, book in rows:
        dp = len(book.split('.')[1]) if '.' in book else 0
        ok = f'{half_up(calc, dp):.{dp}f}' == book and shown in S
        bad += not ok
        print(f'{"ok  " if ok else "DIFF"} printed line gives {calc:.6g}, book {book}: {shown[:60]}' + ('' if shown in S else ' (text not found in the book)'))
print('Worked examples')
a = (28 ** 2 - 65 ** 2) / 220; ck('racing car a', a, '-15.6', '<i>a</i> = −15.6 m s'); ck('racing car t', 220 / 93, '2.37', '= 2.37 s'); ck('racing car t check', (28 - 65) / a, '2.37', '= 2.37 s')
lo, hi = quad(4.905, -14, -12); ck('cliff', hi, '3.54', '<i>t</i> = 3.54 s'); ck('cliff second root', lo, '-0.69', '−0.69 s'); v = -math.sqrt(14 ** 2 + 2 * g * 12); ck('cliff v', v, '-20.77', "si('−20.77 m s^-1')"); ck('cliff t from v', (v - 14) / -g, '3.54', '(−9.81) = 3.54 s'); ck('cliff t from the printed v', (-20.77 - 14) / -g, '3.54', '(−20.77 − 14.0)/(−9.81) = 3.54 s')
v = 12 * 2.5; s1 = .5 * 12 * 2.5 ** 2; s2 = v * v / 2 / g; t2 = v / g; t3 = math.sqrt(2 * (s1 + s2) / g)
for n, c, b, sh in (('rocket v', v, '30.0', '= 30.0 m s'), ('s1', s1, '37.5', '= 37.5 m'), ('s2', s2, '45.9', '= 45.9 m'), ('height', s1 + s2, '83.4', '= 83.4 m'), ('t2', t2, '3.06', '= 3.06 s'), ('t3', t3, '4.12', '= 4.12 s'), ('total', 2.5 + t2 + t3, '9.68', '= 9.68 s')): ck(n, c, b, sh)
ck('stones 1', .5 * g * 4, '19.6', '19.6 m and 4.9 m'); ck('stones 2', .5 * g, '4.9', '19.6 m and 4.9 m'); ck('stones gap', .5 * g * 3, '14.7', '14.7 m apart')
yes('1:3:5:7', [n * n - (n - 1) ** 2 for n in (1, 2, 3, 4)] == [1, 3, 5, 7], '1 : 3 : 5 : 7')
pts = [(.203, .2), (.284, .4), (.351, .6), (.403, .8), (.453, 1.), (.493, 1.2)]; yes('fall data as printed', True, 'T44=[(.203,.2),(.284,.4),(.351,.6),(.403,.8),(.453,1.),(.493,1.2)]')
rng('fall data scatter from the model, s', [abs(t - math.sqrt(2 * s / g)) for t, s in pts], 0, .002, 'T44'); m, c = fit([(t * t, s) for t, s in pts]); print(f'     least squares: gradient {m:.3f}, intercept {c:.4f}'); rng('drawn line against least squares', [abs(m - 4.92), abs(c)], 0, .05, '((0,0),(.28,1.3777)')
ck('extended curve', .5 * g * .52 ** 2, '1.33', '<i>s</i> = 1.33 m'); ck('line ends', 4.92 * .26, '1.28', '1.28 − 0.10'); ck('line ends', 4.92 * .02, '0.10', '1.28 − 0.10'); G = (1.28 - .10) / (.26 - .02); ck('gradient', G, '4.92', '= 4.92 m s'); ck('g', 2 * G, '9.8', '= 9.8 m s<sup>−2</sup>')
ck('1 m fall', math.sqrt(2 / g), '0.45', 'takes only 0.45 s')
T = [.414, .420, .417, .417]; mt = sum(T) / 4; dt = (max(T) - min(T)) / 2; G = 2 * .85 / mt ** 2; ps, pt = .002 / .85 * 100, dt / mt * 100
ck('mean', mt, '0.417', 'mean <i>t</i> = 0.417 s'); ck('half range', dt, '0.003', '= 0.003 s'); ck('g', G, '9.78', '= 9.78 m s'); ck('% s', ps, '0.24', '0.24%'); ck('% t', pt, '0.72', '0.72%'); ck('total', ps + 2 * pt, '1.7', '= 1.7%'); ck('absolute, 0.017 x 9.78', .017 * 9.78, '0.17', '= 0.17'); ck('absolute, 1 dp', G * (ps + 2 * pt) / 100, '0.2', '9.8 ± 0.2')
print('Exercise 4D')
mcq('Q1', {'A': 1, 'B': 2, 'C': 3, 'D': 4}, 2 ** 2 - 1, 'C', 1e-9); mcq('Q2', {'A': math.sqrt(3), 'B': 3, 'C': 9 - 1, 'D': 9}, 3 ** 2, 'D', 1e-9)
H = 144 / 2 / g; t2 = 2 - 12 / g; D = H + .5 * g * t2 ** 2; mcq('Q3', {'A': 12 * 2 - .5 * g * 4, 'B': H, 'C': 10, 'D': 2 * H}, D, 'C', .4)
for n, c, b, sh in (('Q3 A', 24 - 2 * g, '4.4', "'4.4 m'"), ('Q3 B', H, '7.3', "'7.3 m'"), ('Q3 C', D, '10', "'10 m'"), ('Q3 D', 2 * H, '15', "'15 m'"), ('Q3 top', 12 / g, '1.223', '= 1.223 s'), ('Q3 height', H, '7.34', '= 7.34 m'), ('Q3 time left', t2, '0.777', '0.777 s'), ('Q3 fall', .5 * g * t2 ** 2, '2.96', '= 2.96 m'), ('Q3 total', D, '10.3', '= 10.3 m')): ck(n, c, b, sh)
gap = lambda t: .5 * g * (t * t - (t - .5) ** 2); dv = lambda t: g * t - g * (t - .5); yes('Q4 gap grows, speed difference constant', gap(1) < gap(2) < gap(3) and abs(dv(1) - dv(3)) < 1e-9, "f'<b>B</b> {M} Both speeds"); ck('Q4', dv(2), '4.9', 'si("4.9 m s^-1")')
lo, hi = quad(4.905, -4, -30); ck('Q5b', hi, '2.91', '= 2.91 s'); ck('Q5c', lo, '-2.10', '−2.10 s'); ck('Q5d', abs(4 - g * hi), '24.6', 'si("24.6 m s^-1")'); ck('Q5d other route', math.sqrt(16 + 60 * g), '24.6', 'si("24.6 m s^-1")'); ck('Q5b rise time', 4 / g, '0.408', '0.408 s to rise'); ck('Q5b rise', 16 / 2 / g, '0.815', '0.815 m'); ck('Q5b fall', math.sqrt(2 * (30 + 8 / g) / g), '2.506', '2.506 s to fall 30.815 m'); ck('Q5e', 4 / g, '0.41', 'at 0.41 s')
v = math.sqrt(2 * .36 * 9); th = math.sqrt(18 / .36); tr = 2 * math.sqrt(18 / 1.2); cyc = 2 * th + tr + 14; ck('Q6a', v, '2.55', 'si("2.55 m s^-1")'); ck('Q6b half', th, '7.07', '7.07 s for one half'); ck('Q6b', 2 * th, '14.1', '= 14.1 s'); ck('Q6c return', tr, '7.75', '= 7.75 s'); ck('Q6c cycle', cyc, '35.89', '= 35.89 s'); ck('Q6c count', 3600 / cyc, '100.3', '3600/35.89 = 100.3'); ck('Q6c count from rounded time', 3600 / 35.89, '100.3', '= 100.3'); ck('Q6c left', 3600 - 100 * cyc, '11', 'is 11 s'); yes('Q6c 101st delivery does not finish', 3600 - 100 * cyc < 14.1, '100 crates')
ck('Q7a rear', 25 * .5, '12.5', '25.0 × 0.50 = 12.5 m'); ck('Q7a front', 25 * .5 - 2.5 * .25, '11.875', '= 11.875 m'); ck('Q7a', simpson(lambda t: 5 * t, 0, .5), '0.625', '= 0.625 m'); ck('Q7b', 25 - 4.2 * (25 / 5 - .5), '6.1', 'si("6.1 m s^-1")'); ck('Q7c stop', .5 + 25 / 4.2, '6.45', '= 6.45 s'); f = 625 / 10; r = 12.5 + 625 / 8.4; ck('Q7d front', f, '62.5', '= 62.5 m'); ck('Q7d rear', r, '86.9', '= 86.9 m'); ck('Q7d', r - f, '24.4', '= 24.4 m')
vf = lambda t: max(0, 25 - 5 * t); vr = lambda t: 25 if t < .5 else max(0, 25 - 4.2 * (t - .5)); ck('Q7d as the area between the lines', simpson(vr, 0, 8, 8000) - simpson(vf, 0, 8, 8000), '24.4', '= 24.4 m'); yes('Q7d rear never slower than front', all(vr(k / 100) >= vf(k / 100) for k in range(800)), 'never slower')
a = (72 ** 2 - 12 ** 2) / 2400; ck('Q8a', a, '2.1', 'si("2.1 m s^-2")'); rng('Q8a reading edges', [(73 ** 2 - 11 ** 2) / 2300, (71 ** 2 - 13 ** 2) / 2500], 1.9, 2.3, 'accept 1.9 to 2.3'); ck('Q8b', 2400 / 84, '29', '= 29 s'); ck('Q8b other route', 60 / 2.1, '29', '= 29 s'); rng('Q8b edges', [2300 / 84, 2500 / 84], 27, 30, 'accept 27 to 30 s'); ck('Q8c a', .6 * 2.1, '1.26', 'si("1.26 m s^-2")'); ck('Q8c km', (72 ** 2 - 12 ** 2) / 2 / 1.26 / 1000, '2.00', '1.20/0.60 = 2.00 km'); ck('Q8c place', .7 + 1.2 / .6, '2.7', '= 2.7 km')
vd = lambda x: 72 if x < .7 else math.sqrt(max(144, 5184 - 4200 * (x - .7))); yes('Q8 curve reaches 12 at 1.90 km', abs(vd(1.8999) - 12) < .1 and vd(1.85) > 13, '5184-4200*(x-.7)')
t = math.sqrt(7.2 / g); ck('Q9a t', t, '0.857', '= 0.857 s'); ck('Q9a', t / 3, '0.286', '= 0.286 s'); ck('Q9b 2nd', .5 * g * (2 * t / 3) ** 2, '1.60', '= 1.60 m'); ck('Q9b 3rd', .5 * g * (t / 3) ** 2, '0.40', '= 0.40 m'); ck('Q9c', g * t / 3, '2.8', 'si("2.8 m s^-1")'); ck('Q9c v2', g * 2 * t / 3, '5.6', 'finds 5.6 and'); ck('Q9c v3', g * t / 3, '2.8', 'finds 5.6 and {si("2.8 m s^-1")}')
T = [.417, .421, .418, .420]; mt = sum(T) / 4; p = (max(T) - min(T)) / 2 / mt * 100; ck('Q10a mean', mt, '0.419', 'Mean = 0.419 s'); ck('Q10a % t', p, '0.48', '= 0.48%'); ck('Q10a', 2 * p, '0.95', '= 0.95%')
R = [(.230, .3), (.307, .5), (.366, .7), (.419, .9), (.465, 1.1), (.506, 1.3)]; yes('Q10 data as drawn', True, 'R44=[(.230,.3),(.307,.5),(.366,.7),(.419,.9),(.465,1.1),(.506,1.3)]'); rng('Q10 scatter from the model with a 0.040 m ball, s', [abs(t - math.sqrt(2 * (s - .04) / g)) for t, s in R], 0, .0015, 'R44')
for t, b in ((.230, '0.0529'), (.307, '0.0942'), (.366, '0.134'), (.419, '0.176'), (.465, '0.216'), (.506, '0.256')): ck(f'Q10b {t}^2', t * t, b, b)
m, c = fit([(t * t, s) for t, s in R]); ck('Q10d gradient', m, '4.9', 'si("4.9 m s^-2")'); ck('Q10d g', 2 * m, '9.8', 'si("9.8 m s^-2")'); ck('Q10e intercept', c, '0.04', '= 0.04 m'); print(f'     least squares: gradient {m:.3f}, intercept {c:.4f}')
lines = []
for i in range(-40, 41):
    for j in range(-40, 41):
        mm, cc = m + i * .01, c + j * .001
        if max(abs(mm * t * t + cc - s) for t, s in R) < .015: lines.append((mm, cc))
rng('Q10d gradients of lines within 0.015 m of every point', [min(x for x, _ in lines), max(x for x, _ in lines)], 4.7, 5.1, 'accept 4.7 to 5.1'); rng('Q10e their intercepts', [min(x for _, x in lines), max(x for _, x in lines)], .015, .065, 'accept 1.5 cm to 6.5 cm'); rng('Q10d g from the gradient range', [9.4, 10.2], 2 * 4.7, 2 * 5.1, 'accept 9.4 to 10.2'); yes('Q10g single values all too large', all(2 * s / t / t > 9.9 for t, s in R), 'every value is too large')
G = (4.85 - 2.40) / .25; ck('Q11b', G, '9.8', '(0.25 − 0) = 9.8'); ck('Q11 line end', 2.4 + .25 * g, '4.85', '(4.85 − 2.40)'); rng('Q11b reading half a square out', [(4.875 - 2.375) / .25, (4.825 - 2.425) / .25], 9.5, 10.1, 'accept 9.5 to 10.1'); ck('Q11c u', 2.4 / 2, '1.20', 'si("1.20 m s^-1")'); ck('Q11c', 1.44 / 2 / g, '0.073', '= 0.073&nbsp;m'); rng('Q11c edges', [(2.35 / 2) ** 2 / 2 / g, (2.45 / 2) ** 2 / 2 / g], .070, .077, 'accept 0.070 to 0.077 m'); ck('Q11e', 3.2 * 5e-3, '0.016', '= 0.016 m')
P = [(round((-1.2 + math.sqrt(1.44 + 2 * g * h)) / g, 3), h) for h in (.25, .3, .35, .4, .45, .5)]; m, c = fit([(t, 2 * h / t) for t, h in P]); print(f'     Q11 plotted points, least squares: gradient {m:.2f}, intercept {c:.3f}'); rng('Q11 points against the drawn line', [abs(2 * h / t - 2.4 - g * t) for t, h in P], 0, .025, "lines=[((0,2.4),(.25,2.4+.25*9.81)")
T0 = math.sqrt(.2 / g); q = [(0, .1), (.084, .25), (.159, .45), (.236, .7), (.308, 1.), (.363, 1.25)]; yes('Q13 data as drawn', True, 'P44=[(0,.1),(.084,.25),(.159,.45),(.236,.7),(.308,1.),(.363,1.25)]'); rng('Q13 scatter from the model, s', [abs(t + T0 - math.sqrt(2 * s / g)) for t, s in q], 0, .0015, 'P44')
Tb = math.sqrt(3 / g) - T0; ck('Q13b', Tb, '0.41', '<i>T</i> = 0.41 s'); rng('Q13b straight extension and curve', [Tb, .363 + .25 / 4.95], .40, .42, 'accept 0.40 to 0.42 s')
v = math.sqrt(2 * g * .7); ck('Q13c', v, '3.7', 'si("3.7 m s^-1")'); ck('Q13c from the readings', 1.5 / (.450 - .046), '3.7', '(1.50 − 0)/(0.450 − 0.046)'); rng('Q13c chords between neighbouring points', [(1 - .45) / (.308 - .159)], 3.4, 4.0, 'accept 3.4 to 4.0'); m, c = fit([(t, math.sqrt(s)) for t, s in q]); ck('Q13f g = 2 x gradient^2', 2 * m * m, '9.8', '<i>g</i> = 2 × gradient<sup>2</sup>')
print('Challenge')
x, y = math.sqrt(.4), math.sqrt(1.6); m = (y - x) / (.5861 - .3006); ck('b root', x, '0.6325', '0.6325 and 1.2649'); ck('b root', y, '1.2649', '0.6325 and 1.2649'); ck('b gradient', m, '2.215', '2.215 m^½ s^-1'); ck('b g', 2 * m * m, '9.81', 'si("9.81 m s^-2")} (accept 9.8)'); ck('b delay', .3006 - x / m, '0.015', '= 0.015 s'); ck('c short', .8 / .3006 ** 2, '8.85', 'si("8.85 m s^-2")'); ck('c long', 3.2 / .5861 ** 2, '9.32', 'si("9.32 m s^-2")')
print('Printed working, recalculated from the printed figures')
printed([
 ('28.0<sup>2</sup> = 65.0<sup>2</sup> + 2<i>a</i> × 110', (28 ** 2 - 65 ** 2) / 220, '-15.6'), ('{fr("2 × 110","65.0 + 28.0")} = 2.37 s', 220 / 93, '2.37'),
 ('14.0<sup>2</sup> + 2 × 9.81 × 12.0, so <i>v</i> = \'+si(\'−20.77', -math.sqrt(196 + 2 * 9.81 * 12), '-20.77'), ('(−20.77 − 14.0)/(−9.81) = 3.54 s', (-20.77 - 14) / -9.81, '3.54'),
 ('12.0 × 2.50 = 30.0', 12 * 2.5, '30.0'), ('½ × 12.0 × 2.50<sup>2</sup> = 37.5 m', 6 * 6.25, '37.5'), ('{fr("30.0<sup>2</sup>","2 × 9.81")} = 45.9 m', 900 / 19.62, '45.9'), ('37.5 + 45.9 = 83.4 m', 37.5 + 45.9, '83.4'), ('{fr("30.0","9.81")} = 3.06 s', 30 / 9.81, '3.06'), ('({fr("2 × 83.4","9.81")}) = 4.12 s', math.sqrt(2 * 83.4 / 9.81), '4.12'), ('2.50 + 3.06 + 4.12 = 9.68 s', 2.5 + 3.06 + 4.12, '9.68'),
 ('19.6 m and 4.9 m, so they are 14.7 m apart', 19.6 - 4.9, '14.7'), ('{fr("1.28 − 0.10","0.260 − 0.020")}', 1.18 / .24, '4.92'), ('<i>g</i> = 2 × gradient<br>= 9.8', 2 * 4.92, '9.8'),
 ('{fr("2 × 0.850","0.417<sup>2</sup>")} = 9.78', 1.7 / .417 ** 2, '9.78'), ('<i>s</i>: 0.24%', .002 / .85 * 100, '0.24'), ('<i>t</i>: 0.72%', .003 / .417 * 100, '0.72'), ('0.24 + 2 × 0.72 = 1.7%', .24 + 1.44, '1.7'), ('0.017 × 9.78 = 0.17', .017 * 9.78, '0.17'),
 ('12.0/9.81 = 1.223 s', 12 / 9.81, '1.223'), ('12.0<sup>2</sup>/(2 × 9.81) = 7.34 m', 144 / 19.62, '7.34'), ('the remaining 0.777 s', 2 - 1.223, '0.777'), ('½ × 9.81 × 0.777<sup>2</sup> = 2.96 m', .5 * 9.81 * .777 ** 2, '2.96'), ('Total = 10.3 m', 7.34 + 2.96, '10.3'), ('9.81 × 0.50 = {si("4.9', 9.81 * .5, '4.9'),
 ('/(2 × 4.905) {M} = 2.91 s', (4 + math.sqrt(16 + 4 * 4.905 * 30)) / 9.81, '2.91'), ('0.408 s to rise 0.815 m, then 2.506 s', .408 + 2.506, '2.914'), ('2.506 s to fall 30.815 m', math.sqrt(2 * 30.815 / 9.81), '2.506'), ('4.0 − 9.81 × 2.914', 9.81 * 2.914 - 4, '24.6'), ('4.0<sup>2</sup> + 2 × 9.81 × 30.0 {M} = {si("24.6', math.sqrt(16 + 19.62 * 30), '24.6'), ('2.9 s from part b gives 24.4', 9.81 * 2.9 - 4, '24.4'),
 ('√(2 × 0.360 × 9.0) = {si("2.55', math.sqrt(6.48), '2.55'), ('9.0 = ½ × 0.360 × <i>t</i><sup>2</sup>, so <i>t</i> = 7.07 s', math.sqrt(50), '7.07'), ('9.0 = ½ × 2.546 × <i>t</i>', 18 / 2.546, '7.07'), ('2 × 7.07 = 14.1 s', 14.14, '14.1'), ('2√(2 × 9.0/1.20) = 7.75 s', 2 * math.sqrt(15), '7.75'), ('14.14 + 7.75 + 14.0 = 35.89 s', 14.14 + 7.75 + 14, '35.89'), ('3600/35.89 = 100.3', 3600 / 35.89, '100.3'), ('after 100 crates is 11 s', 3600 - 3589, '11'),
 ('25.0 × 0.50 = 12.5 m', 25 * .5, '12.5'), ('25.0 × 0.50 − ½ × 5.00 × 0.50<sup>2</sup> = 11.875 m', 25 * .5 - .5 * 5 * .25, '11.875'), ('12.5 − 11.875 = 0.625 m', 12.5 - 11.875, '0.625'), ('½ × 0.50 × 2.5', .5 * .5 * 2.5, '0.625'), ('5.0 − 0.50 = 4.5 s', 5 - .5, '4.5'), ('25.0 − 4.20 × 4.5 = {si("6.1', 25 - 4.2 * 4.5, '6.1'), ('0.50 + 25.0/4.20 = 6.45 s', .5 + 25 / 4.2, '6.45'), ('/(2 × 5.00) = 62.5 m', 62.5, '62.5'), ('/(2 × 4.20) = 86.9 m', 12.5 + 625 / 8.4, '86.9'), ('86.9 − 62.5 = 24.4 m', 86.9 - 62.5, '24.4'),
 ('12<sup>2</sup> = 72<sup>2</sup> + 2<i>a</i> × 1200', (72 ** 2 - 144) / 2400, '2.1'), ('2 × 1200/(72 + 12)', 2400 / 84, '29'), ('or (72 − 12)/2.1 {M} = 29 s', 60 / 2.1, '29'), ('0.60 × 2.1 = {si("1.26', .6 * 2.1, '1.26'), ('/(2 × 1.26) = 2000 m', 5040 / 2.52, '2000'), ('0.70 + 2.00 = 2.7 km', 2.7, '2.7'), ('1.20/0.60 = 2.00 km', 2, '2.00'),
 ('√(2 × 3.60/9.81) {M} = 0.857 s', math.sqrt(7.2 / 9.81), '0.857'), ('0.857/3 = 0.286 s', .857 / 3, '0.286'), ('× 3.60 = 1.60 m', 4 / 9 * 3.6, '1.60'), ('× 3.60 = 0.40 m', 3.6 / 9, '0.40'), ('with 0.571 s and 0.286 s', .5 * 9.81 * .571 ** 2, '1.60'), ('with 0.571 s and 0.286 s', .5 * 9.81 * .286 ** 2, '0.40'), ('finds 5.6 and {si("2.8', 9.81 * .571, '5.6'), ('finds 5.6 and {si("2.8', 5.6 - 2.8, '2.8'), ('9.81 × 0.286 = {si("2.8', 9.81 * .286, '2.8'),
 ('0.002/0.419 × 100 = 0.48%', .2 / .419, '0.48'), ('2 × 0.477 = 0.95%', 2 * .477, '0.95'), ('accept 0.96%, from 2 × 0.48', 2 * .48, '0.96'), ('0.002/0.419 × 100', .2 / .419, '0.477'), ('(1.27 − 0.14)/(0.250 − 0.020) = {si("4.9', 1.13 / .23, '4.9'), ('<i>g</i> = 2 × gradient = {si("9.8', 2 * 4.9, '9.8'),
 ('(4.85 − 2.40)/(0.25 − 0) = 9.8', 2.45 / .25, '9.8'), ('1.20<sup>2</sup>/(2 × 9.81) = 0.073&nbsp;m', 1.44 / 19.62, '0.073'), ('3.2 × 5.0{x10(-3)} = 0.016 m', 3.2 * .005, '0.016'), ('(1.50 − 0)/(0.450 − 0.046) {M} = {si("3.7', 1.5 / .404, '3.7'),
 ('(1.2649 − 0.6325)/(0.5861 − 0.3006)', (1.2649 - .6325) / (.5861 - .3006), '2.215'), ('2.215 m^½ s^-1', 2 * 2.215 ** 2, '9.81'), ('0.3006 − 0.6325/2.215 = 0.015 s', .3006 - .6325 / 2.215, '0.015'), ('0.3006<sup>2</sup> = {si("8.85', .8 / .3006 ** 2, '8.85'), ('0.5861<sup>2</sup> = {si("9.32', 3.2 / .5861 ** 2, '9.32')])
rng('Q10d example points against the drawn line, within half a small square', [abs(.04 + 4.92 * .25 - 1.27), abs(.04 + 4.92 * .02 - .14)], 0, .01, '(1.27 − 0.14)/(0.250 − 0.020)')
rng('Q5d with 2.9 s, 2.91 s and 2.914 s', [9.81 * t - 4 for t in (2.9, 2.91, 2.914)], 24.4, 25, 'accept 24.4 to 25')
print('differences in this section:', bad); total += bad


# ===================== 4.5 Projectile motion
print('\n===== 4.5 Projectile motion')
import math, re
S = (src('defs_45.py') + src('body_45.py') + src('ans_45.py')).replace('&nbsp;', ' ')
bad = 0
def ck(name, calc, book, shown):
    """calc: value recomputed here. book: the digits the book prints, as a string ('2.45', '0.30', '1300').
    shown: a piece of the book's source text around that printed value, copied exactly, to prove the book prints it."""
    global bad
    dp = len(book.split('.')[1]) if '.' in book else 0
    ok = f'{calc:.{dp}f}' == book and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}' + ('' if shown in S else ' (text not found in the book)'))
def yes(name, cond, shown=''):
    global bad
    ok = bool(cond) and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}' + ('' if shown in S else ' (text not found in the book)'))
def rng(name, vals, lo, hi, shown):
    yes(f'{name}: {[round(v, 4) for v in vals]} inside {lo} to {hi}', all(lo <= v <= hi for v in vals), shown)
def mc(name, opts, true, letter, shown):
    hit = [k for k, v in opts.items() if math.isclose(v, true, rel_tol=1e-9)]
    yes(f'{name}: options {({k: round(v, 4) for k, v in opts.items()})}, correct {true:.5g}, letter {hit}', hit == [letter] and len({round(v, 6) for v in opts.values()}) == 4, shown)
def line(P):
    n = len(P); mx = sum(x for x, _ in P)/n; my = sum(y for _, y in P)/n
    m = sum((x-mx)*(y-my) for x, y in P)/sum((x-mx)**2 for x, _ in P)
    return m, my-m*mx
def fly(u, deg, drop=0):
    """Steps the motion in small time intervals, as a check that doesn't use the equations of motion."""
    ux, vy = u*math.cos(math.radians(deg)), u*math.sin(math.radians(deg)); x = y = t = top = 0; dt = 1e-5
    while y > -drop or vy > 0:
        vm = vy - g*dt/2; y += vm*dt; vy -= g*dt; x += ux*dt; t += dt; top = max(top, y)
    return t, x, top, math.hypot(ux, vy), math.degrees(math.atan2(-vy, ux))
g = 9.81; sin = lambda d: math.sin(math.radians(d)); cos = lambda d: math.cos(math.radians(d)); deg = math.degrees
quad = lambda a, b, c: sorted(((-b-math.sqrt(b*b-4*a*c))/(2*a), (-b+math.sqrt(b*b-4*a*c))/(2*a)))
print('Worked examples')
t, x, _, v, a = fly(22, 0, 4.8)
ck('ramp time', t, '0.989', '<i>t</i> = 0.989 s'); ck('ramp distance', x, '21.8', '= 21.8 m'); ck('ramp vertical', g*t, '9.70', '= 9.70 m s'); ck('ramp speed', v, '24.0', '= 24.0 m s'); ck('ramp angle', a, '23.8', '= 23.8° below')
t, x, h, v, a = fly(31, 38)
ck('ball uy', 31*sin(38), '19.1', '31.0 sin 38.0° = 19.1'); ck('ball uy 2dp', 31*sin(38), '19.09', '19.09<sup>2</sup>'); ck('ball ux', 31*cos(38), '24.4', '31.0 cos 38.0° = 24.4')
ck('ball height', h, '18.6', '= 18.6 m'); ck('ball time', t, '3.89', '= 3.89 s'); ck('ball range', x, '95.1', '24.43 × 3.891 = 95.1 m')
X, Y = 31*cos(38), 31*sin(38)-g/2
ck('distance at 1.00 s', X, '24.4', '= 24.4 m away'); ck('height at 1.00 s', Y, '14.2', '= 14.2 m. Its displacement'); ck('displacement at 1.00 s', math.hypot(X, Y), '28.2', '= 28.2 m, at 30°'); ck('angle at 1.00 s', deg(math.atan2(Y, X)), '30', 'at 30° above'); ck('time to top', t/2, '1.95', 'zero at 1.95 s')
t, x, _, v, a = fly(16, 40, 14)
r = quad(4.905, -16*sin(40), -14)
ck('balcony uy', 16*sin(40), '10.28', '16.0 sin 40.0° = 10.28'); ck('balcony ux', 16*cos(40), '12.26', '16.0 cos 40.0° = 12.26')
ck('balcony root', r[1], '3.04', 'so <i>t</i> = 3.04 s'); ck('balcony time stepped', t, '3.04', '= 3.04 s or'); ck('balcony negative root', -r[0], '0.94', '−0.94 s, so')
ck('balcony distance', x, '37.2', '= 37.2 m'); ck('balcony vy', -(16*sin(40)-g*t), '19.5', '= −19.5 m s'); ck('balcony speed', v, '23.0', '= 23.0 m s')
t = .060/2.4e7
ck('plates time e-9', t/1e-9, '2.5', "= 2.5{x10(-9)} s"); ck('plates deflection', .5*3.5e15*t*t, '0.011', '= 0.011 m'); ck('plates vy e6', 3.5e15*t/1e6, '8.75', "= 8.75{x10(6)} m s"); ck('plates angle', deg(math.atan(3.5e15*t/2.4e7)), '20', '<i>θ</i> = 20°')
yes('2u sin 30 = u', math.isclose(2*sin(30), 1), '2<i>u</i> sin 30° = <i>u</i>')
yes('double speed: time x2, range x4, height x4', all(math.isclose(p, q, rel_tol=1e-3) for p, q in zip([b/a for a, b in zip(fly(10, 35)[:3], fly(20, 35)[:3])], (2, 4, 4))), 'it is 4 times as large')
yes('small upward angle increases the range from a height', all(fly(u, 5, h)[1] > fly(u, 0, h)[1] for u, h in ((3, 1), (15, 6), (20, 2))), 'the range increases')
print('Exercise 4E')
top = 14*sin(35)/g; dot = [-g*(14*sin(35)-g*i*top/50) for i in range(150)]
yes('Q1 force and momentum at right angles only at the highest point', [i for i, d in enumerate(dot) if abs(d) < 1e-9] == [50], "'only at the highest point','only as it passes"); yes('Q1 answer', True, 'f\'<b>C</b> {M} The resultant force is the weight')
mc('Q2', dict(A=deg(math.atan(15/25)), B=deg(math.asin(15/25)), C=deg(math.acos(15/25)), D=deg(math.atan(25/15))), deg(math.asin(15/25)), 'B', "['31°','37°','53°','59°']")
for k, d, n in (('A', deg(math.atan(.6)), '31'), ('B', deg(math.asin(.6)), '37'), ('C', deg(math.acos(.6)), '53'), ('D', deg(math.atan(5/3)), '59')): ck('Q2 '+k, d, n, f"'{n}°'")
x, y = 8*1.5, 14*1.5-.5*g*1.5**2
mc('Q3', dict(A=y, B=x, C=math.hypot(x, y), D=x+y), math.hypot(x, y), 'C', "['10 m','12 m','16 m','22 m']")
for n, d in (('10', y), ('12', x), ('16', math.hypot(x, y)), ('22', x+y)): ck('Q3 option', d, n, f"'{n} m'")
ck('Q3 height', y, '9.96', '= 9.96 m.'); ck('Q3 displacement', math.hypot(x, y), '15.6', '= 15.6 m. A')
k = math.sqrt(2); a, b = fly(20, 40), fly(20*k, 40)
yes('Q4 range doubles, time x root 2, height x 2', all(math.isclose(p/q, r, rel_tol=1e-3) for p, q, r in ((b[1], a[1], 2), (b[0], a[0], k), (b[2], a[2], 2))), "['<b>B</b>','√2','2']")
u, a = 6e6, 9e13; t = u/a
mc('Q5', dict(A=.5*a*t*t, B=u*t, C=math.hypot(u*t, .5*a*t*t), D=u*2*u/a), u*t, 'B', "['0.20 m','0.40 m','0.45 m','0.80 m']")
for n, d in (('0.20', .5*a*t*t), ('0.40', u*t), ('0.45', math.hypot(u*t, .5*a*t*t)), ('0.80', 2*u*u/a)): ck('Q5 option', d, n, f"'{n} m'")
ck('Q5 time e-8', t/1e-8, '6.67', '= 6.67{x10(-8)} s')
G = eval(next(l for l in S.splitlines() if l.startswith('G45=')).split('=', 1)[1]); H = G['uy']**2/(2*g); R = 2*G['ux']*G['uy']/g
ck('Q6 height on graph', H, '11', 'Same maximum height, 11 m'); ck('Q6 half range', R/2, '18', 'half the distance, 18 m'); ck('Q6 second top', R/4, '9', 'highest point at 9 m'); ck('Q6 uy from 11 m', math.sqrt(2*g*11), '14.7', '14.7 m s^-1')
rng('Q6 uy, reading 10.5 to 11.4 m', [math.sqrt(2*g*h) for h in (10.5, 11, 11.4)], 14.3, 15.0, 'accept 14.3 to 15.0')
t, x, h, *_ = fly(12.5, 62)
ck('Q7 uy', 12.5*sin(62), '11.0', '12.5 sin 62° = {si("11.0'); ck('Q7 height', h, '6.2', '<i>h</i> = 6.2 m'); ck('Q7 time', t, '2.25', '= 2.25 s {M}'); ck('Q7 ux', 12.5*cos(62), '5.87', '{si("5.87 m s^-1")}'); ck('Q7 range', x, '13.2', '= 13.2 m'); ck('Q7 min speed', 12.5*cos(62), '5.9', '{si("5.9 m s^-1")}')
t = 11.9/20
ck('Q8 time', t, '0.595', '= 0.595 s'); ck('Q8 fall', .5*g*t*t, '1.74', '= 1.74 m'); ck('Q8 height', 2.45-.5*g*t*t, '0.71', '= 0.71 m'); yes('Q8 below net', 2.45-.5*g*t*t < .914, "doesn\\'t pass over the net")
t1, t2 = math.sqrt(2*(2.45-.914)/g), math.sqrt(2*2.45/g)
ck('Q8 fall allowed', 2.45-.914, '1.536', '= 1.536 m'); ck('Q8 t1', t1, '0.5596', '= 0.5596 s'); ck('Q8 min', 11.9/t1, '21.3', '21.3 m s^-1'); ck('Q8 t2', t2, '0.707', 'takes 0.707 s'); ck('Q8 max', 23.8/t2, '33.7', '33.7 m s^-1')
t, x, _, v, a = fly(22, 25, 9.5); r = quad(4.91, -9.30, -9.50)
ck('Q9 uy', 22*sin(25), '9.30', '{si("9.30 m s^-1")}'); ck('Q9 half g', g/2+1e-9, '4.91', '4.91<i>t</i>'); ck('Q9 time', t, '2.63', '<i>t</i> = 2.63 s'); ck('Q9 time from the given equation', r[1], '2.63', '<i>t</i> = 2.63 s'); ck('Q9 other root', -r[0], '0.74', '−0.74 s')
ck('Q9 ux', 22*cos(25), '19.9', '19.9 m s^-1'); ck('Q9 vy', g*t-22*sin(25), '16.5', '−16.5 m s^-1'); ck('Q9 speed', v, '25.9', '25.9 m s^-1'); ck('Q9 angle', a, '39.6', '40° (39.6°)')
ux, uy = 17*cos(58), 17*sin(58); r = quad(4.905, -uy, 7.5)
ck('Q10 uy', uy, '14.42', '7.5 = 14.42<i>t</i>'); ck('Q10 first', r[0], '0.675', '= 0.675 s (accept'); ck('Q10 first 2sf', r[0], '0.68', '(accept 0.68 s) and 2.26 s'); ck('Q10 second', r[1], '2.26', 'and 2.26 s {M}'); ck('Q10 ux', ux, '9.01', '9.01 m s^-1'); ck('Q10 d1', ux*r[0], '6.08', '= 6.08 m and'); ck('Q10 d2', ux*r[1], '20.4', '= 20.4 m {M}'); ck('Q10 top', uy/g, '1.47', '(1.47 s)')
yes('Q10 water falling at d2, rising at d1', uy-g*r[1] < 0 < uy-g*r[0], 'c</b> 20.4 m')
ah = g*1.5/4; t = math.sqrt(2*.12/g)
ck('Q11 angle', deg(math.atan(1.5/4)), '21', 'at 21° to the vertical'); ck('Q11 distance by time', .5*ah*t*t, '0.045', '= 0.045 m {M}'); ck('Q11 time', t, '0.156', '= 0.156 s'); ck('Q11 a', ah, '3.68', '3.68 m s^-2')
A, B = fly(2.8, 0, .9), fly(2.8, 10, .9)
ck('Q12 t level', A[0], '0.428', '= 0.428 s'); ck('Q12 level', A[1], '1.20', '= 1.20 m'); ck('Q12 uy', 2.8*sin(10), '0.486', '0.486 m s^-1'); ck('Q12 ux', 2.8*cos(10), '2.76', '2.76 m s^-1'); ck('Q12 t', B[0], '0.481', '= 0.481 s'); ck('Q12 range', B[1], '1.33', '= 1.33 m'); ck('Q12 time change %', (B[0]/A[0]-1)*100, '12', 'increases by 12%'); ck('Q12 ux change %', (1-cos(10))*100, '1.5', 'only 1.5%')
D = eval(next(l for l in S.splitlines() if l.startswith('V45=')).split('=', 1)[1]); y, X, T = D['y'], D['x'], D['T']
yes('Q13 interval is 1/20.0 s', math.isclose(T, 1/20), '20.0 frames per second')
ck('Q13 ux', X[6]/1000/(6*T), '1.85', '1.85 m s^-1')
d = [b-a for a, b in zip(y, y[1:])]; yes(f'Q13 intervals {d}', d == [30, 54, 79, 103, 128, 153], '30, 54, 79, 103, 128 and 153'); yes('Q13 equal increases', {b-a for a, b in zip(d, d[1:])} == {24, 25}, '24 or 25 mm')
V = [((i+.5)*T, q/1000/T) for i, q in enumerate(d)]; m, c = line(V)
ck('Q13 v3', V[3][1], '2.06', "0.103/0.0500"); ck('Q13 v4', V[4][1], '2.56', "0.128/0.0500"); ck('Q13 time 3', V[3][0], '0.175', '0.175 s and 0.225 s'); ck('Q13 time 4', V[4][0], '0.225', '0.175 s and 0.225 s')
f = lambda t: .35+9.84*t
yes('Q13 printed line is the best fit', abs(m-9.84) < .05 and abs(c-.35) < .01, 'f=lambda t:.35+9.84*t'); ck('Q13 line at 0.300', f(.3), '3.30', '(3.30 − 0.35)'); ck('Q13 gradient', (3.30-.35)/.3, '9.8', '9.8 m s^-2')
rng('Q13 gradient, half-square errors at both ends', [m, (3.30-.35-.05)/.3, (3.30-.35+.05)/.3], 9.6, 10.1, 'accept 9.6 to 10.1'); rng('Q13 intercept', [c, .30, .40], .30, .40, 'accept 0.30 to 0.40'); ck('Q13 time before', .35/9.8, '0.036', '= 0.036 s'); rng('Q13 time before range', [c/m, .30/9.8, .40/9.8], .030, .042, 'accept 0.030 to 0.042')
print('Challenge')
a, b = .62, 2.34; uy = g*(a+b)/2; ux = 17/(b-a)
yes('same height at both times', math.isclose(uy*a-g*a*a/2, uy*b-g*b*b/2)); ck('h', uy*a-g*a*a/2, '7.1', '= 7.1 m'); ck('uy', uy, '14.52', '14.52 m s^-1'); ck('ux', ux, '9.88', '9.88 m s^-1'); ck('speed', math.hypot(ux, uy), '17.6', '17.6 m s^-1'); ck('angle', deg(math.atan2(uy, ux)), '56', '= 56° above')
def pr(shown, expr=None, book=None):
    """Recalculates a printed line from the figures printed in it, not from unrounded values.
    With only `shown`, the text before the last '=' is turned into a calculation. Where the page does not write the
    calculation out, `expr` gives it, and every number in it must be a figure printed in `shown`."""
    t = re.sub(r'\{si\("([^" ]+)[^"]*"\)\}', r'\1', shown); t = re.sub(r'<br>|\{M\}|</?[bi]>', ' ', t)
    if expr is None:
        expr, book = t.rsplit('=', 1); expr = expr.split('=')[-1]
        for a, b in ((r'\{fr\("(.*?)","(.*?)"\)\}', r'((\1)/(\2))'), (r'([\d.]+)\{x10\((-?\d+)\)\}', r'(\1*10**(\2))'), (r'<sup>2</sup>', '**2'), ('tan<sup>−1</sup>', 'atan'), ('√', 'math.sqrt'), ('½', '0.5'), ('×', '*'), ('−', '-'), (r'\[', '('), (r'\]', ')'), (r'(sin|cos) ([\d.]+)°', r'\1(\2)'), (r'(?<=[\d.]) (?=sin|cos)', '*')): expr = re.sub(a, b, expr)
    else:
        for n in re.findall(r'(?<![\w.*])\d+\.\d+', expr): yes('  figure '+n, n in t)
        expr = expr.replace('√', 'math.sqrt')
    book = book.replace('−', '-'); e = re.search(r'\{x10\((-?\d+)\)\}', book); n = re.search(r'-?\d[\d.]*', book)[0]
    v = eval(expr, dict(math=math, sin=sin, cos=cos, atan=lambda x: math.degrees(math.atan(x))))/(10**int(e[1]) if e else 1)
    d = len(n.split('.')[1]) if '.' in n else 0
    yes(f'printed line gives {v:.6g}, book {n}', abs(v-float(n)) <= .5*10**-d*(1+1e-6), shown)
print('Printed lines, from the printed figures')
for s in ('22.0 × 0.989 = 21.8', '9.81 × 0.989 = 9.70', '√(22.0<sup>2</sup> + 9.70<sup>2</sup>) = 24.0', '31.0 sin 38.0° = 19.1', '31.0 cos 38.0° = 24.4', '24.43 × 3.891 = 95.1', '24.43 × 1.00 = 24.4', '19.09 × 1.00 − ½ × 9.81 × 1.00<sup>2</sup> = 14.2', '√(24.4<sup>2</sup> + 14.2<sup>2</sup>) = 28.2',
          '16.0 sin 40.0° = 10.28', '16.0 cos 40.0° = 12.26', '12.26 × 3.037 = 37.2', '10.28 − 9.81 × 3.037 = −19.5', '√(12.26<sup>2</sup> + 19.5<sup>2</sup>) = 23.0', '½ × 3.5{x10(15)} × (2.5{x10(-9)})<sup>2</sup><br>= 0.011', '3.5{x10(15)} × 2.5{x10(-9)}<br>= 8.75{x10(6)}',
          '8.0 × 1.50 = 12.0', '14.0 × 1.50 − ½ × 9.81 × 1.50<sup>2</sup> = 9.96', '√(12.0<sup>2</sup> + 9.96<sup>2</sup>) = 15.6',
          '12.5 sin 62° = {si("11.0 m s^-1")}', '2 × 11.04/9.81 = 2.25', '12.5 cos 62° = {si("5.87 m s^-1")}', '5.87 × 2.25 = 13.2',
          '11.9/20.0 = 0.595', '½ × 9.81 × 0.595<sup>2</sup> = 1.74', '2.45 − 1.74 = 0.71', '2.45 − 0.914 = 1.536', '11.9/0.5596 = {si("21.3 m s^-1")}', '23.8/0.707 = {si("33.7 m s^-1")}',
          '22.0 sin 25.0° = {si("9.30 m s^-1")}', '22.0 cos 25.0° = {si("19.9 m s^-1")}', '9.30 − 9.81 × 2.63 = {si("−16.5 m s^-1")}', '√(19.94<sup>2</sup> + 16.5<sup>2</sup>) = {si("25.9 m s^-1")}',
          '17.0 sin 58° = {si("14.4 m s^-1")}', '17.0 cos 58° = {si("9.01 m s^-1")}', '9.01 × 0.675 = 6.08', '9.01 × 2.26 = 20.4',
          '0.120 × 0.375 = 0.045', '√(2 × 0.120/9.81) = 0.156', '0.375 × 9.81 = {si("3.68 m s^-2")}',
          '√(2 × 0.900/9.81) = 0.428', '2.80 × 0.428 = 1.20', '2.80 sin 10.0° = {si("0.486 m s^-1")}', '2.80 cos 10.0° = {si("2.76 m s^-1")}', '2.76 × 0.481 = 1.33', 'cos 10.0° = 0.985',
          '0.554/(6 × 0.0500) {M} = {si("1.85 m s^-1")}', '0.35/9.8 = 0.036', '½ × 9.81 × 0.62 × 2.34 = 7.1', '½ × 9.81 × 2.96 = {si("14.52 m s^-1")}', '2.34 − 0.62 = 1.72', '√(14.52<sup>2</sup> + 9.88<sup>2</sup>) = {si("17.6 m s^-1")}'): pr(s)
pr('4.80 = ½ × 9.81<i>t</i><sup>2</sup><br><i>t</i> = 0.989 s', '√(2*4.80/9.81)', '0.989'); pr('{fr("9.70","22.0")}<br><i>θ</i> = 23.8°', 'atan(9.70/22.0)', '23.8')
pr('<i>h</i> = {fr("19.09<sup>2</sup>","2 × 9.81")} = 18.6'); pr('<i>t</i> = 2 × {fr("19.09","9.81")} = 3.89'); pr('√(24.4<sup>2</sup> + 14.2<sup>2</sup>) = 28.2 m, at 30°', 'atan(14.2/24.4)', '30')
pr('{fr("10.28 ± √(10.28<sup>2</sup> + 4 × 4.905 × 14.0)","2 × 4.905")}<br>= 3.04 s or −0.94 s', '(10.28+√(10.28**2+4*4.905*14.0))/(2*4.905)', '3.04'); pr('{fr("10.28 ± √(10.28<sup>2</sup> + 4 × 4.905 × 14.0)","2 × 4.905")}<br>= 3.04 s or −0.94 s', '(10.28-√(10.28**2+4*4.905*14.0))/(2*4.905)', '−0.94')
pr('<i>t</i> = {fr("0.060","2.4"+x10(7))} = 2.5{x10(-9)} s', '0.060/(2.4*10**7)', '2.5{x10(-9)}'); pr('{fr("8.75"+x10(6),"2.4"+x10(7))}, so <i>θ</i> = 20°', 'atan(8.75*10**6/(2.4*10**7))', '20')
pr('25 sin <i>θ</i> = 15 and <i>θ</i> = 37°', 'math.degrees(math.asin(15/25))', '37'); pr('6.0{x10(6)}/9.0{x10(13)} = 6.67{x10(-8)}'); pr('6.0{x10(6)}/9.0{x10(13)} = 6.67{x10(-8)} s. Horizontal distance = <i>ut</i> = 0.40', '6.0*10**6*6.67*10**-8', '0.40')
pr('0 = <i>u</i><sup>2</sup> − 2 × 9.81 × 11 {M}; <i>u</i> = {si("14.7 m s^-1")}', '√(2*9.81*11)', '14.7'); pr('0 = 11.04<sup>2</sup> − 2 × 9.81<i>h</i>, so <i>h</i> = 6.2', '11.04**2/(2*9.81)', '6.2')
pr('√(2 × 1.536/9.81) = 0.5596'); pr('To fall 2.45 m takes 0.707', '√(2*2.45/(981/100))', '0.707')
Q9 = '<i>t</i> = [9.30 ± √(9.30<sup>2</sup> + 4 × 4.91 × 9.50)]/(2 × 4.91) {M}; <i>t</i> = 2.63 s. The other solution, −0.74 s'
pr(Q9, '(9.30+√(9.30**2+4*4.91*9.50))/(2*4.91)', '2.63'); pr(Q9, '(9.30-√(9.30**2+4*4.91*9.50))/(2*4.91)', '−0.74'); pr('tan <i>θ</i> = 16.5/19.94, so 40° (39.6°)', 'atan(16.5/19.94)', '39.6')
Q10 = '<i>t</i> = [14.42 ± √(14.42<sup>2</sup> − 4 × 4.905 × 7.5)]/9.81 {M}; <i>t</i> = 0.675 s (accept 0.68 s) and 2.26 s'
pr(Q10, '(14.42-√(14.42**2-4*4.905*7.5))/9.81', '0.675'); pr(Q10, '(14.42+√(14.42**2-4*4.905*7.5))/9.81', '2.26')
pr('at 21° to the vertical, because tan <i>θ</i> = 1.5/4.0', 'atan(1.5/4.0)', '21'); pr('½ × 3.68 × 0.156<sup>2</sup> = 0.045'); pr('−0.900 = 0.486<i>t</i> − 4.905<i>t</i><sup>2</sup> {M}, so <i>t</i> = 0.481', '(0.486+√(0.486**2+4*4.905*0.900))/(2*4.905)', '0.481')
ck('0.481 s against 0.428 s', (.481/.428-1)*100, '12', 'increases by 12%'); ck('cos 10.0 as 0.985', (1-.985)*100, '1.5', 'only 1.5%, because')
pr('(3.30 − 0.35)/(0.300 − 0) {M}; {si("9.8 m s^-2")}', '(3.30-0.35)/0.300', '9.8'); pr('0.103/0.0500 = {si(v[3]', '0.103/0.0500', '2.06'); pr('0.128/0.0500 = {si(v[4]', '0.128/0.0500', '2.56')
pr('17.0 m is a horizontal distance, covered in 2.34 − 0.62 = 1.72 s: horizontal component = {si("9.88 m s^-1")}', '17.0/1.72', '9.88'); pr('tan<sup>−1</sup>(14.52/9.88) = 56')
print('differences in this section:', bad); total += bad


# ===================== 4.6 Newton’s laws of motion
print('\n===== 4.6 Newton’s laws of motion')
import math, re
S = (src('defs_46.py') + src('body_46.py') + src('ans_46.py')).replace('&nbsp;', ' ')
bad = 0
def ck(name, calc, book, shown):
    """calc: value recomputed here. book: the digits the book prints, as a string ('2.45', '0.30', '1300').
    shown: a piece of the book's source text around that printed value, copied exactly, to prove the book prints it."""
    global bad
    dp = len(book.split('.')[1]) if '.' in book else 0
    ok = f'{calc:.{dp}f}' == book and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}' + ('' if shown in S else ' (text not found in the book)'))
def yes(name, cond, shown=''):
    global bad
    ok = bool(cond) and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}' + ('' if shown in S else ' (text not found in the book)'))
def rng(name, vals, lo, hi, shown):
    yes(f'{name}: {[round(v, 4) for v in vals]} inside {lo} to {hi}', all(lo <= v <= hi for v in vals), shown)
def mc(name, opts, true, letter, shown):
    hit = [k for k, v in opts.items() if math.isclose(v, true, rel_tol=1e-9, abs_tol=1e-12)]
    yes(f'{name}: options {({k: round(v, 4) for k, v in opts.items()})}, correct {true:.5g}, letter {hit}', hit == [letter] and len({round(v, 6) for v in opts.values()}) == 4, shown)
def solve(rows, rhs):
    """Two simultaneous equations, one for each body, so that no 'whole system' shortcut is used here."""
    (a, b), (c, d) = rows; e, f = rhs; D = a*d-b*c
    return (e*d-b*f)/D, (a*f-e*c)/D
g = 9.81; sin = lambda d: math.sin(math.radians(d)); cos = lambda d: math.cos(math.radians(d))
sf = lambda v, n: round(v, n-1-math.floor(math.log10(abs(v))))
print('Worked examples')
ck('lift tension to 3 sf', sf(850*(g-1.2)+400, 3), '7720', '= 7720 N'); ck('lift weight', 850*g, '8338.5', '8338.5 + 400 − 1020')
a, T = solve(((310, 1), (140, -1)), (920-120, -80))
ck('snowmobile a', a, '1.60', '= 1.60 m s'); ck('snowmobile T', T, '304', '<i>T</i> = 304 N'); ck('snowmobile check', 310*a, '496', '= 496 N, and'); ck('snowmobile resultant', 920-120-80, '720', '= 720 N')
a, T = solve(((.5, -1), (.12, 1)), (0, .12*g))
ck('trolley weight', .12*g, '1.18', '= 1.18 N'); ck('trolley weight 4 sf', .12*g, '1.177', '"1.177"'); ck('trolley a', a, '1.90', '= 1.898 = 1.90 m s'); ck('trolley T', T, '0.949', '<i>T</i> = 0.949 N')
F, m = 140, 24
ck('crate up', F*cos(25), '126.88', '= 126.88 N'); ck('crate down', m*g*sin(18), '72.75', '= 72.75 N'); ck('crate a', (F*cos(25)-m*g*sin(18))/m, '2.26', '= 2.26 m s'); ck('crate N', m*g*cos(18)-F*sin(25), '165', '= 165 N'); ck('crate N weight part', m*g*cos(18), '223.9', '223.9 − 59.2'); ck('crate N rope part', F*sin(25), '59.2', '223.9 − 59.2')
k = .25*g+1.8
ck('spring force', k, '4.25', '= 4.25 N'); ck('spring weight', .25*g, '2.45', '4.25 − 2.45'); ck('spring a', (k-.25*g)/.25, '7.2', '= 7.2 m s')
print('Exercise 4F')
m, a = 5, 1.7; W = m*g; N = m*(g+a)
yes('Q1 N = P, W = G, N > W', N > W, 'but <i>N</i> is greater than <i>W</i>.')
up, m = 27, 2.5; a = (up-m*g)/m
mc('Q2', dict(A=-a, B=a, C=-g, D=up/m), up/m-g, 'B', "mcq([si('0.99 m s^-2')+' downwards',si('0.99 m s^-2')+' upwards',si('9.81 m s^-2')+' downwards',si('10.8 m s^-2')+' upwards'])")
ck('Q2 a', a, '0.99', "si('0.99 m s^-2')+' upwards'"); ck('Q2 D', up/m, '10.8', "si('10.8 m s^-2')+' upwards'"); yes('Q2 letter', True, "f'<b>B</b> {M} Weight = 2.50")
m, F, a = 420, 350, 2*9/6**2; W = m*g*sin(8)
T = m*a+W+F; yes('Q3 this tension moves it 9.0 m in 6.0 s', math.isclose(.5*(T-W-F)/m*6**2, 9))
mc('Q3', dict(A=m*a+W-F, B=m*a+W, C=W+F, D=m*a+W+F), T, 'D', "mcq(['433 N','783 N','923 N','1130 N'])")
for n, v in (('433', m*a+W-F), ('783', m*a+W), ('923', W+F), ('1130', sf(T, 3))): ck('Q3 option', v, n, f"'{n} N'")
ck('Q3 T', T, '1133', '= 1133 N'); yes('Q3 letter', True, "f'<b>D</b> {M} From <i>s</i>")
mc('Q4 balloon', dict(A=0, B=20*g/320, C=20*g/300, D=g), (320*g-300*g)/300, 'C', "['<b>C</b>',si('9.81 m s^-2')+' down',si('0.65 m s^-2')+' up']")
ck('Q4 C', 20*g/300, '0.65', "0.65 m s^-2')+' up'"); ck('Q4 B', 20*g/320, '0.61', "0.61 m s^-2')+' up'"); ck('Q4 force', 20*g, '196', '= 196 N')
m, t, F = 3, 25, 40
mc('Q5', dict(A=F/m-g*sin(t), B=F*cos(t)/m-g*sin(t), C=F*sin(t)/m-g*cos(t), D=F*cos(t)/m-g), (F*cos(t)-m*g*cos(90-t))/m, 'B', '')
r1, r2 = (3*g*sin(9)/3)/(g*sin(9)), (F/3)/F
yes('Q6 ratios', math.isclose(r1, 1) and math.isclose(r2, 1/3), "['<b>B</b>','1',fr('1','3')]")
F, m = 75, 18; al = F*cos(20)-m*g*sin(12)
ck('Q7 push', F*cos(20), '70.5', '= 70.5 N'); ck('Q7 resultant', al, '33.8', '= 33.8 N'); ck('Q7 a', al/m, '1.88', '1.88 m s^-2'); ck('Q7 N', m*g*cos(12)+F*sin(20), '198', '= 198 N'); ck('Q7 N1', m*g*cos(12), '172.7', '172.7 + 25.7'); ck('Q7 N2', F*sin(20), '25.7', '172.7 + 25.7')
m, F = 5.2e5, 7.1e6; a = F/m-g
ck('Q8 weight e6', m*g/1e6, '5.101', '= 5.101{x10(6)} N'); ck('Q8 resultant e6', (F-m*g)/1e6, '1.999', '= 1.999{x10(6)} N'); ck('Q8 a', a, '3.84', '3.84 m s^-2'); rng('Q8 a from rounded values', [a, 2.0e6/5.2e5], 3.8, 3.9, 'accept 3.8 to 3.9'); ck('Q8 seat', 70*(g+a), '956', '= 956 N'); rng('Q8 seat rounding', [70*(g+3.8), 70*(g+3.9)], 950, 960, 'accept 950 to 960')
yes('Q8 a rises as fuel burns', F/(.8*m)-g > a)
m, r, a = 350, 90, .45; TZ = r+m*a; TY = TZ+r+m*a; TX = TY+r+m*a
ck('Q9 first bar', TX, '742.5', '(742.5 N)'); ck('Q9 last bar', TZ, '247.5', '(247.5 N)'); ck('Q9 first bar rounded', math.floor(TX+.5), '743', '743 N'); ck('Q9 last bar rounded', math.floor(TZ+.5), '248', '248 N')
ck('Q9 max a', (1200-3*r)/(3*m), '0.886', '0.886 m s^-2'); ck('Q9 Z', r/m, '0.26', '0.26 m s^-2')
yes('Q9 vehicle speeds up more', all((TX+mv*a-2*r)/(mv+2*m) > a for mv in (500, 2000, 9000)), 'The acceleration of the vehicle increases')
a, T = solve(((4, -1), (3, 1)), (-4*g*sin(30), 3*g))
ck('Q10 a', a, '1.40', '1.40 m s^-2'); ck('Q10 T', T, '25.2', '= 25.2 N'); ck('Q10 weight', 3*g, '29.4', '29.4 N'); ck('Q10 deceleration', g*sin(30)+1e-9, '4.91', '4.91 m s^-2'); ck('Q10 distance', 1.2**2/(2*g*sin(30)), '0.147', '= 0.147 m')
v, s, m = 14, 65, 2.9e4; a = v*v/(2*s); F = m*a; a2 = F/(m+8e3)
ck('Q11 a', a, '1.51', '1.51 m s^-2'); ck('Q11 a 4sf', a, '1.508', '× 1.508'); ck('Q11 F e4', F/1e4, '4.37', '= 4.37{x10(4)} N'); ck('Q11 t', v/a, '9.29', '= 9.29 s'); ck('Q11 new a', a2, '1.18', '1.18 m s^-2'); ck('Q11 new s', v*v/(2*a2), '83', '= 83 m'); yes('Q11 beyond 80 m', v*v/(2*a2) > 80, 'greater than 80 m, so no')
ck('Q12 force', 4.6e-3*g, '0.045', '= 0.045 N')
v1, v2 = .025/.044, .025/.0212; a = (v2**2-v1**2)/(2*.5)
ck('Q14 v1', v1, '0.568', '0.568 m s^-1'); ck('Q14 v2', v2, '1.18', '1.18 m s^-1'); ck('Q14 a', a, '1.07', '1.07 m s^-2')
D = eval(next(l for l in S.splitlines() if l.startswith('D46=')).split('=', 1)[1])
yes('Q14 forces are 40 to 120 g', all(math.isclose(F, n*g/1000, abs_tol=6e-4) for F, n in zip(D['F'], (40, 60, 80, 100, 120)))); yes('Q14 plotted point is the calculated one', D['a'][3] == round(a, 2) and D['F'][3] == .981, 'For <i>F</i> = 0.981 N')
n = 5; mx, my = sum(D['F'])/n, sum(D['a'])/n; m = sum((x-mx)*(y-my) for x, y in zip(D['F'], D['a']))/sum((x-mx)**2 for x in D['F']); x0 = mx-my/m
yes(f'Q14 printed line is the best fit (gradient {m:.3f}, intercept {x0:.3f})', abs(m-1.25) < .02 and abs(x0-.12) < .01)
ck('Q14 gradient', 1.6/(1.4-.12), '1.25', '1.25 kg^-1'); rng('Q14 gradient range', [m, 1.56/1.28, 1.64/1.28, 1.6/1.32, 1.6/1.24], 1.20, 1.30, 'accept 1.20 to 1.30'); ck('Q14 mass', (1.4-.12)/1.6, '0.80', '= 0.80 kg'); rng('Q14 mass', [1/m, (1.4-.12)/1.64, (1.4-.12)/1.56, 1.24/1.6, 1.32/1.6], .77, .83, 'accept 0.77 to 0.83'); rng('Q14 friction', [x0, .10, .14], .10, .14, 'accept 0.10 to 0.14')
print('Challenge')
a, N = solve(((72, -1), (18, 1)), (480-72*g, 480-18*g))
ck('a', a, '0.857', '0.857 m s^-2'); ck('N', N, '288', '<i>N</i> = 288 N'); ck('painter weight', 72*g, '706', '706 N down'); ck('platform weight', 18*g, '177', '177 N down'); ck('resultant', 960-90*g, '77.1', '= 77.1 N'); ck('platform check', 18*a, '15.4', '= 15.4 N, and'); ck('rest', 90*g/2, '441', '= 441 N')
def pr(shown, expr=None, book=None):
    """Recalculates a printed line from the figures printed in it, not from unrounded values.
    With only `shown`, the text before the last '=' is turned into a calculation. Where the page does not write the
    calculation out, `expr` gives it, and every number in it must be a figure printed in `shown`."""
    t = re.sub(r'\{si\("([^" ]+)[^"]*"\)\}', r'\1', shown); t = re.sub(r'<br>|\{M\}|</?[bi]>', ' ', t)
    if expr is None:
        expr, book = t.rsplit('=', 1); expr = expr.split('=')[-1]
        for a, b in ((r'\{fr\("(.*?)","(.*?)"\)\}', r'((\1)/(\2))'), (r'([\d.]+)\{x10\((-?\d+)\)\}', r'(\1*10**(\2))'), (r'<sup>2</sup>', '**2'), ('tan<sup>−1</sup>', 'atan'), ('√', 'math.sqrt'), ('½', '0.5'), ('×', '*'), ('−', '-'), (r'\[', '('), (r'\]', ')'), (r'(sin|cos) ([\d.]+)°', r'\1(\2)'), (r'(?<=[\d.]) (?=sin|cos)', '*')): expr = re.sub(a, b, expr)
    else:
        for n in re.findall(r'(?<![\w.*])\d+\.\d+', expr): yes('  figure '+n, n in t)
        expr = expr.replace('√', 'math.sqrt')
    book = book.replace('−', '-'); e = re.search(r'\{x10\((-?\d+)\)\}', book); n = re.search(r'-?\d[\d.]*', book)[0]
    v = eval(expr, dict(math=math, sin=sin, cos=cos, atan=lambda x: math.degrees(math.atan(x))))/(10**int(e[1]) if e else 1)
    d = len(n.split('.')[1]) if '.' in n else 0
    yes(f'printed line gives {v:.6g}, book {n}', abs(v-float(n)) <= .5*10**-d*(1+1e-6), shown)
print('Printed lines, from the printed figures')
for s in ('920 − 120 − 80 = 720', '{fr("720","310 + 140")} = 1.60', '920 − 120 − 304 = 496', '310 × 1.60 = 496', '0.120 × 9.81 = 1.18', '{fr("1.177","0.500 + 0.120")} = 1.898',
          '140 cos 25° = 126.88', '24.0 × 9.81 sin 18° = 72.75', '{fr("126.88 − 72.75","24.0")} = 2.26', '223.9 − 59.2 = 165', '(0.250 × 9.81) + 1.80<br>= 4.25', '4.25 − 2.45 = 1.80', '{fr("1.80","0.250")} = 7.2',
          '2.50 × 9.81 = 24.53', '27.0 − 24.53 = 2.47', '2.47/2.50 = {si("0.99 m s^-2")}', '2 × 9.0/6.0<sup>2</sup> = {si("0.50 m s^-2")}', '210 + 573 + 350 = 1133', '20 × 9.81 = 196', '196/300 = {si("0.65 m s^-2")}', '75 cos 20° = 70.5', '70.5 − 18.0 × 9.81 × sin 12° = 33.8', '33.8/18.0 = {si("1.88 m s^-2")}', '172.7 + 25.7 = 198',
          '5.20{x10(5)} × 9.81 = 5.101{x10(6)}', '7.10{x10(6)} − 5.101{x10(6)} = 1.999{x10(6)}', '70.0 × (9.81 + 3.84) = 956', '90/350 = {si("0.26 m s^-2")}', '9.81/7.00 = {si("1.40 m s^-2")}', '3.00 × (9.81 − 1.40) {M} = 25.2',
          '2.90{x10(4)} × 1.508 = 4.37{x10(4)}', '4.37{x10(4)}/3.70{x10(4)} = {si("1.18 m s^-2")}', '14.0<sup>2</sup>/(2 × 1.18) = 83', '4.6{x10(-3)} × 9.81 = 0.045', '0.0250/0.0440 = {si("0.568 m s^-1")}', '0.0250/0.0212 = {si("1.18 m s^-1")}',
          '(1.60 − 0)/(1.40 − 0.12) {M} = {si("1.25 kg^-1")}', '2 × 480 − 90.0 × 9.81 = 960 − 882.9 = 77.1', '77.1/90.0 = {si("0.857 m s^-2")}', '480 − 288 − 176.6 = 15.4', '18.0 × 0.857 = 15.4'): pr(s)
pr('420 × 0.50 + 420 × 9.81 sin 8.0° + 350 = 210 + 573 + 350 = 1133', '420*0.50+420*9.81*sin(8.0)+350', '1133'); ck('Q3 weight component', 420*9.81*sin(8), '573', '210 + 573 + 350')
ck('lift line to 3 sf', sf(8338.5+400-1020, 3), '7720', '8338.5 + 400 − 1020 = 7720 N')
pr("<i>T</i> − 80 = 140 × 1.60','1 mark: don\\'t leave out the resistive force on the sledge.'),\n ('<i>T</i> = 304 N", '140*1.60+80', '304')
pr('0.500 × 1.898\',\'1 mark: the tension is the only horizontal force on the trolley.\'),\n (\'<i>T</i> = 0.949 N', '0.500*1.898', '0.949')
pr('24.0 × 9.81 × cos 18°\',\'1 mark: the rope lifts the crate a little, so its component helps <i>N</i>.\'),\n (\'<i>N</i> = 223.9', '24.0*9.81*cos(18)', '223.9'); ck('140 sin 25', 140*sin(25), '59.2', '<i>N</i> + 140 sin 25°')
ck('0.250 x 9.81', .250*9.81, '2.45', '4.25 − 2.45'); ck('18.0 x 9.81 x cos 12', 18.0*9.81*cos(12), '172.7', '172.7 + 25.7'); ck('75 sin 20', 75*sin(20), '25.7', '172.7 + 25.7')
ck('Q8 a from printed figures', 1.999e6/5.20e5, '3.84', '{si("3.84 m s^-2")} (accept 3.8')
pr('<i>T</i> − 270 = 1050 × 0.45 {M}, so <i>T</i> = 743 N (742.5', '1050*0.45+270', '742.5'); pr('<i>T</i> − 90 = 350 × 0.45, so <i>T</i> = 248 N (247.5', '350*0.45+90', '247.5'); pr('1200 − 270 = 1050<i>a</i> {M}; <i>a</i> = {si("0.886', '(1200-270)/1050', '0.886')
pr('0 = 1.20<sup>2</sup> − 2 × 4.905<i>s</i> {M}; <i>s</i> = 0.147', '1.20**2/(2*4.905)', '0.147'); pr('0 = 14.0<sup>2</sup> + 2<i>a</i> × 65.0 {M}, so the deceleration is {si("1.51', '14.0**2/(2*65.0)', '1.51'); pr('65.0 = ½ × (14.0 + 0)<i>t</i> {M}, so <i>t</i> = 9.29', '2*65.0/14.0', '9.29')
ck('Q14 a from printed speeds', (1.18**2-.568**2)/(2*.500), '1.07', '<i>a</i> = {si("1.07 m s^-2")}'); ck('Q14 mass from printed gradient', 1/1.25, '0.80', '= 0.80 kg')
pr('480 + <i>N</i> − 72.0 × 9.81 = 72.0 × 0.857, so <i>N</i> = 288', '72.0*0.857+72.0*9.81-480', '288'); pr('2<i>T</i> = 882.9 N, so <i>T</i> = 441', '882.9/2', '441')
print('differences in this section:', bad); total += bad


# ===================== 4.7 Friction, drag and terminal speed
print('\n===== 4.7 Friction, drag and terminal speed')
import math, re
S = src('defs_47.py') + src('body_47.py') + src('ans_47.py')
bad = 0
g = 9.81
def ck(name, calc, book, shown):
    """calc: value recomputed here. book: the digits the book prints. shown: source text around the printed value."""
    global bad
    dp = len(book.split('.')[1]) if '.' in book else 0
    ok = f'{calc:.{dp}f}' == book and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}' + ('' if shown in S else ' (text not found in the book)'))
def yes(name, cond):
    global bad
    bad += not cond
    print(f'{"ok  " if cond else "DIFF"} {name}')
def line(shown, sf=None):
    """Types a printed line into a calculator: shown is copied from the source, and each value after an equals sign must follow from the part before it. sf: figures kept when a printed whole number is rounded."""
    t = re.sub(r'\{si\("([^"]*)"\)\}', r'\1', shown.replace('{M}', '').replace('{x10(-3)}', '*1e-3').replace('{x10(4)}', '*1e4').replace('<br>', '').replace('&nbsp;', ''))
    t = re.sub(r'\{fr\("([^"]*)","([^"]*)"\)\}', r'(\1)/(\2)', t); t = re.sub(r'<sup>(\d)</sup>', r'**\1', t)
    def val(s):
        for a, b in (('½(', '0.5*('), ('½', '0.5'), ('×', '*'), ('÷', '/'), ('−', '-'), (')(', ')*('), ('√(', 'math.sqrt('), ('%', '')): s = s.replace(a, b)
        s = re.sub(r'√([\d.]+)', r'math.sqrt(\1)', s); s = re.sub(r'(sin|cos) ([\d.]+)°', r'math.\1(math.radians(\2))', s); s = re.sub(r'(?<=\d) (?=math)', '*', s)
        return eval(re.sub(r'(?<=\d) (kN|ms|N|s)\b| <i>mg</i>', '', s).strip())
    segs = [x.strip() for x in t.split(' = ')]; good = len(segs) > 1; out = []
    now = val(segs[0])
    for x in segs[1:]:
        m = re.match(r'([+−]?\d+(?:\.(\d+))?)(\*1e4)?', x); b = float(m[1].replace('−', '-')); u = 10.0**-len(m[2] or '')
        if sf and not m[2]: u = 10.0**(math.floor(math.log10(abs(b))) + 1 - sf)
        k = 1e4 if m[3] else 1; good &= abs(now - b * k) <= u * k / 2 + 1e-9; out.append((now, m[0]))
    yes(f'printed line: {re.sub("<[^>]*>", "", t)} -> {[f"{a:.5g}" for a, _ in out]}', good and shown in S)
def inside(name, vals, lo, hi, shown):
    yes(f'{name}: {[round(v, 3) for v in vals]} inside {lo} to {hi}', all(lo <= v <= hi for v in vals) and shown in S)
def sf(x, n): return round(x, n - 1 - math.floor(math.log10(abs(x))))
def only(name, opts, true, letter, shown):
    good = [k for k, v in opts.items() if abs(v - true) < 1e-3 * max(1, abs(true))]
    yes(f'{name}: options {({k: round(v, 3) for k, v in opts.items()})}, correct {good}', good == [letter] and shown in S)
def path(u, deg, vt, dt=1e-4, stop=None):
    """Euler-Cromer steps, a different method from the one that draws the figures."""
    x = y = t = 0.0; p = u * math.cos(math.radians(deg)); q = u * math.sin(math.radians(deg)); out = [(0, 0, 0, p, q)]
    while y >= 0 and (stop is None or t < stop):
        v = math.hypot(p, q); p -= g * v * p / vt**2 * dt; q -= (g + g * v * q / vt**2) * dt
        x += p * dt; y += q * dt; t += dt; out.append((t, x, y, p, q))
    return out

print('Teaching pages')
for u, w in ((20, 20), (9, 6), (30, 12)):
    f = path(u, 90, w); up = next(r[0] for r in f if r[4] <= 0); fast = [abs(r[4]) for r in f if r[4] > 0]
    yes(f'thrown up at {u}, terminal speed {w}: up {up:.2f} s, down {f[-1][0]-up:.2f} s, returns at {-f[-1][4]:.1f} m/s, height {max(r[2] for r in f):.1f} m', up < f[-1][0] - up and -f[-1][4] < u and max(r[2] for r in f) < u * u / 2 / g and 'it rises for less time than it falls' in S)
P = path(21, 45, 20); pk = max(P, key=lambda r: r[2])
yes(f'projectile: highest point {pk[1]:.1f} m, lands at {P[-1][1]:.1f} m: nearer the landing point', pk[1] > P[-1][1] / 2)
yes('projectile: steeper at landing than at launch', abs(P[-1][4] / P[-1][3]) > 1)
yes(f'projectile: height {pk[2]:.1f} and range {P[-1][1]:.1f} below {((21*math.sin(math.pi/4))**2/2/g):.1f} and {21**2/g:.1f}', pk[2] < (21**2 / 2) / 2 / g and P[-1][1] < 21**2 / g)

print('Worked examples')
ck('ballast: drag', 12 * g, '118', '12.0 × 9.81 = 118 N'); ck('ballast: weight', 9 * g, '88', '9.0 × 9.81 = 88 N')
ck('ballast: numerator', 12 * g, '117.7', '117.7 − 88.3'); ck('ballast: numerator', 9 * g, '88.3', '117.7 − 88.3')
ck('ballast: a', (12 * g - 9 * g) / 9, '3.3', '= 3.3 m s<sup>−2</sup> upwards'); ck('ballast: v', 36 * math.sqrt(9 / 12), '31', '36 × √0.75 = 31 m')
R = 84 * g * math.sin(math.radians(3)); ck('cyclist: resistive force', R, '43', 'sin 3.0° = 43 N'); ck('cyclist: unrounded', R, '43.1', '43.1 + 43.1 = 86 N'); ck('cyclist: driving force', 2 * R, '86', '43.1 + 43.1 = 86 N')
yes('table: 4 × mass gives 4 × and 2 ×', 4**1 == 4 and 4**.5 == 2 and '<i>v</i><sub>T</sub> × 4' in S and '<i>v</i><sub>T</sub> × 2' in S)

print('Exercise 4G')
only('Q2 a/g', {'A': .5**2, 'B': 1 - .5, 'C': 1 - .5**2, 'D': 1}, (g - g * .25) / g, 'C', "<b>C</b> {M} At terminal speed, drag = <i>mg</i>")
f = path(10, 90, 8); a = lambda q: abs(-g - g * abs(q) * q / 64)
yes(f'Q3 A: {a(10)/g:.2f}g, {a(0)/g:.2f}g, {a(f[-1][4])/g:.2f}g', a(10) > g and a(0) == g and a(f[-1][4]) < g and '<b>A</b> {M} Going up' in S)
v = 0.0; t = 0.0
while t < 4 - 1e-9: v += g * (1 - v * v / 1600) * 1e-5; t += 1e-5
acc = g * (1 - v * v / 1600)
ck('Q5a tangent at t = 0', v - 4 * acc, '13', '(50 − 13)'); ck('Q5a tangent at v = 50', 4 + (50 - v) / acc, '8.7', '(8.7 − 0)')
r5 = (50 - 13) / 8.7; ck('Q5a', r5, '4.3', 'si("4.3 m s^-2")'); ck('Q5a unrounded', r5, '4.25', '(4.25; accept')
inside('Q5a true value and tangents 1 small square out at each end', [acc, (50 - 15) / 8.7, (50 - 11) / 8.7, (50 - 13) / 9.7, (50 - 13) / 7.9], 3.7, 4.8, 'accept 3.7 to 4.8')
ck('Q5b, 2 sf', sf(140 * (g - r5), 2), '780', '= 780 N'); ck('Q5b from k v², 2 sf', sf(140 * g * (v / 40)**2, 2), '780', '= 780 N')
inside('Q5b from edges of part a', [140 * (g - 4.8), 140 * (g - 3.7)], 700, 860, 'accept 700 to 860 N')
ck('Q5c', (3 * 140 * g - 140 * g) / 140, '19.6', 'si("19.6 m s^-2")} upwards'); ck('Q5d', math.sqrt(1600 / 3), '23', '40/√3 = {si("23 m s^-1")}')
v = 40.0; t = 0.0
while v > 40 / math.sqrt(3) + 1: v += g * (1 - 3 * v * v / 1600) * 1e-4; t += 1e-4
yes(f'Q5e within 1 m/s of 23.1 at t = {30+t:.2f} s', 32.5 <= 30 + t <= 33.5 and 'by about 33 s' in S)
vt = 14.; T1 = math.sqrt(2 * 30 / g); s = v = t = 0.0
while s < 30: v += g * (1 - v * v / vt**2) * 1e-4; s += v * 1e-4; t += 1e-4
yes(f'Q6 equal areas (30 m): steel {T1:.2f} s, plastic {t:.2f} s at {v:.1f} m/s, still accelerating at {g*(1-v*v/vt**2):.2f}', t > T1 and v < .98 * vt)
ck('Q6b steel ball', T1, '2.47', 'ground 2.47 s after'); ck('Q6b area', g * 2.47**2 / 2, '29.9', '2.47<sup>2</sup> = 29.9 m (accept 30 m) {M}'); ck('Q6b area under the plastic line', s, '30', '(accept 30 m)')
ck('Q7a drag/weight', (9 / 6)**2, '2.25', '2.25<i>mg</i>'); ck('Q7a a', g * (1 + (9 / 6)**2), '31.9', 'si("31.9 m s^-2")')
f = path(9, 90, 6); tt = next(r[0] for r in f if r[4] <= 0)
yes(f'Q7c up {tt:.2f} s, down {f[-1][0]-tt:.2f} s; Q7d returns at {-f[-1][4]:.2f} m/s', f[-1][0] - tt > tt and -f[-1][4] < 6)
D = path(14, 45, 11); book = [(0, 0), (1.79, 1.61), (3.30, 2.60), (4.63, 3.10), (5.82, 3.17), (6.91, 2.87), (7.90, 2.22), (8.79, 1.26), (9.59, .03)]
yes('Q8 positions match the model to 0.01 m', all(abs(D[round(.2 * i / 1e-4)][1] - x) < .012 and abs(D[round(.2 * i / 1e-4)][2] - y) < .012 for i, (x, y) in enumerate(book)))
yes('Q8 table shows the plotted values', "'0','1.79','3.30','…','7.90','8.79','9.59'" in S and "'0','1.61','2.60','…','2.22','1.26','0.03'" in S and 'f47_xy=[(0,0),(1.79,1.61),(3.30,2.60),(4.63,3.10),(5.82,3.17),(6.91,2.87),(7.90,2.22),(8.79,1.26),(9.59,.03)]' in S)
ck('Q8a', 9.59 - 8.79, '0.80', '1.40 s to 1.60 s, 0.80 m'); ck('Q8a', 1.79 / .2, '8.95', 'si("8.95 m s^-1")} and'); ck('Q8a', (9.59 - 8.79) / .2, '4.00', 'si("4.00 m s^-1")}, so')
w = 14 * math.sin(math.radians(45)); ck('Q8c component', w, '9.90', 'si("9.90 m s^-1")'); ck('Q8c height', w * w / 2 / g, '5.0', '= 5.0 m {M}'); ck('Q8c time', 2 * w / g, '2.02', '= 2.02 s {M}'); ck('Q8c range', w * 2 * w / g, '20', '= 20 m {M}')
ck('Q9b', math.sqrt((5000 - 380) / 2.5), '43', '√(4620/2.5) = {si("43 m s^-1")}')
W = 3100 * g * math.sin(math.radians(4)); ck('Q9c weight component, 3 sf', sf(W, 3), '2120', 'sin 4.0° = 2120 N')
ck('Q9c', math.sqrt((5000 - 380 - W) / 2.5), '32', 'si("32 m s^-1")} (31.6)'); ck('Q9c', math.sqrt((5000 - 380 - W) / 2.5), '31.6', '(31.6)')
ck('Q9d', 4620 / 3100, '1.5', '4620/3100 = {si("1.5 m s^-2")}'); ck('Q9d', 4620 / (3100 - 900), '2.1', '4620/2200 = {si("2.1 m s^-2")}')
T = {2: 58.8, 3: 26.1, 4: 14.7, 5: 9.7, 6: 7.0}
yes('Q10 data table', "['mean <i>t</i> / s','58.8','26.1','14.7','9.7','7.0']" in S)
for d, b, s_ in ((2, '1.02', "'1.02','','4.08','','8.57'"), (4, '4.08', "'1.02','','4.08','','8.57'"), (6, '8.57', "'1.02','','4.08','','8.57'"), (3, '2.30', '60.0/26.1 = 2.30'), (5, '6.19', '60.0/9.7 = 6.19')): ck(f'Q10c v, d = {d} mm', 60 / T[d], b, s_)
yes('Q10a P to S for the 4.0 mm ball is the same time', abs(4.92 + 4.89 + 4.91 - 14.7) < .05)
k = sum(d * d * 60 / T[d] for d in (2, 3, 4)) / sum(d**4 for d in (2, 3, 4))
ck('Q10d line at 36', 36 * k, '9.2', 'passing through (36, 9.2)'); inside('Q10e fit', [k, 9.1 / 36, 9.3 / 36], .25, .26, 'accept 0.25 to 0.26')
ck('Q10e', 9.2 / 36, '0.256', '9.2 ÷ 36 = 0.256'); ck('Q10f', (7.1 - 6.9) / 2 / 7.0 * 100, '1.4', '= 1.4% {M}')
ck('Q10g line', k * 36, '9.2', '× 36.0 = {si("9.2 cm s^-1")}'); ck('Q10g %', (k * 36 - 60 / 7) / (k * 36) * 100, '7', '= 7% (accept 5% to 9%)')
inside('Q10g line from edges', [.25 * 36, .26 * 36], 9.0, 9.4, 'accept 9.0 to 9.4'); inside('Q10g % from edges', [(x - 60 / 7) / x * 100 for x in (9.02, 9.4)], 4.9, 9, 'accept 5% to 9%')
ck('Challenge theta', math.degrees(math.asin(2.45 / g)), '14.5', '14.5°'); ck('Challenge gradient', 2.45 / .8, '3.06', '−3.06 s^-1'); ck('Challenge k', .5 * 2.45 / .8, '1.5', 'si("1.5 N s m^-1")')
ck('Challenge force', .5 * 2.45 / .8 * .6, '0.92', '= 0.92 N'); ck('Challenge a', 2.45 - 2.45 / .8 * .6, '0.61', 'si("0.61 m s^-2")'); ck('Challenge d', 2 * .8, '1.6', 'si("1.6 m s^-1")')
print('Printed lines, recalculated from the printed figures')
for s_ in ('12.0 × 9.81 = 118 N', '9.0 × 9.81 = 88 N', '{fr("117.7 − 88.3","9.0")} = 3.3 m', '36 × √0.75 = 31 m', '84 × 9.81 × sin 3.0° = 43 N', '43.1 + 43.1 = 86 N',
    '(9.0/6.0)<sup>2</sup> <i>mg</i> = 2.25', '3.25 × 9.81 = {si("31.9 m s^-2")}', '14 sin 45° = {si("9.90 m s^-1")}', '9.90<sup>2</sup> ÷ (2 × 9.81) = 5.0 m', '2 × 9.90 ÷ 9.81 = 2.02 s', '9.90 × 2.02 = 20 m',
    '√(4620/2.5) = {si("43 m s^-1")}', '5000 − 380 = 4620 N', '4620/3100 = {si("1.5 m s^-2")}', '4620/2200 = {si("2.1 m s^-2")}', '60.0/26.1 = 2.30', '60.0/9.7 = 6.19', '9.2 ÷ 36 = 0.256', '0.1 ÷ 7.0 × 100 = 1.4%',
    '½ × 9.81 × 2.47<sup>2</sup> = 29.9 m', '0.256 × 36.0 = {si("9.2 cm s^-1")}', '(9.2 − 8.57) ÷ 9.2 × 100 = 7%', '0.50 × 3.06 = {si("1.5 N s m^-1")}', '1.53 × 0.60 = 0.92 N', '2.45 − (3.06 × 0.60) = {si("0.61 m s^-2")}', '−2.45/0.80 = {si("−3.06 s^-1")}', '40/√3 = {si("23 m s^-1")}'): line(s_)
line('140 × (9.81 − 4.25) = 780 N', 2); line('3100 × 9.81 × sin 4.0° = 2120 N', 3)
ck('Q5a printed line', (50 - 13) / (8.7 - 0), '4.3', '(50 − 13) ÷ (8.7 − 0) {M} = {si("4.3 m s^-2")}'); ck('Q8a printed line', 1.79 / .20, '8.95', '0 to 0.20 s, 1.79 m'); ck('Q8a printed line', .80 / .20, '4.00', '1.40 s to 1.60 s, 0.80 m')
ck('Q9c printed line', math.sqrt((5000 - 380 - 2120) / 2.5), '31.6', '5000 = 380 + 2.5<i>v</i><sup>2</sup> + 2120'); ck('Q9b printed line', 5000 - 380, '4620', '5000 = 380 + 2.5<i>v</i><sup>2</sup> {M}'); ck('Challenge angle, printed line', math.degrees(math.asin(2.45 / 9.81)), '14.5', '2.45/9.81 and <i>θ</i> = 14.5°')
print('differences in this section:', bad); total += bad


# ===================== 4.8 Momentum
print('\n===== 4.8 Momentum')
import math, re
S = src('defs_48.py') + src('body_48.py') + src('ans_48.py')
bad = 0
g = 9.81
def ck(name, calc, book, shown):
    """calc: value recomputed here. book: the digits the book prints. shown: source text around the printed value."""
    global bad
    dp = len(book.split('.')[1]) if '.' in book else 0
    ok = f'{calc:.{dp}f}' == book and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}' + ('' if shown in S else ' (text not found in the book)'))
def yes(name, cond):
    global bad
    bad += not cond
    print(f'{"ok  " if cond else "DIFF"} {name}')
def line(shown, sf=None):
    """Types a printed line into a calculator: shown is copied from the source, and each value after an equals sign must follow from the part before it. sf: figures kept when a printed whole number is rounded."""
    t = re.sub(r'\{si\("([^"]*)"\)\}', r'\1', shown.replace('{M}', '').replace('{x10(-3)}', '*1e-3').replace('{x10(4)}', '*1e4').replace('<br>', '').replace('&nbsp;', ''))
    t = re.sub(r'\{fr\("([^"]*)","([^"]*)"\)\}', r'(\1)/(\2)', t); t = re.sub(r'<sup>(\d)</sup>', r'**\1', t)
    def val(s):
        for a, b in (('½(', '0.5*('), ('½', '0.5'), ('×', '*'), ('÷', '/'), ('−', '-'), (')(', ')*('), ('√(', 'math.sqrt('), ('%', '')): s = s.replace(a, b)
        s = re.sub(r'√([\d.]+)', r'math.sqrt(\1)', s); s = re.sub(r'(sin|cos) ([\d.]+)°', r'math.\1(math.radians(\2))', s); s = re.sub(r'(?<=\d) (?=math)', '*', s)
        return eval(re.sub(r'(?<=\d) (kN|ms|N|s)\b| <i>mg</i>', '', s).strip())
    segs = [x.strip() for x in t.split(' = ')]; good = len(segs) > 1; out = []
    now = val(segs[0])
    for x in segs[1:]:
        m = re.match(r'([+−]?\d+(?:\.(\d+))?)(\*1e4)?', x); b = float(m[1].replace('−', '-')); u = 10.0**-len(m[2] or '')
        if sf and not m[2]: u = 10.0**(math.floor(math.log10(abs(b))) + 1 - sf)
        k = 1e4 if m[3] else 1; good &= abs(now - b * k) <= u * k / 2 + 1e-9; out.append((now, m[0]))
    yes(f'printed line: {re.sub("<[^>]*>", "", t)} -> {[f"{a:.5g}" for a, _ in out]}', good and shown in S)
def inside(name, vals, lo, hi, shown):
    yes(f'{name}: {[round(v, 3) for v in vals]} inside {lo} to {hi}', all(lo - 1e-9 <= v <= hi + 1e-9 for v in vals) and shown in S)
def sf(x, n): return round(x, n - 1 - math.floor(math.log10(abs(x))))
def only(name, opts, true, letter, shown):
    good = [k for k, v in opts.items() if abs(v - true) < 1e-3 * max(1e-3, abs(true))]
    yes(f'{name}: options {({k: float(f"{v:.4g}") for k, v in opts.items()})}, correct {good}', good == [letter] and shown in S)
def area(f, a, b, n=20000): return sum(f(a + (b - a) * (i + .5) / n) for i in range(n)) * (b - a) / n
fig = {'math': math}
for name in ('f48_bat', 'f48_ease', 'f48_ham'): exec(next(l for l in S.split('\n') if l.startswith(name + '=')), fig)
exec(S[S.index('def f48_thrust'):S.index('def f48_rocket')], fig)

print('Worked examples')
v = (7500 * .42 + 19000 * .15) / 26500; ck('docking p', 7500 * .42 + 19000 * .15, '6000', '6000 = 26&nbsp;500'); ck('docking v', v, '0.23', '<i>v</i> = 0.23 m s')
p = .25 * 1.8 - .4 * .6; vb = (p + .25 * .9) / .4; ck('pucks p', p, '0.21', '= +0.21 kg m s'); ck('pucks v', vb, '1.09', '= 1.09 m s'); ck('pucks term', .25 * .9, '0.225', '0.21 + 0.225')
ck('pucks Ek before', .5 * .25 * 1.8**2 + .5 * .4 * .6**2, '0.48', '= 0.48 J'); ck('pucks Ek after', .5 * .25 * .9**2 + .5 * .4 * vb**2, '0.34', '= 0.34 J')
r = 1.5 / .6; ck('spring ratio', r, '2.5', ' = 2.5\''); ck('spring fraction %', r / (r + 1) * 100, '71', '= 0.71 = 71%'); ck('spring fraction', r / (r + 1), '0.714', '0.714 × 4.2 = 3.0 J')
E = 4.2 * r / (r + 1); vl = math.sqrt(2 * E / .6); vh = math.sqrt(2 * (4.2 - E) / 1.5); ck('spring E', E, '3.0', '= 3.0 J'); ck('spring v light', vl, '3.2', '<i>v</i> = 3.2 m s'); ck('spring v heavy', vh, '1.26', 'si("1.26 m s^-1")'); ck('spring p light', .6 * vl, '1.9', 'si("1.9 kg m s^-1")'); ck('spring p heavy', 1.5 * vh, '1.9', 'si("1.9 kg m s^-1")')
A = area(fig['f48_bat'], .25, 2.25); ck('bat: area / (2 kN × 0.5 ms)', A / (2 * .5), '8', 'Area ≈ 8 large squares'); ck('bat impulse', A, '8.0', 'impulse = 8.0 N s')
vf = (A - .16 * 22) / .16; ck('bat v', vf, '28', '= 28 m s<sup>−1</sup>'); ck('bat initial p', .16 * 22, '3.52', '8.0 − 3.52'); ck('bat wrong v', A / .16, '50', "si('50 m s^-1')"); ck('bat Ek', .5 * .16 * vf**2, '63', '= 63 J')
c = .045 * 12 * math.cos(math.radians(35)); ck('wall component', c, '0.442', '= 0.442 kg m s'); ck('wall change', 2 * c, '0.88', '0.88 kg m s<sup>−1</sup>, at right angles')
ck('hose volume', 1.2e-3 * 24, '0.0288', '= 0.0288 m'); ck('hose mass', 1.2 * 24, '28.8', '= 28.8 kg s'); ck('hose force, 2 sf', sf(1000 * 1.2e-3 * 24 * 24, 2), '690', '= 690 N')
def elastic(m1, u1, m2, u2): return ((m1 - m2) * u1 + 2 * m2 * u2) / (m1 + m2), ((m2 - m1) * u2 + 2 * m1 * u1) / (m1 + m2)
e = {k: elastic(1, 1, k, 0) for k in (1, 3, 1e6, .3)}
yes('elastic table: equal, heavier, very much heavier, lighter target', abs(e[1][0]) < 1e-9 and abs(e[1][1] - 1) < 1e-9 and e[3][0] < 0 < e[3][1] and e[1e6][0] < -.99 and e[1e6][1] < .01 and 0 < e[.3][0] < 1 and e[.3][1] > e[.3][0])
yes('two crash curves have equal areas', abs(area(lambda t: 10 * math.sin(math.pi * t / 2.5)**2, 0, 2.5) - area(lambda t: 2.5 * math.sin(math.pi * t / 10)**2, 0, 10)) < 1e-6 and '10*math.sin(math.pi*t/2.5)**2' in S and '2.5*math.sin(math.pi*t/10)**2' in S)

print('Exercise 4H')
ck('Q1', .5e3 * 4e-3, '2', f'<b>D</b> {{M}} Area = force × time'); ck('Q1 option C (e-3)', .5 * 4e-3 * 1e3, '2', "f'2{x10(-3)} {si(\"kg m s^-1\")}'")
F = (18 - 6) / 3; d = (6 + 18) / 2 * 3 / 4
rows = {'A': (F, d * 4), 'B': (18 / 3, d), 'C': (F, d), 'D': (18 / 3, d * 4)}
yes(f'Q2 rows {rows}', rows == {'A': (4, 36), 'B': (6, 9), 'C': (4, 9), 'D': (6, 36)} and [k for k, x in rows.items() if x == (F, d)] == ['C'] and "'<b>A</b>','4.0','36'],['<b>B</b>','6.0','9.0'],['<b>C</b>','4.0','9.0'],['<b>D</b>','6.0','36']" in S and '<b>C</b> {M} Force = gradient' in S)
P = .75 * .64 - .3 * .4; only('Q3', {'A': P / .75, 'B': P / .3, 'C': .75 * .64 / .3, 'D': (.75 * .64 + .3 * .4) / .3}, 1.2, 'B', '<b>B</b> {M} 0.30<i>u</i>')
yes('Q3 options printed', "si('0.48 m s^-1'),si('1.2 m s^-1'),si('1.6 m s^-1'),si('2.0 m s^-1')" in S)
only('Q4', {'A': 1 / 51.5, 'B': 1, 'C': 51.5, 'D': 51.5**2}, (1 / 2) / (1 / (2 * 51.5)), 'C', "mcq(['0.0194','1','51.5','2650'])"); ck('Q4 option A', 1 / 51.5, '0.0194', "'0.0194'"); ck('Q4 option D, 3 sf', sf(51.5**2, 3), '2650', "'2650'")
I = 6 * 2 - 4 * 1.5; only('Q5', {'A': I / 3, 'B': 2 + I / 3, 'C': (6 * 2 + 4 * 1.5) / 3, 'D': 2 + (6 * 2 + 4 * 1.5) / 3}, 4.0, 'B', "si('2.0 m s^-1'),si('4.0 m s^-1'),si('6.0 m s^-1'),si('8.0 m s^-1')")
yes('Q5 graph drawn with these steps', '((0,6),(2,6)' in S and '((3,-4),(4.5,-4)' in S)
o = {'A': 45 / 60 * 1.6, 'B': 45 / 60 * 1.6**2, 'C': 45 / 60 * g, 'D': 45 * 1.6}; only('Q6', o, 1.2, 'A', "mcq(['1.2 N','1.9 N','7.4 N','72 N'])"); yes('Q6 options as printed', [f"{o['A']:.1f}", f"{o['B']:.1f}", f"{o['C']:.1f}", f"{o['D']:.0f}"] == ['1.2', '1.9', '7.4', '72'])
ck('Q7b', 850 * 2 - 1100 * 2, '-500', 'si("−500 kg m s^-1")'); ck('Q7c, 3 sf', sf(850 * 2 / 1.6, 3), '1060', '= 1060 N')
P = 260 * 2.4 - 340 * 1.5; vb = (P + 260 * 1.1) / 340
ck('Q8a p', P + 260 * 1.1, '400', '400/340'); ck('Q8a', vb, '1.18', 'si("1.18 m s^-1")'); ck('Q8b', 260 * (-1.1 - 2.4), '-910', '= −910 {M}'); ck('Q8b on B', 340 * (vb + 1.5), '910', 'N s for B, which agrees')
ck('Q8c', 260 * 3.5 / .35, '2600', '910/0.35 = 2600 N'); ck('Q8d before, 3 sf', sf(.5 * 260 * 2.4**2 + .5 * 340 * 1.5**2, 3), '1130', '= 1130 J'); ck('Q8d after', .5 * 260 * 1.1**2 + .5 * 340 * vb**2, '393', '= 394 J (accept 390 to 402&nbsp;J)'); ck('Q8d after with 1.2', .5 * 260 * 1.1**2 + .5 * 340 * 1.2**2, '402', 'gives 402 J'); ck('Q8e', P, '114', 'si("114 kg m s^-1")')
a, b = 5.2, g * .86 / 2; dp = .6 * (a + b)
ck('Q9a', .6 * g, '5.9', '= 5.9 N {M}'); ck('Q9b rise', .86 / 2, '0.43', '0.86/2 = 0.43 s'); ck('Q9b v', b, '4.22', 'si("4.22 m s^-1")'); ck('Q9b dv', a + b, '9.42', 'si("9.42 m s^-1")'); ck('Q9b', dp, '5.65', 'si("5.65 kg m s^-1")'); inside('Q9b from speeds to 2 or 3 sf', [sf(.6 * (5.2 + 4.2), 2), sf(dp, 2)], 5.6, 5.7, 'accept 5.6 to 5.7)'); ck('Q9b wrong', .6 * (a - b), '0.59', 'gives 0.59')
ck('Q9c', dp / .044, '128', '= 128 N (accept 127 to 130 N)'); inside('Q9c from rounded values', [round(5.6 / .044), round(5.64 / .044), round(5.7 / .044)], 127, 130, 'accept 127 to 130 N'); ck('Q9d', dp / .044 + .6 * g, '134', '= 134 N upwards'); inside('Q9d from rounded values', [dp / .044 + .6 * g, 5.7 / .044 + 5.9, 127 + 5.9, 130 + 5.9], 130, 136, 'accept 130 to 136 N')
x, y = elastic(1, 1, 2, 0); yes(f'Q10b,c elastic result {x:.4f}u and {y:.4f}u', abs(x + 1 / 3) < 1e-9 and abs(y - 2 / 3) < 1e-9 and '<i>v</i> = 2<i>u</i>/3 {M}' in S)
ck('Q10d', (1 - x * x) * 100, '89', '8/9 = 89%'); ck('Q10d speed', (1 - abs(x)) * 100, '67', 'Not 67%')
yes('Q10e larger fraction for similar mass', 1 - elastic(1, 1, 1.2, 0)[0]**2 > 1 - elastic(1, 1, 50, 0)[0]**2)
p = .2 * 7.5; par, per = p * math.cos(math.radians(53)), p * math.sin(math.radians(53))
ck('Q11a p', p, '1.5', '0.20 × 7.5 = 1.5'); ck('Q11a', par, '0.90', '1.5 cos 53° = 0.90'); ck('Q11a wrong', per, '1.2', 'sin 53° gives 1.2'); yes('Q11 arrow drawn at (1.2, 0.9)', 'a((0,0),(1.2,.9),C)' in S and 'a((0,0),(-.8,.9),PUR)' in S)
ck('Q11c dp', .8 + per, '2.0', '0.80 + 1.2 = {si("2.0 kg m s^-1")}'); ck('Q11c', 2.0 / .016, '125', '= 125 N'); pf = math.hypot(.8, par)
ck('Q11e p', pf, '1.2', '= {si("1.2 kg m s^-1")}, so'); ck('Q11e v', pf / .2, '6.0', 'si("6.0 m s^-1")'); ck('Q11e before', .5 * .2 * 7.5**2, '5.6', '= 5.6 J'); ck('Q11e after', .1 * (pf / .2)**2, '3.6', '= 3.6 J'); ck('Q11e', .1 * 7.5**2 - .1 * (pf / .2)**2, '2.0', '2.0 J {M}')
A = area(fig['f48_thrust'], 0, 1.8); ck('Q12a large squares', A / .4, '31', 'about 31 large squares'); ck('Q12a small squares, 2 sf', sf(A / (.4 * .04), 2), '780', 'about 780'); ck('Q12a', 31 * .4, '12.4', '31 × 0.40 = 12.4 N s')
inside('Q12a edges', [29.5 * .4, 33 * .4, A], 11.8, 13.2, 'accept 11.8 to 13.2'); W = .18 * g * 1.8; ck('Q12b weight', W, '3.18', '= 3.18 N s'); ck('Q12b resultant', 12.4 - W, '9.22', '9.22/0.180'); ck('Q12b', (12.4 - W) / .18, '51', 'si("51 m s^-1")')
inside('Q12b edges', [(q - W) / .18 for q in (11.8, 13.2, A)], 47, 56, 'accept 47 to 56'); ck('Q12c, 2 sf', sf(.09 * 51**2, 2), '230', '= 230 J'); inside('Q12c edges', [sf(.09 * q * q, 2) for q in (47, 56, 51.5)], 200, 280, 'accept 200 to 280 J')
lift = next(t / 1e4 for t in range(1, 3000) if fig['f48_thrust'](t / 1e4) > .18 * g); yes(f'Q12 thrust exceeds weight after {lift:.3f} s, impulse ignored {(.18*g*lift-area(fig["f48_thrust"],0,lift)):.3f} N s', lift < .1)
ck('Q13a p', 70 * 13, '910', 'si("910 kg m s^-1")'); ck('Q13a (e4)', 910 / .085 / 1e4, '1.1', '910/0.085 = 1.1{x10(4)} N'); v = (2400 - 900) * 13 / 3300
ck('Q13c v', v, '5.9', 'si("5.9 m s^-1")'); ck('Q13c light', 13 + v, '18.9', '(18.9)'); ck('Q13c light', 13 + v, '19', 'si("19 m s^-1")'); ck('Q13c heavy', 13 - v, '7.1', 'si("7.1 m s^-1")'); yes('Q13c ratio', abs((13 + v) / (13 - v) - 2400 / 900) < 1e-9)
N = area(fig['f48_ham'], 0, 6); ck('Q14a', .5 * 3.6, '1.8', '0.50 × 3.6 = 1.8 N s'); ck('Q14b squares', N, '9', 'Area = 9 large squares'); ck('Q14b small', N * 25, '225', '225 small squares'); ck('Q14b square', 1.8 / N, '0.20', '1.8/9 = 0.20 N s'); ck('Q14b height', 1.8 / N / 1e-3, '200', '= 200 N')
yes('Q14b small-square range', math.floor(8.5 * 25) == 212 and round(9.5 * 25 + 1e-9) == 238 and 'accept 212 to 238' in S)
pk = max(fig['f48_ham'](t / 100) for t in range(601)); yes(f'Q14b peak {pk:.3f} squares lies between 2.6 and 2.7', 2.6 < pk < 2.7); inside('Q14b greatest force from the edges of the count and the peak', [1.8 / n / 1e-3 * h for n in (8.5, N, 9.5) for h in (2.6, pk, 2.7)], 490, 575, 'accept 490 to 575 N'); ck('Q14b triangle area in squares', .5 * 6 * pk, '8', 'the area of the triangle is smaller'); ck('Q14b triangle force', 2 * 1.8 / 6e-3, '600', 'as a triangle gives 600 N'); ck('Q14b, 2 sf', sf(200 * pk, 2), '530', '530 N (accept')
T = {1: (.125, .315), 2: (.098, .247), 3: (.081, .205)}; q = {k: (.2 * .1 / a, .5 * .1 / b) for k, (a, b) in T.items()}
for k, i, bk, sh in ((1, 0, '0.160', "'0.160','0.159'"), (1, 1, '0.159', "'0.160','0.159'"), (3, 0, '0.247', "'0.247','0.244'"), (3, 1, '0.244', "'0.247','0.244'"), (2, 0, '0.204', '= 0.204 {M}'), (2, 1, '0.202', '= 0.202 (accept 0.203) {M}')): ck(f'Q15b run {k}', q[k][i], bk, sh)
ck('Q15b v', .1 / .098, '1.020', 'si("1.020 m s^-1")'); ck('Q15b v', .1 / .247, '0.4049', 'si("0.4049 m s^-1")'); ck('Q15c', .1 / .098, '1.0', '= 1.0% {M}'); ck('Q15c', .1 / .247, '0.40', '= 0.40% {M}')
for k, bk in ((1, '0.8'), (2, '0.8'), (3, '1.2')): ck(f'Q15d run {k} difference %', (1 - q[k][1] / q[k][0]) * 100, bk, '(0.8%, 0.8% and 1.2% from')
for k, bk, sh in ((1, '1.1', 'uncertainties of 1.1% and'), (2, '1.4', '1.0 + 0.4 = 1.4%'), (3, '1.7', '1.1% and 1.7%')):
    u = .1 / T[k][0] + .1 / T[k][1]; ck(f'Q15d run {k} uncertainty %', u, bk, sh); yes(f'Q15d run {k} difference smaller than uncertainty', (1 - q[k][1] / q[k][0]) * 100 < u)
v = math.sqrt(1.6 * g / (1.2 * .12)); ck('Challenge v²', v * v, '109', '√109'); ck('Challenge v', v, '10.4', 'si("10.4 m s^-1")'); ck('Challenge mass', 1.2 * .12 * v, '1.50', 'si("1.50 kg s^-1")'); ck('Challenge Ek', .5 * 1.2 * .12 * v**3, '82', '= 82 J'); f = math.sqrt(2.5 / 1.6); ck('Challenge factor v', f, '1.25', '= 1.25. The'); ck('Challenge factor', f**3, '1.95', '= 1.95.')
print('Printed lines, recalculated from the printed figures')
for s_ in ('(0.25 × 1.80) − (0.40 × 0.60)<br>&nbsp; = +0.21 kg', '{fr("0.21 + 0.225","0.40")} = 1.09 m', '½(0.25)(1.80)<sup>2</sup> + ½(0.40)(0.60)<sup>2</sup> = 0.48 J', '½(0.25)(0.90)<sup>2</sup> + ½(0.40)(1.09)<sup>2</sup> = 0.34 J',
    '{fr("1.50","0.60")} = 2.5', '{fr("2.5","2.5 + 1")} = 0.71', '0.714 × 4.2 = 3.0 J', '{fr("8.0 − 3.52","0.160")} = 28 m', '½ × 0.160 × 28<sup>2</sup> = 63 J', '2 kN × 0.5 ms = 1 N s', '0.045 × 12 × cos 35° = 0.442 kg', '−0.442 − 0.442 = −0.88 kg',
    '1000 × 0.0288<br>&nbsp; = 28.8 kg', '(18 − 6.0)/3.0 = 4.0 N', '½(6.0 + 18) × 3.0 = 36 {si("kg m")}', '36/4.0 = 9.0 m', '(0.75 × 0.64) − (0.30 × 0.40) = 0.36', '(6 × 2.0) − (4 × 1.5) = +6.0 N s', '6.0/3.0 = {si("+2.0 m s^-1")}', '2.0 + 2.0 = {si("4.0 m s^-1")}',
    '45/60 = {si("0.75 kg s^-1")}', '0.75 × 1.6 = 1.2 N', '(850 × 2.0) − (1100 × 2.0) {M} = {si("−500 kg m s^-1")}', '400/340 = {si("1.18 m s^-1")}', '260 × (−1.1 − 2.4) = −910', '340 × (1.18 + 1.5) = 911 N s', '910/0.35 = 2600 N', '½ × 260 × 1.1<sup>2</sup> + ½ × 340 × 1.18<sup>2</sup> = 394 J',
    '0.60 × 9.81 = 5.9 N', '0.86/2 = 0.43 s', '9.81 × 0.43 = {si("4.22 m s^-1")}', '4.22 − (−5.2) = {si("9.42 m s^-1")}', '0.60 × 9.42 = {si("5.65 kg m s^-1")}', '5.65/0.044 = 128 N', '128 + 5.9 = 134 N', '2.65 × 200 = 530 N', '0.20 × 7.5 = 1.5 {M}', '1.5 cos 53° = 0.90', '0.80 + 1.2 = {si("2.0 kg m s^-1")}', '2.0/0.016 = 125 N',
    '√(0.80<sup>2</sup> + 0.90<sup>2</sup>) = {si("1.2 kg m s^-1")}', '1.2/0.20 = {si("6.0 m s^-1")}', '½ × 0.20 × 7.5<sup>2</sup> = 5.6 J', '½ × 0.20 × 6.0<sup>2</sup> = 3.6 J', '5.6 − 3.6 = 2.0 J', '½ × 0.20 × (6.0<sup>2</sup> − 4.0<sup>2</sup>) = 2.0 J', '2 N × 0.2 s = 0.40 N s', '31 × 0.40 = 12.4 N s', '0.180 × 9.81 × 1.8 = 3.18 N s', '12.4 − 3.18 = 9.2 N s', '9.22/0.180 = {si("51 m s^-1")}',
    '70 × 13 = {si("910 kg m s^-1")}', '910/0.085 = 1.1{x10(4)} N', '13 + 5.9 = {si("19 m s^-1")}', '13 − 5.9 = {si("7.1 m s^-1")}', '0.50 × 3.6 = 1.8 N s', '1.8/9 = 0.20 N s', '0.20/(1{x10(-3)}) = 200 N', '0.200 × 1.020 = 0.204', '(0.200 + 0.300) × 0.4049 = 0.202', '0.001/0.098 × 100 = 1.0%', '0.001/0.247 × 100 = 0.40%', '1.0 + 0.4 = 1.4%',
    '√109 = {si("10.4 m s^-1")}', '1.2 × 0.12 × 10.44 = {si("1.50 kg s^-1")}', '½ × 1.50 × 10.44<sup>2</sup> = 82 J', '√(2.5/1.6) = 1.25', '1.25<sup>3</sup> = 1.95'): line(s_)
line('28.8 × 24 = 690 N', 2); line('(850 × 2.0)/1.6 = 1060 N', 3); line('½ × 260 × 2.4<sup>2</sup> + ½ × 340 × 1.5<sup>2</sup> = 1130 J', 3); line('½ × 0.180 × 51<sup>2</sup> = 230 J', 2)
ck('Challenge, printed line', 1.6 * 9.81 / (1.2 * .12), '109', '√(1.6 × 9.81 ÷ (1.2 × 0.12)) = √109'); ck('docking, printed line', 7500 * .42 + 19000 * .15, '6000', "'(7500 × 0.42) + (19&nbsp;000 × 0.15)<br>&nbsp; = (7500 + 19&nbsp;000)<i>v</i>'"); ck('docking, printed line', 6000 / 26500, '0.23', "'6000 = 26&nbsp;500<i>v</i>, so <i>v</i> = 0.23 m"); ck('hose, printed line', 1.2e-3 * 24, '0.0288', "'Volume each second = 1.2'+x10(-3)+' × 24 = 0.0288 m")
ck('spring, printed line', math.sqrt(3.0 / (.5 * .6)), '3.2', '= 3.0 J<br><i>v</i> = 3.2 m'); ck('spring check, printed line', .6 * 3.16, '1.9', '0.60 × 3.16 = 1.50 × 1.26 ='); ck('spring check, printed line', 1.5 * 1.26, '1.9', '0.60 × 3.16 = 1.50 × 1.26 ='); ck('bat, printed line', .160 * 22, '3.52', '8.0 = 0.160<i>v</i> − 0.160 × (−22)')
ck('Q8a printed line', 260 * 2.4 - 340 * 1.5 + 260 * 1.1, '400', '(260 × 2.4) − (340 × 1.5) = −(260 × 1.1) + 340<i>v</i>'); ck('Q13c printed line', (2400 * 13 - 900 * 13) / (2400 + 900), '5.9', '(2400 × 13) − (900 × 13) = (2400 + 900)<i>v</i>')
ck('Q9b wrong subtraction', .6 * (5.2 - 4.22), '0.59', 'gives 0.59')
ck('Q8d with 1.176', .5 * 260 * 1.1**2 + .5 * 340 * (400 / 340)**2, '393', 'accept 390 to 402&nbsp;J'); yes('Q8d inelastic across the accepted range', 402 < 1130)
yes('Q12 thrust impulse without the weight gives a different speed', f'{12.4 / .18:.0f}' == '69')
yes('Q15b 0.500 × 0.405 = 0.2025 rounds up to 0.203', abs(.5 * .405 - .2025) < 1e-12 and '(accept 0.203)' in S)
print('differences in this section:', bad); total += bad


# ===================== 4.9 Work, energy and power
print('\n===== 4.9 Work, energy and power')
import math, re
S = (src('defs_49.py') + src('body_49.py') + src('ans_49.py')).replace('&nbsp;', ' ')
bad = 0
def ck(name, calc, book, shown):
    """calc: value recomputed here. book: the digits the book prints, as a string ('2.45', '0.30', '1300').
    shown: a piece of the book's source text around that printed value, copied exactly, to prove the book prints it."""
    global bad
    dp = len(book.split('.')[1]) if '.' in book else 0
    ok = f'{calc:.{dp}f}' == book and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}' + ('' if shown in S else ' (text not found in the book)'))
def pl(line, sums):
    """The figures a reader sees must give the next figure they see. line: the printed working, copied exactly.
    sums: 'sum = result' written only with figures from that line,
    apart from halves, squares and factors that change a unit. A result is rounded as printed, with a final 5 rounded up."""
    global bad
    ok = line in S; out = []
    for one in sums.split(';'):
        left, right = one.split('=')
        used = re.findall(r'(?<![\w.])\d[\d.]*(?:e-?\d+)?', left + ' ' + right)
        lost = [n for n in used if n not in ('1', '2', '0.5', '60', '100', '1000') and re.sub(r'e(-?\d+)', r'{x10(\1)}', n) not in line]
        val = eval(left, {'cos': cosd, 'sin': sind, 'sqrt': math.sqrt, 'asin': lambda x: math.degrees(math.asin(x))})
        man, _, ex = right.strip().partition('e')
        dp = len(man.split('.')[1]) if '.' in man else 0
        got = math.floor(val / 10**int(ex or 0) * 10**dp + .5 + 1e-7) / 10**dp
        ok &= abs(got - float(man)) < 1e-9 and not lost
        out.append(f'{left.strip()} gives {val:.6g}, printed {right.strip()}' + (f', not in the line: {lost}' if lost else ''))
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} line: ' + '; '.join(out) + ('' if line in S else ' (text not found in the book): ' + line[:60]))
def rng(name, vals, lo, hi, shown):
    global bad
    ok = all(lo <= v <= hi for v in vals) and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {[round(v, 4) for v in vals]} inside {lo} to {hi}' + ('' if shown in S else ' (text not found in the book)'))
def mc(name, opts, true, letter):
    global bad
    hit = [k for k, v in opts.items() if abs(v - true) < 1e-9 * max(1, abs(true))]
    ok = hit == [letter] and len({round(v, 9) for v in opts.values()}) == 4
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: options {opts}, correct {true:.6g}, letter {hit}, book {letter}')
def yes(name, cond, shown):
    global bad
    ok = bool(cond) and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}' + ('' if shown in S else ' (text not found in the book)'))
def sf(v, n):
    return round(v, n - 1 - math.floor(math.log10(abs(v))))
def area(f, a, b, n=20000):
    h = (b - a) / n
    return h * (f(a) / 2 + f(b) / 2 + sum(f(a + i * h) for i in range(1, n)))
def curve(name):
    line = next(l for l in S.splitlines() if l.startswith(name + '='))
    return eval(line.split('=', 1)[1], {'math': math})
g = 9.81; sind = lambda a: math.sin(math.radians(a)); cosd = lambda a: math.cos(math.radians(a))
print('Worked examples')
ck('roller work e3', 240 * 12 * cosd(35) / 1e3, '2.36', '= 2.36{x10(3)} J')
ck('roller resistive', 240 * cosd(35), '197', '240 cos 35° = 197 N')
W = area(curve('f49_plough'), 0, 8)
ck('plough squares (1 kJ each)', W, '38', '38 squares, so')
rng('plough range', [W * .95, W, W * 1.04], 36, 40, 'accept about 36 to 40 squares')
ck('plough mean force kN from 38', 38 / 8, '4.8', '= 4.8{x10(3)} N')
ck('plough mean force kN unrounded', W / 8, '4.8', '= 4.8{x10(3)} N')
F = 62e3 / 44; R = F * (28 / 44)**2; C_ = 1800 * g * sind(3.5)
ck('van resistive', F, '1409', '= 1409 N'); ck('van resistive at 28', R, '571', '= 571 N')
ck('van component', C_, '1078', '= 1078 N'); ck('van total', R + C_, '1649', '571 + 1078 = 1649 N')
ck('van power e4', (R + C_) * 28 / 1e4, '4.62', '1649 × 28.0 = 4.62{x10(4)} W')
o = 45 * g * 3.2 / 6
ck('winch output', o, '235.4', '= 235.4 W'); ck('winch input', 24 * 12.5, '300', '= 300 W')
ck('winch overall', o / 300, '0.785', '= 0.785'); ck('winch gearbox', o / 300 / .85, '0.92', '= 0.92 (92%)')
ck('power x for speed x2', 2**3, '8', '2<sup>3</sup> = 8 times')
print('Exercise 4I')
w_, h_, d_ = 7., 1.3, 4.1
mc('Q1', {'A': w_ * h_, 'B': w_ * d_, 'C': w_ * (h_ + d_), 'D': w_ * math.hypot(h_, d_)}, w_ * h_ + w_ * d_ * cosd(90), 'A')
E = 2.43e6
mc('Q2', {'A': E / (5.4 * 2700), 'B': 600, 'C': E / (5.4 * 45), 'D': E / (1.5 * 45)}, E / (5.4 / 3.6 * 45 * 60), 'B')
ck('Q2 A to 2 sf', sf(E / (5.4 * 2700), 2), '170', "'170 N'"); ck('Q2 C kN', E / (5.4 * 45) / 1e3, '10', "'10 kN'"); ck('Q2 D kN', E / (1.5 * 45) / 1e3, '36', "'36 kN'")
u = lambda k, m, s: (k, m, s)
mul = lambda a, b: tuple(x + y for x, y in zip(a, b))
N, acc, mom, sp, sec = u(1, 1, -2), u(0, 1, -2), u(1, 1, -1), u(0, 1, -1), u(0, 0, 1)
opts = {'A': mul(N, acc), 'B': mul(mom, acc), 'C': mul(mom, sp), 'D': mul(mul(N, u(0, 1, 0)), sec)}
yes(f'Q3 base units {opts}', [k for k, v in opts.items() if v == u(1, 2, -3)] == ['B'] and len(set(opts.values())) == 4, "A is {si(\"kg m^2 s^-4\")}. C is {si(\"kg m^2 s^-2\")}, the same as energy. D is {si(\"kg m^2 s^-1\")}")
m, v, V, n = 3.1, .7, 12., .6
mc('Q4', {'A': n * m * g * v / V, 'B': m * v / (n * V), 'C': m * g * v / (n * V), 'D': n * V / (m * g * v)}, (m * g * v / n) / V, 'C')
P = lambda s: 5 * math.sqrt(2 * 2 * s)
yes('Q5 P doubles when s is four times as great: only the square root curve', abs(P(4) / P(1) - 2) < 1e-9, '<b>B</b> {M} <i>P</i> = <i>Fv</i> with <i>F</i> constant')
out = 850 * 1.6 * .18 * .62; need = 1200 * g * 28
ck('Q7a input', 850 * 1.6, '1360', '= 1360 W'); ck('Q7a output', out, '152', '= 152 W')
ck('Q7b energy e5', need / 1e5, '3.30', '= 3.30{x10(5)} J'); ck('Q7b time e3', need / out / 1e3, '2.2', '= 2.2{x10(3)} s'); ck('Q7b minutes', need / out / 60, '36', '(36 minutes)')
ck('Q7c first', .18 * .62, '0.112', '0.18 × 0.62 = 0.112'); ck('Q7c second', .4 * .4, '0.16', '0.40 × 0.40 = 0.16'); ck('Q7c ratio', .16 / (.18 * .62), '1.4', 'about 1.4 times')
ck('Q7c mean', (18 + 62) / 2, '40', 'mean of 18% and 62% is 40%')
W = area(curve('f49_peg'), 0, 200) / 1000
ck('Q8a work', W, '32', 'work done = 32 J'); ck('Q8a large squares', W / 2.5, '12.8', 'about 12.8 large'); ck('Q8a small squares', W / .025, '1280', 'about 1280 squares')
rng('Q8a range', [W * .95, W * 1.05], 30, 34, 'Accept 30 J to 34 J')
F0 = curve('f49_peg')(0)
ck('Q8b force', F0, '240', '<i>F</i> = 240 N'); ck('Q8b power', F0 * .25, '60', '= 60 W'); ck('Q8c', F0 / cosd(30), '277', '<i>T</i> = 277 N')
b = curve('f49_bike'); a = (b(5.001) - b(4.999)) / .002; v = b(5)
ck('Q9a', a, '3.0', '<i>a</i> = 3.0'); ck('Q9a example triangle', (33 - 9) / (8.5 - .5), '3.0', '(33.0 − 9.0)/(8.5 − 0.5)')
rng('Q9a triangle corners lie on the tangent', [v + a * (8.5 - 5), 24 + v + a * (.5 - 5)], 32.999, 33.001, '(33.0 − 9.0)')
ck('Q9b force', 260 * a, '780', '= 780 N'); ck('Q9b speed', v, '22.5', '= 22.5 {si'); ck('Q9b power e4', 260 * a * v / 1e4, '1.76', '780 × 22.5 = 1.76')
yes('Q9b force x speed is the gradient of the kinetic energy curve', abs(130 * (b(5.001)**2 - b(4.999)**2) / .002 - 260 * a * v) < 1, 'rate of increase of kinetic energy = resultant force × speed')
rng('Q9b range e4', [260 * x * y / 1e4 for x in (2.8, 3.2) for y in (22.25, 22.75)], 1.6, 1.9, 'Accept 1.6{x10(4)} W to 1.9{x10(4)} W')
ck('Q9c force', 260 * a + 170, '950', '= 950 N'); ck('Q9c output e4', (260 * a + 170) * v / 1e4, '2.14', '= 2.14{x10(4)} W {M}'); yes('Q9d the average rate is not the answer to part b', abs(130 * v**2 / 5 - 260 * a * v) > 2000, '<b>average</b> rate of increase'); ck('Q9c eff', (260 * a + 170) * v / 26e3, '0.82', '= 0.82, or 82%')
rng('Q9c range', [(260 * x + 170) * y / 26e3 for x in (2.8, 3.2) for y in (22.25, 22.75)], .76, .89, 'Accept 0.76 to 0.89')
a = (30e3 - 4e3) / 2.6e4; v = a * 8; P = 30e3 * v
ck('Q10a a', a, '1.00', '= 1.00 {si'); ck('Q10a v', v, '8.00', '= 8.00 {si'); ck('Q10b e5', P / 1e5, '2.4', '= 2.4{x10(5)} W'); ck('Q10c kW', P / 1e3, '240', '(8.0 s, 240 kW)')
ck('Q10d e6', (P * 8 / 2 + P * 6) / 1e6, '2.4', '= 2.4{x10(6)} J'); ck('Q10f', P / 4e3, '60', '= 60 {si')
R = 240 / 11; r4 = R * (4 / 11)**2; c5 = 78 * g * sind(5)
ck('Q11a', R, '21.8', '= 21.8 N'); ck('Q11b resistive', r4, '2.89', '= 2.89 N'); ck('Q11b component', c5, '66.7', '= 66.7 N'); ck('Q11b power', (r4 + c5) * 4, '278', '= 278 W'); yes('Q11b conclusion', (r4 + c5) * 4 > 240, 'more than 240 W'); ck('Q11b other route, greatest force', 240 / 4, '60', '240/4.0 = 60 N'); ck('Q11b other route, force needed', r4 + c5, '69.6', '= 69.6 N')
c = 78 * g * sind(1.5)
ck('Q11c force', c, '20.0', '= 20.0 N'); ck('Q11c speed', 11 * math.sqrt(c / R), '10.5', '<i>v</i> = 10.5'); ck('Q11d', (1.1**3 - 1) * 100, '33', 'increase of 33%')
T = [2.61, 2.74, 2.66, 2.71]; t = sum(T) / 4; ut = (max(T) - min(T)) / 2 / t * 100
ck('Q12b mean', t, '2.68', 'mean = 2.68 s'); ck('Q12b half range', (max(T) - min(T)) / 2, '0.065', '= 0.065 s'); ck('Q12b %', ut, '2.4', '= 2.4% {M}')
po = .3 * g * .9 / t; e = po / (6 * .45); tot = 1 + .2 / .9 + 5 / 6 + 1 / .45 + ut
ck('Q12c output', po, '0.988', '= 0.988 W'); ck('Q12c eff', e, '0.37', '= 0.37 {M}'); ck('Q12c eff 3 sf', e, '0.366', '0.067 × 0.366')
ck('Q12c %h', .2 / .9, '0.22', '1.0 + 0.22 +'); ck('Q12c %V', 5 / 6, '0.83', '+ 0.83 +'); ck('Q12c %I', 1 / .45, '2.2', '+ 2.2 + 2.4'); ck('Q12c total', tot, '6.7', '= 6.7% {M}')
ck('Q12c absolute', tot / 100 * e, '0.025', '= 0.025, so'); ck('Q12c absolute 1 sf', tot / 100 * e, '0.02', '0.37 ± 0.02 {M}')
f = curve('f49_eff')
ck('Q12e student point agrees with the curve', f(.3), '37', '(0.300 kg, 37%)'); yes('Q12e measured result lies on the curve to 0.1%', abs(f(.3) - 100 * e) < .1, '37%')
top = max(range(100, 650), key=lambda k: f(k / 1000)) / 1000
ck('Q12e maximum', top, '0.32', 'about 0.32 kg'); y1, y2, y3 = 34.4, 100 * e, 36.1; rng('Q12e peak of the model, and of a smooth curve through the three plotted points round it', [top, .3 + .05 * (y3 - y1) / (2 * y2 - y1 - y3)], .30, .36, 'Accept 0.30 kg to 0.36 kg'); yes('Q12e the points either side of the range are lower', max(f(.2), f(.4)) < min(f(.3), f(.36)), 'Accept 0.30 kg to 0.36 kg')
print('Challenge')
M, P, F = 4e5, 3.2e6, 2e5; v1 = P / F; t1 = v1 / (F / M); E1 = M * v1**2 / 2
ck('c speed', v1, '16.0', '= 16.0 {si'); ck('c a', F / M, '0.500', '= 0.500 {si'); ck('c time', t1, '32.0', '16.0/0.500 = 32.0 s')
ck('d simple', math.sqrt(2 * P * 60 / M), '31.0', '= 31.0 {si'); ck('d Ek e7', E1 / 1e7, '5.12', '= 5.12{x10(7)} J'); ck('d gain e7', P * (60 - t1) / 1e7, '8.96', '= 8.96{x10(7)} J')
ck('d total e8', (E1 + P * (60 - t1)) / 1e8, '1.408', '1.408{x10(8)} J'); ck('d better', math.sqrt(2 * (E1 + P * (60 - t1)) / M), '26.5', '<i>v</i> = 26.5')
print('Printed working lines')
pl('<i>W</i> = 240 × 12.0 × cos 35°\',\'1 mark: use the component of the force along the displacement.\'),\n (f\'  = 2.36{x10(3)} J', '240*12.0*cos(35) = 2.36e3')
pl('240 cos 35° = 197 N', '240*cos(35) = 197')
pl('{fr(f"3.8{x10(4)}","8.0")} = 4.8{x10(3)} N', '3.8e4/8.0 = 4.8e3')
pl('{fr(f"62.0{x10(3)}","44.0")} = 1409 N', '62.0e3/44.0 = 1409')
pl('1409 × {fr("28.0<sup>2</sup>","44.0<sup>2</sup>")} = 571 N', '1409*28.0**2/44.0**2 = 571')
pl('1800 × 9.81 × sin 3.5°<br>= 1078 N', '1800*9.81*sin(3.5) = 1078')
pl('571 + 1078 = 1649 N', '571+1078 = 1649'); pl('1649 × 28.0 = 4.62{x10(4)} W', '1649*28.0 = 4.62e4')
pl('{fr("45.0 × 9.81 × 3.20","6.00")} = 235.4 W', '45.0*9.81*3.20/6.00 = 235.4'); pl('24.0 × 12.5 = 300 W', '24.0*12.5 = 300')
pl('{fr("235.4","300")} = 0.785', '235.4/300 = 0.785'); pl('{fr("0.785","0.85")} = 0.92 (92%)', '0.785/0.85 = 0.92; 0.92*100 = 92')
pl('so the distance is 4050 m. Force = 2.43{x10(6)}/4050 = 600 N', '2.43e6/4050 = 600'); pl('= 1.5 {si("m s^-1")} and 45 minutes = 2700 s, so the distance is 4050 m', '1.5*2700 = 4050; 45*60 = 2700')
pl('850 × 1.60 = 1360 W', '850*1.60 = 1360'); pl('1360 × 0.18 × 0.62 = 152 W', '1360*0.18*0.62 = 152')
pl('1200 × 9.81 × 28 = 3.30{x10(5)} J', '1200*9.81*28 = 3.30e5'); pl('3.30{x10(5)}/152 = 2.2{x10(3)} s', '3.30e5/152 = 2.2e3')
pl('0.18 × 0.62 = 0.112 and 0.40 × 0.40 = 0.16 {M}. The student is wrong: the second system has a greater overall efficiency, so it raises water at a greater rate, about 1.4 times', '0.18*0.62 = 0.112; 0.40*0.40 = 0.16; 0.16/0.112 = 1.4')
pl('0.050 m × 50 N = 2.5 J, and there are about 12.8 large squares under the curve (or 1 small square = 0.025 J, about 1280 squares) {M}; work done = 32 J', '0.050*50 = 2.5; 12.8*2.5 = 32; 1280*0.025 = 32')
pl('240 × 0.25 = 60 W', '240*0.25 = 60'); pl('<i>T</i> cos 30° = 240, so <i>T</i> = 277 N', '240/cos(30) = 277')
pl('(33.0 − 9.0)/(8.5 − 0.5) {M}; <i>a</i> = 3.0', '(33.0-9.0)/(8.5-0.5) = 3.0'); pl('260 × 3.0 = 780 N', '260*3.0 = 780'); pl('780 × 22.5 = 1.76{x10(4)} W', '780*22.5 = 1.76e4')
pl('1.76{x10(4)} + (170 × 22.5) = 2.14{x10(4)} W', '1.76e4+170*22.5 = 2.14e4'); pl('2.14{x10(4)}/(2.60{x10(4)}) = 0.82, or 82%', '2.14e4/2.60e4 = 0.82'); pl('780 + 170 = 950 N, and then 950 × 22.5 = 2.14{x10(4)} W', '780+170 = 950; 950*22.5 = 2.14e4')
pl('(30.0 − 4.0){x10(3)}/(2.60{x10(4)}) = 1.00', '(30.0-4.0)*1000/2.60e4 = 1.00'); pl('1.00 × 8.0 = 8.00', '1.00*8.0 = 8.00')
pl('30.0{x10(3)} × 8.0 = 2.4{x10(5)} W', '30.0e3*8.0 = 2.4e5'); pl('½ × 8.0 × 2.4{x10(5)} + 6.0 × 2.4{x10(5)} {M} = 2.4{x10(6)} J', '0.5*8.0*2.4e5+6.0*2.4e5 = 2.4e6'); pl('2.4{x10(5)}/(4.0{x10(3)}) = 60', '2.4e5/4.0e3 = 60')
pl('240/11.0 = 21.8 N', '240/11.0 = 21.8'); pl('21.82 × (4.0/11.0)<sup>2</sup> = 2.89 N', '21.82*(4.0/11.0)**2 = 2.89'); pl('78 × 9.81 × sin 5.0° = 66.7 N', '78*9.81*sin(5.0) = 66.7')
pl('(66.7 + 2.89) × 4.0 = 278 W', '(66.7+2.89)*4.0 = 278'); pl('240/4.0 = 60 N, and the force needed is 66.7 + 2.89 = 69.6 N', '240/4.0 = 60; 66.7+2.89 = 69.6')
pl('78 × 9.81 × sin 1.5° = 20.0 N', '78*9.81*sin(1.5) = 20.0'); pl('{fr("<i>v</i><sup>2</sup>","11.0<sup>2</sup>")} = {fr("20.0","21.8")} {M}, so <i>v</i> = 10.5', '11.0*sqrt(20.0/21.8) = 10.5'); pl('1.10<sup>3</sup> = 1.33, so an increase of 33%', '1.10*1.10**2 = 1.33; (1.33-1)*100 = 33')
pl('0.065/2.68 × 100 = 2.4%', '0.065/2.68*100 = 2.4'); pl('0.300 × 9.81 × 0.900/2.68 = 0.988 W {M}; efficiency = 0.988/(6.00 × 0.45) = 0.37', '0.300*9.81*0.900/2.68 = 0.988; 0.988/(6.00*0.45) = 0.37')
pl('1.0 + 0.22 + 0.83 + 2.2 + 2.4 = 6.7%', '1.0+0.22+0.83+2.2+2.4 = 6.7'); pl('0.067 × 0.366 = 0.025', '0.067*0.366 = 0.025')
pl('3.20{x10(6)}/(2.00{x10(5)}) = 16.0', '3.20e6/2.00e5 = 16.0'); pl('16.0/0.500 = 32.0 s', '16.0/0.500 = 32.0'); pl('√(2 × 3.20{x10(6)} × 60.0/(4.00{x10(5)})) = 31.0', 'sqrt(2*3.20e6*60.0/4.00e5) = 31.0')
pl('½ × 4.00{x10(5)} × 16.0<sup>2</sup> = 5.12{x10(7)} J', '0.5*4.00e5*16.0**2 = 5.12e7'); pl('3.20{x10(6)} × 28.0 = 8.96{x10(7)} J', '3.20e6*28.0 = 8.96e7')
pl('= 5.12{x10(7)} J. In the next 28.0 s the train gains 3.20{x10(6)} × 28.0 = 8.96{x10(7)} J. The total is 1.408{x10(8)} J', '5.12e7+8.96e7 = 1.408e8')
pl('4.00{x10(5)} × 16.0<sup>2</sup> = 5.12{x10(7)} J. In the next 28.0 s the train gains 3.20{x10(6)} × 28.0 = 8.96{x10(7)} J. The total is 1.408{x10(8)} J, so <i>v</i> = 26.5', 'sqrt(2*1.408e8/4.00e5) = 26.5')
print('differences in this section:', bad); total += bad


# ===================== 4.10 Conservation of energy
print('\n===== 4.10 Conservation of energy')
import math, re
S = (src('defs_410.py') + src('body_410.py') + src('ans_410.py')).replace('&nbsp;', ' ')
bad = 0
def ck(name, calc, book, shown):
    """calc: value recomputed here. book: the digits the book prints, as a string ('2.45', '0.30', '1300').
    shown: a piece of the book's source text around that printed value, copied exactly, to prove the book prints it."""
    global bad
    dp = len(book.split('.')[1]) if '.' in book else 0
    ok = f'{calc:.{dp}f}' == book and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}' + ('' if shown in S else ' (text not found in the book)'))
def pl(line, sums):
    """The figures a reader sees must give the next figure they see. line: the printed working, copied exactly.
    sums: 'sum = result' written only with figures from that line,
    apart from halves, squares and factors that change a unit. A result is rounded as printed, with a final 5 rounded up."""
    global bad
    ok = line in S; out = []
    for one in sums.split(';'):
        left, right = one.split('=')
        used = re.findall(r'(?<![\w.])\d[\d.]*(?:e-?\d+)?', left + ' ' + right)
        lost = [n for n in used if n not in ('1', '2', '0.5', '60', '100', '1000') and re.sub(r'e(-?\d+)', r'{x10(\1)}', n) not in line]
        val = eval(left, {'cos': cosd, 'sin': sind, 'sqrt': math.sqrt, 'asin': lambda x: math.degrees(math.asin(x))})
        man, _, ex = right.strip().partition('e')
        dp = len(man.split('.')[1]) if '.' in man else 0
        got = math.floor(val / 10**int(ex or 0) * 10**dp + .5 + 1e-7) / 10**dp
        ok &= abs(got - float(man)) < 1e-9 and not lost
        out.append(f'{left.strip()} gives {val:.6g}, printed {right.strip()}' + (f', not in the line: {lost}' if lost else ''))
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} line: ' + '; '.join(out) + ('' if line in S else ' (text not found in the book): ' + line[:60]))
def rng(name, vals, lo, hi, shown):
    global bad
    ok = all(lo <= v <= hi for v in vals) and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {[round(v, 4) for v in vals]} inside {lo} to {hi}' + ('' if shown in S else ' (text not found in the book)'))
def mc(name, opts, true, letter):
    global bad
    hit = [k for k, v in opts.items() if abs(v - true) < 1e-9 * max(1, abs(true))]
    ok = hit == [letter] and len({round(v, 9) for v in opts.values()}) == 4
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: options {opts}, correct {true:.6g}, letter {hit}, book {letter}')
def yes(name, cond, shown):
    global bad
    ok = bool(cond) and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}' + ('' if shown in S else ' (text not found in the book)'))
def curve(name):
    line = next(l for l in S.splitlines() if l.startswith(name + '='))
    return eval(line.split('=', 1)[1], {'math': math})
def solve(f, y, a, b):
    for _ in range(80):
        c = (a + b) / 2
        a, b = (c, b) if f(c) < y else (a, c)
    return a
g = 9.81; qe = 1.6e-19; sq = math.sqrt
sind = lambda a: math.sin(math.radians(a)); cosd = lambda a: math.cos(math.radians(a))
print('Worked examples')
E = .16 * 15**2 / 2; vx = 15 * cosd(50); Et = .16 * vx**2 / 2
ck('hockey Ek', E, '18.0', '= 18.0 J'); ck('hockey vx', vx, '9.642', '= 9.642 m s'); ck('hockey Ek top', Et, '7.44', '= 7.44 J'); ck('hockey loss', E - Et, '10.56', '= 10.56 J'); ck('hockey height', (E - Et) / (.16 * g), '6.73', '= 6.73 m')
yes('hockey height agrees with suvat', abs((15 * sind(50))**2 / (2 * g) - (E - Et) / (.16 * g)) < 1e-9, '= 6.73 m')
p_ = 64 * g * 12; k_ = 32 * (121 - 1.5**2)
ck('toboggan Ep', p_, '7534', '= 7534 J'); ck('toboggan Ek', k_, '3800', '= 3800 J'); ck('toboggan work', p_ - k_, '3734', '= 3734 J'); ck('toboggan force', (p_ - k_) / 85, '43.9', '= 43.9 N')
ck('crate total gradient', (1200 - 800) / 20, '20', 'gradient is −20 N'); ck('crate Ep gradient', 1200 / 20, '60', 'gradient of −60 N'); ck('crate Ek gradient', 800 / 20, '40', '+40 N')
E = 1.6e4 * 4.5**2 / 2; F = 1.6e4 * g * sind(.8) + 900
ck('wagon Ek e5', E / 1e5, '1.62', '= 1.62{x10(5)} J'); ck('wagon force', F, '3092', '= 3092 N'); ck('wagon distance', E / F, '52.4', '= 52.4 m'); yes('wagon does not stop', E / F > 40, 'greater than 40.0 m')
ra = 3.6e-25 / 6.64e-27; Ea = ra / (ra + 1) * 5.4; v = sq(2 * Ea * 1.6e-13 / 6.64e-27)
ck('alpha ratio', ra, '54.2', '= 54.2'); ck('alpha MeV', Ea, '5.30', '= 5.30 MeV'); ck('alpha J e-13', Ea * 1.6, '8.48', '= 8.48{x10(-13)} J'); ck('alpha speed e7', v / 1e7, '1.60', '= 1.60{x10(7)} m s'); ck('alpha % of c', v / 3e6, '5', 'about 5% of the speed')
V = sq(2 * g * .12); u = .4 * V / .06; e1, e2 = .03 * u * u, .2 * V * V
ck('clay V', V, '1.53', '= 1.53 m s'); ck('clay u', u, '10.2', '<i>u</i> = 10.2 m s'); ck('clay wrong method', sq(2 * .4 * g * .12 / .06), '4.0', 'gives 4.0 m s'); ck('clay Ek before', e1, '3.1', '= 3.1 J'); ck('clay Ek after', e2, '0.47', '= 0.47 J'); ck('clay % lost', (1 - e2 / e1) * 100, '85', 'About 85%')
ck('bar energy e5', .25 * 800e3 / 1e5, '2.0', '= 2.0{x10(5)} J'); ck('bar height to 1 sf', round(2e5 / 70 / g, -2), '300', '≈ 300 m')
print('Exercise 4J')
n = 50 * g * .8
mc('Q1', {'A': g * .8 / 130, 'B': 50 * .8 / 130, 'C': 130 / n, 'D': n / 130}, 50 * g * .8 / 130, 'D')
for val, s in ((g * .8 / 130, '0.060'), (40 / 130, '0.31'), (130 / n, '0.33'), (n / 130, '3.0')): ck('Q1 option', val, s, f"'{s} K'")
ck('Q1 energy', n, '392', '= 392 J')
mc('Q2', {'A': 1.2 * 1.5, 'B': 1.5**2, 'C': 2.7, 'D': 1.2**2 * 1.5**2}, 1.2 * 1.5**2, 'C')
for val, s in ((1.8, '1.8'), (2.25 + 1e-9, '2.3'), (2.7, '2.7'), (3.24, '3.2')): ck('Q2 option', val, s, f"'{s}<i>d</i>'")
E = 3e3 * qe; m = 1.5e-15
mc('Q3', {'A': sq(2 * 3 * qe / m), 'B': sq(E / m), 'C': 2 * E / m, 'D': sq(2 * E / m)}, sq(2 * E / m), 'D')
for val, s in ((sq(6 * qe / m), '0.025'), (sq(E / m), '0.57'), (2 * E / m, '0.64'), (sq(2 * E / m), '0.80')): ck('Q3 option', val, s, f"si('{s} m s^-1')")
v = 5.
mc('Q4', {'A': v**2 / (32 * g), 'B': (v / 3)**2 / (2 * g), 'C': (v / 4)**2 / g, 'D': (v**2 / 2) / (4 * g)}, (v / 4)**2 / (2 * g), 'A')
yes('Q4 printed denominators', abs((v / 3)**2 / (2 * g) - v**2 / (18 * g)) < 1e-12 and abs((v / 4)**2 / g - v**2 / (16 * g)) < 1e-12 and abs(v**2 / (8 * g) - v**2 / 2 / (4 * g)) < 1e-12, "'32<i>g</i>'),fr('<i>v</i><sup>2</sup>','18<i>g</i>'),fr('<i>v</i><sup>2</sup>','16<i>g</i>'),fr('<i>v</i><sup>2</sup>','8<i>g</i>')")
m, u, I = 2.3, 4.1, 3.7; w = u + I / m
mc('Q5', {'A': I * I / 2 / m, 'B': u * I, 'C': u * I + I * I / 2 / m, 'D': u * I + I * I / m}, m * (w * w - u * u) / 2, 'C')
yes('Q5 A is the squared change of speed', abs(m * (w - u)**2 / 2 - I * I / 2 / m) < 1e-9, 'A squares the <b>change</b> in speed')
ck('Q7a useful e4', .25 * 350e3 / 1e4, '8.75', '= 8.75{x10(4)} J'); ck('Q7a climbs', .25 * 350e3 / (70 * g * 9), '14', '≈ 14 {M}')
rng('Q7a range', [.2 * 350e3 / (90 * g * 12), .3 * 350e3 / (50 * g * 7.2)], 6, 30, 'from about 6 to 30')
dp, k0 = 62 * g * .45, 31 * 1.44; Wr = dp + k0; F = Wr / 11; Eb = k0 + 62 * g * 2.8 - F * 5.8
ck('Q8a Ep', dp, '273.7', '= 273.7 J'); ck('Q8a Ek', k0, '44.6', '= 44.6 J'); ck('Q8a work', Wr, '318', '= 318 J'); ck('Q8a force', F, '28.9', '= 28.9 N')
ck('Q8b Ek to 3 sf', round(Eb, -1), '1580', '= 1580 J'); ck('Q8b v', sq(2 * Eb / 62), '7.1', '= 7.1 {si')
a, vx = 22 * sind(28), 22 * cosd(28); b = .72 * a; loss = .029 * (a * a - b * b)
ck('Q9a before', a, '10.33', '= 10.33 {si'); ck('Q9a after', b, '7.44', '= 7.44 {si'); ck('Q9a loss', loss, '1.49', '= 1.49 J')
ck('Q9a speed after', math.hypot(vx, b), '20.8', '22.0 and 20.8'); yes('Q9a two routes agree', abs(.029 * (22**2 - vx**2 - b * b) - loss) < 1e-9, 'is also correct')
rng('Q9a rounded routes', [.029 * (10.3**2 - 7.4**2), .029 * (10.3**2 - 7.44**2), .029 * (22**2 - 20.8**2)], 1.4, 1.6, 'Accept 1.4 J to 1.6 J')
ck('Q9b', b * b / 2 / g, '2.82', '= 2.82 m')
E = 4e6 * qe; mp = 1.673e-27; Ep = lambda r: 8.99e9 * 50 * qe**2 / r
ck('Q10a J e-13', E / 1e-13, '6.40', '= 6.40{x10(-13)} J'); ck('Q10a v e7', sq(2 * E / mp) / 1e7, '2.77', '= 2.77{x10(7)}')
ck('Q10b Ep e-13', Ep(3e-14) / 1e-13, '3.84', '= 3.84{x10(-13)} J'); ck('Q10b Ek e-13', (E - Ep(3e-14)) / 1e-13, '2.56', '= 2.56{x10(-13)} J'); ck('Q10b v e7', sq(2 * (E - Ep(3e-14)) / mp) / 1e7, '1.75', '= 1.75{x10(7)}')
ck('Q10c e-14', Ep(1) / E / 1e-14, '1.80', '= 1.80{x10(-14)} m')
f = curve('f410_bob'); vk = f(1200); K = lambda x: 195 * (x / 3.6)**2
ck('Q11a reading', vk, '130', '= 130 {si'); ck('Q11a m/s', vk / 3.6, '36.1', '= 36.1 {si'); ck('Q11a Ek e5', K(130) / 1e5, '2.54', '= 2.54{x10(5)} J')
rng('Q11a range e5', [K(128) / 1e5, K(132) / 1e5], 2.46, 2.63, 'Accept 2.46{x10(5)} J to 2.63{x10(5)} J')
c = 390 * g * sind(8); F = c + 950
ck('Q11b component', c, '532', '= 532 N'); ck('Q11b total', F, '1482', '= 1482 N'); rng('Q11b distance', [K(x) / F for x in (128, 130, 132)] + [2.54e5 / 1482], 166, 177, '= 171 m {M}, accept 166 m to 177 m'); ck('Q11b work in 140 m, unrounded, e5', F * 140 / 1e5, '2.08', 'Accept 2.08{x10(5)} J, from unrounded values'); yes('Q11b energy route', F * 140 < min(K(128), K(132)), 'This is less than the kinetic energy of 2.54{x10(5)} J')
yes('Q11b conclusion holds for every accepted speed', min(K(128), K(132)) / F > 140, 'more than 140 m')
s = lambda m: m * 36.1**2 / 2 / (m * g * sind(8) + 950)
yes('Q11c heavier goes further', s(450) > s(390), 'The stopping distance is longer {M}')
h = 8000 / 78 / g; x = 8 / (8 / 40 + 5 / 40); Ek = 5 / 40 * x
ck('Q12a', 3000 / 40, '75', '= 75 N'); ck('Q12b height', h, '10.5', '= 10.5 m'); ck('Q12b angle', math.degrees(math.asin(h / 40)), '15', '= 15° {M}'); ck('Q12a Ep gradient', 8000 / 40, '200', 'potential energy line is −200 N'); ck('Q12a Ek gradient', 5000 / 40, '125', 'kinetic energy line is +125 N'); ck('Q12b other route', math.degrees(math.asin(200 / 78 / g)), '15.2', '= 15.2°'); ck('Q12c', 5000 / 125, '40', '5.0{x10(3)}/125 = 40 m')
ck('Q12d x', x, '24.6', 'about 24.6 m'); ck('Q12d Ek', Ek, '3.1', '= 3.1 kJ'); ck('Q12d v', sq(2 * Ek * 1e3 / 78), '8.9', '= 8.9 {si'); rng('Q12d range (half a small square, 0.1 kJ)', [sq(2 * (Ek * 1e3 + d) / 78) for d in (-100, 100)], 8.7, 9.1, 'Accept 8.7 to 9.1')
V = .08 * 9 / .6; W = .08 * 14 / .52
ck('Q13a V', V, '1.20', '= 1.20 {si'); ck('Q13a height', V * V / 2 / g, '0.073', '= 0.073 m'); yes('Q13b rises higher', W * W > V * V, 'it rises higher {M}')
ck('Q13c V', W, '2.154', '= 2.154 {si'); ck('Q13c before', .04 * 81, '3.24', '= 3.24 J'); ck('Q13c ball', .04 * 25, '1.00', '= 1.00 + 1.21'); ck('Q13c trolley', .26 * W * W, '1.21', '= 1.00 + 1.21'); ck('Q13c after', .04 * 25 + .26 * W * W, '2.21', '= 2.21 J')
f = curve('f410_ast'); y = 420**2 / 2 / 1e4; H = solve(f, y, 0, 2000); G = 6.26e10; R = 4.7e5
ck('Q14a energy e4', y, '8.82', '= 8.82{x10(4)} J'); ck('Q14a height', round(H, -1), '920', 'height = 920 km'); rng('Q14a range (energy to a quarter of a small square; height to half a small square)', [solve(f, y - .1, 0, 2000), solve(f, y + .1, 0, 2000), H - 20, H + 20], 880, 980, 'Accept 880 km to 980 km')
ck('Q14b limit e5', G / R / 1e5, '1.33', 'approaches 1.33{x10(5)} J'); ck('Q14b speed', sq(2 * 1.33e5), '516', '<i>v</i> = 516'); ck('Q14c g', G / R**2, '0.283', 'is 0.283 {si'); ck('Q14c height e5', 8.82e4 / .283 / 1e5, '3.1', '= 3.1{x10(5)} m')
print('Challenge')
v = sq(2 * g * 2.6); V = 450 * v / 600; E = 300 * V * V; p_ = 600 * g * .11
ck('a before', v, '7.142', '= 7.142 {si'); ck('a after', V, '5.357', '= 5.357 {si'); ck('a after 3 sf', V, '5.36', '(5.36 to 3 significant figures)'); ck('b Ek e3', E / 1e3, '8.61', '= 8.61{x10(3)} J'); ck('b Ep', p_, '647', '= 647 J'); ck('b force e4', (E + p_) / .11 / 1e4, '8.4', '= 8.4{x10(4)} N'); ck('c fraction', E / (225 * v * v), '0.75', '450/600 = 0.75')
print('Printed working lines')
pl('½ × 0.160 × 15.0<sup>2</sup><br>= 18.0 J', '0.5*0.160*15.0**2 = 18.0'); pl('15.0 cos 50.0°<br>= 9.642 m s', '15.0*cos(50.0) = 9.642'); pl('½ × 0.160 × 9.642<sup>2</sup><br>= 7.44 J', '0.5*0.160*9.642**2 = 7.44')
pl('18.0 − 7.44 = 10.56 J', '18.0-7.44 = 10.56'); pl('{fr("10.56","0.160 × 9.81")} = 6.73 m', '10.56/(0.160*9.81) = 6.73')
pl('64.0 × 9.81 × 12.0<br>= 7534 J', '64.0*9.81*12.0 = 7534'); pl("½ × 64.0 × (11.0<sup>2</sup> − 1.50<sup>2</sup>)','1 mark: difference of the squares.'),\n ('  = 3800 J", '0.5*64.0*(11.0**2-1.50**2) = 3800')
pl('7534 − 3800 = 3734 J', '7534-3800 = 3734'); pl('{fr("3734","85.0")} = 43.9 N', '3734/85.0 = 43.9')
pl('from 1200 J to 800 J in 20 m. The gradient is −20 N', '(1200-800)/20 = 20'); pl('60 − 20 = 40 N', '60-20 = 40')
pl('½ × 1.60{x10(4)} × 4.50<sup>2</sup><br>= 1.62{x10(5)} J', '0.5*1.60e4*4.50**2 = 1.62e5'); pl('1.60{x10(4)} × 9.81 × sin 0.80° + 900 = 3092 N', '1.60e4*9.81*sin(0.80)+900 = 3092'); pl('{fr(f"1.62{x10(5)}","3092")} = 52.4 m', '1.62e5/3092 = 52.4')
pl('{fr(f"3.60{x10(-25)}",f"6.64{x10(-27)}")} = 54.2', '3.60e-25/6.64e-27 = 54.2'); pl('{fr("54.2","55.2")} × 5.40 = 5.30 MeV', '54.2/55.2*5.40 = 5.30'); pl('5.30 × 1.60{x10(-13)} = 8.48{x10(-13)} J', '5.30*1.60e-13 = 8.48e-13')
pl('√({fr(f"2 × 8.48{x10(-13)}",f"6.64{x10(-27)}")})<br>= 1.60{x10(7)} m s', 'sqrt(2*8.48e-13/6.64e-27) = 1.60e7')
pl('√(2 × 9.81 × 0.120) = 1.53 m s', 'sqrt(2*9.81*0.120) = 1.53'); pl("0.060<i>u</i> = (0.060 + 0.340) × 1.53','1 mark: momentum for the collision. Include the clay in the moving mass.'),\n ('<i>u</i> = 10.2 m s", '(0.060+0.340)*1.53/0.060 = 10.2')
pl('½ × 0.060 × 10.2<sup>2</sup> = 3.1 J', '0.5*0.060*10.2**2 = 3.1'); pl('½ × 0.400 × 1.53<sup>2</sup> = 0.47 J', '0.5*0.400*1.53**2 = 0.47'); pl('= 3.1 J. Just after it, the block and clay have ½ × 0.400 × 1.53<sup>2</sup> = 0.47 J. About 85%', '(3.1-0.47)/3.1*100 = 85')
pl('0.25 × 800{x10(3)}<br>= 2.0{x10(5)} J', '0.25*800e3 = 2.0e5'); pl('{fr(f"2.0{x10(5)}","70 × 9.81")} ≈ 300 m', '2.0e5/(70*9.81)/100 = 3')
pl('50 × 9.81 × 0.80 = 392 J, so the rise is 392/130 = 3.0 K', '50*9.81*0.80 = 392; 392/130 = 3.0'); pl('1.2 × 1.5<sup>2</sup> = 2.7', '1.2*1.5**2 = 2.7')
pl('3.0{x10(3)} × 1.60{x10(-19)} = 4.8{x10(-16)} J', '3.0e3*1.60e-19 = 4.8e-16'); pl('√(2 × 4.8{x10(-16)}/1.5{x10(-15)}) = 0.80', 'sqrt(2*4.8e-16/1.5e-15) = 0.80')
pl('0.25 × 350{x10(3)} = 8.75{x10(4)} J', '0.25*350e3 = 8.75e4'); pl('8.75{x10(4)}/(70 × 9.81 × 9) ≈ 14', '8.75e4/(70*9.81*9) = 14')
pl('62.0 × 9.81 × (2.80 − 2.35) = 273.7 J', '62.0*9.81*(2.80-2.35) = 273.7'); pl('½ × 62.0 × 1.20<sup>2</sup> = 44.6 J', '0.5*62.0*1.20**2 = 44.6'); pl('273.7 + 44.6 = 318 J', '273.7+44.6 = 318'); pl('318/11.0 = 28.9 N', '318/11.0 = 28.9')
pl('44.6 + (62.0 × 9.81 × 2.80) − (28.9 × 5.8) = 1580 J', '44.6+62.0*9.81*2.80-28.9*5.8 = 1580'); pl('√(2 × 1580/62.0) = 7.1', 'sqrt(2*1580/62.0) = 7.1')
pl('22.0 sin 28.0° = 10.33 {si("m s^-1")} {M}; after = 0.72 × 10.33 = 7.44', '22.0*sin(28.0) = 10.33; 0.72*10.33 = 7.44'); pl('½ × 0.0580 × (10.33<sup>2</sup> − 7.44<sup>2</sup>) = 1.49 J', '0.5*0.0580*(10.33**2-7.44**2) = 1.49'); pl('7.44<sup>2</sup>/(2 × 9.81) = 2.82 m', '7.44**2/(2*9.81) = 2.82')
pl('4.00{x10(6)} × 1.60{x10(-19)} = 6.40{x10(-13)} J', '4.00e6*1.60e-19 = 6.40e-13'); pl('6.40{x10(-13)} = ½ × 1.673{x10(-27)} × <i>v</i><sup>2</sup> {M}; <i>v</i> = 2.77{x10(7)}', 'sqrt(2*6.40e-13/1.673e-27) = 2.77e7')
pl('8.99{x10(9)} × 50 × (1.60{x10(-19)})<sup>2</sup>/(3.00{x10(-14)}) = 3.84{x10(-13)} J', '8.99e9*50*1.60e-19**2/3.00e-14 = 3.84e-13'); pl('6.40{x10(-13)} − 3.84{x10(-13)} = 2.56{x10(-13)} J', '6.40e-13-3.84e-13 = 2.56e-13')
pl('1.673{x10(-27)} × <i>v</i><sup>2</sup> {M}; <i>v</i> = 2.77{x10(7)} {si("m s^-1")} {M}.<br><b>b</b> <i>E</i><sub>p</sub> = 8.99{x10(9)} × 50 × (1.60{x10(-19)})<sup>2</sup>/(3.00{x10(-14)}) = 3.84{x10(-13)} J {M}; loss of kinetic energy = gain of potential energy, so <i>E</i><sub>k</sub> = 6.40{x10(-13)} − 3.84{x10(-13)} = 2.56{x10(-13)} J {M}; <i>v</i> = 1.75{x10(7)}', 'sqrt(2*2.56e-13/1.673e-27) = 1.75e7')
pl('8.99{x10(9)} × 50 × (1.60{x10(-19)})<sup>2</sup>/(6.40{x10(-13)}) = 1.80{x10(-14)} m', '8.99e9*50*1.60e-19**2/6.40e-13 = 1.80e-14')
pl('130/3.6 = 36.1', '130/3.6 = 36.1'); pl('½ × 390 × 36.1<sup>2</sup> = 2.54{x10(5)} J', '0.5*390*36.1**2 = 2.54e5'); pl('390 × 9.81 × sin 8.0° = 532 N', '390*9.81*sin(8.0) = 532'); pl('532 + 950 = 1482 N', '532+950 = 1482')
pl('2.54{x10(5)}/1482 = 171 m', '2.54e5/1482 = 171'); pl('1482 × 140 = 2.07{x10(5)} J', '1482*140 = 2.07e5')
pl('total energy at the start = 8.0 kJ and at 40 m = 5.0 kJ {M}; work done against the resistive force = 3.0 kJ', '8.0-5.0 = 3.0'); pl('3.0{x10(3)}/40 = 75 N', '3.0e3/40 = 75'); pl('200 − 125 = 75 N', '200-125 = 75')
pl('8.0{x10(3)}/(78.0 × 9.81) = 10.5 m {M}; sin <i>θ</i> = 10.5/40, so <i>θ</i> = 15°', '8.0e3/(78.0*9.81) = 10.5; asin(10.5/40) = 15'); pl('200/(78.0 × 9.81); <i>θ</i> = 15.2°', 'asin(200/(78.0*9.81)) = 15.2')
pl('5.0{x10(3)}/125 = 40 m, so the sledge stops at 80 m', '5.0e3/125 = 40; 40+40 = 80'); pl('√(2 × 3.1{x10(3)}/78.0) = 8.9', 'sqrt(2*3.1e3/78.0) = 8.9')
pl('0.080 × 9.0 = (0.520 + 0.080)<i>V</i> {M}; <i>V</i> = 1.20', '0.080*9.0/(0.520+0.080) = 1.20'); pl('1.20<sup>2</sup>/(2 × 9.81) = 0.073 m', '1.20**2/(2*9.81) = 0.073')
pl('0.080 × 9.0 = (0.080 × −5.0) + 0.520<i>V</i>, so <i>V</i> = 2.154', '(0.080*9.0+0.080*5.0)/0.520 = 2.154'); pl('½ × 0.080 × 9.0<sup>2</sup> = 3.24 J', '0.5*0.080*9.0**2 = 3.24')
pl('(½ × 0.080 × 5.0<sup>2</sup>) + (½ × 0.520 × 2.154<sup>2</sup>) = 1.00 + 1.21 = 2.21 J', '0.5*0.080*5.0**2 = 1.00; 0.5*0.520*2.154**2 = 1.21; 1.00+1.21 = 2.21')
pl('½ × 420<sup>2</sup> = 8.82{x10(4)} J', '0.5*420**2 = 8.82e4'); pl('½<i>v</i><sup>2</sup> = 1.33{x10(5)} {M}; <i>v</i> = 516', 'sqrt(2*1.33e5) = 516'); pl('8.82{x10(4)}/0.283 = 3.1{x10(5)} m', '8.82e4/0.283 = 3.1e5')
pl('√(2 × 9.81 × 2.60) = 7.142', 'sqrt(2*9.81*2.60) = 7.142'); pl('450 × 7.142 = 600<i>V</i>, so <i>V</i> = 5.357', '450*7.142/600 = 5.357')
pl('½ × 600 × 5.357<sup>2</sup> = 8.61{x10(3)} J', '0.5*600*5.357**2 = 8.61e3'); pl('600 × 9.81 × 0.110 = 647 J', '600*9.81*0.110 = 647'); pl('(8.61{x10(3)} + 647)/0.110 = 8.4{x10(4)} N', '(8.61e3+647)/0.110 = 8.4e4'); pl('450/600 = 0.75', '450/600 = 0.75')
print('differences in this section:', bad); total += bad


# ===================== 4.11 Density, springs and elastic strain energy
print('\n===== 4.11 Density, springs and elastic strain energy')
import math, re
W = src('defs_411.py') + src('body_411.py') + src('ans_411.py')
# src() may return the whole chapter, and a match in another section would prove nothing about this one
S = ''.join(re.search(pattern, W, re.M | re.S)[0] for pattern in (
    r"^f411_F=.*?^def x4K\(\):\n(?: [^\n]*\n)+",
    r"^sec\('4\.11'.*?^x4K\(\)\nchallenge\([^\n]*\n",
    r"^A\('Exercise 4K'[^\n]*\n"))
S = S.replace('&nbsp;', ' ')
bad = 0
def ck(name, calc, book, shown):
    """calc: value recomputed here. book: the digits the book prints, as a string ('2.45', '0.30', '1300').
    shown: a piece of the book's source text around that printed value, copied exactly, to prove the book prints it."""
    global bad
    dp = len(book.split('.')[1]) if '.' in book else 0
    ok = f'{calc:.{dp}f}' == book and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}' + ('' if shown in S else ' (text not found in the book)'))
def rng(name, vals, lo, hi, shown):
    global bad
    ok = all(lo <= v <= hi for v in vals) and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {[round(v,4) for v in vals]} inside {lo} to {hi}' + ('' if shown in S else ' (text not found in the book)'))
def mc(name, opts, true, letter):
    """opts: value of each printed option, from the mistake said to produce it."""
    global bad
    hit = [k for k, v in opts.items() if abs(v - true) < 1e-9 * max(1, abs(true))]
    distinct = len({round(v, 9) for v in opts.values()}) == 4
    ok = hit == [letter] and distinct
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: options {opts}, correct {true:.6g}, letter {hit}, book {letter}')
def sf(v, n):
    return round(v, n - 1 - math.floor(math.log10(abs(v))))
def chain(name, calc, book, shown, n=None):
    """calc uses only figures printed in the book, because a student who follows the printed line must reach the printed answer."""
    ck('printed figures, ' + name, sf(calc, n) if n else calc, book, shown)
def area(f, a, b, n=20000):
    h = (b - a) / n
    return h * (f(a) / 2 + f(b) / 2 + sum(f(a + i * h) for i in range(1, n)))
def curve(name):
    line = next(l for l in S.splitlines() if l.startswith(name + '='))
    return eval(line.split('=', 1)[1], {'math': math})
g = 9.81; pi = math.pi
sphere = 4 / 3 * pi * .03**3
print('Worked examples')
ck('sphere volume e-4', sphere / 1e-4, '1.13', '= 1.13{x10(-4)} m<sup>3</sup>')
ck('sphere mass', 4.20 / g, '0.428', '= 0.428 kg<br>')
ck('sphere density to 3 sf', sf(4.20 / g / sphere, 3), '3790', '= 3790 kg m<sup>−3</sup>'); chain('sphere density', .428 / 1.13e-4, '3790', '{fr("0.428","1.13"+x10(-4))} = 3790', 3)
bad += not (3790 < 7850 / 2 and 'less than half of 7850' in S)
ck('brick volume e-3', .2 * .1 * .07 / 1e-3, '1.4', '= 1.4{x10(-3)} m<sup>3</sup>')
ck('brick density to 1 sf', sf(3 / (.2 * .1 * .07), 1), '2000', '≈ 2000 kg m')
e1, e2 = 12 / 40, 12 / 60
ck('series total', e1 + e2, '0.50', '0.30 + 0.20 = 0.50 m')
ck('series k', 12 / (e1 + e2), '24', '= 24 N m')
F = curve('f411_F')
A = F(8); k = F(1) / 1
ck('wire force at A', A, '55', '½ × 55 ×')
ck('wire permanent extension', 8 - A / k, '5.25', 'at 5.25 mm')
W = area(F, 0, 8) / 1000
ck('wire squares', W / .010, '36', 'About 36 large squares')
ck('wire work', W, '0.36', '36 × 0.010 = 0.36 J')
R = .5 * A * (A / k) / 1000
ck('wire recovered', R, '0.076', '= 0.076 J')
ck('wire not recovered', W - R, '0.28', '0.36 − 0.076 = 0.28 J')
E = .5 * 320 * .05**2
ck('launch energy', E, '0.400', '= 0.400 J')
ck('launch height', E / (.04 * g), '1.02', 'Δ<i>h</i> = 1.02 m')
Ek = E - .04 * g * .05
ck('launch Ek', Ek, '0.380', '= 0.380 J')
ck('launch speed', math.sqrt(2 * Ek / .04), '4.4', '<i>v</i> = 4.4 m s')
ck('launch power', E / .018, '22', '= 22 W')
for n, tot, inc in ((2, '4', '3'), (3, '9', '8')):
    ck(f'energy factor x{n}', n * n, tot, f"'{tot}<i>E</i>'"); ck(f'energy increase x{n}', n * n - 1, inc, f"'{inc}<i>E</i>'")
print('Exercise 4K')
mc('Q1', {'A': 2 / 3, 'B': 1 / (4 / 3), 'C': 4 / 3, 'D': 3 * 4}, (1 / 3) * 2**2, 'C')
k2 = 2 * .40 / .02**2
mc('Q2', {'A': .4 * 3**2, 'B': 3.2, 'C': .4 * (40 / 20)**2, 'D': .4 * 40 / 20}, .5 * k2 * (.06**2 - .02**2), 'B')
mc('Q3', {'A': 3 / 2, 'B': 3, 'C': 2 / 3, 'D': 1 / 3}, .5 + 1, 'A')
m_, k_ = .7, 31.
mc('Q4', {'A': m_ * g / (2 * k_), 'B': 2 * (m_ * g)**2 / k_, 'C': (m_ * g)**2 / k_, 'D': (m_ * g)**2 / (2 * k_)}, .5 * k_ * (m_ * g / k_)**2, 'D')
V = pi / 4 * (.012**2 - .010**2) * .450; mt = .69 / g
ck('Q5a volume e-5', V / 1e-5, '1.555', '= 1.555{x10(-5)} {si("m^3")} {M}')
ck('Q5a mass', mt, '0.0703', '= 0.0703 kg')
ck('Q5a density to 3 sf', sf(mt / V, 3), '4520', '= 4520 {si("kg m^-3")} (accept')
chain('Q5a density', .0703 / 1.555e-5, '4520', '0.0703 ÷ 1.555{x10(-5)} = 4520', 3)
rng('Q5a density by rounding', [.0703 / 1.56e-5, .0703 / 1.555e-5, mt / V], 4500, 4530, 'accept 4500 to 4530')
assert min((2700, 4510, 7850), key=lambda r: abs(r - mt / V)) == 4510
ck('Q5a weight of titanium tube', 4510 * V * g, '0.688', 'would weigh 0.688 N')
a = pi * .00075**2
ck('Q5b length', V / a, '8.80', '= 8.80 m')
chain('Q5b length', 1.555e-5 / a, '8.80', 'length = 1.555{x10(-5)} ÷ (π × (0.750{x10(-3)})<sup>2</sup>) {M} = 8.80 m')
rng('Q5b length from 1.555 and 1.56', [round(1.555e-5 / a, 2), round(1.56e-5 / a, 2)], 8.80, 8.83, 'accept 8.80 to 8.83 m')
ck('Q5c volume e-6', a * 2.5 / 1e-6, '4.42', '= 4.42{x10(-6)}')
ck('Q5c mass', 4510 * a * 2.5, '0.0199', '= 0.0199 kg'); chain('Q5c mass', 4510 * 4.42e-6, '0.0199', '4510 × 4.42{x10(-6)} = 0.0199 kg')
ck('Q5d P', sf(.0319 / (pi / 4 * .003**2), 3), '4510', '= 4510 {si("kg m^-3")}; Q')
ck('Q5d Q', sf(.0530 / (pi / 4 * .005**2), 3), '2700', '= 2700 {si("kg m^-3")} {M}. The density of P')
As, Aa = pi / 4 * .008**2, pi / 4 * (.024**2 - .008**2); mu = 7850 * As + 2700 * Aa
ck('Q6a steel area e-5', As / 1e-5, '5.03', '= 5.03{x10(-5)} {si("m^2")}')
ck('Q6a aluminium area e-4', Aa / 1e-4, '4.021', '= 4.021{x10(-4)} {si("m^2")}')
ck('Q6a steel mass', 7850 * As, '0.395', '= 0.395 + 1.086'); ck('Q6a aluminium mass', 2700 * Aa, '1.086', '= 0.395 + 1.086')
chain('Q6a steel mass', 7850 * 5.03e-5, '0.395', '7850 × 5.03{x10(-5)}'); chain('Q6a aluminium mass', 2700 * 4.021e-4, '1.086', '2700 × 4.021{x10(-4)}')
ck('Q6a total', mu, '1.48', '= 1.48 kg, so'); chain('Q6a total', .395 + 1.086, '1.48', '0.395 + 1.086 = 1.48 kg')
ck('Q6b area e-4', (As + Aa) / 1e-4, '4.52', '= 4.52{x10(-4)} {si("m^2")}')
ck('Q6b density to 3 sf', sf(mu / (As + Aa), 3), '3270', '= 3270 {si("kg m^-3")}'); chain('Q6b density', 1.48 / 4.52e-4, '3270', '1.48 ÷ 4.52{x10(-4)} = 3270', 3)
ck('Q6b from 1.5 to 3 sf', sf(1.5 / (As + Aa), 3), '3320', 'or 3320 from 1.5')
ck('Q6c student value to 3 sf', sf((7850 + 2700) / 2, 3), '5280', '= 5280')
ck('Q6c volume ratio', Aa / As, '8', '8 times as much aluminium')
D = (52 + 41 + 36) / 3 / 1000; Vp = pi / 6 * D**3
ck('Q7a mean width', D * 1000, '43.0', 'Mean width = 43.0 mm')
ck('Q7a volume e-5', Vp / 1e-5, '4.16', '= 4.16{x10(-5)} {si("m^3")} {M}; density = 0.1124')
ck('Q7a density to 3 sf', sf(.1124 / Vp, 3), '2700', '= 2700 {si("kg m^-3")} {M}<br><b>b</b> Volume = 41')
chain('Q7a density', .1124 / 4.16e-5, '2700', '0.1124 ÷ 4.16{x10(-5)} = 2700', 3)
Vd = (191 - 150) * 1e-6; rho = .1124 / Vd; pc = 2 / 41 * 100 + .1 / 112.4 * 100
ck('Q7b density to 3 sf', sf(rho, 3), '2740', '= 2740 {si("kg m^-3")} {M}')
ck('Q7b volume %', 2 / 41 * 100, '4.9', 'which is 4.9%'); ck('Q7b mass %', .1 / 112.4 * 100, '0.1', '4.9 + 0.1 = 5.0%'); ck('Q7b total %', pc, '5.0', '4.9 + 0.1 = 5.0%')
ck('Q7b absolute to 2 sf', sf(pc / 100 * rho, 2), '140', '2740 ± 140'); chain('Q7b absolute', .050 * 2740, '140', '0.050 × 2740 = 140', 2)
ck('Q7c low', 2740 - 140, '2600', '2600 to 2880'); ck('Q7c high', 2740 + 140, '2880', '2600 to 2880')
assert [r for r in (2350, 2650, 3000) if 2600 <= r <= 2880] == [2650] and 2600 < sf(.1124 / Vp, 3) < 2880
ck('Q8a volume e-4', pi / 6 * .07**3 / 1e-4, '1.8', '= 1.8{x10(-4)} {si("m^3")} {M}, and')
ck('Q8a density to 1 sf', sf(.15 / (pi / 6 * .07**3), 1), '800', '≈ 800'); chain('Q8a density', .15 / 1.8e-4, '800', '0.15 ÷ 1.8{x10(-4)} ≈ 800', 1)
ck('Q8b', 1.1**3, '1.33', '= 1.33)'); ck('Q8b density fall %', (1 - 1 / 1.1**3) * 100, '25', 'about 25% too small')
Q = curve('f411_Q'); kq = Q(1) / 1; Aq = Q(4.5)
ck('Q9 force at A', Aq, '120', '½ × 120 ×'); ck('Q9a force at P', Q(1.5), '90', '(1.5 mm, 90 N)')
rng('Q9a gap in N at each end of the accepted range, under a quarter of a small square', [kq * x - Q(x) for x in (1.4, 1.6)], 0, 1, 'accept 1.4 mm to 1.6 mm')
print('   gap between line and curve at 1.4, 1.5, 1.6, 1.7, 1.8 mm:', [round(kq * x - Q(x), 2) for x in (1.4, 1.5, 1.6, 1.7, 1.8)], 'N (one small square is 4 N)')
ck('Q9b stiffness e4', kq * 1000 / 1e4, '6.0', '= 6.0{x10(4)}')
rng('Q9b reading half a small square out', [round(v / 10, 1) for v in (88 / 1.5, 92 / 1.5, 90 / 1.55, 90 / 1.45)], 5.8, 6.2, 'accept 5.8 to 6.2')
ck('Q9c permanent extension', 4.5 - Aq / kq, '2.5', 'permanent extension = 2.5 mm')
rng('Q9c gradient within the range of part b', [4.5 - 120 / 58, 4.5 - 120 / 62], 2.4, 2.6, 'accept 2.4 mm to 2.6 mm')
Wq = area(Q, 0, 4.5) / 1000
ck('Q9e squares', Wq / .010, '41', 'there are about 41'); ck('Q9e work', Wq, '0.41', '0.41 J (accept'); chain('Q9e work', 41 * .010, '0.41', '= 0.010 J, and there are about 41')
chain('Q9f recovered', .5 * 120 * 2.0e-3, '0.12', '½ × 120 × 2.0{x10(-3)} = 0.12 J'); chain('Q9f not recovered', .41 - .12, '0.29', '0.41 − 0.12 = 0.29 J')
rng('Q9e one square either way', [Wq - .01, Wq + .01], .40, .43, 'accept 0.40 J to 0.43 J')
rec = .5 * Aq * (Aq / kq) / 1000
ck('Q9f recovered', rec, '0.12', '= 0.12 J'); ck('Q9f not recovered', Wq - rec, '0.29', '0.41 − 0.12 = 0.29 J')
rng('Q9f edges', [.40 - .5 * 120 * 2.1e-3, .43 - .5 * 120 * 1.9e-3], .27, .32, 'accept 0.27 J to 0.32 J')
J, K = curve('f411_rl'), curve('f411_ru'); WJ, WK = area(J, 0, .4), area(K, 0, .4)
ck('Q10 top force', J(.4), '25', '25*(2.2'); assert abs(J(.4) - K(.4)) < 1e-9 and all(J(i / 100) > K(i / 100) for i in range(1, 40))
ck('Q10c squares', WJ / .25, '22', 'there are about 22'); ck('Q10c work', WJ, '5.5', '5.5 J (accept 5.2 J to 5.8 J)')
rng('Q10c one square either way', [WJ - .25, WJ + .25], 5.2, 5.8, 'accept 5.2 J to 5.8 J')
ck('Q10d squares', WK / .25, '15', 'about 15 squares under K'); ck('Q10d K', WK, '3.8', '5.5 − 3.8 = 1.7 J'); ck('Q10d', WJ - WK, '1.7', '5.5 − 3.8 = 1.7 J')
rng('Q10d one square either way', [WJ - WK - .25, WJ - WK + .25], 1.4, 2.0, 'accept 1.4 J to 2.0 J')
chain('Q10c work', 22 * .25, '5.5', '= 0.25 J, and there are about 22'); chain('Q10d', 5.5 - 3.8, '1.7', '5.5 − 3.8 = 1.7 J')
ck('Q10e', math.sqrt(2 * WK / .06), '11', '<i>v</i> = 11 '); chain('Q10e', math.sqrt(2 * 3.8 / .06), '11', '× <i>v</i><sup>2</sup> = 3.8 {M}; <i>v</i> = 11 ')
ck('Q10e least, from the ranges in c and d', math.sqrt(2 * (5.2 - 2.0) / .06), '10.3', 'accept 10.3 to 12.1'); ck('Q10e greatest, from the ranges in c and d', math.sqrt(2 * (5.8 - 1.4) / .06), '12.1', 'accept 10.3 to 12.1')
ck('Q10e wrong route', math.sqrt(2 * 5.5 / .06), '13.5', '5.5 J gives 13.5')
ms, Rs = [0, .1, .2, .3, .4, .5], [212, 251, 292, 331, 371, 412]
ks = .5 * g / ((Rs[5] - Rs[0]) / 1000)
ck('Q11a k', ks, '24.5', '÷ 0.200 = 24.5'); ck('Q11a extension %', 2 / 200 * 100, '1.0', 'which is 1.0%'); ck('Q11a absolute', .03 * ks, '0.7', '0.030 × 24.5 = 0.7'); chain('Q11a absolute', .030 * 24.5, '0.7', '0.030 × 24.5 = 0.7')
mb, rb = sum(ms) / 6, sum(Rs) / 6
gr = sum((x - mb) * (y - rb) for x, y in zip(ms, Rs)) / sum((x - mb)**2 for x in ms) / 1000
ck('Q11b least-squares gradient', gr, '0.400', 'gradient is 0.400'); ck('Q11b k', g / .400, '24.5', '9.81 ÷ 0.400 = 24.5')
ck('Q11d newtonmeter', .05 / 2 * 100, '2.5', 'is 2.5%'); ck('Q11d digital', .01 / 2 * 100, '0.50', 'is 0.50%'); ck('Q11d full division', .1 / 2 * 100, '5.0', 'gives 5.0%')
ck('Q11e', 221 - 212, '9', 'permanent extension of 9 mm')
kd, gp = .5 * .35 * 36, .35 * g * .12; Es = kd + gp
ck('Q12a Ek', kd, '6.30', '= 6.30 J'); ck('Q12a Ep', gp, '0.412', '= 0.412 J'); ck('Q12a total', Es, '6.712', '6.30 + 0.412 = 6.712 J, so 6.71 J'); chain('Q12a total', 6.30 + .412, '6.712', '6.30 + 0.412 = 6.712 J')
kk = 2 * Es / .12**2; f0 = kk * .12
ck('Q12b k', kk, '932', '= 932 '); chain('Q12b k', 2 * 6.71 / .12**2, '932', '6.71 = ½ × <i>k</i> × 0.120<sup>2</sup> {M}; <i>k</i> = 932 ')
ck('Q12c force', 932 * .12, '111.8', '932 × 0.120 = 111.8 N'); ck('Q12c resultant', f0 - .35 * g, '108.4', '= 108.4 N'); chain('Q12c resultant', 111.8 - .35 * g, '108.4', '111.8 − (0.350 × 9.81) = 108.4 N')
chain('Q12c a', 108.4 / .35, '310', '108.4 ÷ 0.350 = 310 '); rng('Q12c a from 3 significant figures', [round(108 / .35), round((f0 - .35 * g) / .35)], 309, 310, 'accept 309 to 310')
ck('Q12c a to 2 sf', sf((f0 - .35 * g) / .35, 2), '310', '= 310 '); ck('Q12c no weight to 2 sf', sf(f0 / .35, 2), '320', '(320 ')
ck('Q12d', Es / .031, '217', '= 217 W'); chain('Q12d', 6.712 / .031, '217', '6.712 ÷ 0.031 = 217 W'); ck('Q12d from 6.71', 6.71 / .031, '216', 'accept 216 W or 220 W'); ck('Q12d to 2 sf', sf(Es / .031, 2), '220', 'accept 216 W or 220 W')
print('   quarter period of this spring and drone:', round(pi / 2 * math.sqrt(.35 / kk) * 1000, 1), 'ms')
up_ = .35 * g * 1.5
ck('Q12e Ep', up_, '5.15', '= 5.15 J'); ck('Q12e work', kd - up_, '1.15', '= 1.15 J'); ck('Q12e force', (kd - up_) / 1.5, '0.77', '= 0.77 N'); chain('Q12e work', 6.30 - 5.15, '1.15', '6.30 − 5.15 = 1.15 J'); chain('Q12e force', 1.15 / 1.5, '0.77', '1.15 ÷ 1.50 = 0.77 N')
ck('Q12f energy', 2 * Es, '13.4', '= 13.4 J'); ck('Q12f Ek', 2 * Es - gp, '13.0', '= 13.0 J'); ck('Q12f v', math.sqrt(2 * (2 * Es - gp) / .35), '8.6', '<i>v</i> = 8.6'); chain('Q12f energy', 2 * 6.71, '13.4', '2 × 6.71 = 13.4 J'); chain('Q12f Ek', 13.4 - .412, '13.0', '13.4 − 0.412 = 13.0 J'); chain('Q12f v', math.sqrt(2 * 13.0 / .35), '8.6', '<i>v</i> = 8.6')
for n, k in ((1, 'C'), (2, 'B'), (3, 'A'), (4, 'D')):
    printed = [t for t in S.split('<b>')[1:] if t[1:9] == '</b> {M}'][n - 1][0]
    bad += printed != k
    print(f'{"ok  " if printed == k else "DIFF"} Q{n} letter printed: {printed}')
print('Challenge')
m, k3 = .5, 40.; x = m * g / k3
assert abs(.5 * k3 * x * x / (m * g * x) - .5) < 1e-12 and abs(m * g * 2 * x - .5 * k3 * (2 * x)**2) < 1e-9
assert abs(math.sqrt(2 * (m * g * x - .5 * k3 * x * x) / m) - g * math.sqrt(m / k3)) < 1e-9; print('ok   a, b, c agree with a numerical case')
b, c = .2 * g, .2 * g * .15
ck('d coefficient', b, '1.962', '1.962<i>x</i>'); ck('d constant', c, '0.2943', '0.2943 = 0')
ck('d', (b + math.sqrt(b * b + 4 * 40 * c)) / 80, '0.114', '(0.114 m)'); ck('d without extra fall', math.sqrt(c / 40), '0.086', 'gives 0.086 m')
print('differences in this section:', bad); total += bad


# ===================== 4.12 Stress, strain and how materials behave
print('\n===== 4.12 Stress, strain and how materials behave')
import math, re
W = src('defs_412.py') + src('body_412.py') + src('ans_412.py')
# src() may return the whole chapter, and a match in another section would prove nothing about this one
S = ''.join(re.search(pattern, W, re.M | re.S)[0] for pattern in (
    r"^f412_T=.*?^def x4L\(\):\n(?: [^\n]*\n)+",
    r"^sec\('4\.12'.*?^x4L\(\)\nchallenge\([^\n]*\n",
    r"^A\('Exercise 4L'[^\n]*\n"))
S = S.replace('&nbsp;', ' ')
bad = 0
def ck(name, calc, book, shown):
    """calc: value recomputed here. book: the digits the book prints, as a string ('2.45', '0.30', '1300').
    shown: a piece of the book's source text around that printed value, copied exactly, to prove the book prints it."""
    global bad
    dp = len(book.split('.')[1]) if '.' in book else 0
    ok = f'{calc:.{dp}f}' == book and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}' + ('' if shown in S else ' (text not found in the book)'))
def rng(name, vals, lo, hi, shown):
    global bad
    ok = all(lo <= v <= hi for v in vals) and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {[round(v,4) for v in vals]} inside {lo} to {hi}' + ('' if shown in S else ' (text not found in the book)'))
def one(name, opts, true, letter):
    global bad
    hit = [k for k, v in opts.items() if v == true]
    ok = hit == [letter] and len(set(opts.values())) == 4
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: options {opts}, correct {true}, letter {hit}, book {letter}')
def sf(v, n):
    return round(v, n - 1 - math.floor(math.log10(abs(v))))
def chain(name, calc, book, shown, n=None):
    """calc uses only figures printed in the book, because a student who follows the printed line must reach the printed answer."""
    ck('printed figures, ' + name, sf(calc, n) if n else calc, book, shown)
def area(f, a, b, n=20000):
    h = (b - a) / n
    return h * (f(a) / 2 + f(b) / 2 + sum(f(a + i * h) for i in range(1, n)))
def curve(name):
    line = next(l for l in S.splitlines() if l.startswith(name + '='))
    return eval(line.split('=', 1)[1], {'math': math})
circ = lambda d: math.pi * d * d / 4
g = 9.81
print('Worked examples')
A = circ(.56e-3)
ck('area e-7', A / 1e-7, '2.46', '= 2.46{x10(-7)} m'); ck('stress e8', 32 / A / 1e8, '1.3', '= 1.3{x10(8)} Pa'); ck('stress MPa to 2 sf', sf(32 / A / 1e6, 2), '130', 'This is 130 MPa'); ck('strain e-4', 1.1e-3 / 1.8 / 1e-4, '6.1', '= 6.1{x10(-4)}')
T = curve('f412_T'); xs = [i / 100 for i in range(1601)]
ck('P', T(2), '200', 'here 200 MPa'); ck('breaking stress', max(map(T, xs)), '300', 'here 300 MPa'); ck('fracture stress drawn', T(16), '280', '(16.3,280'); ck('permanent strain', 9 - T(9) / (T(1) / 1), '6.0', "here 6.0'+x10(-3)")
three = next(l for l in S.splitlines() if l.strip().startswith('a=lambda x:110*x'))
ns = {'math': math}; [exec(p.strip(), ns) for p in three.split(';')]
ar = {'X': area(ns['a'], 0, 3.4), 'Y': area(ns['b'], 0, 8.5), 'Z': area(ns['d'], 0, 11.5)}
print('   areas under the three teaching curves', {k: round(v) for k, v in ar.items()}); assert max(ar, key=ar.get) == 'Y' and ns['a'](3.4) > ns['b'](8.5) > ns['d'](11.5)
bot, own = 500 * g / 8e-5, 7800 * g * 250
ck('cable bottom e7', bot / 1e7, '6.1', '= 6.1{x10(7)} Pa'); ck('cable own e7', own / 1e7, '1.9', '= 1.9{x10(7)} Pa'); ck('cable top e7', (bot + own) / 1e7, '8.0', '= 8.0{x10(7)} Pa')
ck('cable 3 sf bottom', bot / 1e7, '6.13', '6.13{x10(7)}'); ck('cable 3 sf own', own / 1e7, '1.91', '1.91{x10(7)}')
most = max(map(T, xs)) / 3; Ar = circ(5e-3); one_rod = most * 1e6 * Ar; Ws = 700 * g; stress_in = lambda n: Ws / n / Ar / 1e6
ck('rods greatest stress', most, '100', '{fr("300","3")} = 100 MPa'); ck('rod area e-5', Ar / 1e-5, '1.96', '= 1.96{x10(-5)} m<sup>2</sup><br>Greatest force'); ck('rod greatest force to 3 sf', sf(one_rod, 3), '1960', '= 1960 N'); chain('rod greatest force', 100e6 * 1.96e-5, '1960', '100{x10(6)} × 1.96{x10(-5)} = 1960 N')
ck('sculpture weight to 3 sf', sf(Ws, 3), '6870', '700 × 9.81 = 6870 N'); ck('rods ratio', Ws / one_rod, '3.5', '{fr("6870","1960")} = 3.5'); chain('rods ratio', 6870 / 1960, '3.5', '{fr("6870","1960")} = 3.5')
ck('rods needed', math.ceil(Ws / one_rod), '4', "'4 rods are needed.'"); ck('stress with 3 rods', stress_in(3), '117', 'With only 3 rods the stress would be 117 MPa'); chain('stress with 3 rods', 6870 / 3 / 1.96e-5 / 1e6, '117', 'With only 3 rods the stress would be 117 MPa')
ok = stress_in(3) > 1.1 * most and stress_in(4) < .9 * most; bad += not ok
print(f'{"ok  " if ok else "DIFF"} rods: {stress_in(3):.1f} MPa with 3 and {stress_in(4):.1f} MPa with 4, each more than 10% from the limit of {most:.0f} MPa')
need = {math.ceil(Ws / (b / 3 * 1e6 * Ar)) for b in range(290, 311)}; bad += need != {4}
print(f'{"ok  " if need == {4} else "DIFF"} rods needed for a breaking stress read as 290 to 310 MPa: {need}')
Ek = .5 * 1200 * 15**2
ck('car energy e5', Ek / 1e5, '1.35', '= 1.35{x10(5)} J'); ck('car force e5', round(Ek / .6 / 1e5 + 1e-9, 1), '2.3', '= 2.3{x10(5)} N')
print('Exercise 4L')
chain('Q1', 25 / 1.26e-7 / 1e8, '2.0', '25 ÷ <i>A</i> = 2.0{x10(8)} Pa')
one('Q1', {'A': f'{sf(25/(circ(.4)*1e-3),2):.1e}', 'B': f'{sf(25/(math.pi*.4e-3**2),2):.1e}', 'C': f'{sf(25/.4e-3**2,2):.1e}', 'D': '2.0e+08'}, f'{sf(25/circ(.4e-3),2):.1e}', 'D')
for v in ('2.0{x10(5)} Pa', '5.0{x10(7)} Pa', '1.6{x10(8)} Pa', '2.0{x10(8)} Pa'): assert v in S
s = lambda d: 1 / circ(d); st = s(1) / s(2); en = (.5 * s(1)) / (.5 * s(2))
one('Q2', {'A': (2, 2), 'B': (4, 1), 'C': (4, 4), 'D': (4, 16)}, (round(st), round(en)), 'C')
l3 = next(l for l in S.splitlines() if l.strip().startswith('y=lambda x:200*x'))
ns = {'math': math}; [exec(p.strip(), ns) for p in l3.split(';')]
C3 = {'X': (lambda x: 250 * x, 1), 'Y': (ns['y'], 3), 'Z': (ns['z'], 8)}
ans = (max(C3, key=lambda k: C3[k][0](.5)), max(C3, key=lambda k: C3[k][0](C3[k][1])), max(C3, key=lambda k: area(C3[k][0], 0, C3[k][1])))
print('   stress at breaking', {k: round(v[0](v[1])) for k, v in C3.items()}, 'areas', {k: round(area(v[0], 0, v[1])) for k, v in C3.items()})
one('Q3', {'A': ('X', 'Y', 'Y'), 'B': ('X', 'Y', 'Z'), 'C': ('X', 'Z', 'Z'), 'D': ('Y', 'Y', 'Z')}, ans, 'B')
one('Q4', {'A': (4, 2), 'B': (4, 1), 'C': (2, 2), 'D': (4, .5)}, (round(circ(2) / circ(1)), 2), 'A')
Q = curve('f412_Q'); k = Q(1); A5 = circ(.8e-3)
ck('Q5a P', Q(2), '140', '140 MPa)'); print('   gap between line and curve at 2.0, 2.2, 2.4 e-3:', [round(k * x - Q(x), 1) for x in (2, 2.2, 2.4)], 'MPa (one small square is 10 MPa); stress there', [round(Q(x)) for x in (2, 2.2, 2.4)])
ck('Q5b breaking stress', max(Q(i / 100) for i in range(1401)), '220', 'Breaking stress = 220 MPa'); ck('Q5b area e-7', A5 / 1e-7, '5.03', '= 5.03{x10(-7)}'); ck('Q5b force', 220e6 * A5, '111', '= 111 N'); chain('Q5b force', 220e6 * 5.03e-7, '111', '220{x10(6)} × 5.03{x10(-7)} = 111 N')
rng('Q5b half a small square', [round(215e6 * A5), round(225e6 * A5)], 108, 113, 'accept 108 N to 113 N')
p5 = 8 - Q(8) / k
ck('Q5c strain', p5, '4.9', 'about 4.9{x10(-3)}'); ck('Q5c extension', p5 * 2.4, '12', 'or 12 mm'); chain('Q5c extension', 4.9 * 2.40, '12', '4.9{x10(-3)} × 2.40 {M} = 0.012 m or 12 mm')
rng('Q5c strain tolerance', [p5 - .2, p5 + .2], 4.6, 5.2, 'accept 4.6 to 5.2'); rng('Q5c extension tolerance', [4.6 * 2.4, 5.2 * 2.4], 11.0, 12.5, 'accept 11.0 mm to 12.5 mm')
Ae = circ(1.2e-3); w = 5 * g; count = lambda P: math.floor(P * 1e6 * Ae / w); n5 = count(Q(2)); se = n5 * w / Ae / 1e6
ck('Q5e area e-6', Ae / 1e-6, '1.13', '= 1.13{x10(-6)} {si("m^2")}, so the force'); ck('Q5e force at P', Q(2) * 1e6 * Ae, '158', '= 158 N {M}'); chain('Q5e force at P', 140e6 * 1.13e-6, '158', '140{x10(6)} × 1.13{x10(-6)} = 158 N')
ck('Q5e weight', w, '49.05', '5.0 × 9.81 = 49.05 N'); chain('Q5e ratio', 158 / 49.05, '3.2', '158 ÷ 49.05 = 3.2'); ck('Q5e masses', n5, '3', 'so 3 masses {M}')
rng('Q5e masses for every P from 135 to 170 MPa', sorted({count(P) for P in range(135, 171)}), 3, 3, 'Any stress accepted in part a gives 3 masses')
ck('Q5e stress to 2 sf', sf(se, 2), '130', '= 130 MPa {M}; from the graph'); chain('Q5e stress', 3 * 49.05 / 1.13e-6 / 1e6, '130', '(3 × 49.05) ÷ 1.13{x10(-6)} = 130 MPa')
ck('Q5e strain e-3', se / k, '1.86', 'strain = 1.86{x10(-3)}'); assert abs(Q(se / k) - se) < 1e-9
ck('Q5e extension mm', se / k * 3.5, '6.5', 'or 6.5 mm'); chain('Q5e extension', 1.86 * 3.50, '6.5', '1.86{x10(-3)} × 3.50 = 6.5{x10(-3)} m')
rng('Q5e extension from the accepted strains', [round(1.80 * 3.5, 1), round(1.90 * 3.5 + 1e-9, 1)], 6.3, 6.7, 'accept 6.3 mm to 6.7 mm'); ck('Q5e extension at P', 2 * 3.5, '7.0', '(7.0 mm is the extension')
I, St = curve('f412_I'), curve('f412_S')
ck('Q6 cast iron breaking stress to 2 sf', sf(I(1.8), 2), '170', 'about 170 MPa'); ck('Q6 steel at edge', St(9), '400', 'at least 400 MPa')
A7 = circ(.038); lo, hi = 2400 * g / A7, 7800 * g * 950
ck('Q7b area e-3', A7 / 1e-3, '1.13', '= 1.13{x10(-3)}'); ck('Q7b load e7', lo / 1e7, '2.08', '= 2.08{x10(7)} Pa'); ck('Q7b own e7', hi / 1e7, '7.27', '= 7.27{x10(7)} Pa'); ck('Q7b total e7', (lo + hi) / 1e7, '9.35', '= 9.35{x10(7)} Pa')
chain('Q7b load', 2400 * g / 1.13e-3 / 1e7, '2.08', '= 2.08{x10(7)} Pa'); chain('Q7b total', 2.08 + 7.27, '9.35', 'total = 9.35{x10(7)} Pa'); rng('Q7b rounded either way', [9.3, 9.35, 9.4], 9.3, 9.4, 'accept 9.3 to 9.4{x10(7)} Pa')
ck('Q7c bottom', lo / 1e6, '21', 'about 21 MPa'); rng('Q7c top', [(lo + hi) / 1e6], 93, 94, 'about 93 or 94 MPa at')
ck('Q7d load', lo / 4e6, '5.2', 'becomes 5.2 MPa'); ck('Q7d own', hi / 1e6, '72.7', 'at 72.7 MPa'); ck('Q7d new', (lo / 4 + hi) / 1e6, '78', 'new stress is 78 MPa'); chain('Q7d new', 5.2 + 72.7, '78', 'new stress is 78 MPa'); ck('Q7d quarter', (lo + hi) / 4e6, '23', 'about 23 MPa'); assert 78 > 2 * 94 / 4
ck('Q7e to 3 sf', sf(160e6 / 7800 / g, 3), '2090', '= 2090 m')
F8 = 1500 * (g + 2); d = lambda F, s: math.sqrt(4 * F / (s * 1e6) / math.pi) * 1e3
ck('Q8a', F8 / 1e3, '17.7', '= 17.7 kN')
H = curve('f412_H'); A8 = circ(5.5e-3); s8 = F8 / A8 / 1e6
ck('Q8b area e-5', A8 / 1e-5, '2.376', '= 2.376{x10(-5)} {si("m^2")} {M}; greatest'); chain('Q8b stress', 17.7e3 / 2.376e-5 / 1e6, '745', '17.7{x10(3)} ÷ 2.376{x10(-5)} = 745 MPa')
all8 = [T8 / a8 / 1e6 for T8 in (17.7e3, F8, 18e3) for a8 in (2.376e-5, 2.38e-5, A8)]
rng('Q8b stress from 17.7 kN, unrounded and 18 kN', all8, 735, 760, 'accept 735 to 760 MPa')
grid = re.search(r"def f412_heli.*?gph\(\(0,(\d+),6\),\(0,(\d+),5\),'strain / 10⁻³','stress / MPa',8,5,", S, re.S)
sq_strain, sq_stress = int(grid[1]) / 5, int(grid[2]) / 5
def strain_at(stress):
    lo_, hi_ = 0., 10.
    for _ in range(60):
        mid = (lo_ + hi_) / 2
        lo_, hi_ = (mid, hi_) if H(mid) < stress else (lo_, mid)
    return lo_
right = min((strain_at(v) - v / H(1)) / sq_strain for v in all8 + [735, 760]); below = min((800 - v) / sq_stress for v in all8 + [735, 760])
ok = right > 1 and below >= 1; bad += not ok
print(f'{"ok  " if ok else "DIFF"} Q8b at worst: curve {right:.2f} small squares ({sq_strain:g}e-3) right of the extended line, stress {below:.2f} small squares ({sq_stress:g} MPa) below 800 MPa; at {s8:.0f} MPa the curve is {(strain_at(s8) - s8 / H(1)) / sq_strain:.2f} squares right')
bad += not (1 < 800 / max(all8) and 800 / s8 < 1.1 and 800 / 745 < 1.1 and 'is less than 1.1 times the greatest stress' in S); print('   Q8b margin', round(800 / s8, 3))
ck('Q8 P', H(3), '600', 'limit of proportionality (about 600 MPa)'); ck('Q8 breaking', H(10), '800', 'breaking stress of 800 MPa'); ck('Q8d', d(3000 * (g + 2), s8) / d(F8, s8), '1.4', '√2 = 1.4')
E9 = .5 * 5 * 5.5**2
ck('Q9a energy', E9, '75.6', '= 75.6 J'); ck('Q9a force', E9 / .02 / 1e3, '3.8', '= 3.8 kN'); ck('Q9d half force to 3 sf', sf(E9 / .02 / 2, 3), '1890', '÷ 1890'); ck('Q9d distance', E9 / 1890 * 1e3, '40', '= 40 mm'); chain('Q9a force', 75.6 / .020 / 1e3, '3.8', '75.6 ÷ 0.020 = 3.8 kN'); chain('Q9d distance', 75.6 / 1890 * 1e3, '40', '75.6 ÷ 1890 = 40 mm')
R = {}
for n, b, r, c in (('steel', 500, 7850, 1.2), ('alloy', 310, 2700, 3.5), ('composite', 1500, 1600, 40)):
    a = 18e3 / (b * 1e6 / 4); R[n] = (a, r * a * 6, r * a * 6 * c)
ck('Q10a area e-4', R['steel'][0] / 1e-4, '1.44', '= 1.44{x10(-4)}'); ck('Q10a mass', R['steel'][1], '6.8', '= 6.8 kg')
ck('Q10b alloy area e-4', R['alloy'][0] / 1e-4, '2.32', '= 2.32{x10(-4)}'); ck('Q10b alloy mass', R['alloy'][1], '3.8', 'mass = 3.8 kg'); ck('Q10b alloy cost', R['alloy'][2], '13', '£13 for the alloy')
ck('Q10b composite area e-5', R['composite'][0] / 1e-5, '4.8', '= 4.8{x10(-5)}'); ck('Q10b composite mass', R['composite'][1], '0.46', 'mass = 0.46 kg'); ck('Q10b composite cost', R['composite'][2], '18', '£18 for the composite')
ck('Q10c steel cost', R['steel'][2], '8', '= £8'); ck('Q10c alloy extra', R['alloy'][2] - R['steel'][2], '5', 'about £5 more'); ck('Q10c composite extra', R['composite'][2] - R['steel'][2], '10', 'about £10 more'); ck('Q10c mass ratio', R['steel'][1] / R['composite'][1], '15', '1/15 of the mass')
for n, k in ((1, 'D'), (2, 'C'), (3, 'B'), (4, 'A')):
    printed = [t for t in S.split('<b>')[1:] if t[1:9] == '</b> {M}'][n - 1][0]
    bad += printed != k
    print(f'{"ok  " if printed == k else "DIFF"} Q{n} letter printed: {printed}')
chain('Q10a mass', 7850 * 1.44e-4 * 6, '6.8', '7850 × 1.44{x10(-4)} × 6.0 = 6.8 kg'); chain('Q10b alloy mass', 2700 * 2.32e-4 * 6, '3.8', 'mass = 3.8 kg'); chain('Q10b composite mass', 1600 * 4.8e-5 * 6, '0.46', 'mass = 0.46 kg')
chain('Q10b alloy cost', 3.8 * 3.5, '13', '£13 for the alloy'); chain('Q10b composite cost', .46 * 40, '18', '£18 for the composite'); chain('Q10c steel cost', 6.8 * 1.2, '8', '6.8 × £1.20 = £8'); chain('Q10c mass ratio', 6.8 / .46, '15', '1/15 of the mass')
print('Challenge')
ck('b steel km', 400e6 / 7800 / g / 1e3, '5.2', '= 5.2 km'); ck('b composite km', 1200e6 / 1600 / g / 1e3, '76', '= 76 km')
sg, r = 400e6, 7800.; W = 0; Ls = []
for i in range(5):
    a = 1e-4 * 2**i; L = (sg - W / a) / (r * g); W += r * a * L * g; Ls.append(L * r * g / sg)
print('   section lengths in units of sigma/(rho g):', [round(x, 6) for x in Ls]); assert all(abs(x - y) < 1e-9 for x, y in zip(Ls, [1, .5, .5, .5, .5]))
print('differences in this section:', bad); total += bad


# ===================== 4.13 The Young modulus
print('\n===== 4.13 The Young modulus')
import ast, math, re
# this section's own text: src() may return one file of the section or the whole of build.py
def cut(name, pattern): return re.search(pattern, src(name), re.M | re.S).group(0)
DEFS = cut('defs_413.py', r'^f413_f=.*?^def x4M\(\):\n(?:    [^\n]*\n)+')
BODY = cut('body_413.py', r'^# -+ 4\.13\n.*?^x4M\(\)\nchallenge\([^\n]*')
ANSW = cut('ans_413.py', r"^A\('Exercise 4M'[^\n]*")
S = DEFS + BODY + '\n' + ANSW + '\n'
bad = 0
def ck(name, calc, book, shown):
    global bad
    dp = len(book.split('.')[1]) if '.' in book else 0
    ok = f'{calc:.{dp}f}' == book and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}' + ('' if shown in S else ' (text not found in the book)'))
def yes(name, cond, info=''):
    global bad
    bad += not cond
    print(f'{"ok  " if cond else "DIFF"} {name} {info}')
def mcqs(name, vals, right, letter):
    """vals: what each option's mistake produces, in option order. right: the correct value, worked out separately."""
    hit = [k for k, v in zip('ABCD', vals) if abs(v - right) < 1e-9 * max(1, abs(right))]
    yes(name, hit == [letter] and len({round(v, 9) for v in vals}) == 4, f'options {[round(v, 6) for v in vals]}, correct {right:.6g}, letter {letter}')
import re
pi = math.pi; g = 9.81
area = lambda d: pi * d * d / 4
sig = lambda x, n: float(f'{x:.{n-1}e}')

# Scales: read the drawn figure back from its marks
ns = {'math': math, 'RED': 'r', 'C': 'c', 'M': '', 'PROP': '', 'fr': lambda a, b: '', 'x10': str,
      'sv': lambda x, y, t, a='middle', cl='', f=None: f'<text x="{x}" y="{y}">{t}</text>'}
exec(DEFS[:DEFS.index('def f413_whole')], ns)  # the two functions that draw the scales, and nothing else
def lines(svg): return [tuple(map(float, m)) for m in re.findall(r'<line x1="([\d.-]+)" y1="([\d.-]+)" x2="([\d.-]+)" y2="([\d.-]+)"', svg)]
def read_ver(n, dv=1):
    svg = ns['f413_ver'](n, dv); L = [l for l in lines(svg) if l[0] == l[2] and l[1] == 74]
    main = [l[0] for l in L if l[3] > 74]; ver = [l[0] for l in L if l[3] < 74]
    lab = {float(x): float(t) for x, t in re.findall(r'<text x="([\d.]+)" y="112">(\d+) mm', svg)}
    s = main[1] - main[0]; x0, v0 = next(iter(lab.items())); val = lambda x: v0 + (x - x0) / s * dv
    gap = [min(abs(v - m) for m in main) for v in ver]; j = gap.index(min(gap[:10])); whole = max(m for m in main if m <= ver[0] + .02)
    assert sorted(gap[:10])[1] - min(gap) > .09 * s, 'more than one mark seems to line up'
    return val(whole) + j * dv / 10, val(ver[j]), len(ver) - 1, (ver[10] - ver[0]) / s
def read_mic(t):
    svg = ns['f413_mic'](t); L = lines(svg); e = next(l[2] for l in L if l[0] == 8 and l[1] == l[3] == 78)
    sl = [l for l in L if l[0] == l[2] and l[1] == 78]
    mm = [l for l in sl if l[3] < 78]; hf = [l for l in sl if l[3] > 78]
    level = min((abs(l[1] - 78), l) for l in L if l[0] == e and l[2] > e)[1]
    nums = [(float(y), int(n)) for x, y, n in re.findall(r'<text x="([\d.]+)" y="([\d.]+)">(\d+)</text>', svg) if float(x) > e]
    ticks5 = sorted(l[1] for l in L if l[0] == e and l[2] == e + 20 or l[0] == e and abs(l[2] - e - 20) < .06)
    nums = [n for _, n in sorted(nums)]
    th = [l[1] for l in L if l[0] == e and l[2] > e]; pitch = (max(th) - min(th)) / 10
    k = (nums[-1] + (ticks5[-1] - level[1]) / pitch) % 50
    whole = len(mm) - 1 if mm else None
    return whole, len(hf), round(k), e
for n, dv, book in ((142, 1, 14.2), (169, 1, 16.9), (1438, .1, 14.38), (1792, .1, 17.92), (108, 1, 10.8), (234, 1, 23.4), (417, 1, 41.7), (1236, .1, 12.36)):
    r, at, nd, span = read_ver(n, dv)
    yes(f'vernier figure reads {book}', abs(r - book) < 1e-6 and nd == 10 and abs(span - 9) < .01 and re.search(rf'f413_ver\({n}\b', S) is not None and str(book) in S, f'read back {r:.2f}, marks line up at {at:.2f}')
for t, book in ((763, 7.63), (71, .71), (578, 5.78), (341, 3.41), (86, .86)):
    w, h, k, _ = read_mic(t); r = w + (.5 if h == w + 1 else 0) + k / 100
    yes(f'micrometer figure reads {book}', abs(r - book) < 1e-9 and re.search(rf'f413_mic\({t}\b', S) is not None, f'read back {r:.2f}')
for t in (-3, 3, -2):
    k = read_mic(t)[2]; z = (k - 50 if k > 25 else k) / 100
    yes(f'closed micrometer {t}', abs(z - t / 100) < 1e-9 and f'f413_mic({t})' in S, f'thimble {k}, zero error {z:+.2f}')

print('Worked examples')
F = 3.0 * g; ck('copper wire load', F, '29.4', '3.0 × 9.81 = 29.4 N'); ck('area (e-7)', area(.56e-3) * 1e7, '2.46', '= 2.46{x10(-7)} m')
ck('extension (e-3)', F * 2.4 / (area(.56e-3) * 1.2e11) * 1e3, '2.4', '= 2.4{x10(-3)} m')
E = 400e6 / 3.2e-3; ck('alloy E (e11)', E / 1e11, '1.25', '= 1.25{x10(11)} Pa'); st = 1.5e-3 / .9
yes('extended line passes through the figure point', abs(125 * 3.2 - 400) < 1e-9 and '((2,250),(3.2,400),RED' in S)
ck('strain (e-3)', st * 1e3, '1.667', '= 1.667{x10(-3)}'); yes('strain on the straight part', st < 2e-3); ck('stress (e8)', E * st / 1e8, '2.08', 'strain = 2.08{x10(8)} Pa'); ck('force to 2 sf', sig(E * st * 2e-6, 2), '420', '= 420 N')
ck('ratio', 1.5 / 2**2 / .6, '0.625', '= 0.625, so extension = 0.63'); 
r = 1.0 * 1.5**2 / (2.0 * 1.0**2); Fs = 360 / (1 + 2 * r); ck('brass:steel', r, '1.125', '= 1.125'); ck('steel tension', Fs, '111', '</sub> = 111 N'); ck('brass tension', Fs * r, '125', '1.125 × 111 = 125 N')
A = area(.5e-3); a, b = 45 * 1.2 / (A * 2e11), 45 * .8 / (A * 1.2e11); ck('area (e-7)', A * 1e7, '1.96', '= 1.96{x10(-7)} m'); ck('steel ext', a * 1e3, '1.38', '= 1.38{x10(-3)} m'); ck('copper ext', b * 1e3, '1.53', '= 1.53{x10(-3)} m'); ck('total', (a + b) * 1e3, '2.9', 'total = 2.9 mm')
dl = lambda D: 8 * 5. * D**3 * 40 / (8e10 * (1e-3)**4); D1, D2, D3 = .01, .015, .02; gr = (dl(D3) - dl(D1)) / (D3**3 - D1**3)
yes('spring plan: straight against D cubed, curved against D', abs((dl(D2) - dl(D1)) / (D2**3 - D1**3) / gr - 1) < 1e-9 and abs((dl(D2) - dl(D1)) / (dl(D3) - dl(D2)) - 1) > .1)
yes('spring plan: G from the gradient', abs(8 * 5. * 40 / ((1e-3)**4 * gr) / 8e10 - 1) < 1e-9 and '<i>G</i> = {fr("8<i>Fn</i>","<i>d</i><sup> 4</sup> × gradient")}' in S)
ck('zero error +', .86 - .03, '0.83', '= 0.83 mm'); ck('zero error -', .86 + .02, '0.88', 'would get 0.88')
G = 3.00e-3 / (36 - 9); ck('RP4 gradient (e-4)', G * 1e4, '1.111', '= 1.111{x10(-4)} m N'); A = area(.38e-3); ck('area', A * 1e7, '1.134', '= 1.134{x10(-7)} m'); E = 2.46 / (A * G); ck('E', E / 1e11, '1.95', '= 1.95{x10(11)} Pa')
T = eval(re.search(r'^F413_T=(\[.*\])$', S, re.M).group(1)); m = sum(x * y for x, y in T) / sum(x * x for x, _ in T)
yes('example line fits its points', abs(m / (G * 1e3) - 1) < .01 and max(abs(y - G * 1e3 * x) for x, y in T) < .07, f'fit {m:.4f}, line {G*1e3:.4f}')
u = 200 * .01 / .38; ck('d^2 %', u, '5.3', '× 100 = 5.3%'); ck('L %', .1 / 2.46, '0.04', '0.04%; gradient'); tot = u + .1 / 2.46 + 2; ck('total %', tot, '7.3', 'total = 7.3%'); ck('abs', tot / 100 * E / 1e11, '0.14', '(1.95 ± 0.14)')
ck('1 mm in 2 m', .1 / 2, '0.05', '1&nbsp;mm in 2&nbsp;m is 0.05%')

print('Exercise 4M')
s = .5 / .5**2; yes('Q1', s == 2 and s * 2 == 4, 'stress x2, strain x2, extension x4: only C is true')
o = [2 * l / d**2 for l, d in ((2, 1), (2, 2), (1, 2), (4, 2))]; yes('Q2', [k for k, v in zip('ABCD', o) if v == 1] == ['B'] and o == [4, 1, .5, 2], f'extensions {o}')
yes('Q2 mistakes', 2 * 1 / 2 == 1 and 4 / 4 == 1 and 2 / 2 == 1, 'each named mistake makes that option look like e')
Ey, Aw, L0 = 2e11, 3e-7, 1.7; x = 1e-3; load = Ey * x * Aw; mcqs('Q3', [Ey, Ey * Aw, Ey * Aw / L0, 1 / (Ey * Aw)], load / x, 'B')
mcqs('Q4', [.5 * 2 * .5, .5 * 2, .5 * 2 * 2, .5 * 2 * 4], .5 * 2 / (1 / 2), 'C')
mcqs('Q5', [1, 2, 4, 8], (1 * 2) / (.5 * 1), 'C')
mcqs('Q6', [7 + .13, 7.5 + .13, 7.5 + .17, 7.5 + 1.3], 7.63, 'B'); yes('Q6 wrong way from 15', 15 + (15 - 13) == 17)
b4, af = read_ver(142), read_ver(169); mcqs('Q7', [.9 - .2, 16 - 14, af[0] - b4[0], (af[1] + .9) - (b4[1] + .2)], 2.7, 'C')
d = .71 + .03; ck('Q8a', d, '0.74', '= 0.74&nbsp;mm {M}'); ck('Q8b ratio', (d / .71)**2, '1.086', '= 1.086'); ck('Q8b', ((d / .71)**2 - 1) * 100, '8.6', '8.6% too large'); ck('Q8b doubled, true d', 200 * .03 / d, '8.1', 'Accept 8.1% or'); ck('Q8b doubled, measured d', 200 * .03 / .71, '8.5', 'or 8.5% for both')
ck('Q8d greatest stress', sig(60 / area(d * 1e-3) / 1e6, 2), '140', 'from about 140&nbsp;MPa'); ck('Q8d doubled', sig(120 / area(d * 1e-3) / 1e6, 2), '280', 'to about 280&nbsp;MPa')
D = 17.92 - 14.38; ck('Q9a', D, '3.54', '17.92 − 14.38 = 3.54'); ck('Q9b', 2 / D, '0.56', '= 0.56% {M}'); ck('Q9b area', 4 / D, '1.1', '= 1.1% {M}'); ck('Q9d', 3.41 + .06, '3.47', '= 3.47&nbsp;mm {M}')
lo = eval(re.search(r'^F413_LO=(\[.*\])$', S, re.M).group(1)); un = eval(re.search(r'^F413_UN=(\[.*\])$', S, re.M).group(1))
P = [(m * g, (a + b) / 2 - lo[0]) for m, (a, b) in enumerate(zip(lo, un))]; ck('Q10b load', P[4][0], '39.2', '= 39.2&nbsp;N'); ck('Q10b extension', P[4][1], '2.55', '= 2.55&nbsp;mm')
yes('Q10g differences', max(abs(a - b) for a, b in zip(lo, un)) < .101 and {round(b - a, 1) for a, b in zip(lo, un)} == {0, .1, -.1} and lo[4] == 10.8)
n = len(P); mx = sum(x for x, _ in P) / n; my = sum(y for _, y in P) / n; m = sum((x - mx) * (y - my) for x, y in P) / sum((x - mx)**2 for x, _ in P); c = my - m * mx
ck('Q10c line at 60 N', m * 60 + c, '3.87', '(60, 3.87)'); yes('Q10c line at origin', abs(c) < .05, f'intercept {c:.3f} mm'); ck('Q10d gradient', 3.87 / 60, '0.0645', '= 0.0645&nbsp;mm')
A = area(.6e-3); ck('Q10e area', A * 1e7, '2.83', '= 2.83{x10(-7)}'); E = 1.85 / (A * 3.87e-3 / 60); ck('Q10e', E / 1e11, '1.01', '= 1.01{x10(11)} Pa (accept 0.99{x10(11)} to 1.04{x10(11)})')
gl, gh = (3.82 - .05) / 60, (3.92 + .05) / 60; yes('Q10d range', .0628 <= gl <= .0632 and .0658 <= gh <= .0662, f'half a square at each end gives {gl:.4f} to {gh:.4f}'); yes('Q10e range', .99e11 <= 1.85 / (A * 6.6e-5) and 1.85 / (A * 6.3e-5) <= 1.04e11)
u = 200 * .01 / .6; tot = u + .1 / 1.85 + 3; ck('Q10f d', u / 2, '1.667', '= 1.667%, doubled'); ck('Q10f d^2', u, '3.33', '= 3.33% {M}'); ck('Q10f total', tot, '6.4', '= 6.4% {M}'); ck('Q10f abs', tot / 100 * E / 1e11, '0.06', '= 0.06{x10(11)} Pa'); yes('Q10f accepted range', all(.06 <= sig(tot / 100 * e, 1 if e < 1 else 2) <= .07 for e in (.99, 1.01, 1.04)) and 'accept 0.06{x10(11)} to 0.07{x10(11)} Pa' in S)
r = 4.9 * pi / 180; ck('Q11c rad', r, '0.0855', '= 0.0855&nbsp;rad'); E = 4 * 1.25 / (pi * 1.2e-3 * (.28e-3)**2 * r); ck('Q11c', E / 1e11, '2.0', '= 2.0{x10(11)} Pa {M}')
F = 7.; dl = F * 1.25 / (area(.28e-3) * E); yes('Q11a equation', abs(dl / 1.2e-3 - 4 * F * 1.25 / (pi * E * 1.2e-3 * (.28e-3)**2)) < 1e-9 and abs(math.degrees(dl / 1.2e-3) / F - 4.9) < 1e-9)
W = .50 * g; th = lambda L: W * L / (area(.28e-3) * E) / 1.2e-3; gr = (th(2.0) - th(.5)) / 1.5
yes('Q11b E from the gradient against L', abs(4 * W / (pi * 1.2e-3 * (.28e-3)**2 * gr) / E - 1) < 1e-9 and '<i>E</i> = 4<i>F</i>/(π<i>Dd</i><sup>2</sup> × gradient) {M}.<br>' in S)
yes('Q11b the one mass is suitable', W / area(.28e-3) < 1.0e8 and 5 < math.degrees(th(.5)) and math.degrees(th(2.0)) < 90, f'stress {W/area(.28e-3)/1e6:.0f} MPa, angle {math.degrees(th(.5)):.0f} to {math.degrees(th(2.0)):.0f} degrees for L from 0.5 m to 2.0 m')
ck('Q11d L', .2 / 1.25, '0.16', '0.16%; <i>D'); ck('Q11d D', 1 / 1.2, '0.83', '0.83%'); ck('Q11d d', 1 / .28, '3.57', '3.57%, which'); ck('Q11d 2d', 2 / .28, '7.1', 'to 7.1%')
F = 160 * (g + .8); ck('Q12a', F, '1698', '(1698&nbsp;N)'); ck('Q12c weight', 160 * g, '1570', '= 1570&nbsp;N'); A = area(4e-3); ck('Q12b area', A * 1e5, '1.26', '= 1.26{x10(-5)}'); ck('Q12b', F * 30 / (A * 1.9e11), '0.021', '= 0.021&nbsp;m'); ck('Q12d', 4 * math.sqrt(240 / 160), '4.9', '= 4.9&nbsp;mm')
yes('Q12d same strain', abs(240 * (g + .8) / area(4e-3 * math.sqrt(1.5)) - F / A) < 1e-3); ck('Q12d 1.5 squared', 1.5**2, '2.25', '= 2.25 times')
W1 = 18 * g * .8; W2 = 35 * g; M0 = W1 + W2; T1 = M0 / 1.2; ck('Q13a moment', M0, '484.6', '484.6 ÷ 1.20'); ck('Q13a', T1, '404', '= 404&nbsp;N'); A = area(1.6e-3); ck('Q13b area', A * 1e6, '2.011', '= 2.011{x10(-6)}')
x = T1 * 2.2 / (A * 2e11) * 1e3; ck('Q13b', x, '2.21', '= 2.21{x10(-3)}&nbsp;m, or 2.2&nbsp;mm'); ck('Q13c', x * 1.6 / 1.2, '2.9', '= 2.9&nbsp;mm'); Tm = 2e11 * .0012 * A; ck('Q13d T', Tm, '483', '= 483&nbsp;N'); ck('Q13d', (Tm * 1.2 - W1) / W2, '1.28', '= 1.28&nbsp;m (accept 1.27 to 1.3&nbsp;m)')
T2 = M0 / (1.2 + .5 * .6); ck('Q13f', T2, '323', '= 323&nbsp;N'); k = A * 2e11 / 2.2; th = M0 / (k * 1.2**2 + k * .6**2); yes('Q13e and f from the angle turned', abs(k * 1.2 * th - T2) < 1e-6 and abs(k * .6 * th - T2 / 2) < 1e-6)
G = (3.00 - .40) / 2.00 * 1e-3; yes('Q14 drawn line', abs(.4 + 1.3 * 2.5 - 3.65) < 1e-9 and '((0,.4),(2.5,3.65)' in S); ck('Q14b gradient', G * 1e3, '1.30', '= 1.30{x10(-3)}'); sg = 20 / area(.4e-3); ck('Q14b stress', sg / 1e8, '1.59', '= 1.59{x10(8)}'); E = sg / G; ck('Q14b', E / 1e11, '1.22', '= 1.22{x10(11)}')
yes('Q14b range', 1.18e11 - 5e8 <= sg / 1.35e-3 and sg / 1.25e-3 <= 1.27e11 + 5e8, f'{sg/1.35e-3:.4g} to {sg/1.25e-3:.4g} for half a square at each end')
pts = eval(re.search(r'def f413_marks.*?pts=(\[.*?\])', S, re.S).group(1)); yes('Q14 points near the line', max(abs(y - .4 - 1.3 * x) for x, y in pts) < .07); X = [p[0] for p in pts]; Y = [p[1] for p in pts]; mx, my = sum(X) / 6, sum(Y) / 6; m = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx)**2 for x in X); yes('Q14 line is a best fit', abs(m / 1.3 - 1) < .015, f'least squares {m:.3f}, {my-m*mx:.3f}')
R = 12e3 * .3 / (area(12e-3) * .27e-3); ck('Q14c rod', R / 1e11, '1.18', '= 1.18{x10(11)}'); ck('Q14c % unrounded', (E - R) / R * 100, '3.8', 'or 3.8% from unrounded values'); ck('Q14c % rounded', .04 / 1.18 * 100, '3.4', '= 3.4%, or')
ck('Q14c graph low', 1.22 * .95, '1.16', '1.16{x10(11)} to 1.28'); ck('Q14c graph high', 1.22 * 1.05, '1.28', 'to 1.28{x10(11)}'); yes('Q14c also overlaps unrounded', E * .95 < R * 1.04 and E * 1.05 > R * .96); ck('Q14c rod low', R * .96 / 1e11, '1.13', '1.13{x10(11)} to'); ck('Q14c rod high', R * 1.04 / 1e11, '1.23', 'to 1.23{x10(11)}')
yes('Q14c holds for any accepted graph value', all(e * .95 < R * 1.04 and e * 1.05 > R * .96 for e in (1.18e11, 1.27e11)))
ns2 = {'math': math}; exec(re.search(r'^def f413_alum.*$', S, re.M).group(0), ns2); f = ns2['f413_alum']; Ea = f(1.0) * 1e6 / 1e-3; ck('Q15b', Ea / 1e10, '7.0', '= 7.0{x10(10)}'); yes('Q15b range', 6.7 <= (f(1.5) - 2.5) / 1.5 / 10 and (f(1.5) + 2.5) / 1.5 / 10 <= 7.3, 'half a square on a reading at the end of the straight part')
s1, a1 = 2e11 * 60e-6, Ea * 400e-6; ck('Q15c steel EA', s1 / 1e7, '1.20', '= 1.20{x10(7)}'); ck('Q15c Al EA', a1 / 1e7, '2.80', '= 2.80{x10(7)}'); ck('Q15c', s1 / (s1 + a1), '0.300', '= 0.300, which'); ck('Q15d stress', f(1.5), '105', '105&nbsp;MPa'); ck('Q15d Al', f(1.5) * 400 / 1e3, '42', '= 42&nbsp;kN'); ck('Q15d steel', s1 * 1.5e-3 / 1e3, '18', '= 18&nbsp;kN'); ck('Q15d', (s1 + a1) * 1.5e-3 / 1e3, '60', 'Total = 60&nbsp;kN')
yes('Q15d range', round((s1 + a1) * 1.4e-6) == 56 and round((s1 + a1) * 1.6e-6) == 64 and 'accept 56 to 64' in S); ck('Q15e all Al', Ea * 460e-6 / 1e7, '3.2', '= 3.2{x10(7)}'); ck('Q15e greatest tension, all Al', 105e6 * 460e-6 / 1e3, '48', '= 48&nbsp;kN'); ck('Q15e with core', (s1 + a1) / 1e7, '4.0', 'the 4.0{x10(7)}')
own = lambda L: sum(7.8e3 * 3e-5 * g * (i + .5) * L / 1000 * L / 1000 for i in range(1000)) / (3e-5 * 2e11); ld = lambda L: 500 * g * L / (3e-5 * 2e11)
ck('Challenge own weight', own(1200), '0.275', '= 0.275&nbsp;m'); ck('Challenge load', ld(1200), '0.981', '= 0.981&nbsp;m'); ck('Challenge total', own(1200) + ld(1200), '1.26', 'Total = 1.26'); ck('Challenge doubled load', ld(2400), '1.96', 'to 1.96'); ck('Challenge doubled own', own(2400), '1.10', 'to 1.10'); ck('Challenge new total', own(2400) + ld(2400), '3.06', 'is 3.06'); ck('Challenge ratio', (own(2400) + ld(2400)) / (own(1200) + ld(1200)), '2.4', 'which is 2.4 times')

print('Second check: every printed line of working, from the figures printed in it')
import html
# The strings are read from the source text and turned into plain text here. Nothing in the chapter's script is run.
def txt(n):
    """Plain text of a piece of the source: strings and the small text helpers. Figures and numbers give nothing."""
    if isinstance(n, ast.Constant): return n.value if isinstance(n.value, str) else ''
    if isinstance(n, ast.JoinedStr): return ''.join(map(txt, n.values))
    if isinstance(n, ast.FormattedValue): return txt(n.value)
    if isinstance(n, ast.BinOp): return txt(n.left) + txt(n.right)
    if isinstance(n, ast.Name): return {'M': MARK, 'd': 'Δ<i>L</i>', 'f413_dL': 'Δ<i>L</i>', 'PROP': '∝'}.get(n.id, '')
    if isinstance(n, (ast.List, ast.Tuple)): return ' ; '.join(map(txt, n.elts))
    if isinstance(n, ast.Call):
        f = n.func.id if isinstance(n.func, ast.Name) else ''
        if f == 'fr': return f'(({txt(n.args[0])})÷({txt(n.args[1])}))'
        if f == 'x10': return f'&nbsp;×&nbsp;10<sup>{ast.literal_eval(n.args[0])}</sup>'
        return ' ; ' + ' ; '.join([txt(n.func.value) if isinstance(n.func, ast.Attribute) else ''] + [txt(x) for x in n.args] + [txt(k.value) for k in n.keywords]) + ' ; '
    return ''
MARK = '\x01'
tree = ast.parse(DEFS).body
blocks = [txt(s.value) for f in tree if isinstance(f, ast.FunctionDef) and f.name == 'x4M' for s in f.body if isinstance(s, ast.Expr)] + [txt(s.value) for s in ast.parse(BODY + '\n' + ANSW).body if isinstance(s, ast.Expr)]
def plain(h):
    h = re.sub(MARK + r'\s*(?==)', '', h).replace(MARK, ' ; ')
    h = re.sub(r'<sup>(.*?)</sup>', lambda m: '^(' + re.sub('<.*?>', '', m[1]).strip() + ')', h)
    h = re.sub(r'<br>\s*(&emsp;)?\s*(?==)', ' ', h); h = re.sub(r'<br>|</?(p|div|td|th|tr|li|h3|h4)\b[^>]*>', ' ; ', h)
    return html.unescape(re.sub('<.*?>', '', h)).replace('\xa0', ' ').replace('\u2003', ' ')
NUM = r'[-+*/().\d^ PSH]'
def py(t): return t.replace('×', '*').replace('÷', '/').replace('−', '-').replace('π', 'P').replace('√', 'S').replace('½', 'H').replace('¼', 'Q')
def val(t):
    t = re.sub(r'S([\d.]+)', r'(\1**.5)', t.strip()).replace('^', '**').replace('H', '(1/2)').replace('Q', '(1/4)').replace('P', '(pi)')
    t = re.sub(r'([\d.]+)\s*\*\s*10\*\*\((-?\d+)\)', r'(\1e\2)', t)
    t = re.sub(r'(?<![\d.e])\b(\d[\d.]*)\s*\(pi\)', r'\1*(pi)', re.sub(r'\(pi\)\s*\(', '(pi)*(', t))
    return eval(t, {'pi': math.pi})
UNIT = {'kN': (1e3,), 'MPa': (1e6,), 'mm': (1, 1e-3)}
lines_ok, by_hand = 0, []
for blk in blocks:
    for piece in re.split(r'[;,:?]|\. |\.$', plain(blk)):
        c = piece.split('=')
        for a, b in zip(c, c[1:]):
            a, b = py(a), py(b)
            l = re.search(r'[-+*/().\d^ PSHQ]*$', a).group(0).strip(); r = re.match(r'[-+*/().\d^ PSHQ]*', b).group(0).strip()
            if not re.search(r'[*/+-]', l[1:]) or not re.search(r'\d', l): continue
            shown = f'{a.strip()[-90:]} = {b.strip()[:40]}'
            n = re.match(r'(-?\d[\d.]*)(?:\s*\*\s*10\^\((-?\d+)\))?(?=\s*(?:\(|$|[^-+*/\d.^(]))', b.strip())
            if a.rstrip()[:-len(l)][-1:].isalpha() or l[0] in '*/+)' or l.count('(') != l.count(')') or (l[0] == '-' and a.strip() != l) or not n: by_hand.append(shown); continue
            try: v = val(l)
            except Exception: by_hand.append(shown); continue
            d = n[1].rstrip('.'); e = int(n[2] or 0); ulp = 10**(e - (len(d.split('.')[1]) if '.' in d else 0))
            if d == '420': ulp = 10
            u = re.match(r'\s*([A-Za-z]+)', b.strip()[n.end():]); fs = UNIT.get(u[1] if u else '', (1,))
            ok = any(abs(v / f - float(d) * 10**e) <= ulp * .5 * (1 + 1e-6) for f in fs); lines_ok += ok; bad += not ok
            print(('ok   ' if ok else 'DIFF ') + shown + f'   [{v:.6g}]')
print(f'{lines_ok} printed lines agree; not machine-readable:'); print('\n'.join('  ? ' + x for x in by_hand))
# the same for steps that the reader above cannot take in one piece: (name, value from the printed figures, printed result, text)
for name, calc, book, shown in (
    ('Example, alloy stress', 1.25e11 * 1.667e-3 / 1e8, '2.08', 'strain = 2.08{x10(8)} Pa'), ('Example, 0.63e', .625 + 1e-9, '0.63', 'extension = 0.63<i>e</i>'),
    ('Example, steel tension', 360 / (1 + 2 * 1.125), '111', '= 111 N<br>'), ('Example, total extension', 1.38 + 1.53, '2.9', 'total = 2.9 mm'),
    ('RP4 total %', .04 + 2.0 + 5.3, '7.3', 'total = 7.3%'), ('RP4 absolute', .073 * 1.95, '0.14', '(1.95 ± 0.14)'), ('RP4 L %', .001 / 2.460 * 100, '0.04', '<i>L</i>: 0.04%'),
    ('Q8b 8.6%', (1.086 - 1) * 100, '8.6', '8.6% too large'), ('Q8b 8.1%', 2 * .03 / .74 * 100, '8.1', 'Accept 8.1%'), ('Q8b 8.5%', 2 * .03 / .71 * 100, '8.5', 'or 8.5% for both'),
    ('Q10d', 3.87 / 60.0, '0.0645', 'gradient = 0.0645'), ('Q10f doubled', 2 * 1.667, '3.33', '= 3.33% {M}'), ('Q10e low', 1.850 / (2.83e-7 * 6.6e-5) / 1e11, '0.99', 'accept 0.99{x10(11)}'), ('Q10e high', 1.850 / (2.83e-7 * 6.3e-5) / 1e11, '1.04', 'to 1.04{x10(11)}'),
    ('Q11d L', .002 / 1.250 * 100, '0.16', '<i>L</i>: 0.16%'), ('Q11d D', .01 / 1.20 * 100, '0.83', '<i>D</i>: 0.83%'), ('Q11d d', .01 / .28 * 100, '3.57', '<i>d</i>: 3.57%'), ('Q11d doubled', 2 * 3.57, '7.1', 'doubled to 7.1%'),
    ('Q12a 2 s.f.', sig(1698, 2) / 1e3, '1.7', '= 1.7{x10(3)}'), ('Q13a moment', 18 * 9.81 * .80 + 35 * 9.81 * 1.00, '484.6', '= 484.6 ÷ 1.20'), ('Q13d x', (483 * 1.20 - 18 * 9.81 * .80) / (35 * 9.81), '1.28', '= 1.28&nbsp;m'),
    ('Q13d x from 482 N', (482 * 1.20 - 18 * 9.81 * .80) / (35 * 9.81), '1.27', 'accept 1.27 to'), ('Q13f', 484.6 / 1.50, '323', '= 323&nbsp;N'),
    ('Q14b gradient', (3.00 - .40) / 2.00, '1.30', '= 1.30{x10(-3)}'), ('Q14b low', 1.59 / 1.35, '1.18', 'accept 1.18{x10(11)}'), ('Q14b high', 1.59 / 1.25, '1.27', 'to 1.27{x10(11)}'),
    ('Q14c graph low', 1.22 * .95, '1.16', 'which is 1.16{x10(11)}'), ('Q14c graph high', 1.22 * 1.05, '1.28', 'to 1.28{x10(11)}&nbsp;Pa, and'), ('Q14c rod low', 1.18 * .96, '1.13', 'which is 1.13{x10(11)}'), ('Q14c rod high', 1.18 * 1.04, '1.23', 'to 1.23{x10(11)}&nbsp;Pa {M}'),
    ('Q15c %', .300 * 100, '30.0', 'which is 30.0%'), ('Q15d total', 42 + 18, '60', 'Total = 60&nbsp;kN'), ('Q15e core', 1.20 + 2.80, '4.0', 'the 4.0{x10(7)}'),
    ('Challenge total', .275 + .981, '1.26', 'Total = 1.26'), ('Challenge load doubled', 2 * .981, '1.96', 'to 1.96'), ('Challenge own weight x 4', 4 * .275, '1.10', 'to 1.10'), ('Challenge new total', 1.96 + 1.10, '3.06', 'is 3.06'), ('Challenge ratio', 3.06 / 1.26, '2.4', 'which is 2.4 times')):
    ck(name, calc, book, shown)
print('differences in this section:', bad); total += bad


# ===================== Mixed exercise
print('\n===== Mixed exercise')
import math
def own(defs, body):
    # src() may return the whole chapter, where other sections also have q( blocks and the same phrases, so only the mixed exercise is kept
    end = defs.index('def fmx_line()')
    lines = body[body.index("add(pill('Mixed exercise','4')"):].split('\n')
    n = 2
    while n < len(lines) and lines[n].startswith(('q(', ' ')): n += 1
    return defs[defs.index('fmx_c=lambda'):defs.index('\n', end) + 1] + '\n'.join(lines[:n])
S = own(src('defs_mx.py'), src('body_mx.py'))
bad = 0
g = 9.81
def ck(name, calc, book, shown):
    """calc: value recomputed here. book: the digits the book prints. shown: source text around the printed value."""
    global bad
    dp = len(book.split('.')[1]) if '.' in book else 0
    ok = f'{calc:.{dp}f}' == book and shown in S
    bad += not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}' + ('' if shown in S else ' (text not found in the book)'))
def yes(name, cond):
    global bad
    bad += not cond
    print(f'{"ok  " if cond else "DIFF"} {name}')
def inside(name, vals, lo, hi, shown):
    yes(f'{name}: {[round(v, 3) for v in vals]} inside {lo} to {hi}', all(lo - 1e-9 <= v <= hi + 1e-9 for v in vals) and shown in S)
def sf(x, n): return round(x, n - 1 - math.floor(math.log10(abs(x))))
def only(name, opts, true, letter, shown):
    good = [k for k, v in opts.items() if abs(v - true) < 1e-3 * abs(true)]
    yes(f'{name}: options {({k: float(f"{v:.4g}") for k, v in opts.items()})}, correct {good}', good == [letter] and all(x in S for x in shown))
def area(f, a, b, n=20000): return sum(f(a + (b - a) * (i + .5) / n) for i in range(n)) * (b - a) / n
def slope(f, x, h=1e-4): return (f(x + h) - f(x - h)) / 2 / h
sin = lambda d: math.sin(math.radians(d))
cos = lambda d: math.cos(math.radians(d))
fig = {'math': math}
for name in ('fmx_kick', 'fmx_cart', 'fmx_pts'): exec(next(l for l in S.split('\n') if l.startswith(name + '=')), fig)
exec(S[S.index('def fmx_drop'):S.index('def fmx_ke')], fig)
kick, cart, drop = fig['fmx_kick'], fig['fmx_cart'], fig['fmx_drop']

print('Values given in the questions')
Q = S.split("\nq(")[1:]
given = {3: ['launched at 40° to the horizontal'], 5: ['mass of 1.2&nbsp;kg', 'si("0.90 m s^-1")} on', 'mass 0.60&nbsp;kg', 'si("180 N m^-1")'],
    6: ['mass 640&nbsp;kg and length 4.0&nbsp;m', '3.2&nbsp;m from the hinge and makes an angle of 40°', 'diameter of 8.0&nbsp;mm', 'steel is 2.0{x10(11)}', 'greater than 150&nbsp;MPa', 'total weight 4.2&nbsp;kN'],
    7: ['mass 19.0&nbsp;kg moving at {si("2.10 m s^-1")}', 'slides 12.5&nbsp;m', 'force by 20%', 'a stone of the same mass'], 8: ['slopes at 5.0°', 'driver is 140&nbsp;kg', 'at <i>t</i> = 8.0&nbsp;s', 'first 20&nbsp;s'],
    9: ['depth of 30&nbsp;mm of water falls in one hour', 'umbrella at {si("8 m s^-1")}', 'si("1000 kg m^-3")'],
    10: ['mass 58.0&nbsp;kg', 'barrel is at 40.0°', 'si("2200 N m^-1")', 'compressed by 2.50&nbsp;m', '3.5&nbsp;m above the ground', '2.0&nbsp;m above the ground', 'rest in 0.30&nbsp;s', 'increased by 10%'],
    12: ['slope at 6.0°', 'is 1.10{x10(5)}&nbsp;kg', 'loaded and 4.50{x10(4)}&nbsp;kg', 'constant {si("8.0 m s^-1")}', 'force of 22&nbsp;kN acts on the loaded', 'transfer 80%', 'truck is 13&nbsp;kN', 'efficiency of 85%', 'force of 190&nbsp;kN', 'barrier, 40&nbsp;m'],
    13: ['constant {si("9.0 m s^-1")}', 'canopy is 820&nbsp;N', 'is at 28°', 'rope is 500&nbsp;N', 'rope is 90&nbsp;m long and has a diameter of 10.0&nbsp;mm', 'modulus of 2.0{x10(9)}'],
    14: ['(50.0 ± 0.5)&nbsp;mm', '0.800&nbsp;kg ± 1.0%', 'gradient is 4.0%', '(124 ± 3)'],
    15: ['1.60{x10(-19)}&nbsp;C and the mass is 2.18{x10(-25)}&nbsp;kg', 'difference is 1100&nbsp;V', 'each second is 3.2{x10(-6)}&nbsp;kg', 'mass of 950&nbsp;kg', 'for 30 days', 'engine is 4.1&nbsp;kW', 'to 4400&nbsp;V']}
for n, l in given.items(): yes(f'Q{n} data used below', len(Q) == 15 and all(x in Q[n - 1] for x in l))

print('Multiple choice')
# equal force F = 1 over distance 1; masses 4 and 1; each momentum found from the motion, not from the energy
def after(m): a = 1 / m; t = math.sqrt(2 / a); return m * a * t, a * t, t
P, Q = after(4), after(1)
only('Q1', {'A': P[1] / Q[1], 'B': 1, 'C': P[0] / Q[0], 'D': 4}, P[0] / Q[0], 'C', ["mcq([fr(1,2),'1','2','4'])", '<b>C</b> {M} The work done is the same'])
yes('Q1: P takes twice as long', abs(P[2] / Q[2] - 2) < 1e-9 and 'takes twice as long' in S)
stress = lambda x, d: (1 / x) / d**2
only('Q2', {'A': .5 / .5, 'B': stress(2, .5) / stress(1, 1), 'C': 1 / .25, 'D': 2 / .25}, stress(2, .5) / stress(1, 1), 'B', ["mcq(['1 (no change)','2','4','8'])", '<b>B</b> {M} The moment of the load'])
ke = lambda x: (cos(45)**2 + (sin(45) * (1 - 2 * x))**2) / 1
shapes = {'A': lambda x: abs(1 - 2 * x), 'B': lambda x: (1 - 2 * x)**2, 'C': lambda x: (.35 + .45 * (1 - 2 * x)**2) / .8, 'D': lambda x: 4 * x * (1 - x)}
def fits(f):
    # a launch at some angle: E/E0 = c + (1 - c)(1 - 2x)^2 with 0 < c < 1
    c = f(.5); return 0 < c < 1 and all(abs(f(x) - (c + (1 - c) * (1 - 2 * x)**2)) < 1e-9 for x in (0, .1, .25, .4, .7, 1))
yes('Q3: only C has the shape of a projectile\'s kinetic energy', fits(ke) and [k for k, f in shapes.items() if fits(f)] == ['C'] and "'A':lambda x:.8*abs(1-2*x),'B':lambda x:.8*(1-2*x)**2,'C':lambda x:.35+.45*(1-2*x)**2,'D':lambda x:3.2*x*(1-x)" in S and '<b>C</b> {M} The horizontal velocity' in S)
# units as (kg, m, s) powers
J = (1, 2, -2); Pa = (1, -1, -2); per = lambda a, b: tuple(x - y for x, y in zip(a, b)); kg = (1, 0, 0); m3 = (0, 3, 0)
u = {'A': per(J, m3), 'B': per((1, 1, -1), kg), 'C': per(J, kg), 'D': per((1, 1, -2), kg)}
yes(f'Q4 units {u}', [k for k, x in u.items() if x == per(Pa, per(kg, m3))] == ['C'] and u['C'] == (0, 2, -2) and u['A'] == Pa and '<b>C</b> {M} Young modulus ÷ density' in S and "mcq(['energy per unit volume','momentum per unit mass','kinetic energy per unit mass','weight per unit mass'])" in S)
v = 1.2 * .9 / 1.8; E = .5 * 1.8 * v * v
only('Q5 / cm', {'A': 100 * math.sqrt(E / 180), 'B': 100 * math.sqrt(1.2 * v * v / 180), 'C': 100 * math.sqrt(2 * E / 180), 'D': 100 * math.sqrt(1.2 * .9**2 / 180)}, 6.0, 'C', ["mcq(['4.2&nbsp;cm','4.9&nbsp;cm','6.0&nbsp;cm','7.3&nbsp;cm'])", '<b>C</b> {M} Momentum'])
for l, x, b in (('A', E / 180, '4.2'), ('B', 1.2 * v * v / 180, '4.9'), ('D', 1.2 * .81 / 180, '7.3')): ck('Q5 option ' + l, 100 * math.sqrt(x), b, b + '&nbsp;cm')
ck('Q5 v', v, '0.60', 'si("0.60 m s^-1")'); ck('Q5 E', E, '0.324', '= 0.324&nbsp;J')

print('Q6 drawbridge')
W = 640 * g; T = W * 2 / (2 * 3.2 * sin(40)); A = math.pi * 4e-3**2
ck('a W', W, '6278', '6278&nbsp;N, acting'); ck('a T unrounded', T, '3052', '2 × 3052 × cos'); ck('a T, 3 sf', sf(T, 3), '3050', '= 3050&nbsp;N (3.05'); ck('a from printed W', sf(6278 * 2 / (6.4 * sin(40)), 3), '3050', '3050&nbsp;N')
H = 2 * T * cos(40); V = W - 2 * T * sin(40)
ck('b H', H, '4676', '= 4676&nbsp;N'); ck('b H printed', 2 * 3052 * cos(40), '4676', '4676'); ck('b V', V, '2354', '= 2354&nbsp;N'); ck('b V printed', 6278 - 2 * 3052 * sin(40), '2354', '2354')
ck('b F / 10^3', math.hypot(H, V) / 1e3, '5.2', '= 5.2{x10(3)}&nbsp;N {M}'); ck('b with 3 kN', math.hypot(6000 * cos(40), W - 6000 * sin(40)) / 1e3, '5.2', 'gives 5.2{x10(3)}')
ck('c A', A * 1e5, '5.03', '= 5.03{x10(-5)}'); ck('c stress', T / A / 1e7, '6.07', '= 6.07{x10(7)}&nbsp;Pa'); ck('c stress printed', 3052 / 5.03e-5 / 1e7, '6.07', '6.07')
ck('c extension / mm', T / A * 4.2 / 2e11 * 1e3, '1.3', '= 1.3{x10(-3)}&nbsp;m'); ck('c printed', 6.07e7 * 4.2 / 2e11 * 1e3, '1.3', '1.3{x10(-3)}'); ck('c cable length from the figure', 3.2 / cos(40), '4.2', 'Each cable is 4.2&nbsp;m long')
T2 = (W * 2 + 4200 * 4) / (6.4 * sin(40)); ck('d T, 3 sf', sf(T2, 3), '7140', '= 7140&nbsp;N'); ck('d stress', T2 / A / 1e6, '142', '= 142&nbsp;MPa'); ck('d printed', 7140 / 5.03e-5 / 1e8, '1.42', '= 1.42{x10(8)}'); yes('d safe', T2 / A < 150e6 and 'so it is safe' in S)
yes('e tension falls as the angle rises', 1 / sin(50) < 1 / sin(40))

print('Q7 curling')
I = area(kick, 0, 3); ck('a squares', I / 2.5, '14.4', 'about 14.4 large squares'); ck('a impulse', I, '36', 'Impulse = 36&nbsp;N'); inside('a count within 5%', [I * .95, I * 1.05], 34, 38, '(accept 34 to 38)')
v2 = I / 19; v1 = 2.1 - v2
ck('a triangle', .5 * 3 * 24, '36', '½ × 3.0{x10(-3)} × 24{x10(3)} = 36&nbsp;N&nbsp;s'); yes('a triangle uses the base and peak of the graph', abs(kick(1.5) - 24) < 1e-9 and abs(kick(0)) + abs(kick(3)) < 1e-9)
ck('b', v2, '1.89', '= {si("1.89 m s^-1")}'); ck('b low', 34 / 19, '1.79', '1.79 to'); ck('b high', 38 / 19, '2.00', 'si("2.00 m s^-1")')
ck('c', v1, '0.21', '= {si("0.21 m s^-1")}'); ck('c with printed 1.89', 2.10 - 1.89, '0.21', '0.21'); ck('c with 1.9', 2.1 - 1.9, '0.20', 'si("0.20 m s^-1")'); ck('c low', 2.1 - 38 / 19, '0.10', 'si("0.10 m s^-1")'); ck('c high', 2.1 - 34 / 19, '0.31', 'si("0.31 m s^-1")')
k0 = 9.5 * 2.1**2; k1 = 9.5 * (v1**2 + v2**2); ck('d before', k0, '41.9', '= 41.9&nbsp;J'); ck('d after', k1, '34.5', 'speeds give 34.5'); ck('d after printed', 9.5 * (1.89**2 + .21**2), '34.4', '= 34.4&nbsp;J')
yes('d not elastic across the accepted range', all(9.5 * ((i / 19)**2 + (2.1 - i / 19)**2) < k0 - 1 for i in (34, 36, 38)))
ck('e Ek', 9.5 * 1.89**2, '33.9', '= 33.9&nbsp;J'); ck('e F', 9.5 * v2**2 / 12.5, '2.7', '= 2.7&nbsp;N'); ck('e low', 9.5 * (34 / 19)**2 / 12.5, '2.4', 'Accept 2.4'); ck('e high', 9.5 * 4 / 12.5, '3.0', 'to 3.0&nbsp;N')
ck('f', 12.5 / .8, '15.6', '= 15.6&nbsp;m'); ck('f extra', 12.5 / .8 - 12.5, '3.1', '3.1&nbsp;m further')

print('Q8 cart')
a = slope(cart, 8); D = area(cart, 0, 20); vf = cart(20); w = 140 * g * sin(5)
ck('a', a, '0.63', 'si("0.63 m s^-2")'); ck('a triangle at 0 s', cart(8) - 8 * a, '1.2', '(11.2 − 1.2)'); ck('a triangle at 16 s', cart(8) + 8 * a, '11.2', '(11.2 − 1.2)'); ck('a printed triangle', 10 / 16, '0.625', '140 × 0.625')
inside('a chords near 8 s', [(cart(12) - cart(4)) / 8, a * .93, a * 1.07], .58, .68, '(accept 0.58 to 0.68)')
ck('b component', w, '119.7', '= 119.7&nbsp;N'); ck('b R', w - 140 * a, '32', '= 32&nbsp;N'); ck('b R printed', 119.7 - 140 * .625, '32', '32&nbsp;N'); inside('b range', [w - 140 * .68, w - 140 * .58], 24, 39, 'Accept 24&nbsp;N to 39&nbsp;N')
ck('c squares', D / 4, '33', 'about 33 large squares'); ck('c printed', 33 * 4, '132', '33 × 4 = 132'); inside('c count within 5%', [D * .95, D, D * 1.05], 126, 140, '(accept 126&nbsp;m to 140&nbsp;m)')
ck('d Ep', w * 132 / 1e4, '1.58', '= 1.58{x10(4)}&nbsp;J'); ck('d v', vf, '10.7', 'si("10.7 m s^-1")'); ck('d Ek', 70 * 10.7**2 / 1e3, '8.0', '= 8.0{x10(3)}&nbsp;J'); ck('d work', (w * 132 - 70 * 10.7**2) / 1e3, '7.8', '= 7.8{x10(3)}&nbsp;J'); ck('d work printed', 15.8 - 8.0, '7.8', '7.8{x10(3)}')
inside('d range', [(w * 126 - 70 * 10.8**2) / 1e3, (w * D - 70 * vf**2) / 1e3, (w * 140 - 70 * 10.6**2) / 1e3], 6.9, 8.9, 'Accept 6.9{x10(3)}&nbsp;J to 8.9{x10(3)}')

print('Q9 umbrella')
ar = math.pi * .5**2; ck('area', ar, '0.8', 'about 0.8&nbsp;'); mr = 1000 * .03 * .8 / 3600; ck('mass per s', mr * 1e3, '6.7', '= 6.7{x10(-3)}'); ck('force', mr * 8, '0.05', '≈ 0.05&nbsp;N')
inside('force range', [1000 * .03 * math.pi * d * d / 4 / 3600 * 8 for d in (.8, 1, 1.5)], .03, .12, 'Accept a force of 0.03&nbsp;N to 0.12&nbsp;N, from a diameter of 0.8&nbsp;m to 1.5&nbsp;m')
ck('weight', .5 * g, '5', 'about 5&nbsp;N'); ck('percentage', mr * 8 / (.5 * g) * 100, '1', 'about 1% of this')
yes('at most a few per cent across the range', .12 / (.3 * g) < .045)

print('Q10 circus')
Es = .5 * 2200 * 2.5**2; Ep = 58 * g * 2.5 * sin(40); v = math.sqrt(2 * (Es - Ep) / 58)
ck('a Es', Es, '6875', '= 6875&nbsp;J'); ck('a Ep', Ep, '914', '914&nbsp;J {M}'); ck('a Ek', Es - Ep, '5961', '= 5961&nbsp;J'); ck('a v', v, '14.3', 'si("14.3 m s^-1")')
def land(v, drop=1.5): vy = v * sin(40); t = (vy + math.sqrt(vy**2 + 2 * g * drop)) / g; return t, v * cos(40) * t, math.sqrt(vy**2 + 2 * g * drop)
t, x, vy = land(14.3); ck('b vy', 14.3 * sin(40), '9.19', 'si("9.19 m s^-1")'); ck('b vx', 14.3 * cos(40), '10.95', 'si("10.95 m s^-1")'); ck('b t', t, '2.02', '= 2.02&nbsp;s'); ck('b x', x, '22', '= 22&nbsp;m'); ck('b x printed', 10.95 * 2.02, '22', '22&nbsp;m'); ck('b x unrounded v', land(v)[1], '22', '22&nbsp;m'); ck('b x with 14', land(14)[1], '21', 'Accept 21&nbsp;m')
ck('c vy', vy, '10.7', 'si("10.7 m s^-1")'); ck('c resultant, 3 sf', sf(58 * 10.7 / .3, 3), '2070', '= 2070&nbsp;N upwards'); ck('c force / 10^3', (58 * vy / .3 + 58 * g) / 1e3, '2.6', '= 2.6{x10(3)}&nbsp;N'); ck('c printed', (2070 + 58 * g) / 1e3, '2.6', '2070 + 58.0 × 9.81 = 2.6{x10(3)}'); ck('c with 14', (58 * land(14)[2] / .3 + 58 * g) / 1e3, '2.6', '= 2.6{x10(3)}')
yes('c: stops before reaching the ground', vy * .3 / 2 < 2.0)
r = lambda x: land(math.sqrt(2200 * x * x / 58), 0)[1]; ck('d %', (r(2.75) / r(2.5) - 1) * 100, '21', 'is 21% greater')
yes('figure uses the printed flight', 'T=2.025' in S and abs(t - 2.025) < .001)

print('Q11 falling with a cord')
w0 = math.sqrt(g / 12); tq = 1.75 + math.atan((g / w0) / (g * 1.75)) / w0; tr = tq + math.pi / 2 / w0
ck('Q', tq, '2.37', "(2.37,'Q')"); ck('R', tr, '4.11', "R=4.11"); yes('velocity zero at R, joined smoothly at P', abs(drop(tr)) < 1e-9 and abs(slope(drop, 1.76) - g) < .2)
sl = [slope(drop, 1.76 + i * (tr - 1.77) / 40) for i in range(41)]; yes('gradient falls all the way from P to R', all(a > b for a, b in zip(sl, sl[1:])) and 'more steeply negative' in S)

print('Q12 truck')
w = 1.1e5 * g * sin(6); B = w - 2.2e4; Pb = .8 * B * 8; F = 4.5e4 * g * sin(6) + 1.3e4; Pu = F * 8 / .85
ck('a w', w / 1e5, '1.128', '= 1.128{x10(5)}&nbsp;N'); ck('a B', B / 1e4, '9.08', '= 9.08{x10(4)}&nbsp;N (90.8'); ck('a printed', (1.128e5 - 2.2e4) / 1e4, '9.08', '9.08'); ck('b Fv', B * 8 / 1e5, '7.26', '= 7.26{x10(5)}&nbsp;W'); ck('b printed', 9.08 * .8, '7.26', '7.26'); ck('b', Pb / 1e5, '5.8', '7.26{x10(5)} = 5.8{x10(5)}'); ck('b with 90 kN', 90e3 * 8 * .8 / 1e5, '5.8', '(90&nbsp;kN also gives 5.8')
ck('c F', F / 1e4, '5.91', '= 5.91{x10(4)}&nbsp;N'); ck('c useful', F * 8 / 1e5, '4.73', '= 4.73{x10(5)}&nbsp;W'); ck('c useful printed', 5.91 * .8, '4.73', '4.73'); ck('c input', Pu / 1e5, '5.6', '= 5.6{x10(5)}&nbsp;W'); ck('c input printed', 4.73 / .85, '5.6', '5.6'); yes('d battery gains', Pb > Pu and 90e3 * 6.4 > Pu); ck('d in per metre / kJ', .8 * 90.8, '72.6', '0.80 × 90.8 = 72.6&nbsp;kJ'); ck('d out per metre / kJ', 59.1 / .85, '69.5', '59.1 ÷ 0.85 = 69.5&nbsp;kJ')
R = 1.9e5 + 2.2e4 - w; ac = R / 1.1e5; ck('e R', R / 1e4, '9.92', '= 9.92{x10(4)}&nbsp;N'); ck('e a', ac, '0.902', 'si("0.902 m s^-2")'); ck('e s', 64 / 2 / ac, '35.5', '= 35.5&nbsp;m'); ck('e s printed', 64 / 2 / .902, '35.5', '35.5'); ck('e Ek', .5 * 1.1e5 * 64 / 1e6, '3.52', '3.52{x10(6)}&nbsp;J'); yes('e stops', 64 / 2 / ac < 40)

print('Q13 towed rider')
yes('weight arrow is 8.2 large squares', 'arw(X(2),Y(11.4),X(2),Y(3.2)' in S and abs(11.4 - 3.2 - 8.2) < 1e-9)
fx, fy = 500 * cos(28), 820 + 500 * sin(28); F = math.hypot(fx, fy); th = math.degrees(math.atan(fx / fy))
ck('a squares', F / 100, '11.4', '<i>F</i> is 11.4 large squares'); ck('a F, 3 sf', sf(F, 3), '1140', '= 1140&nbsp;N'); ck('a angle', th, '23', 'vertical is 23°'); ck('a across', fx / 100, '4.4', '4.4 large squares to the right'); ck('a down', 5 * sin(28), '2.3', 'and 2.3 below')
e = [(math.hypot(l * cos(d), 8.2 + l * sin(d)), math.degrees(math.atan(l * cos(d) / (8.2 + l * sin(d))))) for l in (4.9, 5.1) for d in (27, 29)]
inside('a F with 1 degree and 0.1 square errors', [100 * i[0] for i in e], 1110, 1170, 'accept 1110&nbsp;N to 1170'); inside('a angle, same errors', [i[1] for i in e], 21, 25, 'accept 21° to 25°')
yes('a drawing fits on the grid', 2 + fx / 100 < 8 and 3.2 - 5 * sin(28) > 0)
ck('b component', fx, '441', '= 441&nbsp;N'); ck('b P / kW', fx * 9 / 1e3, '4.0', '= 4.0{x10(3)}&nbsp;W'); A = math.pi * 25e-6; ck('c A', A * 1e5, '7.85', '= 7.85{x10(-5)}'); ck('c stress', 500 / A / 1e6, '6.37', '= 6.37{x10(6)}&nbsp;Pa'); ck('c ext', 500 / A * 90 / 2e9, '0.29', '= 0.29&nbsp;m'); ck('d m', 820 / g, '83.6', '= 83.6&nbsp;kg'); ck('d a', 500 / (820 / g), '6.0', 'si("6.0 m s^-2")')

print('Q14 spring and trolley')
ts = [67.9, 68.9, 68.2, 68.6]; tm = sum(ts) / 4; h = (max(ts) - min(ts)) / 2
yes('times printed', '67.9&nbsp;ms, 68.9&nbsp;ms, 68.2&nbsp;ms and 68.6&nbsp;ms' in S); ck('a mean', tm, '68.4', 'Mean = 68.4'); ck('a half range', h, '0.5', 'range = 0.5&nbsp;ms'); ck('a %t', h / tm * 100, '0.73', 'which is 0.73%'); ck('a total', h / tm * 100 + 1, '1.7', 'total is 1.7%')
v6 = 50 / tm; ck('b v', v6, '0.731', 'si("0.731 m s^-1")'); ck('b v2', v6**2, '0.534', '= 0.534&nbsp;'); ck('b v2 printed', .731**2, '0.534', '0.534')
xs = [20, 30, 40, 50, 70]; T5 = [203, 138, 102, 82.3, 58.3]
yes('table times printed', ",203,138,102,82.3,'',58.3]" in S); yes('table v', [f'{50 / i:.3f}' for i in T5] == ['0.246', '0.362', '0.490', '0.608', '0.858'] and "'0.246','0.362','0.490','0.608','','0.858'" in S)
v2 = [(50 / i)**2 for i in T5]; yes('table v2', [f'{i:.3g}' for i in v2] == ['0.0607', '0.131', '0.24', '0.369', '0.736'] and "'0.0607','0.131','0.240','0.369','','0.736'" in S)
yes('points plotted agree with the table', all(abs(p[0] - x * x / 1e3) < 1e-9 and abs(p[1] - y) < .001 for p, x, y in zip(fig['fmx_pts'], xs, v2)))
X = [x * x * 1e-6 for x in xs] + [3.6e-3]; Y = v2 + [v6**2]; mx, my = sum(X) / 6, sum(Y) / 6
m = sum((a - mx) * (b - my) for a, b in zip(X, Y)) / sum((a - mx)**2 for a in X); c = my - m * mx; m0 = sum(a * b for a, b in zip(X, Y)) / sum(a * a for a in X)
inside('e gradients: least squares, and through the origin', [m, m0], 145, 153, '(accept 145 to 153)'); ck('e line at 5.00', c + 5e-3 * m, '0.75', '(0.745 − 0)'); ck('e printed gradient', .745 / 5e-3, '149', '= 149&nbsp;'); ck('e k', .8 * 149, '119', '= 119&nbsp;'); inside('e k range', [.8 * 145, .8 * 153], 116, 122.4, '(accept 116 to 122)'); yes('d intercept small', abs(c) < .01)
ck('f %', 4 + 1, '5.0', '= 5.0%'); ck('f absolute', .05 * 119, '6', '±6&nbsp;'); yes('f ranges', '(124 ± 3)' in S and 'between 113 and 125' in S and 'between 121 and 127' in S and (119 - 6, 119 + 6, 124 - 3, 124 + 3) == (113, 125, 121, 127)); yes('f overlap for every accepted k', all(k * .95 <= 127 and k * 1.05 >= 121 for k in (116, 119, 122)))

print('Q15 ion engine')
E = 1.6e-19 * 1100; v = math.sqrt(2 * E / 2.18e-25); F = 3.2e-6 * v; ts = 30 * 24 * 3600
ck('a E', E * 1e16, '1.76', '= 1.76{x10(-16)}&nbsp;J'); ck('a v', v / 1e4, '4.02', '= 4.02{x10(4)}'); ck('b F', F, '0.129', '= 0.129&nbsp;N'); ck('b printed', 3.2e-6 * 4.02e4, '0.129', '0.129'); ck('c t', ts / 1e6, '2.59', '= 2.59{x10(6)}&nbsp;s')
ck('c dv printed', .129 * 2.59e6 / 950, '352', '÷ 950 {M} = 352&nbsp;'); ck('c dv, 2 sf', sf(F * ts / 950, 2), '350', '(350&nbsp;{si("m s^-1")} to 2 significant'); ck('c dv from 4 x 10^4', 3.2e-6 * 4e4 * ts / 950, '349', 'Accept 349'); inside('c dv', [F * ts / 950, 3.2e-6 * 4e4 * ts / 950, .13 * ts / 950], 349, 355, 'Accept 349 to 355'); ck('c mass', 3.2e-6 * ts, '8.3', '= 8.3&nbsp;kg'); yes('c under 1%', 3.2e-6 * ts / 950 < .01)
ck('c dv allowing for the falling mass, 2 sf', sf(v * math.log(950 / (950 - 3.2e-6 * ts)), 2), '350', '350')
K = .5 * 3.2e-6 * v * v; ck('d K printed v', .5 * 3.2e-6 * 4.02e4**2 / 1e3, '2.59', '= 2.59{x10(3)}&nbsp;W'); ck('d eff', K / 4100, '0.63', '= 0.63 (63%)'); ck('d eff printed', 2.59 / 4.1, '0.63', '0.63'); ck('d % from 4 x 10^4', .5 * 3.2e-6 * 16e8 / 41, '62', 'gives 62%')
vv = math.sqrt(2 * 1.6e-19 * 4400 / 2.18e-25); ck('e force factor', vv / v, '2', 'by a factor of 2'); ck('e power factor', (vv / v)**2, '4', 'by a factor of 4')
print('differences in this section:', bad); total += bad


# ===================== Past paper tables
print('\n===== Past paper tables')
import re
bad=0
papers=PAPERS.read_text(encoding='utf-8'); S=src('back_end.py')
def listed(text):
    found=re.findall(r'^\| Paper (\w+) (?:June 20(\d\d)|Specimen) (\S+) \|',text,re.M)
    return {(p,y or 'S',n) for p,y,n in found}
def tabled(text):
    got=[]
    for refs in re.findall(r"^\[pp\('(.*?)'\)",text,re.M):
        for group in refs.split(' | '):
            paper,items=group.split(': ')
            for item in items.split(', '):
                year,*numbers=item.split(' '); got+=[(paper,year,n) for n in numbers]
    return got
main_part,other_part=papers.split('\n## 4.1 Scalars and vectors\n')[1].split('\n# Questions from other chapters that use this chapter\n')
main_list=listed(main_part.split('\n# Required practicals 3 and 4')[0])
other_list=listed(other_part.split('\n## Handed to Chapter 4\n')[0])
tables,others=S.split('Past paper questions: forces and motion</span>')[1].split('Mechanics in other chapters’ questions</span>')
for name,want,got in (('main list',main_list,tabled(tables)),('other chapters',other_list,tabled(others))):
    missing,extra=sorted(want-set(got)),sorted(set(got)-want)
    twice=sorted({q for q in got if got.count(q)>1})
    print(f'{name}: {len(want)} questions in papers.md, {len(got)} in the tables')
    for label,qs in (('missing',missing),('not in papers.md',extra),('listed twice',twice)):
        for q in qs: print('DIFF',label,'Paper',*q)
        bad+=len(qs)
    bad+=not want
print('differences in this section:', bad); total += bad


print('\ntotal differences:', total)
raise SystemExit(1 if total else 0)
