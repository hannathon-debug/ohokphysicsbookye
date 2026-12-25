"""Separate solutions for Chapter 9.

Every worked example and every question is recalculated here from the data in
the question, then compared with the value printed in the book. Run it after
any change to build.py:

    python chapters/ch9/verify.py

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


# ===================== 9.1 The refracting telescope
print('\n===== 9.1 The refracting telescope')
import math
bad=0; D=src('defs_91.py'); T=src('body_91.py'); K=src('ans_91.py')
def sf(v,n): return float(f'{v:.{n-1}e}')
def chk(name,calc,book,n,text,where):
    # n is the number of significant figures printed; text is the value as the book prints it
    global bad
    ok=math.isclose(sf(calc,n),book,rel_tol=1e-9); seen=text in where; bad+=(not ok)+(not seen)
    print(f'{"ok  " if ok and seen else "DIFF"} {name}: calculated {calc:.5g}, book {book}'+('' if seen else f' NOT FOUND: {text}'))
def yes(name,cond):
    global bad
    bad+=not cond; print(f'{"ok  " if cond else "DIFF"} {name}')
rad=math.pi/180
yes('Sun and Moon: width ratio and distance ratio both about 400',abs(2*6.96e8/3.47e6/400-1)<.03 and abs(1.50e11/3.84e8/400-1)<.03)
yes('small angle better than 1% at 0.1 rad',math.tan(.1)/.1-1<.01)
yes('Ex 1 data','3.47{x10(6)}&nbsp;m and is 3.84{x10(8)}' in T)
chk('Ex 1 rad',3.47e6/3.84e8,9.04e-3,3,'9.04{x10(-3)}&nbsp;rad',T); chk('Ex 1 degrees',3.47e6/3.84e8/rad,.518,3,'0.518°',T)
chk('Ex 2 M',1.20/25e-3,48,2,'{fr("1.20","0.025")} = 48',T); chk('Ex 2 separation',1.20+25e-3,1.225,4,'1.225&nbsp;m',T)
chk('Ex 3 fe',.910/13,.07,3,'0.0700&nbsp;m',T); chk('Ex 3 fo',12*.910/13,.84,3,'0.840&nbsp;m',T); chk('Ex 3 wrong method',.910/12,.0758,3,'0.0758&nbsp;m',T)
chk('Ex 4 angle',1.3e-2/60,2.17e-4,3,'2.17{x10(-4)}&nbsp;rad',T); chk('Ex 4 diameter',1.3e-2/60*3.84e8,8.3e4,2,'8.3{x10(4)}&nbsp;m (83&nbsp;km)',T); chk('Ex 4 with rounded angle',2.17e-4*3.84e8,8.3e4,2,'8.3{x10(4)}',T)
chk('Ex 5 M',3.0e-4/6.0e-6,50,2,'{fr("3.0 × 10<sup>−4</sup>","6.0 × 10<sup>−6</sup>")} = 50',T); chk('Ex 5 fe',.90/(3.0e-4/6.0e-6),.018,2,'0.018&nbsp;m (18&nbsp;mm)',T)
chk('Q2a fo',8.0*28,224,3,'224&nbsp;mm',D); chk('Q2a separation',8.0*28+28,252,3,'252&nbsp;mm',D); chk('Q2b rad',8.0*9.0e-3,.072,2,'0.072&nbsp;rad',D); chk('Q2b degrees',8.0*9.0e-3/rad,4.1,2,'4.1°',D); chk('Q2c mm',9.0e-3*224,2.0,2,'224 = 2.0&nbsp;mm',D)
f={'P':15,'Q':40,'R':600,'S':1200}; pairs=[(o,e) for o in f for e in f if o!=e]; best=max(pairs,key=lambda x:f[x[0]]/f[x[1]])
yes('Q3 lens data',"['focal length / mm','15','40','600','1200']" in D); yes(f'Q3a pair is S, P: {best}',best==('S','P')); chk('Q3a M',1200/15,80,2,'1200 ÷ 15 = 80',D)
fit=[x for x in pairs if f[x[0]]+f[x[1]]<=700]; b2=max(fit,key=lambda x:f[x[0]]/f[x[1]]); yes(f'Q3b pair is R, P: {b2}',b2==('R','P')); chk('Q3b M',600/15,40,2,'600 ÷ 15 = 40',D); chk('Q3b separation',615,615,3,'615&nbsp;mm (0.615&nbsp;m)',D); chk('Q3c M',15/1200,.0125,3,'0.0125',D); chk('Q3c factor',1200/15,80,2,'(80 times)',D)
e=.624/13; o=.624-e; chk('Q4a fe',e,.048,2,'0.048&nbsp;m',D); chk('Q4a fo',o,.576,3,'0.576&nbsp;m',D); chk('Q4a wrong method',.624/12,.052,2,'0.624 ÷ 12 = 0.052&nbsp;m',D); chk('Q4b separation',o+e/2,.6,3,'0.600&nbsp;m',D); chk('Q4b move',.624-(o+e/2),.024,2,'0.024&nbsp;m (24&nbsp;mm) closer',D); chk('Q4c M',o/(e/2),24,2,'0.576 ÷ 0.024 = 24',D)
yes('Q5 diagram has M = 4','fo=288,fe=72' in D and 288/72==4)
a=22e3/3.8e8; m=3.0e-4/a; chk('Q7a angle',a,5.8e-5,2,'5.8{x10(-5)}&nbsp;rad',D); chk('Q7b angle 3 sf',a,5.79e-5,3,'5.79{x10(-5)}',D); chk('Q7b M',m,5.18,3,'= 5.18 {M}',D); chk('Q7b fe 3 sf',.50/m,.0965,3,'0.0965&nbsp;m',D); yes('Q7b fe printed 0.096 or 0.097','0.096&nbsp;m' in D and 'accept 0.097&nbsp;m' in D and .096<=.50/m<=.097); chk('Q7b from 6e-5',.50*6e-5/3.0e-4,.10,2,'0.10&nbsp;m from 6',D)
yes('Q7c suitable eyepieces',[x for x in (110,80,25) if x/1000<=.50/m]==[80,25] and '80&nbsp;mm and 25&nbsp;mm, because' in D); chk('Q7d angle',3.0e-4*.025/.50,1.5e-5,2,'= 1.5{x10(-5)}&nbsp;rad',D); chk('Q7d separation',3.0e-4*.025/.50*3.8e8,5700,2,'5700&nbsp;m',D)
M=1.08/.030; dv=1.21e7; D1,D2=1.61*1.50e11,.38*1.50e11; i1,i2=M*dv/D1,M*dv/D2; yes('Q8 data printed','Venus has a diameter of 1.21{x10(7)}&nbsp;m.' in D and 'objective is 1.08&nbsp;m and the focal length of the eyepiece is 30&nbsp;mm' in D and "['distance from the Earth to Venus / AU','1.61','0.38']" in D and 'The Moon subtends an angle of 9.0{x10(-3)}&nbsp;rad at the unaided eye. The student' in D)
chk('Q8a M',M,36,2,'1.08 ÷ 0.030 = 36 {M}',D); chk('Q8a distance',D1,2.42e11,3,'1.61 × 1.50{x10(11)} = 2.42{x10(11)}&nbsp;m',D); chk('Q8a angle at the eye',dv/D1,5.0e-5,2,'(2.42{x10(11)}) = 5.0{x10(-5)}&nbsp;rad',D); chk('Q8a image',i1,1.8e-3,2,'36 × 5.0{x10(-5)} = 1.8{x10(-3)}&nbsp;rad',D)
chk('Q8b image',i2,7.6e-3,2,'1.61 ÷ 0.38 = 7.6{x10(-3)}&nbsp;rad',D); chk('Q8b date 2 distance',D2,5.7e10,2,'÷ (5.7{x10(10)})',D); yes('Q8b rounded routes are inside the accept range',all(7.5e-3<=x<=7.7e-3 for x in (1.8e-3*1.61/.38,36*2.1e-4,36*2.12e-4,1.8e-3*2.42e11/5.7e10,1.8e-3*2.4e11/5.7e10))); yes('Q8b smaller than the Moon',i2<9.0e-3); yes('Q8c smaller percentage uncertainty on date 2',1/i2<1/i1)
yes('Q8 both distances possible for an orbit of 1.08e11 m',all(1.50e11-1.08e11<x<1.50e11+1.08e11 for x in (D1,D2)))
for h in (20,0,-20):
    k=(-10-h)/80; e100=h+k*100; yes(f'Q9 ray at {h} mm: drawn position at the eyepiece agrees',math.isclose(e100,-10-(10+h)*.25))
yes('Q9 rays leave parallel to the line from the crossing point through the eyepiece centre',math.isclose((0+10)/(100-80),15/30))
a1=10/800; a2=15/300; chk('Q9b i',a1,.0125,3,'0.0125&nbsp;rad',D); chk('Q9b ii',a2,.05,2,'0.050&nbsp;rad',D); chk('Q9c foci',80/20,4.0,2,'80 ÷ 20 = 4.0',D); chk('Q9c angles',a2/a1,4.0,2,'0.050 ÷ 0.0125 = 4.0',D)
pa=math.atan(a1*10),math.atan(a2*10); print(f'     Q9d angles on the page {pa[0]/rad:.1f} and {pa[1]/rad:.1f} degrees, ratio {pa[1]/pa[0]:.2f}'); yes('Q9d page ratio is not 4.0',abs(pa[1]/pa[0]-4)>.2)
short=.930-.905; fo=.930-2*short; chk('Ch short fe',short,.025,2,'<i>f</i><sub>e</sub> = 0.025&nbsp;m and 0.050&nbsp;m',K); chk('Ch fo',fo,.88,3,'0.880&nbsp;m',K); yes('Ch second distance',math.isclose(fo+short,.905))
chk('Ch M1',fo/(2*short),17.6,3,'= 17.6',K); chk('Ch M2',fo/short,35.2,3,'= 35.2',K); chk('Ch b1',fo/(2*short)*1.2e-5,2.1e-4,2,'2.1{x10(-4)}',K); chk('Ch b2',fo/short*1.2e-5,4.2e-4,2,'4.2{x10(-4)}',K); yes('Ch b decision',17.6*1.2e-5<3.0e-4<35.2*1.2e-5)
for m in (12,500): yes(f'Ch c percentage error for M = {m}',math.isclose(((m+1)/m-1)*100,100/m))
chk('Ch c M = 500',100/500,.2,1,'only 0.2%',K)
print('differences in this section:', bad); total += bad


# ===================== 9.2 Reflecting telescopes and aberrations
print('\n===== 9.2 Reflecting telescopes and aberrations')
import math
bad=0; D=src('defs_92.py'); T=src('body_92.py'); K=src('ans_92.py')
def sf(v,n): return float(f'{v:.{n-1}e}')
def chk(name,calc,book,n,text,where):
    global bad
    ok=math.isclose(sf(calc,n),book,rel_tol=1e-9); seen=text in where; bad+=(not ok)+(not seen)
    print(f'{"ok  " if ok and seen else "DIFF"} {name}: calculated {calc:.5g}, book {book}'+('' if seen else f' NOT FOUND: {text}'))
def yes(name,cond):
    global bad
    bad+=not cond; print(f'{"ok  " if cond else "DIFF"} {name}')
# the figures: the drawn paths must obey the law of reflection and Snell's law
g={'math':math,'C':'','sv':lambda *a,**k:''}; exec(D[D.index('f92_R='):D.index('def x9B')],g)
pr,sec,hit,f,q=g['f92_geo'](); (x1,y1),(x2,y2)=hit(92)
def turn(a,p,b,t):
    # angles that the incoming and outgoing rays make with the tangent t at p
    u=(p[0]-a[0],p[1]-a[1]); v=(b[0]-p[0],b[1]-p[1]); c=lambda w:(w[0]*t[0]+w[1]*t[1])/math.hypot(*w)/math.hypot(*t); return abs(c(u)-c(v))
dx=lambda fn,h:(fn(h+1e-4)-fn(h-1e-4))/2e-4
yes('Cassegrain figure: ray obeys the law of reflection at the primary',turn((-376,92),(x1,y1),(x2,y2),(dx(pr,92),1))<1e-6)
yes('Cassegrain figure: ray obeys the law of reflection at the secondary, going to the crossing point',turn((x1,y1),(x2,y2),(-q,0),(dx(sec,y2),1))<1e-6)
yes('Cassegrain figure: rays pass outside the secondary, through the hole, and hit the eyepiece',92>34>y2 and y2/(-q-x2)*q<12 and y2/(-q-x2)*(q+62)<24)
yes('Cassegrain figure: rays cross after the secondary and in front of the hole',x2<-q<0)
yes('Cassegrain figure: secondary bulges towards the primary',sec(0)>sec(30))
R=240
for h in (125,36):
    ph=math.asin(h/R); hx=R-R*math.cos(ph); back=hx+h/math.tan(2*ph); yes(f'mirror figure: ray at {h} px crosses where the law of reflection puts it',math.isclose(back,g['f92_sph'](R,h)))
yes('mirror figure: outer rays focus nearer the mirror',g['f92_sph'](R,125)<g['f92_sph'](R,36))
tr=lambda h,n:g['f92_trace'](h,n,300,33,0)[4]
yes('lens figure: outer rays focus nearer the lens',tr(84,1.5)<tr(30,1.5)); yes('lens figure: blue focus nearer than red',tr(78,1.62)<tr(78,1.44)); F=1/(.5*(2/300-.5*33/(1.5*300**2))); axial=F*(1-.5*33/(1.5*300))+33/2; yes(f'lens figure: near-axis focus {tr(1,1.5):.1f} px agrees with the lens equation for a thick lens, {axial:.1f} px',abs(tr(1,1.5)-axial)<.1)
sl=lambda h,n:g['f92_trace'](h,n,300,33,0)[3]
yes('Q5c: beam near the edge bends towards the axis, blue more than red; beam on the axis is not bent',sl(84,1.62)<sl(84,1.44)<0 and abs(sl(1e-9,1.62))<1e-9 and abs(sl(1e-9,1.44))<1e-9)
# Q4: one glass (indices of a crown glass at 436, 546 and 656 nm) and one lens reproduce the table
rows={'violet':(1.5267,788,785),'green':(1.5187,800,797),'red':(1.5143,807,804)}; RR=2*.5187*800; off=g['f92_trace'](.5,1.5187,RR,4,0)[4]-800
for c,(n,a,b) in rows.items():
    yes(f'Q4 {c} printed',f"['{c}'" in D and f"'{a}','{b}']" in D); ca,cb=(g['f92_trace'](h,n,RR,4,0)[4]-off for h in (.5,40)); yes(f'Q4 {c}: a real lens gives {ca:.1f} and {cb:.1f}',round(ca)==a and round(cb)==b)
yes('Q4b violet focus drawn nearer than red',"((330,'#7a4fb5'),(430,'#d9534f'))" in D); yes('Q4c violet crosses before 800 mm and red after',788<800<807 and 785<800<804)
chk('Q6a fraction',(.070/.20)**2,.12,2,'= 0.12, which is 12%',D); yes('Q6 data',"['X','refractor','0.20','none','2.6','48'],['Y','Cassegrain, parabolic primary','0.20','0.070','0.60','14']" in D)
P=[1.499,1.492,1.479,1.457]; yes('Q7 P printed',"['distance for mirror P / m','1.499','1.492','1.479','1.457']" in D)
for h,b in zip((.1,.3,.5,.7),P): yes(f'Q7 P at {h} m: sphere of radius 3.00 m gives {3-1.5/math.cos(math.asin(h/3)):.4f}',round(3-1.5/math.cos(math.asin(h/3)),3)==b)
chk('Q7 whole spread',P[0]-P[3],.042,2,'1.499 − 1.457 = 0.042&nbsp;m',D); chk('Q7 covered spread',P[0]-P[1],.007,1,'1.499 − 1.492 = 0.007&nbsp;m',D); yes('Q7 one sixth',round((P[0]-P[3])/(P[0]-P[1]))==6 and 'one sixth' in D)
s=1.20/2; w=lambda x:.40*(1.20-x)/1.20
chk('Ch a',s,.6,2,'<i>s</i> = 0.60&nbsp;m',K); chk('Ch b width',w(.60),.2,2,'0.40 × 0.60 ÷ 1.20 = 0.20&nbsp;m',K); chk('Ch b blocked %',(w(.6)/.4)**2*100,25,2,'0.25, which is 25%',K); chk('Ch c width',w(.90),.1,2,'0.40 × 0.30 ÷ 1.20 = 0.10&nbsp;m',K); chk('Ch c blocked %',(w(.9)/.4)**2*100,6.25,3,'0.0625, which is 6.3% (6.25%)',K); chk('Ch d meeting point from primary',.90-(1.20-.90),.6,2,'still 0.60&nbsp;m from the primary',K)
print('differences in this section:', bad); total += bad


# ===================== 9.3 Resolving power, collecting power and detectors
print('\n===== 9.3 Resolving power, collecting power and detectors')
import math
bad=0; D93=src('defs_93.py'); B93=src('body_93.py'); A93=src('ans_93.py')
def flat(s):
    import re
    s=re.sub(r'\{x10\((-?\d+)\)\}',lambda m:'e'+m[1],s)
    return re.sub(r' × 10<sup>−(\d+)</sup>',r'e-\1',s).replace('&nbsp;',' ').replace('<i>','').replace('</i>','')
FD,FB,FA=flat(D93),flat(B93),flat(A93)
def chk(name,calc,shown,where,sf=None):
    # shown is the text printed in the book; its first number must match calc to the figures printed
    global bad
    num=shown.split('|')[0]; m=num.split('e')[0]; e=int(num.split('e')[1]) if 'e' in num else 0
    dp=len(m.split('.')[1]) if '.' in m else 0
    if sf: dp=sf-1-math.floor(math.log10(abs(calc/10**e)))
    ok=abs(round(calc/10**e+1e-12,dp)-float(m))<1e-9; txt=shown.replace('|',''); here=txt in where
    bad+=(not ok)+(not here)
    print('ok  ' if ok and here else 'DIFF',name,f'calculated {calc:.5g}, book {num}','' if here else f'TEXT NOT FOUND: {txt}')
def true(name,cond):
    global bad
    bad+=not cond; print('ok  ' if cond else 'DIFF',name)
def given(*t):
    for s in t: true('question data present: '+s,s in FD or s in FB)
res=lambda lam,D:lam/D
# worked examples
given('0.90 m takes 160 s','diameter 0.36 m'); r=(.90/.36)**2; chk('Ex 1 ratio',r,'6.25| times as much light each second',FB); chk('Ex 1 time',r*160,'1000| s',FB)
chk('Ex 2 D',7*math.sqrt(300),'121| mm',FB); chk('Ex 2 m',7e-3*math.sqrt(300),'0.12| m',FB)
t=res(550e-9,.25); s=1.1/3600*math.pi/180
chk('Ex stars theta',t,'2.2e-6| rad',FB); chk('Ex stars separation',s,'5.3e-6| rad',FB); true('Ex stars resolved',s>t)
t=res(560e-9,.35); s=t*3.8e8
chk('Ex Moon theta',t,'1.6e-6| rad',FB); chk('Ex Moon detail',s,'610| m',FB,2); given('mountain range that is 600 km long','4.2 m wide'); chk('Ex Moon range',600e3/s,'1000| times as long',FB,1); true('Ex Moon range is close to 1000',abs(600e3/s/1000-1)<.02); chk('Ex Moon craft',s/4.2,'145| times smaller',FB)
chk('Ex eye objective',res(550e-9,.150),'3.7e-6| rad',FB)
for fe,M,a in ((.030,'40|',"7.5e-6| rad"),(.010,'120|',"2.5e-6| rad")): chk('Ex eye M',1.2/fe,M,FB); chk('Ex eye angle',3e-4/(1.2/fe),a,FB)
true('Ex eye a limited by eye, b by objective',3e-4/40>550e-9/.15>3e-4/120)
true('Graph points sit on the example',abs(300/40-7.5)<1e-9 and '((40,7.5),(120,t))' in D93 and 't=.55/.15; m=300/t' in D93)
# diffraction curve: first minimum of (2J1(x)/x)^2
def J1(x,k=400): return sum(math.cos((i+.5)*math.pi/k-x*math.sin((i+.5)*math.pi/k)) for i in range(k))/k
lo,hi=3.5,4.2
for _ in range(50):
    mid=(lo+hi)/2; lo,hi=(mid,hi) if J1(mid)>0 else (lo,mid)
chk('first zero of J1',lo,'3.8317|',D93)
I=lambda x:1 if abs(x)<1e-9 else (2*J1(x)/x)**2
true('dip in the total at the criterion',2*I(lo/2)<I(0)+I(lo)-.1)
# 9C 1
given('152 mm','1.22 m','590 nm','3.1e-6 rad')
chk('Q1b',res(590e-9,.152),'3.9e-6| rad',FD); chk('Q1c',3.1e-6*.152,'4.7e-7| m',FD)
# 9C 2
o={'A':(.20,400e-9,'2.0e-6'),'B':(.30,720e-9,'2.4e-6'),'C':(2.0,10e-6,'5.0e-6'),'D':(25,21e-3,'8.4e-4')}
for k,(d,l,p) in o.items(): chk('Q2 '+k,l/d,p+f'| rad for {k}',FD)
v=sorted((l/d,k) for k,(d,l,p) in o.items()); true('Q2 only A is smallest',v[0][1]=='A' and v[1][0]>1.1*v[0][0])
# 9C 3
true('Q3 curve has its first minimum at 4.0','k=F93MIN/4' in D93 and "f93_ay((v-4)*k)" in D93)
given('640 nm'); chk('Q3c',640e-9/4e-6,'0.16| m',FD); chk('Q3d',640e-9/.32,'2.0e-6| rad',FD); true('Q3d light',(2)**2==4)
# 9C 4
given('8 × 25 and 8 × 42','3.0e-4 rad')
chk('Q4a',(42/25)**2,'2.8| times as much light',FD); a,b,e=550e-9/.025,550e-9/.042,3e-4/8
chk('Q4b 25',a,'2.2e-5| rad (8 × 25)',FD); chk('Q4b 42',b,'1.3e-5| rad (8 × 42)',FD); chk('Q4b eye',e,'3.8e-5| rad',FD)
true('Q4b eye limits both',e>a>b); chk('Q4b at eye 25',8*a,'1.8e-4| rad',FD); chk('Q4b at eye 42',8*b,'1.0e-4| rad',FD)
# 9C 5
given('0.28 m','1.3e12 m away','4.8e6 m wide','5.2e6 m')
t=550e-9/.28; s=t*1.3e12
chk('Q5a theta',t,'1.96e-6| rad',FD); chk('Q5a detail',s,'2.6e6| m',FD); chk('Q5b ratio',4.8e6/s,'1.9| times as wide',FD); chk('Q5b angle',4.8e6/1.3e12,'3.7e-6| rad',FD); chk('Q5c ratio',5.2e6/s,'2.0| times as wide',FD)
# 9C 6
given('620 km','0.36 m','20 m across','80 mm high','2.2 μm')
t=550e-9/.36; s=t*620e3
chk('Q6a theta',t,'1.5e-6| rad',FD); chk('Q6a detail',s,'0.95| m',FD); chk('Q6a building',20/s,'20| times as wide as this',FD,1); chk('Q6a letter',s/.080,'12| times smaller',FD)
chk('Q6a angle building',20/620e3,'3.2e-5| rad for a building',FD); chk('Q6a angle letter',.08/620e3,'1.3e-7| rad for a letter',FD)
chk('Q6b ratio',2200/550,'4| times longer',FD); chk('Q6b theta',2.2e-6/.36,'6.1e-6| rad',FD); chk('Q6b detail',2.2e-6/.36*620e3,'3.8| m',FD)
chk('Q6c theta',.08/620e3,'1.29e-7|',FD); chk('Q6c D',550e-9*620e3/.08,'4.3| m',FD); chk('Q6c from rounded',550e-9/1.3e-7,'4.2| m from the rounded',FD)
# 9C 7
given('5.8e-6 rad apart','110 mm','0.90 m','560 nm','3.2e-4 rad','25 mm','5.0 mm','3.0e-6 rad apart')
t=560e-9/.110; chk('Q7a',t,'5.1e-6| rad',FD); true('Q7a resolved',5.8e-6>t)
chk('Q7b M',.9/.025,'36|',FD); chk('Q7b angle',36*5.8e-6,'2.1e-4| rad',FD); true('Q7b not seen',36*5.8e-6<3.2e-4)
chk('Q7c M',3.2e-4/5.8e-6,'55|',FD); chk('Q7c M used',3.2e-4/5.8e-6,'55.2|',FD); chk('Q7c fe',.9*5.8e-6/3.2e-4,'0.016| m',FD)
true('Q7d eye would manage, objective does not',3e-6*.9/.005>3.2e-4 and 3e-6<t)
# 9C 8
given('300 mm to 200 mm'); chk('Q8a',(200/300)**2,'0.44|',FD); chk('Q8b',300/200,'1.5| times larger',FD)
# 9C 9
given('3.6e3 photons','25 s','7.4e4 photons'); n=3.6e3*25
chk('Q9b arriving',n,'9.0e4|',FD); chk('Q9b QE',7.4e4/n,'0.82|',FD); chk('Q9c',.01*n,'900| photons',FD)
# 9C 10
given('diameter of 6.0 mm','55 light years','diameter 150 mm'); r=(150/6)**2; k=math.sqrt(r)
chk('Q10a',r,'625| {M}',FD); chk('Q10a rounded',r,'600| times as much light from a star',FD,1); chk('Q10b used',r,'625| times smaller',FD); chk('Q10b factor',k,'25| times greater',FD); chk('Q10b',k*55,'1400| ly (1375 ly)',FD,2); chk('Q10b unrounded',k*55,'1375| ly) {M}',FD)
true('Q10b range allows for 600','(Accept 1300 ly to 1400 ly' in FD and 1300<math.sqrt(600)*55<1400)
# the Sun's absolute magnitude is 4.8 and the naked eye limit is about 6
true('Q10 distance is right for a star like the Sun',abs(10**((6-4.8+5)/5)*3.26-55)<3)
# 9C 12
D=[.5,1,1.5,2]; L=[1.25,2.55,3.75,5.10]; true('Q12 table',"['<i>L</i> / m','1.25','2.55','3.75','5.10','6.00']" in D93)
chk('Q12a',2e-3/2.55,'7.8e-4| rad',FD); p=[2e-3/l*d*1e-3 for l,d in zip(L,D)]
true('Q12b thetaD',[round(x*1e7,1) for x in p]==[8.0,7.8,8.0,7.8] and '= 8.0e-7, 7.8e-7, 8.0e-7 and 7.8e-7 m' in FD)
true('Q12b L/D',[round(l/d*1e3) for l,d in zip(L,D)]==[2500,2550,2500,2550] and '2500, 2550, 2500 and 2550' in FD)
chk('Q12b spread %',(max(p)-min(p))/min(p)*100,'2|%, so the results',FD); m=sum(p)/4; chk('Q12d',m,'7.9e-7| m',FD); chk('Q12d %',(m/650e-9-1)*100,'20|% larger',FD,1)
true('Q12c outlier',6000/8<.5*2500)
# 9C 13
given('2.5e-6 rad apart'); r=(.6/.25)**2; P,Q=2.2e-6/.6,500e-9/.25
chk('Q13 power',r,'5.8| times as much light',FD); chk('Q13 photons',r*85,'490| times as many photons',FD,2); chk('Q13 P',P,'3.7e-6| rad',FD); chk('Q13 Q',Q,'2.0e-6| rad',FD); true('Q13 tasks',Q<2.5e-6<P)
# challenge
true('Challenge data',all(x in FB for x in ('0.20 m and focal length 1.6 m','5.0 μm','600 nm')))
a=2*5e-6/1.6; t=600e-9/.2; chk('Ch a',a,'6.3e-6| rad',FA); chk('Ch b',t,'3.0e-6| rad',FA); true('Ch b pixels limit',a>t); chk('Ch c',1e-5/t,'3.3| m',FA)
print('differences in this section:', bad); total += bad


# ===================== 9.4 Telescopes for other wavelengths
print('\n===== 9.4 Telescopes for other wavelengths')
import math
bad=0; D94=src('defs_94.py'); B94=src('body_94.py'); A94=src('ans_94.py')
def flat(s):
    import re
    s=re.sub(r'\{x10\((-?\d+)\)\}',lambda m:'e'+m[1],s)
    return re.sub(r' × 10<sup>−(\d+)</sup>',r'e-\1',s).replace('&nbsp;',' ').replace('<i>','').replace('</i>','')
FD,FB,FA=flat(D94),flat(B94),flat(A94)
def chk(name,calc,shown,where,sf=None):
    # shown is the text printed in the book; its first number must match calc to the figures printed
    global bad
    num=shown.split('|')[0]; m=num.split('e')[0]; e=int(num.split('e')[1]) if 'e' in num else 0
    dp=len(m.split('.')[1]) if '.' in m else 0
    if sf: dp=sf-1-math.floor(math.log10(abs(calc/10**e)))
    ok=abs(round(calc/10**e+1e-12,dp)-float(m))<1e-9; txt=shown.replace('|',''); here=txt in where
    bad+=(not ok)+(not here)
    print('ok  ' if ok and here else 'DIFF',name,f'calculated {calc:.5g}, book {num}','' if here else f'TEXT NOT FOUND: {txt}')
def true(name,cond):
    global bad
    bad+=not cond; print('ok  ' if cond else 'DIFF',name)
def given(*t):
    for s in t: true('question data present: '+s,s in FD or s in FB)
# worked example and text
given('25 m and detects','0.21 m','0.30 m and detects','500 nm')
r,o=.21/25,500e-9/.30
chk('Ex radio',r,'8.4e-3| rad',FB); chk('Ex optical',o,'1.7e-6| rad',FB); chk('Ex ratio',r/o,'5000| times',FB,1)
true('Watch out: mm to nm',abs(1e-3/1e-9-1e6)<1e-3)
# 9D 1: each wavelength lies in the region named, with the limits printed on the figure
reg=lambda w:'X-ray' if w<10e-9 else 'ultraviolet' if w<400e-9 else 'visible' if w<700e-9 else 'infrared' if w<1e-3 else 'radio'
true('Q1a regions',[reg(w) for w in (.21,.25e-6,5e-6,30e-6,.5e-9)]==['radio','ultraviolet','infrared','infrared','X-ray'])
given('shorter than 10 nm','10 nm to 400 nm','400 nm to 700 nm','700 nm to 1 mm','longer than 1 mm')
# 9D 2
given('32 m','60 mm','holes 3 mm wide'); t=.060/32
chk('Q2a',t,'1.9e-3| rad',FD); chk('Q2c used',t,'1.88e-3|',FD); chk('Q2c',500e-9/t,'2.7e-4| m',FD); chk('Q2c mm',500e-9/t*1e3,'0.27| mm',FD)
# 9D 3
given('70 m','45 m is used','30 mm'); chk('Q3 power',(45/70)**2,'0.41|, so only 41%',FD); chk('Q3 before',.03/70,'4.3e-4| rad',FD); chk('Q3 after',.03/45,'6.7e-4| rad',FD)
# 9D 4
given('0.50 m','0.25 μm','6.0 μm'); u,i=.25e-6/.5,6e-6/.5
chk('Q4b uv',u,'5.0e-7| rad',FD); chk('Q4b ir',i,'1.2e-5| rad',FD); chk('Q4b ratio',i/u,'24| times smaller',FD); chk('Q4c',6e-6/u,'12| m',FD)
# 9D 5
given('3.0e13 m','4.6e18 m','wavelength 2.0 μm with a telescope whose mirror has a diameter of 8.2 m','outer edge is 1.5e12 m','wavelength of 10 μm','wavelength of 36 mm with a single dish of diameter 100 m'); d=4.6e18; F,T,G=2e-6/8.2,10e-6/8.2,36e-3/100
chk('Q5a angle',F,'2.4e-7| rad',FD); chk('Q5a angle used',F,'2.44e-7| ×',FD); chk('Q5a width',F*d,'1.1e12| m {M}',FD)
chk('Q5b ratio',1.5e12/(F*d),'1.3| times as wide',FD); chk('Q5b ratio, rounded',1.5e12/1.1e12,'1.4| from rounded',FD); chk('Q5b wavelengths',10/2,'5| times longer',FD); chk('Q5b width at 10 μm',T*d,'5.6e12| m (accept',FD); chk('Q5b width, rounded',5*1.1e12,'5.5e12| m from rounded',FD)
chk('Q5b gap angle',1.5e12/d,'3.3e-7| rad',FD); chk('Q5b angle at 10 μm',T,'1.2e-6| rad',FD); true('Q5b shown at 2.0 μm only, rounded or not',F*d<1.1e12*1.03<1.5e12<5.5e12<T*d)
chk('Q5c angle',G,'3.6e-4| rad',FD); chk('Q5c width',G*d,'1.7e15| m {M}',FD); chk('Q5c ratio',G*d/3e13,'55| times the diameter of the disc',FD); chk('Q5c ratio, rounded',1.7e15/3e13,'57| from rounded',FD); chk('Q5c disc angle',3e13/d,'6.5e-6| rad',FD)
# 9D 6
given('0.600 m','0.570 m','0.50 nm','2.5e-6 rad','1.20 m'); g,f=math.pi*(.6**2-.57**2),math.pi*.6**2
chk('Q6c gap',g,'0.110|&nbsp;{si("m^2")}'.replace('&nbsp;',' '),FD); chk('Q6c full',f,'1.13| {si("m^2")}',FD); chk('Q6c gap, 4 sf',g,'0.1103| ÷',FD); chk('Q6c full, 4 sf',f,'1.131| =',FD); chk('Q6c ratio',g/f,'0.0975|, which is about 10%',FD); chk('Q6d',.5e-9/1.2,'4.2e-10| rad',FD); true('Q6d larger',2.5e-6>1000*.5e-9/1.2)
# 9D 7
given('2.0e-4 rad apart',"'64','3.6'","'60 mm','500 nm'"); R,O=.06/64,500e-9/3.6
chk('Q7 power',(64/3.6)**2,'320| times as much',FD,2); chk('Q7 radio',R,'9.4e-4| rad',FD); chk('Q7 optical',O,'1.4e-7| rad',FD); true('Q7 conclusion',O<2e-4<R); chk('Q7 nearly 5',R/2e-4,'5| times the separation',FD,1); true('Q7 over 1000 times smaller',2e-4/O>1000 and 'over 1000 times smaller than their separation' in FD); true('Q7 "nearly"',R/2e-4<5)
chk('Q7 wavelength mm',2e-4*64*1e3,'13| mm',FD); chk('Q7 diameter',.06/2e-4,'300| m',FD)
# 9D 9
given('1.2 μm','8.0 m','2.5e-6 rad','1.5 m'); K,J=1.2e-6/1.5,1.2e-6/8
chk('Q9a',(8/1.5)**2,'28| times as much radiation',FD); chk('Q9b K',K,'8.0e-7| rad',FD); chk('Q9b J',J,'1.5e-7| rad',FD); chk('Q9b ratio',2.5e-6/K,'3| times smaller',FD,1); true('Q9b atmosphere limits J, not K',J<K<2.5e-6)
# challenge
true('Challenge data',all(x in FB for x in ('3.0e-17','64 m','0.10 m and detects')))
A=math.pi*32**2; P=3e-17*A; E=6.63e-34*3e8/.21
chk('Ch a area',A,'3.22e3|',FA); chk('Ch a',P,'9.7e-14| W',FA); chk('Ch b E',E,'9.5e-25| J',FA); chk('Ch b P used',P,'9.65e-14|',FA); chk('Ch b E used',E,'9.47e-25|',FA); chk('Ch b N',P/E,'1.0e11|',FA); chk('Ch c ratio',.21/500e-9,'4.2e5| times longer',FA); chk('Ch c D',.21/500e-9*.1,'4.2e4| m (42 km)',FA)
print('differences in this section:', bad); total += bad


# ===================== 9.5 Magnitudes and distances
print('\n===== 9.5 Magnitudes and distances')
from math import *
S=src('defs_95.py')+src('ans_95.py'); T=src('body_95.py'); bad=0
clean=lambda s:s.replace('&nbsp;',' ').replace('&ensp;',' ').replace('&emsp;',' ')
S,T=clean(S),clean(T)
def forms(n):
    if 'e' not in n: return [n.replace('-','−')]
    a,b=n.split('e'); return [f'{a}{{x10({b})}}',f'{a} × 10<sup>{b.replace("-","−")}</sup>']
def c(name,calc,n,snip,where=S,tol=0):
    # n is the value as printed; the snippet ties it to the place in the book where it is printed
    global bad
    m,_,e=n.partition('e'); k=float('1e'+(e or '0')); m=m.replace(' ','')
    dp=len(m.split('.')[1]) if '.' in m else -(len(m)-len(m.rstrip('0'))) if '.' not in m and m.endswith('0') else 0
    near=abs(calc/k-float(m))<=.5*10**-dp*(1+1e-6)+tol
    there=any(snip.replace('#',f) in where for f in forms(n))
    ok=near and there; bad+=not ok
    print('ok  ' if ok else 'DIFF',name,f'calculated {calc:.6g}, book {n}','' if there else '(NOT FOUND IN SOURCE)')
def t(name,ok):
    global bad
    bad+=not ok; print('ok  ' if ok else 'DIFF',name)
def given(*l,where=S):
    global bad
    for x in l:
        ok=clean(x) in where; bad+=not ok
        if not ok: print('DIFF data not in source:',x)
c0,G,AU,ly,pc=3.00e8,6.67e-11,1.50e11,9.46e15,3.08e16; sig,W,RS=5.67e-8,2.9e-3,6.96e8; K=2.51
arc=radians(1/3600)
dist=lambda m,M:10*10**((m-M)/5)
absm=lambda m,d:m-5*log10(d/10)
mags=lambda ratio:log10(ratio)/log10(K)
power=lambda r,T:sig*4*pi*r**2*T**4
def B(name,calc,n,snip,tol=0): c(name,calc,n,snip,T,tol)
print('-- teaching')
given('<b>3.08{x10(16)}</b>','<b>1.50{x10(11)}</b>','<b>9.46{x10(15)}</b>','<b>2.06{x10(5)}</b>','<b>3.26</b>',where=T)
B('fifth root of 100',100**.2,'2.51','fifth root of 100, which is #'); B('two steps',K**2,'6.3','2.51 × 2.51 = #')
for i,v in enumerate(('100','40','16','6.3','2.5','1')): c(f'bar chart, magnitude {i+1}',K**(5-i),v,f"'#'"+('' if v=='1' else f' if i=={i}'))
given('magnitude of 1.2. Star B has an apparent magnitude of 4.5',where=T); B('Ex A,B difference',4.5-1.2,'3.3','4.5 − 1.2 = #'); B('Ex A,B ratio',K**(4.5-1.2),'21','= # times brighter')
given('Star Q has an apparent magnitude of 8.3','from star P is 60 times',where=T); B('Ex P,Q x',mags(60),'4.4','log 2.51")} = #'); B('Ex P,Q m',8.3-mags(60),'3.9','8.3 − 4.4 = #')
yr=365*24*3600; B('year',yr,'3.154e7','= # s, so light'); B('light year',c0*yr,'9.46e15','{x10(7)} = # m. That')
B('arc second',arc,'4.85e-6','= # rad\''); B('parsec from definition',AU/arc,'3.09e16','= # m\''); t('3.09 and 3.08 agree to 2 sf',f'{AU/arc:.1e}'==f'{pc:.1e}')
B('1 AU in ly',AU/ly,'1.59e-5',"f'#',f'4.85"); B('1 AU in pc',AU/pc,'4.85e-6',"f'#','planets",tol=.03); B('1 AU in pc by definition',arc,'4.85e-6',"f'#','planets")
B('1 ly in AU',ly/AU,'6.31e4',"f'#','1','0.307'"); B('1 ly in pc',1/3.26,'0.307',"'#','stars'")
B('kpc m',1e3*pc,'3.08e19',"f'#'"); B('kpc AU',2.06e8,'2.06e8',"f'#'"); B('kpc ly',3260,'3.26e3',"f'#'"); B('Mpc m',1e6*pc,'3.08e22',"f'#'"); B('Mpc AU',2.06e11,'2.06e11',"f'#'"); B('Mpc ly',3.26e6,'3.26e6',"f'#'")
B('Ex 4a',12.5*3.26,'40.8','12.5 × 3.26 = #',tol=1e-6); B('Ex 4b pc',640/3.26,'196','640 ÷ 3.26 = #'); B('Ex 4b m',640*ly,'6.05e18','<br> 640 × 9.46{x10(15)} = #'); B('Ex 4c',2.5e6*pc,'7.7e22','= # m'); B('Ex 4d',30*AU/c0,'1.5e4','= # s'); t('Ex 4d about 4 hours',round(30*AU/c0/3600)==4)
a=5.2*AU/(25*ly); B('Ex 5 size',5.2*AU,'7.8e11','= # m<br>25'); B('Ex 5 distance',25*ly,'2.37e17','= # m\''); B('Ex 5 rad',a,'3.3e-6','= # rad'); B('Ex 5 deg',degrees(a),'1.9e-4','= # °')
B('Ex 6 d',202/3.26,'62.0','= # pc'); B('Ex 6 log term',5*log10(202/32.6),'3.96','4.7 − #'); B('Ex 6 M',absm(4.7,202/3.26),'0.74','3.96 = #')
B('Ex 7',-1.6+5*log10(45),'6.7','log 45 = #'); t('Ex 7 not visible',-1.6+5*log10(45)>6)
B('Ex 8 log',6.7/5,'1.34','"5")} = #'); B('Ex 8 d',dist(8.2,1.5),'219','1.34</sup> = #'); B('Ex 8 d 2 sf',dist(8.2,1.5),'220','<i>d</i> = # pc'); B('Ex 8 ln',10*exp(1.34),'38',"'# pc means you used ln"); B('Ex 8 swapped',dist(1.5,8.2),'0.46','# pc means you swapped')
B('Ex 9 difference',1.9+3.2,'5.1','(−3.2) = #'); B('Ex 9 ratio',K**5.1,'110','5.1</sup> = # times'); t('Ex 9 Y closer',dist(2.8,1.9)<dist(6.4,-3.2))
given('between 130 pc and 145 pc','apparent magnitude of 9.1','magnitude of 2.5 ± 0.2',where=T); B('Ex 10 power of ten',(9.1-2.5)/5,'1.32','10<sup>#</sup> = 210'); B('Ex 10 d',dist(9.1,2.5),'210','1.32</sup> = # pc'); B('Ex 10 near',dist(9.1,2.7),'190','2.7 gives # pc'); B('Ex 10 far',dist(9.1,2.3),'230','2.3 gives # pc'); B('Ex 10 %',(dist(9.1,2.7)/145-1)*100,'30','is about #% further'); t('Ex 10 % from the rounded distance',round((190/145-1)*100,-1)==30); t('Ex 10 whole range is beyond the cluster',dist(9.1,2.7)>145)
print('-- exercise')
given("['P','4.9','640'],['Q','4.8','5.6'],['R','5.0','92'],['S','4.6','35']")
q1={'P':(4.9,640),'Q':(4.8,5.6),'R':(5.0,92),'S':(4.6,35)}; M1={k:absm(*v) for k,v in q1.items()}
t('1a S looks brightest',min(q1,key=lambda k:q1[k][0])=='S' and '<b>a</b> S {M}' in S); t('1b P brightest M',min(M1,key=M1.get)=='P' and 'so P has the brightest' in S); t('1c only Q has M dimmer than m',[k for k in q1 if M1[k]>q1[k][0]]==['Q'] and '<b>c</b> Q {M}' in S)
for k,n,s in (('P','-4.1','P #, Q'),('Q','6.1','Q #, R'),('R','0.2','R # and'),('S','1.9','S #.)')): c('1 M of '+k,M1[k],n,s)
c('2c rad',arc,'4.85e-6','= # rad {M}; distance'); c('2c AU',1/arc,'2.06e5','= # AU {M} (accept')
c('3b',1.52*pc,'4.68e16','= # m {M}. (Or'); c('3b other',1.52*AU/arc,'4.70e16','= # m)'); c('3c',14/1.52,'9.2','14 ÷ 1.52 = #')
c('4a',8.2e3*3.26,'2.7e4','= # ly'); c('4b',8.2e3*pc,'2.5e20','= # m {M}<br><b>c</b>'); c('4c d',1.3*pc,'4.0e16','= # m {M}; <i>t</i>'); c('4c t',1.3*pc/c0,'1.3e8','= # s {M}. (Or'); c('4c ly',1.3*3.26,'4.24','3.26 = # years'); c('4c other',1.3*3.26*yr,'1.3e8','= # s {M}. (Or')
s5=[2.6,3.5,4.2,5.3,6.2]; given("'2.6','3.5','4.2','5.3','6.2'"); given('brighter than apparent magnitude 4.5','City: three stars, V, W and X','so four stars are seen: V, W, X and Y'); t('5b three in city, four at dark site',(sum(x<4.5 for x in s5),sum(x<=6 for x in s5))==(3,4))
c('5c',K**(6.2-2.6),'27','3.6</sup> = #'); c('5d',K**(5.3-2.6),'12','2.7</sup> = # times'); t('5d magnitudes are about 2 to 1',abs(5.3/2.6-2)<.1)
c('6b ratio',4.1/2.3,'1.78','2.3 = #'); c('6b x',mags(4.1/2.3),'0.63','log 2.51 = # {M}; <i>m</i> = 3.0'); c('6b m',3+mags(4.1/2.3),'3.6','0.63 = #')
given('from star B is 6.9{x10(-9)}','from star C is 4.6{x10(-11)}','apparent magnitude of B is 1.4'); c('7a ratio',6.9e-9/4.6e-11,'150','4.6{x10(-11)} = #. 2.51'); c('7a x',mags(6.9e-9/4.6e-11),'5.4','log 2.51 = # {M}; <i>m</i> = 1.4'); c('7a m',1.4+mags(150),'6.8','5.4 = #'); c('7c x',mags(2),'0.75','<i>x</i> = #, so the pair'); c('7c m',6.4-mags(2),'5.6','0.75 = #'); t('7c visible, single star not',6.4-mags(2)<6<6.4)
c('8b d',365/3.26,'112','3.26 = # pc'); c('8b M',absm(2.9,365/3.26),'-2.3','{M} = # {M}. If'); c('8b in ly',absm(2.9,365),'-4.9','If you got #'); c('8c',dist(6.8,.9),'150','5.9 ÷ 5</sup> = # {M} pc'); c('8c ly',dist(6.8,.9)*3.26,'490','such as # ly'); c('8c m',dist(6.8,.9)*pc,'4.7e18','or # m.)'); c('8c ln',10*exp(5.9/5),'33','If you got #, you used'); c('8c swapped',dist(.9,6.8),'0.66','If you got #, you swapped')
c('9a',K**13,'1.6e5','13.0</sup> = #'); given('galaxy that is 1.4 Mpc away'); m9=-8.9+5*log10(1.4e6/10); c('9b',m9,'16.8','log(1.4{x10(5)}) {M} = # {M}'); t('9c is beyond the galaxy in part b, which the telescope can detect',dist(17.5,-8.9)>1.4e6 and m9<17.5); c('9c',dist(17.5,-8.9),'1.9e6','5.28</sup> = # pc'); c('9c power',26.4/5,'5.28','10<sup>#</sup>')
M10=absm(20.6,16e6); c('10a',M10,'-10.4','{x10(6)}) = #'); c('10b difference',4.8-M10,'15.2','(−10.4) = #'); c('10b',K**(4.8-M10),'1.2e6','about # stars'); c('10b from −10',K**14.8,'8e5','(Accept # from'); c('10b with rounded difference',K**15.2,'1.2e6','about # stars')
given('The dust stops 80%','apparent magnitude of 9.6','shows an absolute magnitude of 4.1'); x11=mags(1/.2); m11=9.6-x11; d11=dist(m11,4.1); w11=dist(9.6,4.1); c('11a ratio',1/.2,'5.0','1 ÷ 0.20 = # times'); c('11a x',x11,'1.75','log 2.51 = # {M}. Without'); c('11a m',m11,'7.85','9.6 − 1.75 = #'); c('11a d',d11,'56','÷ 5</sup> = # pc (accept 55 pc to 58'); t('11a range from a difference of 1.7 or 1.8',[round(dist(9.6-x,4.1)) for x in (1.8,1.7)]==[55,58]); t('11a true distance gives 80% stopped',abs(1-1/K**(9.6-(4.1+5*log10(d11/10)))-.8)<1e-9); c('11c d',w11,'126','<i>d</i> = # pc {M}; {fr("126'); c('11c %, rounded distances',(126-56)/56*100,'125','× 100 = #% too large'); c('11c %, unrounded',(w11/d11-1)*100,'124','(#% without rounding'); t('11c range',[round((w11/dist(9.6-x,4.1)-1)*100) for x in (1.7,1.8)]==[119,129] and round((126/58-1)*100)==117)
given("['X','4.8','−0.6'],['Y','7.9','2.5'],['Z','5.1','1.2']"); c('12a',dist(5.1,1.2),'60','3.9 ÷ 5</sup> = # pc'); c('12b X',dist(4.8,-.6),'120','both are # pc'); c('12b Y',dist(7.9,2.5),'120','both are # pc'); d12=dist(5.4,0); an=radians(.030); c('12c rad',an,'5.24e-4','= # rad'); c('12c pc',d12*an,'0.063','= # pc'); c('12c AU',d12*an*2.06e5,'1.3e4','= # AU'); c('12d near',dist(5.3,0),'115','distance from # pc'); c('12d far',dist(5.5,0),'126','to # pc {M}. One')
c('13a baseline',47*AU,'7.05e12','= # m and'); c('13a distance',4.2*ly,'3.973e16','= # m (or both'); a13=47*AU/(4.2*ly); c('13a rad',a13,'1.77e-4','= # rad'); c('13a deg',degrees(a13),'0.010','rad {M} = #°'); d13=47*AU/5e-6; c('13b',d13,'1.4e18','{M} = # {M} m'); c('13b pc',d13/pc,'46','accept # pc'); c('13b ly',d13/ly,'150','or # ly')
tot=1+1/K**.8; c('Ch a',1/K**.8,'0.479','0.80</sup> = #'); c('Ch a total',tot,'1.48','0.479 = #'); c('Ch b x',mags(tot),'0.425','<i>x</i> = #'); Mp=1.30-mags(tot); c('Ch b M',Mp,'0.875','0.425 = #'); c('Ch b d',dist(4.2,Mp),'46','0.875) ÷ 5</sup> = # pc'); c('Ch c d',dist(4.2,1.3),'38','1.30) ÷ 5</sup> = # pc'); c('Ch c %',100*(1-dist(4.2,1.3)/dist(4.2,Mp)),'18','× 100 = #%')
print('differences in this section:', bad); total += bad


# ===================== 9.6 Black-body radiation and stars
print('\n===== 9.6 Black-body radiation and stars')
from math import *
import math
S=src('defs_96.py')+src('ans_96.py'); T=src('body_96.py'); bad=0
clean=lambda s:s.replace('&nbsp;',' ').replace('&ensp;',' ').replace('&emsp;',' ')
S,T=clean(S),clean(T)
def forms(n):
    if 'e' not in n: return [n.replace('-','−')]
    a,b=n.split('e'); return [f'{a}{{x10({b})}}',f'{a} × 10<sup>{b.replace("-","−")}</sup>']
def c(name,calc,n,snip,where=S,tol=0):
    # n is the value as printed; the snippet ties it to the place in the book where it is printed
    global bad
    m,_,e=n.partition('e'); k=float('1e'+(e or '0')); m=m.replace(' ','')
    dp=len(m.split('.')[1]) if '.' in m else -(len(m)-len(m.rstrip('0'))) if '.' not in m and m.endswith('0') else 0
    near=abs(calc/k-float(m))<=.5*10**-dp*(1+1e-6)+tol
    there=any(snip.replace('#',f) in where for f in forms(n))
    ok=near and there; bad+=not ok
    print('ok  ' if ok else 'DIFF',name,f'calculated {calc:.6g}, book {n}','' if there else '(NOT FOUND IN SOURCE)')
def t(name,ok):
    global bad
    bad+=not ok; print('ok  ' if ok else 'DIFF',name)
def given(*l,where=S):
    global bad
    for x in l:
        ok=clean(x) in where; bad+=not ok
        if not ok: print('DIFF data not in source:',x)
c0,G,AU,ly,pc=3.00e8,6.67e-11,1.50e11,9.46e15,3.08e16; sig,W,RS=5.67e-8,2.9e-3,6.96e8; K=2.51
arc=radians(1/3600)
dist=lambda m,M:10*10**((m-M)/5)
absm=lambda m,d:m-5*log10(d/10)
mags=lambda ratio:log10(ratio)/log10(K)
power=lambda r,T:sig*4*pi*r**2*T**4
def B(name,calc,n,snip,tol=0): c(name,calc,n,snip,T,tol)
exec(S[S.index('def f96_pl'):S.index('def f96_set')])
peak=lambda f:max(range(100,2000),key=f)
print('-- figures')
for Tk in (6000,5000,4000,4500,4800,3900,4900,2.9e6/350,2.9e6/450): t(f'curve for {Tk:.0f} K peaks where Wien says',abs(peak(f96_rel(Tk,9))-W*1e9/Tk)<=1)
t('hotter curve is higher everywhere',all(f96_rel(6000,9,6000)(x)>f96_rel(5000,9,6000)(x)>f96_rel(4000,9,6000)(x) for x in range(100,2001,10)))
area=lambda Tk:sum(f96_rel(Tk,9,6000)(x) for x in range(50,60000,5))
t('area under the curve goes as T^4',abs(area(6000)/area(4000)/(1.5**4)-1)<.01)
g=lambda l:f96_rel(6000,9)(l)*exp(-420/l); t('dust moves the peak to a longer wavelength and lowers it',peak(g)>peak(f96_rel(6000,9)) and g(peak(g))<9)
given('f96_one(4500,(0,200,8),10,u=4)','f96_two()','f96_two(True,312)',where=T); given('f96_one(2.9e6/350,(0,100,10),10)',"f96_grid()","f96_grid(True,24)","((3900,G9R,'X',900),(4900,C,'Y',830))","((2.9e6/450,","(5000,G9R,'time 2'")
print('-- teaching')
given('is 725 nm','is 12 500 K',where=T); B('Ex Wien a',W/725e-9,'4.0e3','= # K'); B('Ex Wien b',W/12500,'2.3e-7','= # m\''); B('Ex Wien b nm',W/12500*1e9,'230','# nm is shorter')
B('Ex sketch m',W/4800,'6.0e-7','= # m<br> = 600'); B('Ex sketch nm',W/4800*1e9,'600','= # nm\''); B('Ex sketch second peak',W/4000*1e9,'725','= # nm\''); B('Ex sketch second peak note',W/4000*1e9,'725','at about # nm'); t('Ex sketch peak is above the second tick','range(300,1801,300)' in S and abs(W/4800*1e9-600)<5); t('Ex sketch second curve is lower everywhere',all(f96_rel(4000,9.5,4800)(x)<f96_rel(4800,9.5)(x) for x in range(120,1791,10)))
B('Ex read T',W/640e-9,'4530','} = # K'); B('Ex read low',W/660e-9,'4390','gives # K to'); B('Ex read high',W/620e-9,'4680','to # K.'); given('of the star as 5200 K',where=T); B('Ex read %',(5200/(W/640e-9)-1)*100,'15','5200 K is #% higher'); t('Ex read 5200 K is outside the reading range',W/5200*1e9<620 and W/620e-9<5200)
B('Ex Sun P',power(RS,5800),'3.9e26','= # W')
r5=12**2*(4200/5800)**4; B('Ex ratio T part',(4200/5800)**4,'0.275','144 × #'); B('Ex ratio',r5,'40','0.275 = #'); rD=sqrt(3.1e29/(4*pi*sig*3600**4)); B('Ex radius',rD,'5.1e10','<i>r</i> = # m'); t('Ex radius back to power',abs(power(rD,3600)/3.1e29-1)<1e-9)
given('−1.8 (G) and 3.4 (H)',where=T); B('Ex larger ratio',K**5.2,'120','5.2</sup> = #'); B('Ex larger radii',sqrt(K**5.2),'11','√120 = #'); t('Ex larger same from rounded value',round(sqrt(120))==11)
IE=3.8e26/(4*pi*AU**2); B('Ex intensity Earth',IE,'1340','= # {si("W m^-2")}\''); B('Ex intensity Mars',IE/1.52**2,'580','<i>I</i> = # {si'); t('Ex Mars from rounded value',round(1340/1.52**2,-1)==580)
given('temperature of 4400 K and a radius of 4.9{x10(8)} m','at a distance of 0.50 AU',where=T); Pp=power(4.9e8,4400); B('Ex planet P',Pp,'6.41e25','= # W'); B('Ex planet d',.5*AU,'7.5e10','0.50 × 1.50{x10(11)} = # m'); Ip=Pp/(4*pi*(.5*AU)**2); B('Ex planet I',Ip,'907','= # {si'); B('Ex planet fraction',Ip/1340,'0.68','1340")} = #'); t('Ex planet: same from rounded values',round(907/1340,2)==.68); t('Ex planet power is less than the Sun',Pp<3.8e26)
given("'1.7','1.3'","'400','520'","f'3.1{x10(-10)}',f'6.5{x10(-11)}'",where=T); Pr=(1.7/1.3)**2*(520/400)**4; Ir=3.1e-10/6.5e-11
B('Ex pair T ratio',520/400,'1.30','fr("520","400")} = #'); B('Ex pair ratio',Pr,'4.9',"= #','1 mark: J gives"); B('Ex pair ratio in the note',Pr,'4.9','gives out # times'); t('Ex pair ratio from the full laws',abs(power(1.7*RS,W/400e-9)/power(1.3*RS,W/520e-9)/Pr-1)<1e-9); B('Ex pair intensity',Ir,'4.8','<sup>−11</sup>")} = #<br>'); B('Ex pair 4.88',Pr,'4.88','Here it is # ÷'); B('Ex pair 4.77',Ir,'4.77','÷ # ='); B('Ex pair d squared',Pr/Ir,'1.02','4.77 = #'); B('Ex pair d',sqrt(Pr/Ir),'1.01','is # times'); B('Ex pair %',100*(sqrt(Pr/Ir)-1),'1','only #% different')
given('temperature of 3200 K','from 400 nm to 750 nm',where=T); B('Ex detector real peak m',W/3200,'9.1e-7','= # m = 910'); B('Ex detector real peak nm',W/3200*1e9,'910','m = # nm'); B('Ex detector estimate',W/750e-9,'3900','} = # K<br>This is above 3200 K'); t('Ex detector: curve is rising up to 750 nm',peak(f96_rel(3200,9))>750 and max(range(100,751),key=f96_rel(3200,9))==750)
print('-- exercise')
c('1a',W/10500,'2.8e-7','{M} = # m'); c('1b',W/.83e-6,'3500','{M} = # K')
given('longest wavelength on the curve is 1900 nm. 1900 ÷ (2.9{x10(-3)})'); c('2c the wrong value',1900/W,'6.6e5','= #, so the temperature'); c('2c the wrong value again',1900/W,'6.6e5','temperature is # K')
given('temperature of X is 3900 K and the surface temperature of Y is 4900 K'); c('3a X m',W/3900,'7.4e-7','3900 = # m'); c('3a X nm',W/3900*1e9,'740','(# nm) and Y'); c('3a Y m',W/4900,'5.9e-7','4900 = # m'); c('3a Y nm',W/4900*1e9,'590','(# nm) {M}. An even'); t('3a Y is higher than X everywhere on the axis',all(f96_rel(4900,11)(x)>f96_rel(3900,11,4900)(x) for x in range(100,2001,10))); c('3c',(4900/3900)**4,'2.5','</sup> = # {M}'); t('3c from the full law',abs(power(RS,4900)/power(RS,3900)/(4900/3900)**4-1)<1e-9)
c('4a T',W/350e-9,'8300','} = # K (accept'); c('4a low',W/360e-9,'8060','accept # K to 8530'); c('4a high',W/340e-9,'8530','8060 K to # K'); c('4b m',W/8500,'3.41e-7','= # m = 341'); c('4b nm',W/8500*1e9,'341','m = # nm'); t('4b within reading range',340<=W/8500*1e9<=360); t('4b difference is less than 3%',100*(8500/(W/350e-9)-1)<3 and 100*(8500/8300-1)<3 and 'differ by less than 3%' in S)
c('5a T1',W/450e-9,'6400','<i>T</i> = # K (accept 6170'); c('5a T1 low',W/470e-9,'6170','accept # K'); c('5a T1 high',W/430e-9,'6740','to # K'); c('5a T2',W/580e-9,'5000','<i>T</i> = # K (accept 4830'); c('5a T2 low',W/600e-9,'4830','accept # K'); c('5a T2 high',W/560e-9,'5180','to # K')
r5=lambda T2,T1:1.08**2*(T2/T1)**4; c('5c',r5(W/580e-9,W/450e-9),'0.42','{M} = # (accept'); c('5c low',r5(W/600e-9,W/430e-9),'0.31','accept # to'); c('5c high',r5(W/560e-9,W/470e-9),'0.58','0.31 to #'); c('5c with rounded T',r5(5000,6440),'0.42','{M} = # (accept')
T6=W/340e-9; c('6a',T6,'8500','{M} = # K {M}<br><b>b</b> The dust'); c('6c ratio',(9800/T6)**2,'1.32','</sup> = # {M}; the calc'); c('6c %',100*((9800/T6)**2-1),'32','radius is #%'); c('6c from 8500',100*((9800/8500)**2-1),'33','accept #%')
given('J is −5.1 and the absolute magnitude of K is 10.4','because 10.4 is greater than −5.1'); t('7a J has the greater power output',K**(10.4+5.1)>1); c('7b',K**15.5,'1.57e6','{M} = # {M}; <i>P'); c('7b radii',sqrt(K**15.5),'1.3e3','= # {M}<br><b>c</b> The abs')
given("['E','8100','0.9','7.2'],['F','8300','1.7','410'],['G','8200','3.6','29']"); ME,MF,MG=absm(.9,7.2),absm(1.7,410),absm(3.6,29); t('8a F has the greatest power',MF<min(ME,MG)); t('8a F is the largest by calculation',K**(-MF)/8300**4>max(K**(-ME)/8100**4,K**(-MG)/8200**4)); c('8b',MF,'-6.4','{M} = # {M}'); t('8c M of G is 1.3',round(MG,1)==1.3)
c('8c difference',1.3+6.4,'7.7','(−6.4) = #'); c('8c powers',K**7.7,'1.2e3','7.7</sup> = #'); c('8c radii',sqrt(K**7.7),'35','}) = # (accept'); t('8c other routes are 33 to 35',all(33<=sqrt(x)<=35 for x in (K**(MG-MF),K**7.6,1200,K**(1.3-MF)))); c('8d',(8300/8200)**4,'1.05','</sup> = # {M}. This'); c('8d %',100*((8300/8200)**2-1),'2','only about #%')
c('9a',power(2.1e11,3650),'5.6e30','{M} = # W'); c('9b',power(2.1e11,3650)/power(RS,5800),'1.4e4','{M} = # {M}. (Or'); T9=3650*sqrt(2.1e11/5.4e10); c('9c',T9,'7198','= # K'); t('9c same power',abs(power(5.4e10,T9)/power(2.1e11,3650)-1)<1e-9); c('9d first',W/3650,'7.95e-7','= # m and'); c('9d second',W/T9,'4.03e-7','= # m {M}'); c('9d change',W/3650-W/T9,'3.9e-7','by # m')
given("'0.72','1.00','1.52'","'2620','1360','590'"); q=[(.72,2620),(1,1360),(1.52,590)]
for (x,y),n in zip(q,('1358','1360','1363')): c(f'10a at {x} AU',x*x*y,n,'#')
t('10a within about 0.4%',(1363.136-1358.208)/1360<.0045); c('10b',1360/5.2**2,'50','<i>I</i> = # {si'); c('10c',.28*1360/5.2**2*60,'840','{M} = # W'); c('10c intermediate',1360/5.2**2,'50.3','0.28 × # ×')
c('11a Earth',IE,'1344','= # {si("W m^-2")} {M}. At the'); c('11a planet',.92*IE,'1236','1344 = #'); c('11a d',.032*AU,'4.8e9','= # m, so'); P11=.92*IE*4*pi*(.032*AU)**2; c('11a P',P11,'3.6e23','= # W {M}'); c('11a P 3 sf',P11,'3.58e23','{fr("#"'); c('11a short route',3.8e26*.92*.032**2,'3.58e23','{fr("#"'); r11=sqrt(P11/(4*pi*sig*2900**4)); c('11a r',r11,'8.4e7','<i>r</i> = # m')
P1=power(3.1e9,5200); d=40*pc; P2=1.1e-10*4*pi*d*d; c('12a P1',P1,'5.01e27','= # W {M}. <i>d'); c('12a d',d,'1.232e18','= # m {M}'); c('12a P2',P2,'2.10e27','= # W {M}. Ratio'); c('12a ratio',P1/P2,'2.39','2.10 = #'); TX=5200/(P1/P2)**.25; c('12b T needed',TX,'4180','2.39<sup>¼</sup> = # K'); c('12b T from the rounded ratio',5200/2.39**.25,'4180','so # K is reasonable'); t('12b T needed removes the difference',abs(power(3.1e9,TX)/P2-1)<1e-9); given('has its peak at 690 nm'); c('12b Wien',W/690e-9,'4200','} = # K {M}. The two'); t('12b within 1%',abs(TX/(W/690e-9)-1)<.01 and abs(4180/4200-1)<.01); c('12b peak at 5200 K',W/5200*1e9,'560','would be at # nm')
given('surface temperature of 6800 K, a radius of 1.1 × 10<sup>9</sup> m and an apparent magnitude of 5.3','surface temperature of 4300 K and an apparent magnitude of 8.6','surface temperature of 9600 K, a radius of 1.6 × 10<sup>9</sup> m and an apparent magnitude of 5.1'); U=power(1.1e9,6800); V=U/K**3.3; rV=sqrt(V/(4*pi*sig*4300**4)); X=power(1.6e9,9600)
c('13a intensity ratio',K**(8.6-5.3),'20.8','3.3</sup> = # times that from V'); c('13a power ratio',U/V,'20.8','also # times'); c('13a r',rV,'6.0e8','<i>r</i> = # m {M}. (Or'); t('13a r from the rounded ratio',round(1.1e9*sqrt((6800/4300)**4/20.8)/1e8,1)==6.0); c('13a U',U,'1.84e27','power output of U, # W'); c('13a V',V,'8.8e25','that of V, # W'); c('13b power ratio',X/U,'8.4','</sup> = # times that of U'); c('13b intensity ratio',K**(5.3-5.1),'1.2','5.1</sup> = # times that from U'); c('13b ratio',sqrt(X/U/K**.2),'2.6','√(8.4 ÷ 1.2) = #'); t('13b W is not at the distance of U, as the question says',X/U/K**.2>5); t('13b from rounded values',round(sqrt(8.4/1.2),1)==2.6)
TE=(1340/(4*sig))**.25; c('Ch b T4',TE**4,'5.91e9','} = #, so'); c('Ch b',TE,'277','<i>T</i> = # K'); c('Ch b peak',W/TE,'1.0e-5','277 = # m')
print('differences in this section:', bad); total += bad


# ===================== 9.7 Spectral classes
print('\n===== 9.7 Spectral classes')
import math, re
bad=0
D,B,A_=src('defs_97.py'),src('body_97.py'),src('ans_97.py')
def chk(name,calc,book,text,s=None):
    # book is the number as printed; its own decimal places set the rounding
    global bad
    dp=len(book.split('.')[1]) if '.' in book else 0
    n=float(book); z=len(book)-len(book.rstrip('0')) if dp==0 else 0
    r=round(calc/10**z)*10**z if dp==0 else round(calc,dp)
    where=D if text=='D' else B if text=='B' else A_
    ok=abs(r-n)<1e-9 and (s or book) in where; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}')
def yes(name,cond):
    global bad
    bad+=not cond; print(f'{"ok  " if cond else "DIFF"} {name}')
W=2.9e-3; h,c,e=6.63e-34,3.00e8,1.60e-19
spec=[('O',25000,50000,'blue','He+ He H'),('B',11000,25000,'blue','He H'),('A',7500,11000,'blue-white','H M+'),('F',6000,7500,'white','M+'),('G',5000,6000,'yellow-white','M+ M'),('K',3500,5000,'orange','M'),('M',0,3500,'red','M TiO')]
cls=lambda T:next(s[0] for s in spec if s[1]<=T<s[2])
import pathlib
sp=(PAPERS.parent/'spec.md').read_text(encoding='utf-8')
rows=[[x.strip() for x in l.strip('|').split('|')] for l in sp.splitlines() if re.match(r'\| [OBAFGKM] \|',l)]
norm=lambda t:re.sub(r'<[^>]+>','',t).replace('&nbsp;',' ').replace('&lt;','<').replace('&amp;','&').replace('⁺','+')
bk=norm(B).replace("','",' | ')
for r in rows: yes('table row '+r[0]+' as in the specification',' | '.join(norm(x) for x in r) in bk)
yes('seven rows in the specification table',len(rows)==7)
chk('Example V temperature',W/620e-9,'4680','B'); yes('Example V class K',cls(W/620e-9)=='K')
chk('Example W temperature',W/935e-9,'3102','B'); yes('Example W class M over the accepted readings',all(cls(W/(x*1e-9))=='M' and abs(W/(x*1e-9)-3100)<110 for x in (905,935,965)) and 'from 905 to 965&nbsp;nm' in B)
E={1:-13.6,2:-3.40,3:-1.51,4:-.85,5:-.54,6:-.38}
for n,l in ((3,656),(4,486),(5,434),(6,410)): yes(f'level diagram 2 to {n}: {h*c/((E[n]-E[2])*e)*1e9:.0f} nm against {l} nm',abs(h*c/((E[n]-E[2])*e)*1e9-l)<4 and str(l) in D)
yes('visible photons cannot excite from the ground state',h*c/400e-9/e<E[2]-E[1]); yes('text: visible photons about 2 to 3 eV',1.7<h*c/700e-9/e<2 and 3<h*c/400e-9/e<3.2)
yes('text: Sun class G',cls(5800)=='G')
opt={'A':('A','blue-white','He H'),'B':('F','white','M+'),'C':('K','orange','M+'),'D':('M','red','H TiO')}
right=[k for k,v in opt.items() if any((s[0],s[3],s[4])==v for s in spec)]; yes(f'Q1 one correct option {right}',right==['B'] and "f'<b>B</b> {M} A: the lines" in D)
yes('Q2a classes',[cls(T) for T in (3200,6600,8900,28000)]==['M','F','A','O'] and 'P is class M and Q is class F' in D and 'R is class A and S is class O' in D)
chk('Q3a',W/470e-9,'6170','D'); chk('Q3c 490 nm',W/490e-9,'5920','D'); chk('Q3c 450 nm',W/450e-9,'6440','D')
yes('Q3 classes',[cls(W/(x*1e-9)) for x in (470,490,450)]==['F','G','F'])
dE=E[5]-E[2]; chk('Q4a energy eV',dE,'2.86','D'); chk('Q4a energy J /1e-19',dE*e/1e-19,'4.58','D'); chk('Q4a wavelength /1e-7',h*c/(dE*e)/1e-7,'4.35','D'); chk('Q4a wavelength nm',h*c/(dE*e)*1e9,'435','D'); chk('Q4b gap',E[2]-E[1],'10.2','D')
T5=[4200,5700,9600,17000,38000]; d5=[3,12,60,35,8]; SB=dict(eval(re.search(r' S=(\[\(-.5.*\])',D)[1])); yes('sketch: Balmer lines stronger in class B than in class F',SB[1]>1.5*SB[3] and SB[.5]>SB[3.5] and SB[1.5]>SB[2.5] and max(SB,key=SB.get)==1.95); yes('Q5 classes',[cls(T) for T in T5]==['K','G','A','B','O']); yes('Q5a strongest is class A',cls(T5[d5.index(max(d5))])=='A')
yes('Q5c 20% crossed twice',[(d5[i]-20)*(d5[i+1]-20)<0 for i in range(4)]==[False,True,False,True])
chk('Q6a',W/535e-9,'5400','D'); chk('Q6a low',W/555e-9,'5230','D','accept 5230 to'); chk('Q6a high',W/515e-9,'5630','D','to 5630&nbsp;K'); yes('Q6a accepted wavelengths printed','accept 515 to 555&nbsp;nm' in D); yes('Q6 hydrogen dips drawn at every wavelength in the table and weaker than the labelled ones',all(f'({x},.1' in re.search(r'def f97_g\(\):\n(.*)',D)[1] for x in (434,486,656))); yes('Q6 whole accepted range is class G',cls(W/555e-9)==cls(W/515e-9)=='G')
yes('Q6 drawn peak inside the accepted range',515<2898/5400*1e3<555 and 'f97_star(5400,D)' in D)
chk('Q7 limit',W/350e-9,'8300','D'); yes('Q7 classes allowed by the shape',[s[0] for s in spec if s[2]>W/350e-9]==['O','B','A']); yes('Q7 drawn temperature is class B, peak not on the graph',cls(18000)=='B' and W/18000<350e-9 and 'f97_star(18000,F97_B)' in D)
yes('Q7 dips drawn are H and He only',sorted(int(x) for x in re.findall(r'\((\d{3}),\.',re.search(r'F97_B=\[(.*)\]',D)[1]))==[410,434,447,486,588,656,668])
chk('Q9b',W/425e-9,'6820','D','= 6820&nbsp;K'); yes('Q9 class F from the peak, and 425 nm is not at a Balmer line',cls(W/425e-9)=='F' and min(abs(425-x) for x in (410,434,486,656))>5 and 'suggests' in D); chk('Q9c longest peak wavelength in class A',W/7500*1e9,'387','D','= 387&nbsp;nm'); yes('Q9c every class A peak is in the ultraviolet',W/11000<W/7500<400e-9)
yes('teaching spectrum: class A, peak drawn at 362 nm and inside 300 to 800 nm',cls(8000)=='A' and abs(2.898e-3/8000*1e9-362)<1 and 'f97_planck(8000)' in D and 'of 8000&nbsp;K (drawn' in B)
yes('Q8 class M line much weaker than class A','b=lambda w:1-.04*' in D and 'for a class M star' in D and 'for a class K star' not in D[D.index('def x9G'):D.index('def x9G')+30000])
L=h*c/(10.2*e); chk('Challenge energy /1e-18',10.2*e/1e-18,'1.63','A'); chk('Challenge wavelength /1e-7',L/1e-7,'1.22','A'); chk('Challenge T',W/1.22e-7,'23800','A','23&nbsp;800'); yes('Challenge class B',cls(W/L)=='B')
chk('Challenge peak at 5000 K',W/5000*1e9,'580','A'); chk('Challenge peak at 3500 K',W/3500*1e9,'830','A')
print('differences in this section:', bad); total += bad


# ===================== 9.8 The Hertzsprung-Russell diagram
print('\n===== 9.8 The Hertzsprung-Russell diagram')
import math, re
bad=0
D,B,A_=src('defs_98.py'),src('body_98.py'),src('ans_98.py')
def chk(name,calc,book,text,s=None):
    # book is the number as printed; its own decimal places set the rounding
    global bad
    dp=len(book.split('.')[1]) if '.' in book else 0
    n=float(book); z=len(book)-len(book.rstrip('0')) if dp==0 else 0
    r=round(calc/10**z)*10**z if dp==0 else round(calc,dp)
    where=D if text=='D' else B if text=='B' else A_
    ok=abs(r-n)<1e-9 and (s or book.replace('-','−')) in where; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}')
def yes(name,cond):
    global bad
    bad+=not cond; print(f'{"ok  " if cond else "DIFF"} {name}')
cls=lambda T:'OBAFGKM'[next(i for i,x in enumerate((25000,11000,7500,6000,5000,3500,0)) if T>=x)]
G={}; exec('import math\n'+D[D.index('F98_EDGE='):D.index('def f98_hr(')],G)
MS=G['F98_MS']
def ms(T):
    (a,m),(b,n)=next((p,q) for p,q in zip(MS,MS[1:]) if p[0]>=T>=q[0]); return m+(n-m)*math.log(a/T)/math.log(a/b)
def inside(T,M,P):
    X=G['f98_px']('class',0,700); q=[(X(t),m) for t,m in P]; x=X(T); r=False
    for (x1,y1),(x2,y2) in zip(q,q[1:]+q[:1]):
        if (y1>M)!=(y2>M) and x<(x2-x1)*(M-y1)/(y2-y1)+x1: r=not r
    return r
def typ(T,M):
    if inside(T,M,G['F98_WD']): return 'w'
    if inside(T,M,G['F98_G']): return 'g'
    if inside(T,M,G['F98_SG']): return 's'
    return 'm' if abs(M-ms(T))<1.3 else '?'
yes('Sun: class G on the main sequence',cls(5800)=='G' and typ(5800,4.8)=='m')
yes('class edges in the figure',G['F98_EDGE'][1:-1]==[25000,11000,7500,6000,5000,3500])
yes('regions stay on the axes',all(-10<=m<=15 and 2500<T<50000 for k in ('F98_MS','F98_G','F98_SG','F98_WD') for T,m in G[k]))
P=sum(G['F98_P'],[]); yes('path never enters the supergiants',not any(inside(T,M,G['F98_SG']) for T,M in P)); yes('path passes giants then white dwarfs',any(inside(*p,G['F98_G']) for p in G['F98_P'][1]) and inside(*P[-1],G['F98_WD'])); yes('path starts right of the Sun and reaches it',P[0][0]<3500 and G['F98_P'][0][-1]==(5800,4.8))
yes('text: class K main sequence about +6 to +10',5.5<ms(4999)<6.6 and 9.5<ms(3501)<11); yes('text: class B main sequence brighter than about 0',ms(11001)<.35)
yes('Example V and W',(cls(4600),typ(4600,.4),cls(15000),typ(15000,11.5))==('K','g','B','w')); yes('Example U on the main sequence',typ(4600,7.4)=='m')
r=2.51**(7.4-.4); chk('Example power ratio',r,'628','B','= 628'); chk('Example radius ratio',r**.5,'25','B','√628 = 25')
rad=lambda T,M:(2.51**(4.8-M))**.5*(5800/T)**2
yes('Q1 star H is class G and above the main sequence',cls(5800)=='G' and ms(5800)+.2>4); chk('Q1a area ratio',10**2,'100','D'); chk('Q1a',4.8-5*math.log10(100)/2,'-0.2','D','= −0.2')
yes('100 is 5 magnitudes at 2.51 each',abs(math.log(100)/math.log(2.51)-5)<.01)
yes('Q6 point Q is a class B point on the main sequence band',cls(17000)=='B' and typ(17000,-1.8)=='m' and '17&nbsp;000' in D and '−1.8' in D); yes('Q6 has no figure','f98_stage_pts' not in D)
yes('Q6 points',(cls(3800),typ(3800,-.5),typ(16000,10.3))==('K','g','w')); f=4.8+.5; chk('Q6b difference',f,'5.3','D','= 5.3 {M}'); chk('Q6b power',2.51**f,'131.3','D','= 131.3 {M}'); chk('Q6b area from the printed ratio',131.3*(5800/3800)**4,'713','D'); chk('Q6b area from 131',131*(5800/3800)**4,'711','D','accept 711'); a=2.51**f*(5800/3800)**4; chk('Q6b area',a,'713','D','= 713 {M}'); chk('Q6b radius',a**.5,'27','D','√713 = 27'); yes('Q6b same answer from rounded 131',round((131*(5800/3800)**4)**.5)==27)
chk('Q6c difference',10.3-4.8,'5.5','D','5.5 magnitudes'); chk('Q6c power',2.51**5.5,'160','D','= 160 times'); yes('Q6c smaller at R',rad(16000,10.3)<.05)
dots=[tuple(map(float,x)) for x in re.findall(r'f98_dot\(X,Y,([\d.]+),(-?[\d.]+),',D)]
S={'W':(18000,-2.2,'B','m'),'X':(3900,-.4,'K','g'),'Y':(12500,11.4,'B','w'),'Z':(3100,12.0,'M','m')}
for k,(T,M,cl,t) in S.items(): yes(f'Q8 star {k}: class {cl}, type {t}, radius {rad(T,M):.3g} Sun',cls(T)==cl and typ(T,M)==t and f'{abs(M)}' in D and (T,M) in dots)
yes('Q8c Y smaller than Z',rad(12500,11.4)<rad(3100,12.0))
q=40**2*(4100/5800)**4; chk('Q9b factor',(4100/5800)**4,'0.2497','D','1600 × 0.2497 = 399.5'); chk('Q9b printed product',1600*.2497,'399.5','D'); chk('Q9b',q,'399.5','D','= 399.5 {M}'); x=math.log10(q)/math.log10(2.51); chk('Q9c difference',x,'6.5','D','= 6.5 {M}'); chk('Q9c magnitude',4.8-x,'-1.7','D','−1.7 {M}'); yes('Q9 U class K giant',cls(4100)=='K' and typ(4100,4.8-x)=='g')
s=3.0e-3*(5800/13000)**4; chk('Q9d ratio squared /1e-4',s/1e-4,'1.19','D','= 1.19{x10(-4)}'); chk('Q9d ratio',s**.5,'0.0109','D','= 0.0109'); R=s**.5*6.96e8; chk('Q9d radius /1e6',R/1e6,'7.6','D','= 7.6{x10(6)}'); yes('Q9 V class B white dwarf, Earth-sized',cls(13000)=='B' and typ(13000,4.8-math.log10(3e-3)/math.log10(2.51))=='w' and 1<R/6.37e6<1.3)
CL=G.get('F98_CL') or eval(re.search(r'F98_CL=(\[.*\])',D)[1]); yes('Q10 cluster follows the main sequence at m − M = 6.2',all(abs(m-6.2-ms(T))<.9 for T,m in CL) and (5800,11.0) in CL)
d=lambda m:10*10**((m-4.8)/5); chk('Q10b',d(11.0),'174','D','= 174'); chk('Q10b low',d(10.9),'166','D','accept 166'); chk('Q10b high',d(11.1),'182','D','to 182')
yes('Q10c Z',cls(4500)=='K' and typ(4500,6.8-6.2)=='g'); chk('Q10c absolute magnitude',6.8-6.2,'0.6','D','= +0.6'); yes('Q10c class K main sequence about 13.5, more than 6 dimmer',dict(CL)[4500]==13.5 and 13.5-6.8>6)
yes('Q7 white dwarfs hotter and dimmer than the Sun, class M main sequence exists',all(T>5800 and M>4.8 for T,M in G['F98_WD']) and ms(3200)>10)
chk('Q5b factor',(16000/8000)**4,'16','D','= 16 {M}'); x=math.log10(16)/math.log10(2.51); chk('Q5b change',x,'3.0','D'); chk('Q5b new',10.1+x,'13.1','D','= +13.1 {M}'); yes('Q5b in the white dwarf region',typ(16000,10.1)=='w' and typ(8000,13.1)=='w')
chk('Challenge a',4.8-x,'1.8','A','= 1.8.'); g=(4.8-x)+.2; chk('Challenge b',g,'2.0','A','This is 2.0 magnitudes'); chk('Challenge c power',2.51**g,'6.2','A','= 6.2, which'); chk('Challenge c radius',2.51**(g/2),'2.5','A','√6.2 = 2.5'); yes('Challenge star on the main sequence',typ(11600,-.2)=='m'); yes('Challenge d',all(rad(T,ms(T))<1 for T in (5400,5000,4500,4000,3500,3000)))
own=D[D.index('F98_EDGE='):D.index('6.8 − 6.2 = +0.6')]+B[B.index('id="r98"'):B.index('shows lines of equal radius')]; names=[m for m in re.findall(r'[Ss]tars? ([A-Z])\b',own)]+[t for t in re.findall(r"f98_dot\(X,Y,[-\d.]+,[-\d.]+,'(\w)'",own)]+list(re.search(r"tb\(\['point','(\w)','(\w)','(\w)','(\w)'\]",D).groups()); yes(f'no star or point is named with a class letter: {sorted(set(names))}',not set(names)&set('OBAFGKM'))
print('differences in this section:', bad); total += bad


# ===================== 9.9 Supernovae, neutron stars and black holes
print('\n===== 9.9 Supernovae, neutron stars and black holes')
import math, re
bad=0
c,G,SUN,LY,AU=3.00e8,6.67e-11,1.99e30,9.46e15,1.50e11
def chk(name,calc,printed,f='defs_99.py'):
    # printed is the text exactly as it stands in the source, for example 5.7{x10(17)} or 38&nbsp;Mpc
    global bad
    m=re.search(r'−?\d+(?:\.\d+)?(?:&nbsp;\d{3})?',printed); num=m[0].replace('&nbsp;','').replace('−','-')
    e=re.search(r'\{x10\((-?\d+)\)\}',printed); n=int(e[1]) if e else 0
    dp=len(num.split('.')[1]) if '.' in num else 0
    ok=abs(calc/10**n-float(num))<=.5*10**-dp*(1+1e-6) and printed in src(f); bad+=not ok
    print('ok  ' if ok else 'DIFF',name,f'calculated {calc:.5g}, book {printed}')
def say(name,ok):
    global bad; bad+=not ok; print('ok  ' if ok else 'DIFF',name)
def has(name,text,f='defs_99.py'): say(f'{name}: the source holds "{text}"',text in src(f))
T='body_99.py'
Rs=lambda m:2*G*m/c**2
vol=lambda r:4/3*math.pi*r**3
dpc=lambda m,M=-19.3:10**(1+(m-M)/5)
esc=lambda m,r:math.sqrt(2*G*m/r)

say('text 2.51^12 is about 60 000',round(2.51**12,-4)==60000); has('text','which is about 60&nbsp;000',T)
m=1.4*SUN; V=vol(1.2e4)
chk('Ex 1 mass',m,'2.786{x10(30)}',T); chk('Ex 1 volume',V,'7.238{x10(12)}',T); chk('Ex 1 density',m/V,'3.8{x10(17)}',T)
say('text 3 km per solar mass',round(Rs(SUN)/1e3)==3)
chk('Ex 2 mass',8.5*SUN,'1.69{x10(31)}',T); chk('Ex 2 radius',Rs(8.5*SUN),'2.5{x10(4)}&nbsp;m',T); chk('Ex 2 in km',Rs(8.5*SUN)/1e3,'= 25&nbsp;km',T)
m=2.5e8*SUN; r=Rs(m)
chk('Ex 3 mass',m,'4.98{x10(38)}',T); chk('Ex 3 radius',r,'7.37{x10(11)}&nbsp;m',T); chk('Ex 3 volume',vol(r),'1.68{x10(36)}',T); chk('Ex 3 density',m/vol(r),'3.0{x10(2)}',T)
life=1.0e10*3.16e7; Esun=3.8e26*life
chk('Ex 4 lifetime',life,'3.16{x10(17)}',T); chk('Ex 4 energy',Esun,'1.2{x10(44)}',T); chk('Ex 4 ratio',1.5e44/Esun,'1.2 times as much',T)
chk('Ex 5 distance',dpc(14.7),'6.3{x10(7)}',T); chk('Ex 5 Mpc',dpc(14.7)/1e6,'63&nbsp;Mpc',T); has('Ex 5','apparent magnitude of 14.7',T)
d=dpc(22.9); chk('Ex 6 distance',d,'2.75{x10(9)}',T); chk('Ex 6 percent',(d/2450e6-1)*100,'12% further away',T); has('Ex 6','2450&nbsp;Mpc away',T)

chk('Q1b difference',-5.2+17.4,'12.2 {M}'); chk('Q1b factor',2.51**12.2,'7.5{x10(4)}')
print('Q2 stages on the scales:')
stage=[('supergiant',3600,-6.0),('1 hour',1.2e5,-15.0),('10 days',1.0e4,-17.5)]
on=[(2500<=t<=50000,-10<=M<=15) for _,t,M in stage]
say('Q2a temperature and magnitude tests',on==[(True,True),(False,False),(True,False)])
has('Q2a','For each stage, refer to both axes.')
for t in ("'3600','−6.0'","1.2{x10(5)}',\'−15.0\'","1.0{x10(4)}',\'−17.5\'"): has('Q2 data',t)
planck=lambda T:1/(math.exp(6.63e-34*c/(550e-9*1.38e-23*T))-1)
rad=lambda T,M:math.sqrt(10**((4.8-M)/2.5)*planck(5800)/planck(T))
go=[('left' if b[1]>a[1] else 'right','up' if b[2]<a[2] else 'down') for a,b in zip(stage,stage[1:])]; say(f'Q2c directions {go}',go==[('left','up'),('right','up')])
has('Q2c','Supergiant to 1 hour: to the left, because the temperature rises, and up'); has('Q2c','1 hour to 10 days: to the right, because the temperature falls, and still up')
R=[rad(t,M) for _,t,M in stage]; print('   radius in solar radii at each stage:',[round(x) for x in R])
v=(R[2]-R[1])*6.96e8/(10*86400); say(f'Q2 data fit an expanding star (mean speed {v:.1e} m/s, below c/10)',R[0]<R[2] and R[1]<R[2] and 1e6<v<c/10)
m=1.6*SUN; r=1.1e4
chk('Q3b mass',m,'3.18{x10(30)}'); chk('Q3b volume',vol(r),'5.58{x10(12)}'); chk('Q3b density',m/vol(r),'5.7{x10(17)}'); chk('Q3d radius',Rs(m),'4.7{x10(3)}'); chk('Q3d escape velocity',esc(m,r),'2.0{x10(8)}'); say('Q3d not a black hole',Rs(m)<r and esc(m,r)<c)
has('Q4 data','surface temperature of 4300&nbsp;K and an absolute magnitude of +7.6'); say('Q4a class K',3500<=4300<=5000)
r=rad(4300,7.6); print(f'   Q4 star radius {r:.2f} solar radii; a red giant at magnitude 0 would be {rad(4300,0):.0f}'); say('Q4a radius fits a class K main sequence star',.5<r<.9)
P4=3.2*86400; a=(G*2.1*SUN*P4**2/(4*math.pi**2))**(1/3)/6.96e8; print(f'   Q4 separation {a:.0f} solar radii for 0.7 and 1.4 solar masses'); say('Q4 orbit has room for the star',a>5*r); say('Q4 period is the same in all three places',src('defs_99.py').count('period of 3.2 days')==3)
m=21*SUN
chk('Q5b mass',m,'4.18{x10(31)}'); chk('Q5b radius',Rs(m),'6.2{x10(4)}&nbsp;m'); chk('Q5b diameter',2*Rs(m),'1.2{x10(5)}&nbsp;m {M}'); chk('Q5b km',2*Rs(m)/1e3,'124&nbsp;km or 120&nbsp;km'); chk('Q5c c not squared',2*2*G*m/c,'3.7{x10(13)}'); has('Q5b','Calculate the diameter of its event horizon')
m=AU*c**2/(2*G); rho=m/vol(AU)
chk('Q6a mass',m,'1.01{x10(38)}'); chk('Q6a solar masses',m/SUN,'5.1{x10(7)}'); chk('Q6b volume',vol(AU),'1.41{x10(34)}'); chk('Q6b density',rho,'7.2{x10(3)}')
say('Q6c density falls by 4 when mass doubles',abs((2*m/vol(Rs(2*m)))/(m/vol(Rs(m)))-.25)<1e-9)
chk('Q6d factor',math.sqrt(rho/1000),'2.68'); w=m*math.sqrt(rho/1000); chk('Q6d mass',w/SUN,'1.4{x10(8)}'); say('Q6d check: density of that black hole is 1000',abs(w/vol(Rs(w))-1000)<1e-6)
T7=24*3.16e7; m=4*math.pi**2*3.2e14**3/(G*T7**2)
chk('Q7a period',T7,'7.58{x10(8)}'); chk('Q7a mass',m,'3.37{x10(37)}'); chk('Q7a solar masses',m/SUN,'1.69{x10(7)}'); chk('Q7b radius',Rs(m),'5.0{x10(10)}&nbsp;m'); chk('Q7b from 1.7e7',Rs(1.7e7*SUN),'5.0{x10(10)}&nbsp;m')
say('Q7c orbit is 6400 radii',round(3.2e14/Rs(m),-2)==6400); has('Q7c','6400 times'); print(f'   Q7 orbital speed {2*math.pi*3.2e14/T7:.2e} m/s'); say('Q7 speed well below c',2*math.pi*3.2e14/T7<c/50)
chk('Q8b lifetime',life,'3.16{x10(17)}'); chk('Q8b energy',Esun,'1.2{x10(44)}'); chk('Q8b ratio',2.1e44/Esun,'1.7 times (accept'); say('Q8b ratio from the rounded energy is inside the range',1.7<=2.1/1.2<=1.8)

ns={'math':math}; exec(src('defs_99.py')[src('defs_99.py').index('F99_LC='):src('defs_99.py').index('def f99_arr')],ns); M=ns['f99_M']
def when(target,a,b):
    for _ in range(60):
        k=(a+b)/2
        if M(k)<target: a=k
        else: b=k
    return a
ts=[i/10 for i in range(-180,3001)]; rate=[(M(t+.1)-M(t))/.1 for t in ts[:-1]]
say('light curve peak −19.3 at time 0',min(ts,key=M)==0 and abs(M(0)+19.3)<1e-9)
say('light curve has one peak',all(r<=1e-9 for t,r in zip(ts,rate) if t<-.05) and all(r>=-1e-9 for t,r in zip(ts,rate) if t>=0))
say(f'rise steeper than the steepest fall ({-min(rate):.2f} against {max(rate):.2f} magnitudes per day)',-min(rate)>max(rate))
say('falls about 4 magnitudes in 100 days',round(M(100)-M(0))==4)
off=13.6+19.3; has('Q12 curve offset',f'f99_M(t)+{off:.1f}')
chk('Q12a peak',M(0)+off,'13.6 (accept'); x=when(-17.3,0,100); chk('Q12a time',x,'23 days (accept'); say('Q12a range 20 to 27 holds a reading error of 0.2 magnitude',20<=when(-17.5,0,100) and when(-17.1,0,100)<=27)
chk('Q12b distance',dpc(13.6),'3.8{x10(7)}'); chk('Q12b Mpc',dpc(13.6)/1e6,'38&nbsp;Mpc'); say('Q12b range 36 to 40',round(dpc(13.5)/1e6)==36 and round(dpc(13.7)/1e6)==40)
say('Q12c ratio of 5 magnitudes is about 100',abs(2.51**5-100)<1); x=when(-14.3,0,300); say(f'Q12c time {x:.0f} days, book about 155',abs(x-155)<=3); has('Q12c','about 155 days (accept 140 to 170 days)'); say('Q12c range holds a reading error of 0.2 magnitude',140<=when(-14.5,0,300) and when(-14.1,0,300)<=170)
chk('Q12d distance',dpc(13.3),'3.3{x10(7)}'); chk('Q12d Mpc',dpc(13.3)/1e6,'33&nbsp;Mpc'); say('Q12d range 32 to 35',round(dpc(13.2)/1e6)==32 and round(dpc(13.4)/1e6)==35)
bell=ns['f99_bell']; say('Q10 graph peaks at −12, unlike the true −19.3',abs(min(bell(i/100) for i in range(501))+12)<1e-9); has('Q10','it should be at about −19.3, not −12'); has('Q10 level start','level at −3'); say('Q10 a white dwarf at +10 to +14 is dimmer than the level part of the graph',10>max(bell(i/100) for i in range(501))); has('Q10 axis',"'time / years'")
say('Q10 graph is symmetrical and starts and ends on the axes',all(abs(bell(2.5+i/10)-bell(2.5-i/10))<1e-9 for i in range(26)) and -3.1<bell(0)<=-3)
SL=ns['F99_SLOW']; IA=[(-21.5,-8)]+ns['F99_LC']; slow=lambda t:M(t,SL); ia=lambda t:M(t,IA); day=[i/10 for i in range(-215,2001)]
say('Q9 other supernova peaks at −17 at time 0',min((slow(t),t) for t in [i/10 for i in range(-500,2001)])==(-17,0)); say('Q9 type 1a curve peaks at −19.3 at time 0',min((ia(t),t) for t in day)==(-19.3,0)); has('Q9','at time 0 and at about −19.3 (accept −18 to −20)')
say('Q9 type 1a rise is steeper than any part of its fall',max(ia(t)-ia(t+.1) for t in day if t<-.05)>max(ia(t+.1)-ia(t) for t in day if t>=0)); say('Q9 rise takes about 20 days',round(-IA[0][0],-1)==20)
fall=ia(100)-ia(0); chk('Q9 fall in 100 days',fall,'4 magnitudes in the first 100 days'); say('Q9 accepted fall holds the book curve, and the other supernova fails it',3<=fall<=6 and slow(100)-slow(0)<3); has('Q9','(accept 3 to 6 magnitudes)')
cross=[t for t in day if t>=0 and (ia(t)<slow(t))!=(ia(t+.1)<slow(t+.1))]; say(f'Q9 curves cross once after the peak, near {cross[0]:.0f} days',len(cross)==1)
say('Q9 both curves stay on axes of −8 to −22',all(-22<f(t)<=-8 for f,s in ((ia,-215),(slow,-500)) for t in [i/10 for i in range(s,2001)])); has('Q9 axes','(-50,50,5),(-8,-2,7)')
has('Q11b','as dim as apparent magnitude 11.0'); chk('Q11b log',(11.0+19.3)/5,'6.06 {M}'); chk('Q11b distance',dpc(11.0),'1.1{x10(7)}'); chk('Q11b 3 figures',dpc(11.0),'1.15{x10(7)}'); chk('Q11c telescope',dpc(21.0),'1.15{x10(9)}'); chk('Q11c difference',21.0-11.0,'10.0 magnitudes'); chk('Q11c ratio',dpc(21.0)/dpc(11.0),'100 {M}. (Or'); chk('Q11d difference',19.3-4.5,'14.8 magnitudes'); chk('Q11d power ratio',2.51**14.8,'8.2{x10(5)}')

def model(z,om=.3,H=65):
    # distance found from brightness in an expanding Universe that holds only matter, with 0.3 of the critical density
    k=math.sqrt(1-om); n=4000; s=sum(z/n/math.sqrt(om*(1+(i+.5)*z/n)**3+(1-om)*(1+(i+.5)*z/n)**2) for i in range(n))
    return 3e5/H*(1+z)*math.sinh(k*s)/k
rows=[('A',.05,236,17.6,'240',2),('B',.40,2140,22.5,'2290',7),('C',.50,2760,23.2,'3160',15),('D',.60,3420,23.6,'3800',11),('E',.70,4100,23.9,'4370',6)]
for n,z,p,mag,bk,pc in rows:
    x=dpc(mag)/1e6; say(f'Q14 {n}: {x:.0f} Mpc (book {bk}), {100*(x/p-1):.1f}% further (book {pc}%), model {model(z):.0f} Mpc (book {p})',float(f'{x:.3g}')==float(bk) and abs(100*(x/p-1)-pc)<=.51 and abs(model(z)/p-1)<.005)
    has('Q14 row',f"['{n}','{z:.2f}','{p}','{mag}']"); has('Q14 answer',f'{n} {bk}&nbsp;Mpc')
say('Q14 0.15 magnitude is 7% in distance',round(100*(10**.03-1))==7)
say('Ex 6 prediction fits the same model',abs(model(.45)/2450-1)<.005)

dd=6500*LY; A=4*math.pi*dd**2; f=1.5e44/A; An='ans_99.py'
chk('Challenge a distance',dd,'6.15{x10(19)}',An); chk('Challenge a area',A,'4.75{x10(40)}',An); chk('Challenge a energy',f,'3.2{x10(3)}',An)
chk('Challenge b',f/.0020,'1.6{x10(6)}',An); chk('Challenge c 3 figures',f/.0020,'1.58{x10(6)}',An); chk('Challenge c intensity',f/.0020/20,'7.9{x10(4)}',An); chk('Challenge c ratio',f/.0020/20/1.4e3,'56 times',An)
print('differences in this section:', bad); total += bad


# ===================== 9.10 The Doppler effect and binary stars
print('\n===== 9.10 The Doppler effect and binary stars')
import math,re
bad=0
D=src('defs_910.py'); T=src('body_910.py'); S=src('ans_910.py')
c=3.00e8; G=6.67e-11; pi=math.pi; day=86400
def chk(name,calc,book,dp,text,where=D):
    # text is the value as printed, so an edit to the book makes this fail
    global bad
    ok=abs(round(calc+1e-12*abs(calc),dp)-book)<1e-9 and text in where; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}{"" if text in where else "  NOT IN SOURCE: "+text}')
def yes(name,cond):
    global bad
    bad+=not cond; print(f'{"ok  " if cond else "DIFF"} {name}')
def orbit(lo,hi): return (hi-lo)/2/((hi+lo)/2)*c
def msun(a,P): return 4*pi**2*a**3/(G*P**2)/1.99e30
# worked examples
chk('Ex star shift',656.28-655.97,.31,2,'656.28 − 655.97 = 0.31',T); chk('Ex star v /1e5',.31/656.28*c/1e5,1.4,1,'= 1.4{x10(5)}',T)
chk('Ex cloud shift',1420.41-1419.72,.69,2,'1420.41 − 1419.72 = 0.69',T); chk('Ex cloud v /1e5',.69/1420.41*c/1e5,1.5,1,'= 1.5{x10(5)}',T)
chk('Ex half difference',(434.61-434.23)/2,.19,2,'= 0.19&nbsp;nm',T); chk('Ex mean',(434.61+434.23)/2,434.42,2,'= 434.42&nbsp;nm',T); chk('Ex orbital v /1e5',orbit(434.23,434.61)/1e5,1.3,1,'3.00{x10(8)} = 1.3{x10(5)}',T)
yes('Graph constants match example',all(x in D for x in ('656.40+.40*math.cos(2*math.pi*(t-1)/5)','(0,656.28),(10,656.28)')))
v=orbit(656.00,656.80); chk('Ex graph v /1e5',v/1e5,1.83,2,'= 1.83{x10(5)}',T); chk('Ex graph system v /1e4',.12/656.28*c/1e4,5.5,1,'= 5.5{x10(4)}',T)
chk('Ex graph T /1e5',5*day/1e5,4.32,2,'= 4.32{x10(5)}',T); chk('Ex graph r /1e10',v*5*day/2/pi/1e10,1.3,1,'= 1.3{x10(10)}',T)
yes('Light curve constants match text',"f910_lc(4,1,6.0,.9,.3,.15)" in D and 'at 1.0, 5.0 and 9.0 days' in T)
w=2*pi/(4*day); chk('Ex light curve T /1e5',4*day/1e5,3.46,2,'= 3.46{x10(5)}',T); chk('Ex omega /1e-5',w*1e5,1.8,1,'= 1.8{x10(-5)}',T); chk('Ex omega 3 sf',w*1e5,1.82,2,'1.82 × 10',T); chk('Ex r /1e9',1.2e5/w/1e9,6.6,1,'= 6.6{x10(9)}',T)
z=(708.8-656.3)/656.3; chk('Ex galaxy z',z,.0800,4,'= 0.0800',T); chk('Ex galaxy v /1e7',z*c/1e7,2.40,2,'= 2.40{x10(7)}',T); chk('Ex galaxy v km/s /1e4',z*c/1e7,2.40,2,'= 2.40{x10(4)}',T)
# 1
z=.11/486.13; chk('1a shift',486.13-486.02,.11,2,'486.13 − 486.02 = 0.11'); chk('1a v /1e4',z*c/1e4,6.8,1,'= 6.8{x10(4)}'); chk('1b shift',z*1420.4,.32,2,'= 0.32&nbsp;MHz'); chk('1b f',1420.4*(1+z),1420.7,1,'= 1420.7&nbsp;MHz')
# 2
o={'A':499.950,'B':500.050,'C':500.087,'D':500.100}; r=500*(1+60e3*math.cos(pi/3)/c)
right=[k for k,x in o.items() if round(r,3)==x]; yes(f'2 exactly one option correct: {right}',right==['B'] and all(f'{x:.3f}&nbsp;nm' in D for x in o.values()))
yes('2 wrong options',round(500*(1+60e3*math.sin(pi/3)/c),3)==o['C'] and round(500*(1+60e3/c),3)==o['D'])
# 3: anticlockwise from the far side, the Earth at the bottom
away=lambda q:-math.sin(2*pi*q); yes('3 star A recedes fastest at position 4',max((0,1,2,3),key=lambda n:away(n/4))==3)
# 4
yes('4 figure constants','434.15+.15*math.cos(2*math.pi*(t-1.6)/8)' in D and '(433.9,.1,5)' in D)
mean4=(434.30+434.00)/2; v=orbit(434.00,434.30); chk('4a T',9.6-1.6,8.0,1,'9.6 − 1.6 = 8.0'); chk('4c mean',mean4,434.15,2,'the mean wavelength, 434.15&nbsp;nm')
l4=434.15+.15*math.cos(2*pi*(5.6-1.6)/8); chk('4b reading',l4,434.00,2,'is 434.00&nbsp;nm'); chk('4b shift',434.05-l4,.05,2,'434.05 − 434.00 = 0.05'); yes('4b shorter than laboratory, so approaching',l4<434.05 and 'towards the Earth, because the wavelength received is shorter than the laboratory value' in D)
chk('4b v /1e4',(434.05-l4)/434.05*c/1e4,3.5,1,'= 3.5{x10(4)}'); chk('4b low',.04/434.05*c/1e4,2.8,1,'accept 2.8 to 4.1'); chk('4b high',.06/434.05*c/1e4,4.1,1,'accept 2.8 to 4.1')
chk('4c half difference',(434.30-434.00)/2,.15,2,'= 0.15&nbsp;nm'); chk('4c v /1e5',v/1e5,1.04,2,'= 1.04{x10(5)}'); chk('4c low',.14/mean4*c/1e5,.97,2,'accept 0.97 to 1.11'); chk('4c high',.16/mean4*c/1e5,1.11,2,'accept 0.97 to 1.11')
s4=1.8e5/c*mean4; chk('4d shift',s4,.26,2,'× 434.15 = 0.26'); chk('4d largest',mean4+s4,434.41,2,'= 434.41&nbsp;nm'); chk('4d through the system velocity',434.05*(1+((mean4-434.05)/434.05*c+1.8e5)/c),434.41,2,'= 434.41&nbsp;nm')
chk('4d low',mean4-.01+s4,434.40,2,'accept 434.40 to 434.42'); chk('4d high',mean4+.01+s4,434.42,2,'accept 434.40 to 434.42'); print('     4 total mass / Sun:',round(msun((v+1.8e5)*8*day/2/pi,8*day),1))
# 5
l0,vo,vs=517.27,1.30e5,4.0e4; up5,dn5=l0*(vo+vs)/c,l0*(vo-vs)/c
chk('5a speed away /1e5',(vo+vs)/1e5,1.70,2,'= 1.70{x10(5)}'); chk('5a speed towards /1e4',(vo-vs)/1e4,9.0,1,'= 9.0{x10(4)}'); chk('5a shift up',up5,.293,3,'0.293&nbsp;nm'); chk('5a shift down',dn5,.155,3,'0.155&nbsp;nm')
chk('5a largest',l0+up5,517.56,2,'= 517.56&nbsp;nm'); chk('5a smallest',l0-dn5,517.11,2,'= 517.11&nbsp;nm'); yes('5a wavelengths give back the orbital speed',abs(orbit(l0-dn5,l0+up5)/vo-1)<.001)
chk('5b change',l0*vs/c,.07,2,'0.07&nbsp;nm'); yes('5b difference unchanged',abs((up5+dn5)-2*l0*vo/c)<1e-9)
w=vo/2.7e9; chk('5c omega /1e-5',w*1e5,4.8,1,'= 4.8{x10(-5)}'); chk('5c T /1e5',2*pi/w/1e5,1.3,1,'= 1.3{x10(5)}&nbsp;s'); chk('5c T hours',2*pi/w/3600,36,0,'= 36 hours'); chk('5c hours with 4.8e-5',2*pi/4.8e-5/3600,36,0,'= 36 hours')
# 6
yes('6 figure constants',all(x in D for x in ('-20+60*s(t)','-20-90*s(t)','(t-1)/12')))
s=lambda t:math.sin(2*pi*(t-1)/12); ts=[i/100 for i in range(2401)]; A=[-20+60*s(t) for t in ts]; B=[-20-90*s(t) for t in ts]
chk('6a A',(max(A)-min(A))/2,60,0,'40 − (−20) = 60'); chk('6a B',(max(B)-min(B))/2,90,0,'70 − (−20) = 90'); chk('6b ratio',90/60,1.5,1,'= 1.5 {M}')
P=12*day; a=150e3*P/2/pi; chk('6c T /1e6',P/1e6,1.04,2,'= 1.04{x10(6)}'); chk('6c d /1e10',a/1e10,2.5,1,'= 2.5{x10(10)}')
x=0; far=[]
for i,t in enumerate(ts[1:],1):
    if A[i-1]>-20>=A[i]: far.append(t)
chk('6d star A farthest',far[0],7,1,'at 7 days'); print('     total mass / Sun:',round(msun(a,P),1))
# 7
z1,z2=(515.3-486.1)/486.1,(695.7-656.3)/656.3; chk('7a z1',z1,.0601,4,'= 0.0601'); chk('7a z2',z2,.0600,4,'= 0.0600 {M}'); yes('7a agree within 0.1 nm',abs(z1-z2)<.1/486.1)
chk('7b v /1e7',z2*c/1e7,1.8,1,'= 1.8{x10(7)}'); chk('7d z',(486.4-121.6)/121.6,3.00,2,'= 3.00 {M}'); chk('7e v /1e8',3*c/1e8,9,0,'9{x10(8)}')
# 8
yes('8 figure constants','f910_lc(3.6,.6,7.2,.7,.2,.12)' in D)
chk('8b T',4.2-.6,3.6,1,'4.2 − 0.6 = 3.6'); d1,d2=1-2.51**-.7,1-2.51**-.2; chk('8d deep',d1,.475,3,'= 0.475'); chk('8d shallow',d2,.168,3,'= 0.168'); chk('8d ratio',d1/d2,2.83,2,'= 2.83 ='); chk('8d T /100',9000/(d1/d2)**.25/100,69,0,'= 6900&nbsp;K')
k=[9000/((1-2.51**-a)/(1-2.51**-b))**.25 for a in (.69,.71) for b in (.18,.22)]; print('     8d range of T from readings:',round(min(k)),round(max(k))); yes('8d accepted range covers readings',6650<min(k) and max(k)<7200 and 'accept 6700 to 7200' in D)
# 9
f1,f2,f0=1411.6,1409.8,1420.4; m=(f1+f2)/2; chk('9b mean',m,1410.7,1,'= 1410.7&nbsp;MHz'); chk('9b shift',f0-m,9.7,1,'= 9.7&nbsp;MHz'); chk('9b v /1e6',(f0-m)/f0*c/1e6,2.05,2,'2.05{x10(6)}')
v=(f1-f2)/2/m*c; chk('9c shift',(f1-f2)/2,.9,1,'= 0.9&nbsp;MHz'); chk('9c v /1e5',v/1e5,1.9,1,'= 1.9{x10(5)}'); chk('9c with emitted f',(f1-f2)/2/f0*c/1e5,1.9,1,'dividing by 1420.4')
P=2*pi*4e20/v; chk('9d T /1e16',P/1e16,1.3,1,'= 1.3{x10(16)}'); chk('9d years with 1.9e5 /1e8',2*pi*4e20/1.9e5/3.16e7/1e8,4.2,1,'= 4.2{x10(8)} years'); chk('9d years unrounded /1e8',P/3.16e7/1e8,4.2,1,'accept 4.1 to 4.2'); chk('9d years from 1.3e16 /1e8',1.3e16/3.16e7/1e8,4.1,1,'accept 4.1 to 4.2')
# 10
yes('10 figure constants','30+150*math.cos(2*math.pi*(.5+i-5)/22)+n*.7' in D); ns={'math':math}
exec(D[D.index('def f910_lc'):D.index('def f910_stages')],ns); exec(re.search(r'F910N=.*\nF910X=.*\n',D)[0],ns)
pts=[(.5+i,30+150*math.cos(2*pi*(.5+i-5)/22)+n*.7) for i,n in enumerate(ns['F910N'][:60]) if i not in ns['F910X']]
def fit(T):
    # least squares for mean + a cos + b sin at a trial period, using only the plotted points
    B=[(1,math.cos(2*pi*t/T),math.sin(2*pi*t/T)) for t,_ in pts]; Y=[y for _,y in pts]
    m=[[sum(b[i]*b[j] for b in B) for j in range(3)]+[sum(b[i]*y for b,y in zip(B,Y))] for i in range(3)]
    for i in range(3):
        m[i]=[x/m[i][i] for x in m[i]]
        for j in range(3):
            if j!=i: m[j]=[x-m[j][i]*y for x,y in zip(m[j],m[i])]
    k=[row[3] for row in m]; return sum((y-sum(a*b for a,b in zip(k,bb)))**2 for bb,y in zip(B,Y)),k
T10=min((15+.05*i for i in range(301)),key=lambda T:fit(T)[0]); k=fit(T10)[1]; amp=math.hypot(k[1],k[2]); top=math.atan2(k[2],k[1])/2/pi*T10%T10
print('     10 best fit: period',round(T10,2),'mean',round(k[0]),'amplitude',round(amp),'first maximum',round(top,1))
chk('10a T from plotted points',T10,22,0,'÷ 2 = 22 hours'); chk('10a first maximum',top,5,0,'at about 5, 27 and 49 hours'); chk('10a last maximum',top+2*T10,49,0,'at about 5, 27 and 49 hours'); chk('10a printed working',(49-5)/2,22,0,'(49 − 5) ÷ 2 = 22')
chk('10b largest /10',(k[0]+amp)/10,18,0,'about 180'); chk('10b smallest /10',(k[0]-amp)/10,-12,0,'−120'); chk('10b speed /10',amp/10,15,0,'= 150&nbsp;'); yes('10b raw extremes give an accepted speed',140<=(max(y for _,y in pts)-min(y for _,y in pts))/2<=160)
yes('10 points on the axes',all(0<=t<=60 and -150<=y<=200 for t,y in pts)); print('     10 points:',len(pts),' total mass / Sun if equal:',round(msun(2*150e3*22*3600/2/pi,22*3600),1))
# 11
g=ns['f910_lc'](5,1,8.0,.8,.3,.14); yes('11 figure constants','f910_lc(5,1,8.0,.8,.3,.14)' in D)
chk('11a shallow at 3.5',g(3.5),8.3,2,'centred on 3.5 days that reaches 8.3'); chk('11a deep at 6.0',g(6),8.8,2,'centred on 6.0 days that reaches 8.8'); chk('11a level',g(5),8.0,2,'level at 8.0')
# challenge
p,q=orbit(433.94,434.26),orbit(433.89,434.31); P=2*day; chk('Ch P /1e5',p/1e5,1.11,2,'= 1.11{x10(5)}',S); chk('Ch Q /1e5',q/1e5,1.45,2,'= 1.45{x10(5)}',S); chk('Ch T /1e5',P/1e5,1.728,3,'(1.728{x10(5)}',T)
d=(p+q)*P/2/pi; chk('Ch d /1e9',d/1e9,7.0,1,'= 7.0{x10(9)}',S); Mt=4*pi**2*d**3/(G*P**2); chk('Ch mass /1e30',Mt/1e30,6.9,1,'= 6.9{x10(30)}',S); chk('Ch mP /1e30',Mt*q/(p+q)/1e30,3.9,1,'= 3.9{x10(30)}',S); chk('Ch mQ /1e30',Mt*p/(p+q)/1e30,3.0,1,'= 3.0{x10(30)}',S)
chk('Ch mass with d=7.0e9',4*pi**2*7.0e9**3/(G*P**2)/1e30,6.8,1,'accept 6.8 to 7.0',S); chk('Ch mP, high',7.0*q/(p+q),4.0,1,'accept 4.0{',S); chk('Ch mQ, low',6.8*p/(p+q),2.9,1,'accept 2.9{',S); chk('Ch mass ratio',q/p,1.31,2,'0.21 ÷ 0.16 = 1.31',S); yes('Ch wavelengths in the question',all(x+'&nbsp;nm' in T for x in ('433.94','434.26','433.89','434.31'))); chk('Ch mean',(433.94+434.26)/2,434.10,2,'mean 434.10',S); chk('Ch mean of Q',(433.89+434.31)/2,434.10,2,'the mean is the same',S)
x1,x2=d*math.sin(2*pi*2.5/48),d*math.sin(2*pi*.5/48); chk('Ch small r, curved orbit /1e8',(x1-x2)/2/1e8,9.0,1,'gives 9.0{x10(8)}',S); chk('Ch large r, curved orbit /1e9',(x1+x2)/2/1e9,1.4,1,'1.4{x10(9)}',S)
u=p+q; chk('Ch relative /1e5',u/1e5,2.56,2,'= 2.56{x10(5)}',S); chk('Ch small D /1e9',u*7200/1e9,1.84,2,'= 1.84{x10(9)}',S); chk('Ch small r /1e8',u*3600/1e8,9.2,1,'is 9.2{x10(8)}',S); chk('Ch large D /1e9',u*10800/1e9,2.76,2,'= 2.76{x10(9)}',S); chk('Ch large r /1e9',u*5400/1e9,1.4,1,'1.4{x10(9)}',S)
yes('Ch stars fit inside orbit',u*9000<d)
# the hidden light must fit the temperatures: the hotter star gives the deeper dip
yes('Deeper dip hides the hotter star in every light curve',all(float(a)>float(b) for a,b in re.findall(r'f910_lc\([\d.]+,[\d.]+,[\d.]+,([\d.]+),([\d.]+),',D)))
print('differences in this section:', bad); total += bad


# ===================== 9.11 Hubble’s law, the Big Bang and quasars
print('\n===== 9.11 Hubble’s law, the Big Bang and quasars')
from math import *
import math
bad=0
def clean(s):
    for a,b in (('&nbsp;',' '),('&ensp;',' '),('&emsp;',' '),('{f911_KM}','km/s'),('{f911_HU}','km/s/Mpc')): s=s.replace(a,b)
    return s
S=clean(src('defs_911.py')); T=clean(src('body_911.py'))
def forms(n):
    if 'e' not in n: return [n.replace('-','−')]
    a,b=n.split('e'); return [f'{a}{{x10({b})}}',f'{a} × 10<sup>{b.replace("-","−")}</sup>']
def c(name,calc,n,snip,where=S):
    # n is the value as printed; the snippet ties it to the place in the book where it is printed
    global bad
    m,_,e=n.partition('e'); k=float('1e'+(e or '0')); m=m.replace(' ','')
    dp=len(m.split('.')[1]) if '.' in m else -(len(m)-len(m.rstrip('0')))
    near=abs(calc/k-float(m))<=.5*10**-dp*(1+1e-6)
    hits=[f for f in forms(n) if snip.replace('#',f) in where]
    ok=near and bool(hits); bad+=not ok
    print('ok  ' if ok else 'DIFF',name,f'calculated {calc:.6g}, book {n}','' if hits else '(NOT FOUND IN SOURCE)')
def B(name,calc,n,snip): c(name,calc,n,snip,T)
def t(name,ok):
    global bad
    bad+=not ok; print('ok  ' if ok else 'DIFF',name)
def given(*l,where=S):
    global bad
    for x in l:
        if clean(x) not in where: bad+=1; print('DIFF data not in source:',x)
cs,H,Mpc,ly,AU,W=3.00e8,65,3.08e22,9.46e15,1.50e11,2.9e-3
Hs=H*1e3/Mpc; yr=365*24*3600
print('-- teaching')
B('H in SI',Hs,'2.11e-18','</sup> m")} = #'); B('table H',Hs,'2.11e-18',"f'# {si("); B('100 Mpc',100*H,'6500','100 Mpc away at # km/s')
given('393.4 nm','is 402.8 nm',where=T); z=(402.8-393.4)/393.4; B('Ex1 z',z,'0.0239','"393.4")} = #'); B('Ex1 z 4 sf',z,'0.02389','= # × 3.00'); B('Ex1 v',z*3e5,'7170','= # km/s'); B('Ex1 d',z*3e5/H,'110',"= #','1 mark: the number")
given('is 1.8 × 10<sup>8</sup> light years','656.3 nm in a laboratory',where=T); d=1.8e8/3.26e6; v=H*d; B('Ex2 d',d,'55.2','= # Mpc'); B('Ex2 v',v,'3590','55.2 = # km/s'); B('Ex2 v by metres',1.8e8*ly*Hs,'3.59e6','= # {si("m s^-1")}'); dl=656.3*v/3e5; B('Ex2 shift',dl,'7.9','Δ<i>λ</i> = # nm'); B('Ex2 wavelength',656.3+dl,'664','7.9 = # nm')
B('graph gradient',16000/250,'64','"250")} = # km/s/Mpc')
B('age s',1/Hs,'4.7e17','= # s. One year'); B('year',yr,'3.15e7','3600 = # s'); B('age yr',1/Hs/yr,'1.5e10','so this is # years'); t('15 billion',round(1/Hs/yr/1e9)==15)
h=64e3/Mpc; B('Ex3 H',h,'2.08e-18','= # {si("s^-1")}'); B('Ex3 age',1/h,'4.8e17','"<i>H</i>")} = # s')
given('A galaxy is 6.5{x10(8)}','1.35{x10(7)}',where=T); d=6.5e8*ly; B('Ex4 d',d,'6.15e24','= # m'); B('Ex4 age',d/1.35e7,'4.6e17','= # s'); B('Ex4 4.55',d/1.35e7,'4.55e17','{fr("#"'); B('Ex4 years',d/1.35e7/yr,'1.4e10','= # years'); t('Ex4 from rounded value',round(4.55/3.15,1)==1.4)
given("['1','0.0081','36'],['2','0.0196','90'],['3','0.0312','118']",where=T); D=[(.0081,36),(.0196,90),(.0312,118)]; hs=[a*3e5/b for a,b in D]
for (a,b),n in zip(D,('2430','5880','9360')): B('Ex5 v',a*3e5,n,'#')
given('2430, 5880, 9360','68, 65, 79 km/s/Mpc',where=T); t('Ex5 H values',[round(x) for x in hs]==[68,65,79]); t('Ex5 1 and 2 within about 3%',.025<hs[0]/hs[1]-1<.035); t('Ex5 3 about 20% higher',.175<hs[2]/((hs[0]+hs[1])/2)-1<.225)
B('CMB T',W/1.07e-3,'2.7','"1.07 × 10<sup>−3</sup>")} = # K'); B('CMB peak',W/2.7*1e3,'1.1','at about # mm'); t('CMB peak at 1.07 mm',round(W/2.7*1e3,2)==1.07); given('about 3000 K, peak about 1 μm','2.7 K, peak about 1.1 mm'); t('3000 K peak about 1 micrometre',round(W/3000*1e6)==1)
t('7 to 1 gives 3 to 1 by mass and 12 to 1 by number',(14/2==7,(16-4)/4,(14-2)/1)==(True,3,12))
B('light time 1 day',cs*86400,'2.6e13','3600 = # m'); B('light time AU',cs*86400/AU,'170','about # AU'); t('galaxy tens of millions of times wider',1e7<.03*Mpc/(cs*86400)<1e8)
given('quasar is 0.12','1.1{x10(-12)}',where=T); v=.12*3e5; d=v/H; B('Ex7 v',v,'36 000','= # km/s'); B('Ex7 d',d,'554','= # Mpc'); B('Ex7 d m',d*Mpc,'1.71e25','= # m'); P=4*pi*(d*Mpc)**2*1.1e-12; B('Ex7 P',P,'4.0e39','= # W'); t('Ex7 rounded route',round(4*pi*1.71e25**2*1.1e-12/1e39,1)==4.0); t('Ex7 about 1e13 Suns',round(log10(P/3.8e26))==13)
given('5.0{x10(28)} W and is 1.2 kpc','is 640 Mpc',where=T); r=640e6/1.2e3; B('Ex8 ratio',r,'530 000','about # times'); B('Ex8 P',5e28*r*r,'1.4e40','<i>P</i> = # W')
F=S[S.index('F911_T='):S.index('def f911_hub')]; exec(F); F=S[S.index('F911_P='):S.index('def f911_plot')]; exec(F)
ls=lambda q:sum(a*b for a,b in q)/sum(a*a for a,b in q)
print('least squares gradients through the origin:',round(ls(F911_T),2),round(ls(F911_P),2)); t('teaching line fits',abs(ls(F911_T)-64)<1); t('exercise line fits',abs(ls(F911_P)-72)<1)
print('-- exercise')
given('486.1 nm when','wavelength of 497.5 nm','K is 3.9 × 10<sup>8</sup> light years')
z=11.4/486.1; v=z*cs; c('1a z',z,'0.0235','} = # {M}; <i>v'); c('1a z 4 sf',z,'0.02345','= # ×'); c('1a v',v,'7.04e6','= # {si("m s^-1")} {M} (at'); d=v/1e3/H; c('1b d',d,'108','{M} = # (accept'); c('1b ly',d*3.26e6,'3.5e8','correctly: # ly'); c('1b m',d*Mpc,'3.3e24','or # m.)'); dk=3.9e8/3.26e6; c('1c d',dk,'120','= # Mpc {M}; <i>v'); c('1c d 4 sf',dk,'119.6','65 × # ='); c('1c v',dk*H*1e3,'7.8e6','km/s = # {si'); t('1c K faster',dk*H*1e3>v)
c('2b',Hs,'2.11e-18','} = # {si("s^-1")} {M}<br><b>c</b> Age'); c('2c s',1/Hs,'4.7e17','} = # s {M}; ÷'); c('2c yr',1/Hs/yr,'1.5e10','3600) = # years')
c('3a',7200/100,'72','{M} = # km/s/Mpc'); a=lambda h:Mpc/(h*1e3); c('3b H',72e3/Mpc,'2.3e-18','} = # {si("s^-1")} {M}; age'); c('3b age',a(72),'4.3e17','<i>H</i> = # s (accept'); t('3b low edge covers a gradient of 76',4.0e17<=a(76)<4.1e17); c('3b high',a(69),'4.5e17','to # s) {M}'); given('accept 69 to 76','accept 4.0{x10(17)} s to 4.5{x10(17)} s')
for h in (69,76): t(f'3a line of gradient {h} leaves points on both sides',{y>h*x for x,y in F911_P}=={True,False})
given("['P','667.0','74'],['Q','674.9','131'],['R','682.4','160'],['S','690.6','243']"); D=[(667.0,74),(674.9,131),(682.4,160),(690.6,243)]; zs=[(l-656.3)/656.3 for l,_ in D]; hs=[z*3e5/d for z,(_,d) in zip(zs,D)]
t('4a z',[round(x,4) for x in zs]==[.0163,.0283,.0398,.0523]); given('0.0163, 0.0283, 0.0398, 0.0523','4890, 8500, 11 900, 15 700 km/s','66, 65, 75, 65 km/s/Mpc'); t('4a v',[round(x*3e5,-1 if x<.03 else -2) for x in zs]==[4890,8500,11900,15700]); t('4a H',[round(x) for x in hs]==[66,65,75,65])
o=[hs[0],hs[1],hs[3]]; t('4a P, Q, S within about 3%',.02<max(o)/min(o)-1<.03); c('4a R %',100*(hs[2]/(sum(o)/3)-1),'14','R is about #% higher')
given('galaxy is 0.031','is 4.2 × 10<sup>8</sup> light years'); v=.031*cs; d=4.2e8*ly; c('5a v',v,'9.3e6','= # {si("m s^-1")} {M}; <i>d'); c('5a d',d,'3.97e24','= # m {M}'); c('5a age',d/v,'4.3e17','= # s {M}. (Or'); c('5a Mpc',4.2e8/3.26e6,'129','= # Mpc and'); c('5a H',v/1e3/(4.2e8/3.26e6),'72','<i>H</i> = # km/s/Mpc, then'); c('5c',4.2e8/.031,'1.4e10','0.031 = # years'); t('5c agrees with 5a',abs(d/v/yr/(4.2e8/.031)-1)<.002)
given('magnitude of −19.3','magnitude is 15.4','wavelength of 669.6 nm','wavelength is 656.3 nm'); d=10*10**((15.4+19.3)/5); c('6a pc',d,'8.7e7','= # pc'); c('6a Mpc',d/1e6,'87','{M} = # Mpc'); given('10<sup>34.7 ÷ 5</sup>'); z=(669.6-656.3)/656.3; c('6b z',z,'0.0203','} = # {M}; <i>v'); c('6b v',z*cs,'6.1e6','= # {si("m s^-1")} (6.1'); c('6c v',z*3e5,'6080','{fr("#","87.1")}'); c('6c d',d/1e6,'87.1','{fr("6080","#")}'); c('6c H',z*3e5/(d/1e6),'70','} = # km/s/Mpc {M}<br><b>d</b> Any'); t('6c from rounded values',round(6100/87)==70)
given('f911_bb(2.9/.30,(0,.2,7),10,u=6)'); pl=lambda x,Tk:x**-5/(math.exp(4.965114*2.9/(x*Tk))-1); t('7 curve peaks at 0.30 mm',abs(max((i/1000 for i in range(50,1400)),key=lambda x:pl(x,2.9/.30))-.30)<.0015); t('teaching curve peaks at 1.07 mm',abs(max((i/1000 for i in range(200,4000)),key=lambda x:pl(x,2.7))-1.074)<.0015)
c('7b',W/.30e-3,'9.7','} = # K (accept'); c('7b low',W/.31e-3,'9.4','accept # K'); c('7b high',W/.29e-3,'10.0','to # K)'); p=W/2.7*1e3; c('7c today',p/1e3,'1.07e-3','} = # m {M}; factor'); c('7c',p/.30,'3.6','} = # (accept 3.5'); c('7c low',p/.31,'3.5','accept # to'); c('7c high',p/.29,'3.7','3.5 to #)'); c('7c by T',W/.30e-3/2.7,'3.6','} = # (accept 3.5'); c('7d z',p/.30-1,'2.6','<i>z</i> = # {M}')
given("['cloud 1','75%','25%','less than 0.01%'],['cloud 2','71%','27%','2%']"); t('8 cloud totals',75+25==100 and 71+27+2==100); c('8c He',25/4,'6.25','4 = # helium'); c('8c',75/6.25,'12','6.25 = #, so')
x=cs*12*3600; given('of another quasar changes greatly in 12 hours','which is 60 AU','helium is 25% of its mass','less than 0.01% {M}'); c('9e m',x,'1.3e13','3600 = # m'); c('9e AU',x/AU,'86','= # AU'); c('9e ratio',x/AU/60,'1.4','about # times the diameter of Nep'); 
given('quasar Q is 0.15','is 7.5 × 10<sup>−13</sup>'); v=.15*3e5; d=v/H; c('10a v',v,'4.5e4','= # km/s {M}'); c('10a d',d,'690','} = # Mpc'); c('10b d',d,'692','= # ×'); c('10b m',d*Mpc,'2.13e25','= # m {M}'); P=4*pi*(d*Mpc)**2*7.5e-13; c('10b P',P,'4.3e39','= # W {M}<br><b>c</b>'); c('10c',4.3e39/1.2e37,'360','} = # (accept'); given('accept 350 to 360'); t('10c range',350<=P/1.2e37<=360); t('10b with 690',round(4*pi*(690*Mpc)**2*7.5e-13/1e39,1) in (4.2,4.3))
given('8.0 × 10<sup>36</sup> W at a distance of 40 Mpc','output of 3.0 × 10<sup>39</sup> W','output of 1.6 × 10<sup>36</sup> W'); c('11a ratio',3e39/8e36,'375','√# ='); d=40*sqrt(375); t('11a 770 or 775',round(d)==775 and '770 Mpc (775 Mpc)' in S); c('11b',40*sqrt(.2),'18','}) = # Mpc'); c('11b intensity',(d/(40*sqrt(.2)))**2,'1900','about # times too small')
given('486 nm in a laboratory is received at 554 nm','6.0{x10(-13)}','greatly in 2 days','about 0.03 Mpc'); z=68/486; v=z*3e5; d=v/H; c('12 z',z,'0.14','486 = #;'); c('12 v',v,'4.2e4','= # km/s; <i>d'); c('12 d',d,'650','<i>H</i> = # Mpc. (<i>z'); t('12 more than 20 000 widths',2e4<d/.03<2.3e4); c('12 d m',d*Mpc,'2.0e25','<i>d</i> = # m, so'); P=4*pi*(d*Mpc)**2*6e-13; c('12 P',P,'3.0e39','<i>I</i> = # W. This'); c('12 Suns',P/3.8e26,'8e12','about # times the power'); c('12 galaxies',P/1e37,'300','about # times that of our'); c('12 size',2*86400*cs,'5e13','= # m (about'); c('12 AU',2*86400*cs/AU,'350','about # AU')
given('1720 km/s at 26 Mpc; 4140 km/s at 64 Mpc; 9790 km/s at 150 Mpc','66, 65 and 65 km/s/Mpc'); t('13 H',[round(a/b) for a,b in ((1720,26),(4140,64),(9790,150))]==[66,65,65]); c('13 age',1/Hs,'4.7e17','about # s'); c('13 age yr',1/Hs/yr,'1.5e10','(# years)'); c('13 T',W/1.07e-3,'2.7','1.07{x10(-3)} = # K'); t('13 ratio',.75/.25==3)
A=clean(src('ans_911.py')); sB,sC=1,3; t('Challenge a: B sees the same H',((sC-sB)/(3-1),sB/1)==(1,1) and '3<i>Hd</i> − <i>Hd</i> = 2<i>Hd</i>' in A)
n=100000; slow=sum(1/(.5+.5*i/n)/n for i in range(1,n+1)); t('Challenge c: slower in the past takes longer than 1/H',slow>1 and '<b>c</b> Greater' in A)
print('differences in this section:', bad); total += bad


# ===================== 9.12 Exoplanets
print('\n===== 9.12 Exoplanets')
import math
bad=0
D=src('defs_912.py'); T=src('body_912.py'); N=src('ans_912.py')
c=3.00e8; G=6.67e-11; AU=1.50e11; LY=9.46e15; PC=3.08e16; day=86400; pi=math.pi
def sf(x,n): return float(f'{x:.{n-1}e}')
def note(ok,name,extra=''):
    global bad
    bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name} {extra}')
def chk(name,calc,book,n,text,where):
    # text is the value exactly as the book's source prints it, so an edited number fails here
    note(math.isclose(sf(calc,n),book,rel_tol=1e-9),name,f'calculated {calc:.5g}, book {book}')
    note(text in where,name+' printed',repr(text))
def e(m,p): return f'{m}{{x10({p})}}'
kep=lambda M,P:(G*M*P**2/(4*pi**2))**(1/3)
depth=lambda a,b:(a/b)**2

i=3.8e26/(4*pi*7.8e11**2); w=i*pi*7.0e7**2
chk('Ex1 intensity',i,49.7,3,'= 49.7&nbsp;W',T); chk('Ex1 power',w,7.65e17,3,e('7.65',17),T); chk('Ex1 fraction',w/3.8e26,2.0e-9,2,e('2.0',-9),T)
note(1e8<1/(w/3.8e26)<1e9,'hundreds of millions')
a=.050*AU/(50*PC); th=550e-9/8.0
chk('Ex2 angle',a,4.9e-9,2,e('4.9',-9),T); chk('Ex2 resolution',th,6.9e-8,2,e('6.9',-8),T); chk('Ex2 ratio',th/a,14,2,'about 14 times too small',T); note(a<th,'Ex2 not resolved')
note('50*math.cos(math.pi*(t-1)/2)' in D,'Ex3 curve: amplitude 50, period 4.0 days')
P=4.0*day; rp=kep(2.2e30,P); rs=50*P/(2*pi)
chk('Ex3 shift',589e-9*50/c,9.8e-14,2,e('9.8',-14),T); chk('Ex3 T',P,3.46e5,3,e('3.46',5),T); chk('Ex3 star orbit',rs,2.8e6,2,e('2.8',6),T); chk('Ex3 planet orbit',rp,7.6e9,2,e('7.6',9),T)
note(2700<rp/rs<3000,'Ex3 nearly 3000 times',f'{rp/rs:.0f}'); note(50/c<1e-6,'less than one in a million')
vs=lambda m,d:m/1.99e30*math.sqrt(G*1.99e30/d)
chk('Figure depth',depth(6.2,62),.010,2,"'0.990'",D); chk('Figure magnitude change',math.log(1/.99)/math.log(2.51),.011,2,'(8.011,8)',D)
chk('Jupiter dip %',100*depth(7.0e7,6.96e8),1.0,2,'would block 1.0%',T); chk('Earth dip %',100*depth(6.37e6,6.96e8),.0084,2,'only 0.0084%',T)
chk('Ex5 ratio',math.sqrt(.0064),.080,2,'√0.0064 = 0.080',T); chk('Ex5 radius',math.sqrt(.0064)*8.5e8,6.8e7,2,e('6.8',7),T)

i=2.4e26/(4*pi*1.2e11**2); s=pi*5.8e7**2
chk('Q1b',i,1326,4,'= 1326&nbsp;W',D); chk('Q1c area',s,1.06e16,3,e('1.06',16),D); chk('Q1c reflected',.4*i*s,5.6e18,2,e('5.6',18),D); chk('Q1c ratio',.4*i*s/2.4e26,2.3e-8,2,e('2.3',-8),D); chk('Q1c with 1300',.4*1300*s/2.4e26,2.3e-8,2,'Using 1300&nbsp;W',D)
a=.35*AU/(120*LY)
chk('Q2a separation',.35*AU,5.25e10,3,e('5.25',10),D); chk('Q2a distance',120*LY,1.14e18,3,e('1.14',18),D); chk('Q2a angle',a,4.6e-8,2,e('4.6',-8),D); chk('Q2b',620e-9/5,1.2e-7,2,e('1.2',-7),D); note(a<620e-9/5,'Q2b not resolved')
chk('Q2c',620e-9/a,13,2,'= 13&nbsp;m',D); chk('Q2e wavelength ratio',10e-6/620e-9,16,2,'about 16 times longer',D); chk('Q2e diameter',10e-6/a,220,2,'about 220&nbsp;m',D); chk('Q2e resolution',10e-6/5,2.0e-6,2,e('2.0',-6),D); chk('Q2e brightness',1e8/1e6,100,1,'about 100 times smaller',D)

note('44*math.sin(math.pi*(t-1)/4)' in D,'Q4 curve: amplitude 44, period 8.0 days, zero rising at 1.0')
P=8.0*day; r=kep(1.7e30,P); rs=44*P/(2*pi)
chk('Q4b',517e-9*44/c,7.6e-14,2,e('7.6',-14),D); chk('Q4b low',517e-9*43/c,7.4e-14,2,e('7.4',-14),D); chk('Q4b high',517e-9*45/c,7.8e-14,2,e('7.8',-14),D)
chk('Q4c T',P,6.91e5,3,e('6.91',5),D); chk('Q4c cube',r**3,1.37e30,3,e('1.37',30),D); chk('Q4c r',r,1.1e10,2,e('1.1',10),D); chk('Q4d star orbit',rs,4.8e6,2,e('4.8',6),D); chk('Q4d ratio',rs/r,4.4e-4,2,e('4.4',-4),D); note(rs/r<1e-3,'Q4d below one thousandth')
f=lambda t:44*math.sin(pi*(t-1)/4)
x=lambda t:-math.cos(pi*(t-1)/4)
note(all(f(t-.1)>0>f(t+.1) for t in (5,13)) and max((x(k/10),k/10) for k in range(0,90))[1]==5.0 and '5.0&nbsp;days (or 13.0&nbsp;days)' in D,'Q4e star farthest at 5.0 and 13.0 days')
note('f912_dips((1.5,5.5,9.5),.125' in D and 1.5+4==5.5 and 5.5+4==9.5 and .125*24==3,'Q5 dips every 4.0 days, 3 hours wide')
chk('Q6a',100*depth(1.2e7,2.6e9),.0021,2,'= 0.0021%',D); chk('Q6b',2.6e9*math.sqrt(5.0e-4),5.8e7,2,'= 5.8{x10(7)}&nbsp;m',D); note(4.5<2.6e9*math.sqrt(5.0e-4)/1.2e7<5,'Q6b nearly 5 times'); chk('Q6c',100*depth(1.2e7,1.3e8),.85,2,'= 0.85%',D); chk('Q6c ratio',depth(2.6e9,1.3e8),400,2,'about 400 times deeper',D)
note(100*depth(1.2e7,2.6e9)<.05<100*depth(1.2e7,1.3e8),'Q6 dip against natural variation')

note('f912_dips((1.2,4.8,8.4,12)' in D and 'f912_dips((2,),2.4,.28,.9872' in D,'Q7 figure data')
P=(12-1.2)/3*day; r=kep(1.6e30,P); rp=math.sqrt(1-.9872)*5.6e8; v=2*pi*r/P; tc=2*5.6e8/v
chk('Q7a',P/day,3.6,2,'= 3.6&nbsp;days',D); chk('Q7b ratio',math.sqrt(.0128),.113,3,'√0.0128 = 0.113',D); chk('Q7b radius',rp,6.3e7,2,e('6.3',7),D)
note([sf(math.sqrt(q)*5.6e8,2) for q in (.0126,.0130)]==[6.3e7,6.4e7],'Q7b accepted range')
chk('Q7d T',P,3.11e5,3,e('3.11',5),D); chk('Q7d cube',r**3,2.62e29,3,e('2.62',29),D); chk('Q7d r',r,6.39e9,3,e('6.39',9),D); chk('Q7e speed',v,1.29e5,3,e('1.29',5),D); chk('Q7e time s',tc,8.7e3,2,e('8.7',3),D); chk('Q7e time h',tc/3600,2.4,2,'= 2.4&nbsp;hours {M}. The two',D)
note(abs(2*rp/v/3600-.28)<.02,'Q7 slope of the figure fits the planet size',f'{2*rp/v/3600:.3f} h')
for d,a,g in ((.05,'0.093','5.3°'),(1,e('4.7',-3),'0.27°')):
    k=7.0e8/(d*AU); chk(f'Q8a {d} AU',k,.093 if d<1 else 4.7e-3,2,a+'&nbsp;rad {M}',D); chk(f'Q8a {d} AU degrees',math.degrees(k),5.3 if d<1 else .27,2,g,D)
chk('Q8b',90/2,45,2,'= 45&nbsp;days',D)

X=dict(M=3.0e29,m=9.0e24,R=1.2e8,p=7.6e6,T=6.0*day,i=.5); Y=dict(M=2.0e30,m=2.55e27,R=7.0e8,p=7.2e7,T=220*day,i=12)
for n,s,r,v in (('X',X,'5.1{x10(9)}','1.9'),('Y',Y,'1.1{x10(11)}','44')):
    o=kep(s['M'],s['T']); u=2*pi*o*s['m']/s['M']/s['T']*math.cos(math.radians(s['i']))
    chk(f'Q9 {n} orbit fits Kepler',o,5.1e9 if n=='X' else 1.1e11,2,r,D); chk(f'Q9 {n} star speed fits',u,1.9 if n=='X' else 44,2,f"'{v}'",D)
chk('Q9 X depth %',100*depth(7.6e6,1.2e8),.40,2,'0.0040 = 0.40%',D); chk('Q9 X times limit',.40/.05,8,1,'8 times the smallest',D); chk('Q9 X angle',1.2e8/5.1e9,.0235,3,'0.0235&nbsp;rad',D); chk('Q9 X degrees',math.degrees(1.2e8/5.1e9),1.3,2,'= 1.3°',D)
chk('Q9 Y depth %',100*depth(7.2e7,7.0e8),1.1,2,'= 1.1% of the light',D); chk('Q9 Y angle',7.0e8/1.1e11,.0064,2,'0.0064&nbsp;rad',D); chk('Q9 Y degrees',math.degrees(7.0e8/1.1e11),.36,2,'= 0.36°',D); chk('Q9 Y shift nm',500*44/c,7.3e-5,2,e('7.3',-5),D)
note(.5<math.degrees(1.2e8/5.1e9) and 12>math.degrees(7.0e8/1.1e11) and 1.9<5<44,'Q9 one method for each system')

P=3.0*day; r=kep(1.8e30,P); rs=60*P/(2*pi); m=1.8e30*rs/r; R=math.sqrt(.011)*6.5e8; V=4/3*pi*R**3
chk('Ch T',P,2.59e5,3,e('2.59',5),N); chk('Ch cube',r**3,2.04e29,3,e('2.04',29),N); chk('Ch a',r,5.9e9,2,e('5.9',9),N); chk('Ch a 3 sf',r,5.89e9,3,e('5.89',9),N); chk('Ch b',rs,2.5e6,2,e('2.5',6),N); chk('Ch b 3 sf',rs,2.48e6,3,e('2.48',6),N); chk('Ch c',m,7.6e26,2,e('7.6',26),N); chk('Ch radius',R,6.8e7,2,e('6.8',7),N); chk('Ch volume',V,1.33e24,3,e('1.33',24),N); chk('Ch density',m/V,570,2,'= 570&nbsp;',N)
for where,texts in ((D,['1.2{x10(11)}&nbsp;m. The power output of S is 2.4{x10(26)}','5.8{x10(7)}&nbsp;m. The intensity','0.35&nbsp;AU. The star is 120&nbsp;ly','diameter 5.0&nbsp;m and light of wavelength 620&nbsp;nm','wavelength of 517&nbsp;nm','of S is 1.7{x10(30)}','radius 2.6{x10(9)}&nbsp;m and mass 3.6{x10(30)}','1.2{x10(7)}&nbsp;m and its mass is 3.0{x10(25)}','radius of 5.6{x10(8)}&nbsp;m and a mass of 1.6{x10(30)}','continuously for 90&nbsp;days']),(T,['mass of 1.8{x10(30)}&nbsp;kg and a radius of 6.5{x10(8)}','dips by 1.1% every 3.0&nbsp;days','line of sight is 60&nbsp;m','mass 2.2{x10(30)}&nbsp;kg'])):
    for t in texts: note(t in where,'question data',repr(t))
boxes=['Specimen 4.1','Specimen 4.3','June 2019 2.4','June 2021 1.3','June 2017 5','June 2025 1.3']; W=PAPERS.read_text(encoding='utf-8')
for b in boxes: note('Paper 3B '+b in T and f'| Paper 3B {b} |' in W,'box source listed',b)
print('differences in this section:', bad); total += bad


# ===================== Mixed exercise
print('\n===== Mixed exercise')
import re
from math import *
bad=0
clean=lambda s:s.replace('&nbsp;',' ').replace('&#8201;',' ')
S=clean(src('back.py'))
G,c,h,e,sig,W=6.67e-11,3.00e8,6.63e-34,1.60e-19,5.67e-8,2.9e-3
AU,ly,pc,Mpc,yr,H0,PS=1.50e11,9.46e15,3.08e16,3.08e22,3.15e7,65.0,3.8e26
def ck(name,got,book,snip,tol=None):
    # book is a printed value such as '1.13e13'; snip shows where it is printed, with # for the value
    global bad
    a,_,b=book.partition('e'); k=float('1e'+(b or '0'))
    dp=len(a.split('.')[1]) if '.' in a else 0
    t=tol if tol is not None else .5*10**-dp*(1+1e-6)
    printed=f'{a}{{x10({b})}}' if b else a.replace('-','−')
    near=abs(got/k-float(a))<=t; there=clean(snip).replace('#',printed) in S; bad+=not(near and there)
    print('ok  ' if near and there else 'DIFF',name,f'calculated {got:.5g}, book {book}','' if there else '(NOT FOUND IN SOURCE)')
def true(name,cond):
    global bad
    bad+=not cond; print('ok  ' if cond else 'DIFF',name)
def given(*l):
    for x in l: true('data in the question: '+x[:60],clean(x) in S)
dist=lambda m,M:10*10**((m-M)/5)
absm=lambda m,d:m-5*log10(d/10)

given('diameter of 80&nbsp;mm and a focal length of 1.20&nbsp;m','focal length of 30&nbsp;mm','1.4{x10(-5)}&nbsp;rad at the Earth','3.0{x10(-4)}&nbsp;rad. The mean wavelength','550&nbsp;nm','85 light years away',"+fb_scope2()+")
ck('1b length',1.20+.030,'1.23','= # m {M}'); ck('1b magnification',1.20/.030,'40','0.030 = # {M}')
ck('1c objective',550e-9/.080,'6.9e-6','= # rad {M}'); ck('1c eye',40*1.4e-5,'5.6e-4','= # rad, which')
true('1c both conditions hold',550e-9/.080<1.4e-5 and 40*1.4e-5>3.0e-4)
x=85*ly*1.4e-5; ck('1d metres',x,'1.13e13','= # m {M}'); ck('1d AU',x/AU,'75',': # AU')

given('(2.9e6/700,(0,200,8)','14.0&nbsp;pc from the Earth','2.4{x10(-9)}&nbsp;{si("W m^-2")}','Its surface temperature is 5.0% lower')
T=W/700e-9; ck('2a',T/10,'414','= #0 K (accept 4000'); true('2a range',4000<=W/720e-9 and W/680e-9<=4300); true('2b class K',3500<W/720e-9 and W/680e-9<5000)
P=4*pi*(14.0*pc)**2*2.4e-9; ck('2c distance',14.0*pc,'4.31e17','= # m {M}. <i>P</i>'); ck('2c power',P,'5.6e27','= # W {M}. From')
r=lambda P,T:sqrt(P/(4*pi*sig*T**4)); ck('2c radius',r(P,T),'5.2e9','<i>r</i> = # m (accept'); true('2c range',4.8<=round(r(P,4300)/1e9,1)<round(r(P,4000)/1e9,1)<=5.6); true('2c same from the printed values',round(r(5.6e27,4140)/1e9,1)==5.2 and '× 4140<sup>4</sup>' in S)
ck('2d',.95**4*2.4e-9,'2.0e-9','= # {si("W m^-2")} (1.95'); ck('2d to 3 sf',.95**4*2.4e-9,'1.95e-9','(#) {M}')

given('apparent magnitude of 2.1 and is 88 light years','wavelength of 690&nbsp;nm','absolute magnitude of 4.8 and a surface temperature of 5800','f98_dot(X,Y,4200,-.06')
d=88/3.26; M=absm(2.1,d); T=W/690e-9; k=2.51**(4.8-M); ck('3b distance',d,'27.0','= # pc'); ck('3b M',M,'-0.06','= # (accept')
ck('3c',T/100,'42','= #00 K {M}. Y'); ck('3d power',k,'87','= # {M}. Power is'); ck('3d radius',sqrt(k)*(5800/T)**2,'18','{M} = # (accept')
true('3d range',17<=sqrt(k)*(5800/T)**2<=19 and 17<=sqrt(2.51**4.9)*(5800/4200)**2<=19)

given('diameter 1.50&nbsp;m','diameter of 0.45&nbsp;m','exposure of 60&nbsp;s','3.9{x10(-6)}&nbsp;rad at a wavelength of 600&nbsp;nm')
ck('4b',(.45/1.5)**2*100,'9.0','which is #%'); ck('4c factor',2.51**1.5,'3.98','= # {M}. Exposure'); ck('4c time',60*2.51**1.5/10,'24','3.98 = #0 s')
ck('4e',600e-9/1.5,'4.0e-7','1.50 = # rad'); ck('4e ratio',3.9e-6/4e-7,'10','about # times wider',.5)

given('f910_lc(5.2,1.3,6.2,.75,.35','7.5{x10(9)}&nbsp;m. The whole system','away from the Earth at 5.0{x10(4)}&nbsp;{FB_MS}','656.30&nbsp;nm. Calculate the longest')
ck('5a',6.5-1.3,'5.2','period is # days'); ck('5b',2.51**-(6.95-6.20),'0.50','</sup> = #. This')
T=5.2*86400; v=2*pi*7.5e9/T; lam=lambda u:656.3*(1+u/c)
ck('5c period',T,'4.49e5','= # s {M}. Orbital'); ck('5c speed',v,'1.05e5','= # {FB_MS} {M}. The wavelength'); ck('5c total',v+5e4,'1.55e5','= # {FB_MS} {M}. Δ'); ck('5c shift',lam(v+5e4)-656.3,'0.34','= # nm, so the wavelength is 656.64'); ck('5c wavelength',lam(v+5e4),'656.64','is # nm (accept 656.63')
true('5c range',all(656.63<=round(lam(2*pi*7.5e9/(d*86400)+5e4),2)<=656.65 for d in (5.1,5.3)) and round(656.3+round(656.3*1.55e5/c,2),2)==656.64)
ck('5d shift',lam(5e4)-656.3,'0.11','= # nm, so the wavelength is 656.41'); ck('5d',lam(5e4),'656.41','is # nm {M}.<br><b>e'); ck('5e',sqrt(.5),'0.7','radius about # times')
true('5 masses are those of stars',1<4*pi**2*(2*7.5e9)**3/(G*T*T)/1.99e30<20)

rows=re.findall(r"\['(\d)','([\d.]+)','([\d.]*)','([\d.]+)','(\d*)'\]",S); pts=[]
true('7 five rows',len(rows)==5)
for n,m,d,l,v in rows:
    D=dist(float(m),-19.3)/1e6; V=(float(l)-656.3)/656.3*3e5; pts.append((D,V))
    if d: true(f'7 row {n} consistent',abs(D-float(d))<.06 and abs(V-float(v))<=5 and f'({d},{v})' in S)
g=sum(a*b for a,b in pts)/sum(a*a for a,b in pts)
ck('7a distance',pts[4][0],'132','= # Mpc'); ck('7a log',(16.3+19.3)/5,'7.12','÷ 10) = # {M}'); ck('7a speed',pts[4][1]/10,'859','= #0 {FB_KM}'); true('7 plotted point','(131.8,8590)' in S)
ck('7b H',g,'65','{M} = # {FB_HU}',1); ck('7b printed gradient',9800/150,'65','{M} = # {FB_HU}'); true('7b range',63<=g<=67)
given('±0.1','9000&nbsp;{FB_KM}')
ck('7c factor',10**.02,'1.047','</sup> = # {M}. The percentage'); ck('7c percent',(10**.02-1)*100,'4.7','uncertainty is #% (accept 4.5'); true('7c range',round((1-10**-.02)*100,1)==4.5)
ck('7d distance',9000/65,'138','65 = # Mpc'); ck('7d pc',9000/65*1e6,'1.38e8','= # pc {M}'); ck('7d m',-19.3+5*log10(1.38e8/10),'16.4','= # (accept 16.3'); true('7d range',[round(-19.3+5*log10(9000/H*1e5),1) for H in (63,67)]==[16.5,16.3])

given("'cloud of dust','29'","'star','5000'",'1.0{x10(7)}','diameter 3.5&nbsp;m','8000 light years from the Earth and 0.30 light years')
ck('8a cloud',W/29,'1.0e-4','cloud # m'); ck('8a star',W/5000,'5.8e-7','star # m'); ck('8a gas',W/1e7,'2.9e-10','gas # m')
ck('8c angle',.30/8000,'3.75e-5','= # rad {M}'); ck('8c limit',W/29/3.5,'2.9e-5','= # rad {M}'); true('8c resolved',.30/8000>W/29/3.5); ck('8d',(5000/29)**2,'3.0e4','= # {M}')

given('radius 4.2{x10(17)}&nbsp;m at a speed of 2.5{x10(5)}','away from the Earth at 2.1{x10(5)}','656.30&nbsp;nm','diameter 6.5&nbsp;m is used at a wavelength of 2.0')
v=2.5e5; M=v*v*4.2e17/G; R=2*G*M/c**2
ck('9b away',2.1e5+v,'4.6e5','= # {FB_MS}. The other'); ck('9b towards',v-2.1e5,'4.0e4','= # {FB_MS} {M}. Δ'); ck('9b shift away',656.30*4.6e5/c,'1.01','= # nm, and'); ck('9b shift towards',656.30*4.0e4/c,'0.09','= # nm. The wavelengths'); ck('9b longer',656.30*(1+4.6e5/c),'657.31','are # nm and'); ck('9b shorter',656.30*(1-4.0e4/c),'656.21','and # nm {M}')
ck('9c',M,'3.9e38','= # kg'); ck('9d',R,'5.8e11','= # m {M}'); true('9d same from the rounded mass',round(2*G*3.9e38/c**2/1e11,1)==5.8)
ck('9e limit',2e-6/6.5,'3.1e-7','= # rad {M}. The disc'); ck('9e disc size',2*4.2e17,'8.4e17','= # m across'); ck('9e distance',8.4e17/3.1e-7,'2.7e24','= # m {M}. Dividing'); ck('9e Mpc',8.4e17/3.1e-7/Mpc,'88','gives # Mpc (accept 87 to 89)'); true('9e range',87<=round(2.7e24/Mpc)<=round(8.4e17/(2e-6/6.5)/Mpc)<=89)
true('9 Hubble distance',round(210/65)==3 and 210/65<87); true('9 not a disc of stars moving faster than light',v<c/100)

given('3400&nbsp;K and a power output of 7.5{x10(24)}','It is 12&nbsp;pc','f912_dips((1.2,4.0,6.8,9.6),.055,.015,.997,1','6.96{x10(8)}','4.0{x10(9)}&nbsp;m from star N','diameter 10&nbsp;m')
rs=r(7.5e24,3400); ck('11b',rs,'2.8e8','<i>r</i> = # m {M}'); ck('11c period',4.0-1.2,'2.8','period is # days'); ck('11c radius',rs*sqrt(.003),'1.5e7','= # m {M}'); ck('11d',(rs*sqrt(.003)/6.96e8)**2*100,'0.05','(about #%)')
a=4e9/(12*pc); ck('11e distance',12*pc,'3.70e17','= # m, so'); ck('11e angle',a,'1.1e-8','= # rad {M}'); ck('11e limit',1e-6/10,'1.0e-7','= # rad {M}'); ck('11e ratio',1e-7/a,'10','about # times too small',1)
true('11 transit lasts as long as the orbit allows',abs(2*(rs+rs*sqrt(.003))/(2*pi*4e9/(2.8*86400))/86400-.07)<.008); true('11 orbit gives a sensible stellar mass',.2<4*pi**2*(4e9)**3/(G*(2.8*86400)**2)/1.99e30<.6)

ck('12a H',500e3/Mpc,'1.62e-17','= # {si("s^-1")}'); ck('12a s',Mpc/500e3,'6.16e16','= # s, and'); ck('12a years',Mpc/500e3/yr,'1.96e9','gives # years'); ck('12c factor',10**(1.5/5),'2.0','</sup> = # {M}. The speeds'); ck('12c H',500/10**.3,'250','halved to # {FB_HU}',1); ck('12c age',2*Mpc/500e3/yr,'3.9e9','doubled to # years'); ck('12c today',Mpc/65e3/yr,'1.5e10','gives # years.)')

given('486.1&nbsp;nm. In the light from star V, its wavelength is 486.65','−3.40&nbsp;eV','−0.85&nbsp;eV','apparent magnitude of 14.9','about +1.4')
E=(3.40-.85)*e; ck('13a energy',E,'4.08e-19','= # J {M}'); ck('13a wavelength',h*c/E,'4.88e-7','= # m {M}',.006); v=.55/486.1*c; ck('13c',v,'3.4e5','= # {FB_MS} {M}, away')
ck('13d Hubble',v/1e3/65,'5.2','= # Mpc {M}. But'); ck('13d magnitudes',dist(14.9,1.4),'5.0e3','= # pc {M}'); ck('13d ratio',v/1e3/65*1e6/dist(14.9,1.4),'1000','about # times smaller',100)

given('apparent magnitude of 15.8','434.0&nbsp;nm has a wavelength of 538.2')
z=(538.2-434.0)/434.0; d=z*3e5/65; M=absm(15.8,d*1e6); ck('14a z',z,'0.240','434.0 = # {M}'); ck('14a v',z*3e5,'7.20e4','= # {FB_KM}'); ck('14a d',d/10,'111','= #0 Mpc'); ck('14b',M,'-24.4','{M} = # {M}'); true('14b same from the printed distance',round(absm(15.8,1.11e9),1)==-24.4==round(absm(15.8,1.1e9),1)); ck('14c',-19.3-M,'5.1','magnitude is # more negative'); ck('14c factor',2.51**5.1,'110','= # times greater (accept 100',1); true('14c range',100<=2.51**5.05<2.51**5.15<=120)

y=PAPERS.read_text(encoding='utf-8'); y=y[y.index('# Main list'):y.index('# Skills that Chapter 1 left')]
want=sorted(('S' if s else a)+' '+q for a,s,q in re.findall(r'^\| Paper 3B (?:June 20(\d\d)|(Specimen)) (\S+) \|',y,re.M))
got=[]
for g in re.findall(r"\[pp\('(3B: .*?)'\)",src('back.py')):
    for i in g[4:].split(', '):
        a,*q=i.split(' '); got+=[a+' '+x for x in q]
print('past paper rows wanted',len(want),'listed',len(got))
true('141 rows in papers.md',len(want)==141==len(set(want))); true('each past paper row listed exactly once',sorted(got)==want)
print('differences in this section:', bad); total += bad


# ===================== Review exercise 2
print('\n===== Review exercise 2')
_whole = (HERE / 'build.py').read_text(encoding='utf-8')
_review = _whole[_whole.index('# ================= review exercise'):_whole.index('# ================= end of review exercise')]
_cut = _review.index('B.append(\'<div class="blk brk rv"></div>\')')
def src(name):
    return _review[:_cut] if name.startswith('defs_') else _review[_cut:]
import ast, math, re
pi=math.pi; bad=0; QS={}; AS={}; NUM={}
def load(name,pick=None):
    s=src(name); i=s.find("cur='Review'")
    if i>=0: s=s[s.rfind('\n',0,i)+1:]
    calls=[n.value for n in ast.parse(s).body if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and getattr(n.value.func,'id','')=='q']
    QS.clear(); AS.clear(); NUM.clear()
    for k,j in enumerate(pick or range(1,len(calls)+1),1):
        c=calls[j-1]; QS[k]=ast.get_source_segment(s,c.args[0]); AS[k]=ast.get_source_segment(s,c.args[1]); NUM[k]=j
def defs(prefix):
    s=src('defs_R2.py'); out=[]
    for n in ast.parse(s).body:
        name=n.name if isinstance(n,ast.FunctionDef) else getattr(n.targets[0],'id','') if isinstance(n,ast.Assign) else ''
        if name.lower().startswith(prefix): out.append(ast.get_source_segment(s,n))
    return '\n'.join(out)
def ck(n,name,got,book,tol):
    global bad; ok=abs(got-book)<=tol*(1+1e-9); bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} Q{NUM[n]} {name}: {got:.6g} | book {book:g}')
def true(n,name,cond):
    global bad; bad+=not cond; print(f'{"ok  " if cond else "DIFF"} Q{NUM[n]} {name}')
def given(n,*strs):
    global bad
    for t in strs:
        ok=t in QS[n]; bad+=not ok
        if not ok: print(f'DIFF Q{NUM[n]}: the question does not contain {t!r}')
def printed(n,*strs):
    global bad
    for t in strs:
        ok=t in AS[n]; bad+=not ok
        if not ok: print(f'DIFF Q{NUM[n]}: the answer does not contain {t!r}')
def key(n,opts,right):
    global bad; hits=[k for k,v in opts.items() if v==right]
    m=re.match(r"\s*f?['\"]{1,3}\(Chapters? [^)]*\) <b>([A-D])</b>",AS[n]); book=m[1] if m else None
    ok=len(hits)==1 and hits[0]==book and len(set(map(str,opts.values())))==4; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} Q{NUM[n]} options {opts} | correct {hits} | book {book}')

exec(defs('fr2a'))
load('body_R2.py',[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 17, 22, 15])
s2=lambda v:float(f'{v:.2g}')
g=9.81; e=1.60e-19; c=3.00e8; h=6.63e-34; kB=1.38e-23; R=8.31; mn=1.675e-27; dT=273
given(1,'1.5 times the weight',"['41°','49°','60°','76°']")
def ratio1(th,m=.2,r=.7): return (m*g+m*2*g*r*(1-math.cos(th))/r)/(m*g)
lo,hi=0,pi/2
for k in range(60):
    mid=(lo+hi)/2
    if ratio1(mid)<1.5: lo=mid
    else: hi=mid
deg=lambda x:round(math.degrees(x))
o={'A':deg(math.acos(.75)),'B':deg(math.asin(.75)),'C':deg(math.acos(1-.50)),'D':deg(math.acos(1-1.5/2))}
key(1,o,deg(lo)); true(1,'options as printed',list(o.values())==[41,49,60,76])
ck(1,'v squared over gr at the limit',2*(1-math.cos(lo)),.50,.0005); ck(1,'1 - cos',1-math.cos(lo),.25,.0005); ck(1,'angle / degrees',math.degrees(lo),41,.5); ck(1,'tension over weight at 41.4 degrees',ratio1(math.radians(41.41)),1.5,.0005)
printed(1,'= 0.50<i>gr</i>','= 0.25','= 0.75','= 41°')
given(2,"['1.0','1.4','2.0','2.8']")
radius=lambda m,Qv,Qf:m*math.sqrt(2*Qv/m)/Qf
key(2,{'A':s2(radius(4,1,2)/radius(1,1,1)),'B':s2(radius(4,2,2)/radius(1,1,1)),'C':s2(4/2),'D':s2(radius(4,2,1)/radius(1,1,1))},s2(math.sqrt(4/2)))
true(2,'options as printed',[s2(radius(4,a,b)/radius(1,1,1)) for a,b in ((1,2),(2,2),(2,1))]==[1.0,1.4,2.8])
ck(2,'speed ratio',math.sqrt(2/4),.71,.005); printed(2,'= 0.71 of','4 × 0.71 ÷ 2 = 1.4')
given(3,"['1.4<i>t</i>','2.0<i>t</i>','2.8<i>t</i>','4.0<i>t</i>']",'halved','doubled')
def cross(V,d): return math.sqrt(2*d/(e*V/(9.11e-31*d)))
key(3,{'A':s2(2*math.sqrt(.5)),'B':s2(math.sqrt(1/.25)),'C':s2(math.sqrt(2/.25)),'D':s2(2*2)},s2(cross(50,.02)/cross(100,.01)))
true(3,'options as printed',[s2(2*math.sqrt(.5)),2.0,s2(math.sqrt(8)),4.0]==[1.4,2.0,2.8,4.0]); printed(3,'√8 = 2.8')
given(4,'470&nbsp;μF','2.2&nbsp;kΩ','5.5&nbsp;mA',"['4.7&nbsp;mJ','13&nbsp;mJ','22&nbsp;mJ','30&nbsp;mJ']")
V0=5.5e-3*2200; E0=.5*470e-6*V0**2*1e3; RC=2200*470e-6; n=200000
heat=sum((5.5e-3*math.exp(-(i+.5)/n))**2*2200*RC/n for i in range(n))*1e3
o={'A':s2(E0*math.exp(-2)),'B':s2(E0*math.exp(-1)),'C':s2(E0*(1-math.exp(-1))),'D':s2(E0*(1-math.exp(-2)))}
key(4,o,s2(heat)); true(4,'options as printed',list(o.values())==[4.7,13,22,30])
ck(4,'pd / V',V0,12.1,.05); ck(4,'stored / mJ',E0,34.4,.05); ck(4,'left / mJ',E0*math.exp(-2),4.7,.05); ck(4,'e^-2',math.exp(-2),.1353,.00005); ck(4,'left, from the printed values / mJ',.1353*34.4,4.7,.05)
printed(4,'12.1&nbsp;V','34.4&nbsp;mJ','4.7&nbsp;mJ','= 0.1353 of','34.4 − 4.7 = 30&nbsp;mJ')
given(5,'period 3<i>T</i>',"['0.73<i>R</i>','2<i>R</i>','3<i>R</i>','8<i>R</i>']")
hp=lambda ratio,law:round(ratio**(2/law)-1,2)
key(5,{'A':round(math.sqrt(3)-1,2),'B':hp(3,2),'C':hp(3,2)+1,'D':hp(3,1)},round(math.sqrt(1/(1/3)**2)-1,2))
true(5,'options as printed',[round(math.sqrt(3)-1,2),hp(3,2),hp(3,2)+1,hp(3,1)]==[.73,2,3,8]); ck(5,'A from the centre',math.sqrt(3),1.73,.005)
printed(5,'1/9','3<i>R</i> from the centre','1.73<i>R</i> from the centre','9<i>R</i> from the centre')
given(6,'nuc(137,55,"Cs")','above the stability band',"['<b>A</b>','β<sup>−</sup>','d → u','W<sup>−</sup>'],['<b>B</b>','β<sup>−</sup>','d → u','W<sup>+</sup>'],['<b>C</b>','β<sup>−</sup>','u → d','W<sup>−</sup>'],['<b>D</b>','β<sup>+</sup>','u → d','W<sup>+</sup>']")
Qq={'u':2,'d':-1}; dq=Qq['u']-Qq['d']
key(6,{'A':('b-','d>u','W-'),'B':('b-','d>u','W+'),'C':('b-','u>d','W-'),'D':('b+','u>d','W+')},('b-','d>u','W-' if dq==3 else 'W+'))
true(6,'neutron-rich: more neutrons per proton than stable barium-137 (Z = 56)',(137-55)/55>(137-56)/56)
given(7,'90&nbsp;°C','450&nbsp;°C',"['0.45<i>λ</i>','0.50<i>λ</i>','0.71<i>λ</i>','1.4<i>λ</i>']")
lam7=lambda T:h/math.sqrt(2*mn*1.5*kB*T)
o={'A':s2(math.sqrt(90/450)),'B':s2((90+dT)/(450+dT)),'C':s2(math.sqrt((90+dT)/(450+dT))),'D':s2(math.sqrt((450+dT)/(90+dT)))}
key(7,o,s2(lam7(450+dT)/lam7(90+dT))); true(7,'options as printed',list(o.values())==[.45,.50,.71,1.4])
ck(7,'ratio from the printed temperatures',math.sqrt(363/723),.71,.005); ck(7,'ratio',lam7(723)/lam7(363),.71,.005)
printed(7,'90 + 273 = 363&nbsp;K','450 + 273 = 723&nbsp;K','√(363 ÷ 723) = 0.71')
given(8,'diameter 50&nbsp;m','12&nbsp;GHz','3.8{x10(8)}&nbsp;m',"['3.3&nbsp;km','190&nbsp;km','380&nbsp;km','11&nbsp;000&nbsp;km']")
lam=c/12e9; th=lam/50; d=3.8e8
o={'A':s2(d*math.radians(th)/1e3),'B':s2(d*th/1e3),'C':s2(d*lam/25/1e3),'D':s2(d*math.degrees(th)/1e3)}
key(8,o,s2(3.8e8*3.00e8/(12e9*50)/1e3)); true(8,'options as printed',list(o.values())==[3.3,190,380,11000])
ck(8,'wavelength / m',lam,.025,.0005); ck(8,'angle / rad',th,5.0e-4,.05e-4); ck(8,'separation / m',d*th,1.9e5,.05e5); ck(8,'separation from the printed values / m',3.8e8*5.0e-4,1.9e5,1)
printed(8,'= 0.025&nbsp;m','0.025 ÷ 50 = 5.0{x10(-4)}&nbsp;rad','× 5.0{x10(-4)} = 1.9{x10(5)}&nbsp;m')
given(9,'230&nbsp;Mpc','300 lines per millimetre','656.3&nbsp;nm',"['10.8°','11.4°','11.9°','23.9°']")
vg=65*230*1e3; z=vg/c; dgr=1e-3/300; ang=lambda lam:math.degrees(math.asin(lam/dgr)); s3=lambda v:float(f'{v:.3g}')
o={'A':s3(ang(656.3e-9*(1-z))),'B':s3(ang(656.3e-9)),'C':s3(ang(656.3e-9*(1+z))),'D':s3(2*ang(656.3e-9*(1+z)))}
key(9,o,s3(ang(656.3e-9*(1+z)))); true(9,'options as printed',list(o.values())==[10.8,11.4,11.9,23.9])
ck(9,'speed / km s-1',vg/1e3,1.495e4,.5); ck(9,'fractional change',z,.0498,.00005); ck(9,'wavelength / nm',656.3*(1+z),689.0,.05); ck(9,'wavelength from the printed factor / nm',656.3*1.0498,689.0,.05); ck(9,'spacing / m',dgr,3.333e-6,.0005e-6); ck(9,'sine',656.3e-9*(1+z)/dgr,.2067,.00005); ck(9,'sine from the printed values',689.0e-9/3.333e-6,.2067,.00005)
ck(9,'angle / degrees',ang(656.3e-9*(1+z)),11.93,.005); ck(9,'D from the printed angle',2*11.93,23.9,.05); printed(9,'(11.93°)','2 × 11.93° = 23.9°','= 1.495{x10(4)}&nbsp;','= 0.0498','= 689.0&nbsp;nm','= 3.333{x10(-6)}&nbsp;m','= 0.2067','= 11.9°')
given(10,'48&nbsp;Ω','340&nbsp;V','1.5&nbsp;kg','18&nbsp;°C to 78&nbsp;°C','4200&nbsp;',"['160&nbsp;s','310&nbsp;s','630&nbsp;s','1700&nbsp;s']")
Q=1.5*4200*(78-18); Pm=(340/math.sqrt(2))**2/48
o={'A':s2(Q/(340**2/48)),'B':s2(Q/Pm),'C':s2(Q/((340/2)**2/48)),'D':s2(1.5*4200*(60+273)/Pm)}
key(10,o,s2(Q/(.5*340**2/48))); true(10,'options as printed',list(o.values())==[160,310,630,1700])
ck(10,'rms pd / V',340/math.sqrt(2),240.4,.05); ck(10,'power from the printed pd / W',240.4**2/48,1204,.5); ck(10,'time from the printed values / s',3.78e5/1204,314,.5); ck(10,'power / W',Pm,1204,.5); ck(10,'energy / J',Q,3.78e5,500)
printed(10,'= 240.4&nbsp;V','240.4<sup>2</sup> ÷ 48 = 1204&nbsp;W','= 3.78{x10(5)}&nbsp;J','÷ 1204 = 314&nbsp;s, which is 310&nbsp;s')
given(11,'1.40&nbsp;kg','38.0&nbsp;','18.5&nbsp;m','17.9&nbsp;m','0.40&nbsp;mm','2.1{x10(11)}&nbsp;Pa','1.5&nbsp;m above','about 110&nbsp;N')
T=1.40*38.0**2/18.5; A=math.pi*(.40e-3)**2/4; S=T/2/A; x=S/2.1e11*17.9
ck(11,'b tension / N',T,109,.5); ck(11,'b tension / N (5 figures)',T,109.28,.005); true(11,'b rounds to 110',s2(T)==110)
ck(11,'c one line / N',T/2,54.64,.005); ck(11,'c stress from the printed tension / 1e8 Pa',54.64/(pi*(.20e-3)**2)/1e8,4.35,.005); ck(11,'c stress / 1e8 Pa',S/1e8,4.35,.005); ck(11,'c extension / m',x,.037,.0005)
true(11,'c 37 mm from a tension of 110 N',s2(55/A/2.1e11*17.9)==.037)
true(11,'c stress well below the breaking stress of a steel wire (above 1e9 Pa)',S<1e9)
t=math.sqrt(2*1.5/g); s=38.0*t; D=math.hypot(18.5,s)
ck(11,'d time / s',t,.553,.0005); ck(11,'d along tangent / m',s,21.0,.05); ck(11,'d distance / m',D,28.0,.05); ck(11,'d distance from the printed values / m',math.hypot(18.5,21.0),28.0,.05); true(11,'d 28 m',s2(D)==28 and s2(math.hypot(18.5,38*.55))==28)
printed(11,'= 109&nbsp;N (109.28)','109.28 ÷ 2 = 54.64&nbsp;N {M}; stress = 54.64 ÷','= 4.35{x10(8)}&nbsp;Pa','= 0.037&nbsp;m (37&nbsp;mm)','0.553&nbsp;s','= 21.0&nbsp;m','= 28&nbsp;m (28.0)')
given(12,'1.2&nbsp;mm','1.0{x10(-9)}&nbsp;{si("m^2")}','2330&nbsp;','49&nbsp;{si("N m^-1")}','about 21&nbsp;kHz','2.0&nbsp;μm','1.0120 times','about 1.2{x10(-8)}&nbsp;m','8000 times','0.80&nbsp;mA','falls by 0.30%','into the page','sinusoidal')
l=1.2e-3; k=49; mb=2330*1.0e-9*l; f=math.sqrt(k/mb)/2/pi
force_y=lambda ix,bz:-ix*bz
true(12,'a current to the right and field into the page: force up the page, away from the plate below',force_y(1,-1)>0 and force_y(-1,-1)<0)
ck(12,'b mass / 1e-9 kg',mb/1e-9,2.80,.005); ck(12,'b f / 1e4 Hz',f/1e4,2.11,.005); ck(12,'b f from the printed mass / 1e4 Hz',math.sqrt(49/2.80e-9)/2/pi/1e4,2.11,.005); true(12,'b rounds to 21 kHz',s2(f)==21000)
lo,hi=0,1e-6
for _ in range(80):
    A=(lo+hi)/2; lo,hi=(A,hi) if (2.0e-6+A)/(2.0e-6-A)<1.0120 else (lo,A)
ck(12,'c amplitude / 1e-8 m',A/1e-8,1.19,.005); ck(12,'c printed working / 1e-8 m',2.0e-6*.0120/2.0120/1e-8,1.19,.005); ck(12,'c accepted route / 1e-8 m',.0120*2.0e-6/2/1e-8,1.20,.0005); true(12,'c rounds to 1.2e-8',s2(A)==1.2e-8)
F0=k*A/8000; I0=.80e-3*math.sqrt(2); Bf=F0/(I0*l)
ck(12,'d constant-force displacement / 1e-12 m',A/8000/1e-12,1.49,.005); ck(12,'d the same from the printed amplitude / 1e-12 m',1.19e-8/8000/1e-12,1.49,.005); ck(12,'d force / 1e-11 N',F0/1e-11,7.3,.05); ck(12,'d force from the printed displacement / 1e-11 N',49*1.49e-12/1e-11,7.3,.05); ck(12,'d peak current / mA',I0/1e-3,1.13,.005)
ck(12,'d flux density / 1e-5 T',Bf/1e-5,5.4,.05); ck(12,'d flux density from the printed values / 1e-5 T',7.3e-11/(1.13e-3*1.2e-3)/1e-5,5.4,.05)
for a in (1.19e-8,1.2e-8,1.20e-8,A):
    for i in (1.1e-3,1.13e-3,I0): true(12,f'd accept 5.3 to 5.6 holds {49*a/8000/(i*l)/1e-5:.2f}',5.3<=round(49*a/8000/(i*l)/1e-5,1)<=5.6)
true(12,'d the rms current gives a value outside the accepted range',F0/(.80e-3*l)>5.65e-5)
fw=math.sqrt(k*(1-.0030)/mb)/2/pi
ck(12,'e root of 0.9970',math.sqrt(.9970),.9985,.00005); ck(12,'e fall / %',100*(1-fw/f),.15,.005); ck(12,'e fall / Hz',f-fw,32,.5); ck(12,'e fall from the printed values / Hz',.0015*21.1e3,32,.5); ck(12,'e fall from 21 kHz / Hz',.0015*21e3,31.5,.05)
resp=lambda r:1/math.sqrt((1-r*r)**2+(r/8000)**2)
ck(12,'e a driven mass on a spring this lightly damped has 8000 times the displacement at resonance',resp(1),8000,.5); true(12,f'e amplitude after warming is {resp(f/fw)/resp(1):.3f} of the amplitude at resonance',resp(f/fw)/resp(1)<.1)
true(12,'the bar stays rigid: its own lowest bending frequency (ends supported, 40 um wide) is above 3 times f',pi/2/l**2*40e-6/math.sqrt(12)*math.sqrt(1.6e11/2330)>3*f)
printed(12,'(Chapters 4, 6 and 7)','towards the top of the page, away from the fixed plate','= 2.80{x10(-9)}&nbsp;kg','√(49 ÷ 2.80{x10(-9)}) = 2.11{x10(4)}&nbsp;Hz (21.1&nbsp;kHz)','2.0{x10(-6)} × 0.0120 ÷ 2.0120 = 1.19{x10(-8)}&nbsp;m','accept 1.20{x10(-8)}&nbsp;m','1.19{x10(-8)} ÷ 8000 = 1.49{x10(-12)}&nbsp;m','49 × 1.49{x10(-12)} = 7.3{x10(-11)}&nbsp;N','0.80 × √2 = 1.13&nbsp;mA','7.3{x10(-11)} ÷ (1.13{x10(-3)} × 1.2{x10(-3)}) = 5.4{x10(-5)}&nbsp;T','accept 5.3{x10(-5)} to 5.6{x10(-5)}&nbsp;T','√0.9970 = 0.9985','0.15% of 21.1&nbsp;kHz, which is 32&nbsp;Hz','accept 30 to 32&nbsp;Hz')
given(13,'2400&nbsp;kg','85%','obeys Hooke’s law')
ts=[i/1000 for i in range(4001)]; vm=max(map(FR2A_V,ts)); up0=[i/1000 for i in range(3999) if FR2A_V(ts[i])<=1e-12<FR2A_V(ts[i+1])]
Tp=(up0[-1]-up0[0])/(len(up0)-1); w=2*pi/Tp; Am=vm/w
ck(13,'a maximum speed from the curve',vm,.36,.005); ck(13,'a period from the curve',Tp,1.6,.05); ck(13,'a omega',w,3.927,.0005); ck(13,'a amplitude from the printed omega / m',.36/3.927,.0917,.00005); ck(13,'b from the printed values',3.927**2*.0917,1.4,.05); true(13,'c accepted k covers a period read as 1.575 s to 1.625 s',3.55e4<4*pi**2*2400/1.625**2 and 4*pi**2*2400/1.575**2<3.85e4); ck(13,'a amplitude / m',Am,.092,.0005); ck(13,'b amplitude used',Am,.0917,.00005)
lo,hi=.35*1.58/2/pi,.37*1.62/2/pi; true(13,f'a accept 0.088 to 0.095 against readings {lo:.4f} to {hi:.4f}',s2(lo)==.088 and s2(hi)==.095)
ck(13,'b acceleration',w*w*Am,1.4,.05); lo,hi=.35*2*pi/1.62,.37*2*pi/1.58; true(13,f'b accept 1.3 to 1.5 holds {lo:.2f} to {hi:.2f}',1.3<=lo and hi<=1.5)
slope=lambda t:(FR2A_V(t+1e-5)-FR2A_V(t-1e-5))/2e-5
for t in (.8,2.4,4.0): true(13,f'b steepest downwards at {t}',abs(slope(t)+w*vm)<1e-4)
E=.5*2400*vm**2; Et=E-.5*2400*(.85*vm)**2
kk=4*pi*pi*2400/1.6**2; ck(13,'c spring constant',kk,3.70e4,50); ck(13,'c change in length / m',2400*9.81/kk,.64,.005); ck(13,'c change in length from the printed k',2400*9.81/3.70e4,.64,.005)
lo,hi=[2400*9.81/(4*pi*pi*2400/t**2) for t in (1.58,1.62)]; true(13,f'c accept 0.62 to 0.65 holds {lo:.3f} to {hi:.3f}',.62<=lo and hi<=.655)
ck(13,'d first energy / J',E,156,.5); ck(13,'d transferred / J',Et,43,.5); ck(13,'d fraction',.85**2,.7225,.00005); ck(13,'d from the printed values',(1-.7225)*156,43,.5)
lo,hi=[(1-.7225)*.5*2400*u*u for u in (.35,.37)]; true(13,f'd accept 40 to 46 holds {lo:.1f} to {hi:.1f}',40<=lo and hi<=46); printed(13,'0.85<sup>2</sup> = 0.7225','(1 − 0.7225) × 156 = 43&nbsp;J','accept 40 to 46&nbsp;J')
printed(13,'= 3.927&nbsp;','0.36 ÷ 3.927 = 0.092&nbsp;m (0.0917)','3.927<sup>2</sup> × 0.0917','accept 0.088 to 0.095&nbsp;m','= 1.4&nbsp;','accept 1.3 to 1.5','0.8&nbsp;s (or 2.4&nbsp;s or 4.0&nbsp;s)','= 3.7{x10(4)}&nbsp;','(3.70{x10(4)}; accept 3.6{x10(4)} to 3.8{x10(4)})','= 0.64&nbsp;m {M}','accept 0.62 to 0.65&nbsp;m','<b>d</b> Energy of the oscillation','= 156&nbsp;J','= 0.7225 of')
given(14,'1900&nbsp;kg','1.01{x10(5)}&nbsp;Pa','12&nbsp;°C','0.029&nbsp;','0.0040&nbsp;','about 1.24&nbsp;')
To=12+dT; nv=1.01e5/R/To; ro=nv*.029; rh=nv*.0040; Vh=1900/(ro-rh)
ck(14,'a mol in 1 m3',nv,42.65,.005); ck(14,'a density from the printed moles',42.65*.029,1.237,.0005); ck(14,'a density',ro,1.237,.0005)
ck(14,'b helium density',rh,.171,.0005); ck(14,'b helium density from the printed moles',42.65*.0040,.171,.0005); ck(14,'b difference',ro-rh,1.066,.0005); ck(14,'b difference from the printed values',1.237-.171,1.066,1e-9)
ck(14,'b volume / m3',Vh,1.78e3,5); ck(14,'b volume from the printed values',1900/1.066,1.78e3,5); ck(14,'b without the helium',1900/1.237,1540,5)
true(14,'b the weights balance at this volume',abs(1900+rh*Vh-ro*Vh)<1e-6)
for w in (1900/(1.24-.17),1900/(1.24-.171),1900/(1.237-.17),Vh): true(14,f'b {w:.0f} is inside the accepted 1770 to 1790',1770<=w<=1790)
true(14,'c equal numbers in equal volumes, so the densities are in the ratio of the molar masses',abs(rh/ro-.0040/.029)<1e-12)
printed(14,'= 42.65&nbsp;mol','42.65 × 0.029 = 1.237&nbsp;','42.65 × 0.0040 = 0.171&nbsp;','1900 ÷ (1.237 − 0.171) = 1900 ÷ 1.066 = 1.78{x10(3)}','accept 1.77{x10(3)} to 1.79{x10(3)}','1900 ÷ 1.237 = 1540&nbsp;')

load('body_R2.py',[21, 25, 12, 19, 26, 29])
G,ME,RE,g,e=6.67e-11,5.97e24,6.37e6,9.81,1.60e-19

given(1,'4.2{x10(5)}&nbsp;kg','410&nbsp;km above','30 days','falls by 2.0&nbsp;km','1600&nbsp;{si("m^2")}','about 7.7&nbsp;{si("km s^-1")}','thrust of 890&nbsp;N','speed of 3.0&nbsp;{si("km s^-1")} relative',"−{fr('<i>GMm</i>','2<i>r</i>')}")
m,r1=4.2e5,RE+410e3; r2=r1-2.0e3
v=math.sqrt(G*ME/r1); ck(1,'a r / m',r1,6.78e6,1); ck(1,'a speed',v,7.66e3,5); printed(1,'<i>v</i> = √(6.67{x10(-11)} × 5.97{x10(24)} ÷ 6.78{x10(6)}) = 7.66{x10(3)}')
true(1,'a rounds to the quoted 7.7 km/s',round(v/1e3,1)==7.7)
kin=lambda r:.5*m*(G*ME/r); pot=lambda r:-G*ME*m/r; tot=lambda r:kin(r)+pot(r)
true(1,'the total energy given in the stem is right',abs(tot(r1)/(-G*ME*m/(2*r1))-1)<1e-12)
ck(1,'b total energy before / J',tot(r1),-1.233360e13,5e6); ck(1,'b total energy after / J',tot(r2),-1.233724e13,5e6); printed(1,'−1.233360{x10(13)}&nbsp;J and −1.233724{x10(13)}&nbsp;J')
ck(1,'b difference of the two printed energies / J',1.233724e13-1.233360e13,3.64e9,5e6)
ck(1,'b lower radius / m',r2,6.778e6,1); printed(1,"'6.778'+x10(6)","'6.780'+x10(6)")
lost=tot(r1)-tot(r2); T=30*24*3600; d=v*T; F=lost/d
ck(1,'b energy lost / J',lost,3.64e9,5e6); printed(1,'= 3.64{x10(9)}&nbsp;J')
ck(1,'b distance / m',d,1.99e10,5e7); ck(1,'b distance from the printed speed / m',7.66e3*T,1.99e10,5e7); printed(1,'= 1.99{x10(10)}&nbsp;m')
ck(1,'b drag / N',F,.18,.005); ck(1,'b drag to 3 figures',F,.183,.0005); ck(1,'b drag from the printed values / N',3.64e9/1.99e10,.183,.0005); printed(1,'= 0.183&nbsp;N, which is 0.18&nbsp;N to 2 significant figures {M}','0.183 ÷ (1600')
true(1,'b speed almost constant, so distance = vt',math.sqrt(G*ME/r2)/v-1<2e-4)
rho=F/(1600*v**2); ck(1,'c density',rho,1.9e-12,.5e-13); printed(1,'= 1.9{x10(-12)}','accept 1.9 to 2.0{x10(-12)}&nbsp;{si("kg m^-3")}')
true(1,'c early rounding stays in 1.9 to 2.0',all(1.85e-12<=a/(1600*b**2)<2.05e-12 for a in(.18,.183,.1832) for b in(7.66e3,7.7e3,v)))
ck(1,'d work done each second / J',890*v,6.82e6,5e3); ck(1,'d time / s',lost/(890*v),534,.5); ck(1,'d time from the printed values / s',3.64e9/6.82e6,534,.5); ck(1,'d time in minutes',lost/(890*v)/60,9,.5)
printed(1,'890 × 7.66{x10(3)} = 6.82{x10(6)}&nbsp;J','÷ (6.82{x10(6)}) = 534&nbsp;s, about 9 minutes','accept 520 to 540&nbsp;s','890<i>t</i> = 0.183 × 30 × 24 × 3600')
true(1,'d early rounding and the drag route stay in 520 to 540',all(520<=x<=540 for x in [E/(890*u) for E in(3.6e9,3.64e9) for u in(7.66e3,7.7e3)]+[f*T/890 for f in(.18,.183)]))
a=(r1+r2)/2; vis=lambda r:math.sqrt(G*ME*(2/r-1/a)); burn=m*((vis(r2)-math.sqrt(G*ME/r2))+(math.sqrt(G*ME/r1)-vis(r1)))/890
ck(1,'d time from two short burns on a transfer orbit / s',burn,534,1); true(1,'d drag is negligible compared with 890 N',F/890<1e-3)
rate=890/3.0e3; gas=rate*lost/(890*v); ck(1,'e rate / kg per s',rate,.2967,5e-5); ck(1,'e mass / kg',gas,158,.5); ck(1,'e mass to 2 figures',gas,160,5); ck(1,'e mass from the printed values / kg',.2967*534,158,.5)
printed(1,'= 0.2967&nbsp;','0.2967 × 534 = 160&nbsp;kg (158)','accept 150 to 160&nbsp;kg'); true(1,'e early rounding stays in 150 to 160',all(145<=q*t<165 for q in(.30,.297,rate) for t in(520,530,534,540))); true(1,'e mass of the station almost constant',gas/m<1e-3)

given(2,'difference of 45.0&nbsp;kV','ion = 1.993{x10(-26)}&nbsp;kg','ion = 2.325{x10(-26)}&nbsp;kg','carbon-14 = 5730&nbsp;years','0.600&nbsp;m from the slit','In 60&nbsp;s','2.4&nbsp;μA and 630 carbon-14 ions','1.2{x10(-12)} carbon-14 atoms for each','mass of 1.0&nbsp;mg','charge of +<i>e</i>')
V,m12,m14,Dm=45.0e3,1.993e-26,2.325e-26,.600
u12=1.661e-27*12; ck(2,'mass of carbon-12 from u / kg',u12,m12,1e-29); ck(2,'mass of carbon-14 (14.003 u) / kg',14.003*1.661e-27,m14,2e-29)
v=math.sqrt(2*e*V/m12); B=m12*v/(e*Dm/2); ck(2,'a speed',v,8.50e5,500); ck(2,'a B / T',B,.353,.0005); ck(2,'a B from the printed speed / T',1.993e-26*8.50e5/(1.6e-19*.300),.353,.0005); ck(2,'a B if 0.600 m is the radius / T',B/2,.176,.0005)
printed(2,'= 8.50{x10(5)}','= 0.353&nbsp;T','gives 0.176&nbsp;T')
dia=lambda mm,b:2*math.sqrt(2*mm*V/e)/b
gap=dia(m14,B)-dia(m12,B); ck(2,'b carbon-14 diameter / m',dia(m14,B),.648,.0005); ck(2,'b distance / m',gap,.048,.0005); printed(2,'= 0.648&nbsp;m','0.648 − 0.600 = 0.048&nbsp;m')
true(2,'b using the rounded B gives the same',round(dia(m14,.353)-.600,3)==.048 and round(dia(m14,.35)-dia(m12,.35),3)==.048); ck(2,'b carbon-14 diameter with 0.35 T / m',dia(m14,.35),.653,.0005); ck(2,'b distance with 0.35 T / m',.653-.600,.053,1e-9); printed(2,'use 0.353&nbsp;T','the diameter is 0.653&nbsp;m, which gives 0.053&nbsp;m')
ck(2,'b distance if r were proportional to m / m',Dm*(m14/m12-1),.100,.0005); printed(2,'would give 0.100&nbsp;m')
n12=2.4e-6*60/e; now=630/n12; ck(2,'c carbon-12 ions',n12,9.0e14,5e12); ck(2,'c ratio now',now,7.0e-13,5e-15); L=math.log(1.2e-12/now); ck(2,'c ln',L,.539,.0005)
age=L*5730/math.log(2); ck(2,'c age / years',age,4460,5); ck(2,'c age to 2 figures',age,4.5e3,50); ck(2,'c age from the printed ln / years',.539*5730/math.log(2),4460,5)
printed(2,'= 9.0{x10(14)}','= 7.0{x10(-13)} {M}','= 0.539 =','= 4.5{x10(3)}&nbsp;years (4460) {M} (accept 4400 to 4500&nbsp;years)')
true(2,'c early rounding stays in 4400 to 4500',all(4400<=round(x,-2)<=4500 for x in(.54*5730/math.log(2),.539/1.21e-4,.539/1.2e-4,.54/1.2e-4)))
N12=1.0e-6/m12; N14=N12*now; lam=math.log(2)/(5730*365*24*3600); A=lam*N14
ck(2,'d carbon-12 atoms',N12,5.02e19,5e16); ck(2,'d carbon-12 atoms from the molar mass',1.0e-3/12*6.02e23,5.02e19,1e17); ck(2,'d carbon-14 atoms',N14,3.51e7,5e4); ck(2,'d carbon-14 atoms from the printed values',5.02e19*7.0e-13,3.51e7,5e4)
ck(2,'d decay constant',lam,3.84e-12,5e-15); ck(2,'d activity / Bq',A,1.35e-4,5e-7); ck(2,'d activity from the printed values / Bq',3.84e-12*3.51e7,1.35e-4,5e-7)
printed(2,'= 5.02{x10(19)},','= 3.51{x10(7)}','= 3.84{x10(-12)}','= 1.35{x10(-4)}&nbsp;Bq {M} (accept 1.3 to 1.4{x10(-4)}&nbsp;Bq)')
true(2,'d early rounding stays in 1.3e-4 to 1.4e-4',all(1.25e-4<=p*q<1.45e-4 for p in(3.8e-12,3.84e-12,lam) for q in(3.5e7,3.51e7,N14)))
ck(2,'e decays in a day',A*86400,11.7,.1); ck(2,'e decays in a day from the printed activity',1.35e-4*86400,11.7,.05); ck(2,'e days for 630 decays',630/A/86400,54,.5); ck(2,'e days from the printed value',630/11.7,54,.5); ck(2,'e decays in 60 s',1.35e-4*60,.008,.0005); printed(2,'× 24 × 3600 = 11.7 decays','630 ÷ 11.7 = 54 days','× 60 = 0.008 decays')
true(2,'speeds far below c',v<.01*3e8)

given(3,'1.2&nbsp;F','15&nbsp;V','5.0&nbsp;mΩ','to fall to 5.0&nbsp;V','4.0&nbsp;mm','0.20&nbsp;mm thick','25% of the energy','at 20&nbsp;°C','8900&nbsp;','1455&nbsp;°C','440&nbsp;','2.98{x10(5)}')
Cp,V0,R=1.2,15,5.0e-3
ck(3,'a RC / s',R*Cp,6.0e-3,5e-5); ck(3,'a current / A',V0/R,3.0e3,50); printed(3,'= 6.0{x10(-3)}&nbsp;s','= 3.0{x10(3)}&nbsp;A')
t=-R*Cp*math.log(5.0/V0); ck(3,'b time / s',t,6.6e-3,5e-5); printed(3,'= 6.6{x10(-3)}&nbsp;s')
E=.5*Cp*V0**2; ck(3,'c stored / J',E,135,.5); ck(3,'c to nickel / J',.25*E,34,.5); printed(3,'= 135&nbsp;J','= 34&nbsp;J')
mn=8900*pi*(4.0e-3/2)**2*2*.20e-3; ck(3,'c mass / kg',mn,4.5e-5,5e-7); ck(3,'c mass to 3 figures',mn,4.47e-5,5e-8); printed(3,'= 4.5{x10(-5)}&nbsp;kg','4.47{x10(-5)} ×')
need=mn*440*(1455-20)+mn*2.98e5; ck(3,'c needed / J',need,42,.5); printed(3,'= 42&nbsp;J'); true(3,'c not enough',.25*E<need and 34<42)
ck(3,'c without latent heat / J',mn*440*1435,28,.5); printed(3,'only 28&nbsp;J'); true(3,'c without latent heat the conclusion reverses',mn*440*1435<.25*E)

given(4,'0.30&nbsp;T','0.12&nbsp;m long','2.4&nbsp;mΩ','0.50&nbsp;kg','1.5&nbsp;{si("m s^-1")}','1.28&nbsp;','0.012&nbsp;kg','900&nbsp;','about 0.05&nbsp;V')
B,l,R,m,u=.30,.12,2.4e-3,.50,1.5
em=B*l*u; ck(4,'a area per second',l*u,.18,1e-9); ck(4,'a emf / V',em,.054,1e-9); printed(4,'= 0.18&nbsp;','= 0.054&nbsp;V'); true(4,'a rounds to 0.05',round(em,2)==.05)
cross=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
true(4,'b current up the page in a field into the page gives a force to the left',cross((0,1,0),(0,0,-1))==(-1,0,0)); printed(4,'gives a current up the page')
I=em/R; F=B*I*l; ck(4,'c current / A',I,22.5,.05); ck(4,'c force / N',F,.81,.005); ck(4,'c deceleration',F/m,1.6,.05); printed(4,'= 22.5&nbsp;A','= 0.81&nbsp;N','= 1.6&nbsp;')
ck(4,'c with 0.05 V',B*l*.05/R/m,1.5,.05); printed(4,'(Accept 1.5&nbsp;','<i>Blv</i> = 0.30 × 0.12 × 1.5 = 0.054&nbsp;V','anticlockwise in the diagram')
x,s,dt=0,u,1e-5
while x<.20: s-=B*B*l*l*s/(R*m)*dt; x+=s*dt
ck(4,'speed when a loop 0.20 m long is inside',s,1.28,.005)
dk=.5*m*(u**2-1.28**2); ck(4,'e energy / J',dk,.153,.0005); ck(4,'e temperature rise / K',dk/(.012*900),.014,.0005); printed(4,'= 0.153&nbsp;J','= 0.014&nbsp;K')
ck(4,'mass of a loop 0.20 m by 0.12 m of this resistance (density 2700, resistivity 2.65e-8)',2700*2.65e-8*.64**2/R,.012,.0005)

given(5,'speed of 45&nbsp;','is 48&nbsp;kN','efficiency of 85%','25.00&nbsp;kV rms','1.0{x10(-4)}&nbsp;{si("m^2")}','1.7{x10(-8)}','25.52&nbsp;kV rms','from 25&nbsp;kV to 1.5&nbsp;kV','about 100&nbsp;A')
use=48e3*45; Pin=use/.85; I=Pin/25.00e3; ck(5,'a useful power / W',use,2.16e6,5e3); ck(5,'a input / W',Pin,2.54e6,5e3); ck(5,'a current / A',I,102,.5); ck(5,'a current from the printed power / A',2.54e6/25e3,102,.5)
printed(5,'= 2.16{x10(6)}&nbsp;W','= 2.54{x10(6)}&nbsp;W','= 102&nbsp;A {M}'); true(5,'a rounds to 100 A',round(I,-1)==100)
drop=25.52e3-25.00e3; R=drop/I; Lw=R*1.0e-4/1.7e-8; ck(5,'b pd along the wire / kV',drop/1e3,.52,1e-9); ck(5,'b R from the printed current / ohm',520/102,5.10,.005); ck(5,'b R unrounded / ohm',R,5.1,.05); ck(5,'b distance / m',Lw,3.0e4,500); ck(5,'b distance from the printed values / m',5.10*1.0e-4/1.7e-8,3.0e4,500)
ck(5,'b distance with 100 A / km',520/100*1.0e-4/1.7e-8/1e3,31,.5); printed(5,'= 0.52&nbsp;kV','520 ÷ 102 = 5.10&nbsp;Ω','= 3.0{x10(4)}&nbsp;m, which is 30&nbsp;km {M} (accept 31&nbsp;km')
Is=Pin/1.5e3; ck(5,'c secondary current / A',Is,1.7e3,50); ck(5,'c from the printed current / A',102*25/1.5,1.7e3,50); ck(5,'c with 100 A',100*25/1.5,1.7e3,50); printed(5,'102 × 25 ÷ 1.5 = 1.7{x10(3)}&nbsp;A')
ck(5,'d ratio of the currents',Is/I,17,.5); ck(5,'d pd along the wire at 1.5 kV / kV',Is*R/1e3,9,.5); printed(5,'about 17 times smaller','about 9&nbsp;kV along the wire'); true(5,'d a 1.5 kV supply could not work',Is*R>1.5e3)

given(6,'moves through equal distances','includes the resistance of the coil')
om,A=2*pi,1.; xs=[A*math.cos(om*k/1000) for k in range(1001)]; emf=[(xs[k+1]-xs[k-1]) for k in range(1,1000)]; k=max(range(len(emf)),key=lambda i:abs(emf[i]))
true(6,'emf is greatest at x = 0 when flux linkage is linear in x',abs(xs[k+1])<.01)

load('body_R2.py',[24, 18, 14, 20, 23, 30])
C='#000'; FR2R='#000'; D={}
def fr2_g(xs,ys,xl,yl,u=7,n=10,**k): D.update(k,xs=xs,ys=ys,n=n); return ''
exec(defs('fr2c'))
G=6.67e-11; c=3.00e8; h=6.63e-34; NA=6.02e23; e=1.60e-19; Msun=1.99e30; AU=1.50e11
small=lambda v,step:abs(v/step-round(v/step))<1e-6

given(1,'0.220&nbsp;','6.29&nbsp;MeV','34&nbsp;eV','1.60{x10(-19)}&nbsp;C','12&nbsp;pF','10&nbsp;GΩ','3{x10(-14)}')
fr2c_radon(); pts=D['pts']; m,b=D['lines'][0][:2]
xm=sum(x for x,_ in pts)/len(pts); ym=sum(y for _,y in pts)/len(pts)
bm=sum((x-xm)*(y-ym) for x,y in pts)/sum((x-xm)**2 for x,_ in pts); bb=ym-bm*xm
ck(1,'drawn gradient is the least-squares gradient',bm,m,.00002); ck(1,'drawn intercept is the least-squares intercept',bb,b,.005)
true(1,'points scatter about the line by less than 0.06',0<max(abs(y-m*x-b) for x,y in pts)<.06)
ck(1,'line at 0',m*0+b,4.10,.005); ck(1,'line at 200',m*200+b,1.60,.006)
pairs=6.29e6/34; Q=pairs*e
ck(1,'a pairs',pairs,1.85e5,500); ck(1,'a charge',Q,2.96e-14,.005e-14); printed(1,'1.85{x10(5)}','2.96{x10(-14)}')
I0=math.exp(bb)*1e-12; A0=I0/Q; lam=-bm; T=math.log(2)/lam
ck(1,'b current / pA',I0*1e12,60,.5); ck(1,'b current, 3 figures',math.exp(4.10),60.3,.05); ck(1,'b activity',A0,2.0e3,50); printed(1,'60&nbsp;pA','60.3{x10(-12)}','2.0{x10(3)}&nbsp;Bq')
acts=[math.exp(v)*1e-12/q for v in (4.05,4.10,4.15) for q in (Q,3e-14)]
true(1,f'b range {min(acts):.0f} to {max(acts):.0f}',1.9e3<=min(acts) and max(acts)<2.15e3); printed(1,'accept 1.9{x10(3)} to 2.1{x10(3)}')
ck(1,'c decay constant',lam,.0125,.00005); ck(1,'c half-life from the printed points',math.log(2)/((4.10-1.60)/200),55,.5)
hs=[math.log(2)/((4.10+a-1.60-d)/200) for a in (-.05,0,.05) for d in (-.05,0,.05)]
true(1,f'c range {min(hs):.1f} to {max(hs):.1f}',53<=min(hs) and max(hs)<=58); printed(1,'accept 53&nbsp;s to 58&nbsp;s','0.0125','55&nbsp;s')
N=A0/lam; ck(1,'d activity, 3 figures',A0,2.04e3,5); ck(1,'d nuclei',N,1.63e5,500); ck(1,'d mass',N*.220/NA,6.0e-20,.05e-20); printed(1,'2.04{x10(3)}','1.63{x10(5)}','1.6{x10(5)}','6.0{x10(-20)}')
ms=[a*t/math.log(2)*.220/NA for a in (1.9e3,2.1e3) for t in (53,58)]
ck(1,'d lowest mass',min(ms),5.3e-20,.05e-20); true(1,f'd highest mass {max(ms):.3g} inside the accepted range',max(ms)<6.55e-20); printed(1,'accept 5.3{x10(-20)} to 6.5{x10(-20)}')
ck(1,'e time constant',10e9*12e-12,.12,.0005); true(1,'e time constant is much shorter than the half-life',T/.12>100); printed(1,'0.12&nbsp;s')

given(2,'diameter 1.8&nbsp;m','at least 1.1&nbsp;eV','5.5{x10(-7)}&nbsp;rad','wavelength 650&nbsp;nm','2.6{x10(4)} photons','in 120&nbsp;s','is 85%')
E0=1.1*e; lm=h*c/E0; tm=lm/1.8; tf=650e-9/1.8
ck(2,'a smallest photon energy',E0,1.76e-19,1e-24); ck(2,'a longest wavelength',lm,1.13e-6,.005e-6); ck(2,'a resolution at the longest wavelength',tm,6.3e-7,.05e-7); ck(2,'a resolution from the printed wavelength',1.13e-6/1.8,6.3e-7,.05e-7); ck(2,'a resolution from 1.1 μm',1.1e-6/1.8,6.1e-7,.05e-7)
true(2,'a stars are not resolved at the longest wavelength, even with it rounded',5.5e-7<1.1e-6/1.8<tm); true(2,'a stars are resolved at shorter visible wavelengths',400e-9/1.8<5.5e-7)
printed(2,'= 1.76{x10(-19)}&nbsp;J.','= 1.13{x10(-6)}&nbsp;m {M}','= 6.3{x10(-7)}&nbsp;rad {M}','accept 6.1{x10(-7)}&nbsp;rad','can’t resolve the stars at the longest wavelengths'); ck(2,'a longest wavelength resolved',5.5e-7*1.8,9.9e-7,.05e-7); true(2,'a it is shorter than the longest detected',5.5e-7*1.8<lm); printed(2,'= 9.9{x10(-7)}&nbsp;m, which is shorter')
ck(2,'b first minimum',tf,3.6e-7,.05e-7); true(2,'b the centres are further apart than the first minimum',tf<5.5e-7); printed(2,'= 3.6{x10(-7)}&nbsp;rad {M}','By the Rayleigh criterion','so the telescope can resolve the stars {M}'); ck(2,'a with a factor of 1.22',1.22*lm/1.8,7.7e-7,.05e-7); ck(2,'a with a factor of 1.22 and 1.1 μm',1.22*1.1e-6/1.8,7.5e-7,.05e-7); ck(2,'b with a factor of 1.22',1.22*tf,4.4e-7,.05e-7); true(2,'the conclusions are the same with a factor of 1.22',1.22*tf<5.5e-7<1.22*1.1e-6/1.8); printed(2,'or 7.5{x10(-7)} to 7.7{x10(-7)}&nbsp;rad with a factor of 1.22','accept 4.4{x10(-7)}&nbsp;rad with a factor of 1.22','650&nbsp;nm is shorter than 9.9{x10(-7)}&nbsp;m')
Ep=h*c/650e-9; na=2.6e4/.85; pw=na*Ep/120; ar=pi*.9**2; I2=pw/ar
ck(2,'c photon energy',Ep,3.06e-19,.005e-19); ck(2,'c photons arriving',na,3.06e4,50); ck(2,'c power',pw,7.80e-17,.005e-17); ck(2,'c power from the printed values',3.06e4*3.06e-19/120,7.80e-17,.005e-17); ck(2,'c area',ar,2.54,.005); ck(2,'c intensity',I2,3.1e-17,.05e-17); ck(2,'c intensity from the printed values',7.80e-17/2.54,3.1e-17,.05e-17)
ii=[p*n/(a*120) for p in (3.06e-19,3.1e-19,Ep) for n in (3.06e4,3.1e4,na) for a in (2.5,2.54,2.545,ar)]
true(2,f'c range {min(ii):.3g} to {max(ii):.3g}',2.95e-17<=min(ii) and max(ii)<3.25e-17)
printed(2,'= 3.06{x10(-19)}&nbsp;J {M}','= 3.06{x10(4)} {M}','= 7.80{x10(-17)}&nbsp;W {M}','= 2.54&nbsp;','= 3.1{x10(-17)}&nbsp;','accept 3.0{x10(-17)} to 3.2{x10(-17)}')

given(3,'total mass 12&nbsp;kg','area 1200&nbsp;','1.10{x10(11)}&nbsp;m from','radiates 3.85{x10(26)}&nbsp;W','about 0.02&nbsp;N')
rs=1.10e11; Ls=3.85e26; Is=Ls/(4*pi*rs**2); Pw=Is*1200; Fl=2*Pw/c; Fg=G*Msun*12/rs**2
true(3,'a momentum change is 2E/c for any wavelength',all(abs(2*h/x-2*(h*c/x)/c)<1e-12*h/x for x in (4e-7,7e-7)))
ck(3,'b intensity',Is,2532,.5); ck(3,'b energy each second',Pw,3.04e6,.005e6); ck(3,'b energy each second from the printed intensity',2532*1200,3.04e6,.005e6); ck(3,'b force',Fl,.0203,.00005); ck(3,'b force, 4 figures',Fl,.02026,.000005); ck(3,'b force from the printed values',2*2532*1200/3e8,.02026,.000005); printed(3,'{fr("2 × 2532 × 1200",f"3.00{x10(8)}")}'); ck(3,'b force, 1 figure',Fl,.02,.005)
printed(3,'= 2532&nbsp;','= 3.04{x10(6)}&nbsp;J','= 0.0203&nbsp;N (0.02026). By Newton’s third law')
ck(3,'c gravitational force',Fg,.13164,.000005); ck(3,'c ratio',Fl/Fg,.154,.0005); ck(3,'c ratio from the printed values',.02026/.13164,.154,.0005); ck(3,'c ratio with 0.02 N',.02/Fg,.15,.005)
true(3,'c ratio is the same at other distances',all(abs(2*Ls*1200/(4*pi*x**2*c)/(G*Msun*12/x**2)-Fl/Fg)<1e-12 for x in (5e10,1.5e11,8e11))); printed(3,'= 0.132&nbsp;N (0.13164) {M}','= 0.154 {M} (accept 0.15)')
per=lambda F:2*pi*math.sqrt(12*rs/F); day=86400; T3=per(Fg-Fl)
ck(3,'d resultant',Fg-Fl,.1114,.00005); ck(3,'d resultant from the printed values',.13164-.02026,.1114,.00005); ck(3,'d period / s',T3,2.16e7,.005e7); ck(3,'d period / days',T3/day,250,.5); ck(3,'d period from the printed resultant / days',per(.1114)/day,250,.5); ck(3,'d period without a sail / days',per(Fg)/day,230,.5)
ds=[per(a-b)/day for a in (.132,.1316,Fg) for b in (.02,.0203,Fl)]+[per(.11)/day]
true(3,f'd range {min(ds):.2f} to {max(ds):.2f}',248.5<=min(ds) and max(ds)<252.5); printed(3,'= 0.1114&nbsp;N {M}','= 2.16{x10(7)}&nbsp;s = 250&nbsp;days {M} (accept 249 to 252&nbsp;days)','shorter, 230&nbsp;days')
mA=Ls/(2*pi*c*G*Msun); ck(3,'e mass per unit area',mA,1.5e-3,.05e-3); ck(3,'e by the ratio',.154*12/1200,1.5e-3,.05e-3); ck(3,'e the two routes agree',Fl/Fg*12/1200,mA,1e-12); true(3,'e sunlight wins below the limit and loses above it',2*Is/c>.99*mA*G*Msun/rs**2 and 2*Is/c<1.01*mA*G*Msun/rs**2)
printed(3,'0.154 × 0.010 = 1.5{x10(-3)}&nbsp;','= 0.010&nbsp;','= 1.5{x10(-3)}&nbsp;{si("kg m^-2")} {M}')

given(4,'radiates 3.85{x10(26)}&nbsp;W','5800&nbsp;K','1.00728','0.00055','4.00151','1.45{x10(17)}','1.0&nbsp;')
Ps=3.85e26; dm=Ps*1.45e17/c**2; lp=2.9e-3/5800; Ee=h*c/lp
ck(4,'a peak wavelength',lp,5.0e-7,.05e-7); ck(4,'a photon energy / J',Ee,3.98e-19,.005e-19); ck(4,'a photon energy / eV',Ee/e,2.5,.05); ck(4,'a photon energy from the printed value / eV',3.98e-19/1.6e-19,2.5,.05); printed(4,'= 5.0{x10(-7)}&nbsp;m {M}','= 3.98{x10(-19)}&nbsp;J','= 2.5&nbsp;eV {M}')
ck(4,'b mass lost',dm,6.2e26,.05e26); ck(4,'b percentage',100*dm/Msun,.031,.0005); ck(4,'b percentage from the printed mass',100*6.2e26/Msun,.031,.0005); printed(4,'f"3.85{x10(26)} × 1.45{x10(17)}"','= 6.2{x10(26)}&nbsp;kg {M}','= 0.031%')
mb=4*1.00728+2*.00055; du=mb-4.00151; E=du*931.5
ck(4,'c mass before',mb,4.03022,5e-6); ck(4,'c mass difference',du,.02871,5e-6); ck(4,'c energy',E,26.7,.05); ck(4,'c energy, 4 figures',E,26.74,.005); ck(4,'c energy from kg',du*1.661e-27*c**2/1.6e-13,26.8,.05); printed(4,'4.03022','0.02871','26.7&nbsp;MeV (26.74) {M}','accept 26.8&nbsp;MeV')
true(4,'d lepton number',4*0+2*1==0+2*1 and 2!=0+2*-1)
rate=Ps/(E*1.6e-13); fl=2*rate/(4*pi*AU**2)
ck(4,'e nuclei each second',rate,9.00e37,.005e37); ck(4,'e neutrinos each second',2*rate,1.80e38,.005e38); ck(4,'e neutrinos through the area',fl,6.4e14,.05e14); ck(4,'e from the printed values',1.80e38/(4*pi*AU**2),6.4e14,.05e14); printed(4,'= 9.00{x10(37)} {M}','= 1.80{x10(38)} {M}','= 6.4{x10(14)} {M}')
ff=[2*Ps/(q*1.6e-13)/(4*pi*AU**2) for q in (26.7,E,26.8,du*1.661e-27*c**2/1.6e-13,27)]; true(4,f'e range {min(ff):.4g} to {max(ff):.4g}',6.25e14<=min(ff) and max(ff)<6.45e14); printed(4,'accept 6.3{x10(14)}')

given(5,'716 times','2.8{x10(30)}','21&nbsp;km','1.2{x10(-15)}')
M=2.8e30; w=2*pi*716; R=(G*M/w**2)**(1/3); V=4/3*pi*R**3; rho=M/V
ck(5,'b angular speed',w,4.499e3,.5); ck(5,'b cube from the printed values',G*M/(4.499e3)**2,9.23e12,.005e12); ck(5,'b cube',R**3,9.23e12,.005e12); ck(5,'b radius / km',R/1e3,21.0,.05); true(5,'b a larger radius fails',G*M/(1.01*R)**2<w**2*1.01*R and G*M/(.99*R)**2>w**2*.99*R); printed(5,'= 4.499{x10(3)}','(4.499{x10(3)})<sup>2</sup>','9.23{x10(12)}','2.10{x10(4)}&nbsp;m = 21.0&nbsp;km')
ck(5,'c volume',V,3.87e13,.005e13); ck(5,'c volume from the printed cube',4/3*pi*9.23e12,3.87e13,.005e13); ck(5,'c density from the printed volume',M/3.87e13,7.2e16,.05e16); ck(5,'c density',rho,7.2e16,.05e16); ck(5,'c density from 21 km',M/(4/3*pi*21e3**3),7.2e16,.05e16); printed(5,'π × 9.23{x10(12)} = 3.87{x10(13)}','7.2{x10(16)}','does not prove that the object is not a black hole')
nd=[x/(4/3*pi*1.2e-15**3) for x in (1.675e-27,1.673e-27)]
for x in nd: ck(5,'d nuclear density',x,2.31e17,.005e17)
true(5,f'd ratio {rho/nd[0]:.3f} is about one third',.3<rho/nd[0]<.35); printed(5,'about 1.675{x10(-27)} × <i>A</i>','{fr(f"1.675{x10(-27)}"','= 2.31{x10(17)}&nbsp;{si("kg m^-3")} {M}','one third')
Rs=2*G*M/c**2; ck(5,'e Schwarzschild radius',Rs,4.2e3,50); true(5,'e the largest radius is above it, so a smaller one is not ruled out',Rs<R); printed(5,'4.2{x10(3)}&nbsp;m','student is not correct')

true(6,'S is where the book puts the Sun, on the band drawn',(5800,4.8) in FR2c_ms)
true(6,'red giant has a larger surface area, white dwarf a smaller one',2.51**(4.8+1.2)*(5800/3700)**4>100 and 2.51**(4.8-11.3)*(5800/18000)**4<.001)

load('body_R2.py',[27, 28, 13, 16])
D={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(defs('fr2d').replace('-1/120',repr(-1/120)).replace('; FR2D_','\nFR2D_')).body if isinstance(n,ast.Assign)}
def fit(p):
    n=len(p); mx=sum(a for a,_ in p)/n; my=sum(b for _,b in p)/n
    m=sum((a-mx)*(b-my) for a,b in p)/sum((a-mx)**2 for a,_ in p); return m,my-m*mx
e=1.60e-19; eps=8.85e-12; k=1.38e-23; u=1.661e-27

given(1,'1.00&nbsp;kg','<i>L</i> = 1.50&nbsp;m','20 oscillations','8.15&nbsp;s, 8.27&nbsp;s, 8.21&nbsp;s and 8.17&nbsp;s','0.41&nbsp;mm, 0.40&nbsp;mm, 0.39&nbsp;mm and 0.40&nbsp;mm','gradient is 4.0%','twice the diameter')
ts=[8.15,8.27,8.21,8.17]; mt=sum(ts)/4; ht=(max(ts)-min(ts))/2; T=mt/20
ck(1,'a mean time',mt,8.20,.005); ck(1,'a T',T,.410,.0005); ck(1,'a half range',ht,.06,.005); ck(1,'a % in T',ht/mt*100,.73,.005)
printed(1,'8.20&nbsp;s','= 0.410&nbsp;s','0.06 ÷ 8.20 × 100 = 0.73%')
F,m0,L0,A0,E0=9.81,1.0,1.5,1.2566e-7,2.8e9
ck(1,'b formula against T from F/extension',2*pi*math.sqrt(m0/(F/(F*L0/(A0*E0)))),math.sqrt(4*pi**2*m0*L0/(E0*A0)),1e-9)
P1=D['FR2D_N']; g1,c1=fit(P1); gl,cl=D['FR2D_NL']
ck(1,'c T squared',T*T,.168,.0005); true(1,'c plotted point is T squared at 1.50 m',(1.5,.168) in P1); printed(1,'= 0.168&nbsp;')
ck(1,'c drawn line gradient',g1,gl,1e-4); ck(1,'c drawn line intercept',c1,cl,1e-4)
r=[y-gl*x-cl for x,y in P1]; true(1,'c points on both sides of the line',min(r)<0<max(r)); true(1,'c scatter below one small square',max(map(abs,r))<.005)
ds=[.41,.40,.39,.40]; dm=sum(ds)/4; A=pi*(dm*1e-3/2)**2; pd=(max(ds)-min(ds))/2/dm*100
ck(1,'d A',A,1.26e-7,.005e-7); ck(1,'d % diameter',pd,2.5,.05); ck(1,'d % A',2*pd,5.0,.05); printed(1,'= 1.26{x10(-7)}','2 × 2.5 = 5.0%')
ck(1,'e line at 3.10 m',gl*3.1+cl,.347,.0005); ck(1,'e line at 0.90 m',gl*.9+cl,.102,.0005); ck(1,'e gradient from the printed readings',(.347-.102)/(3.10-.90),.111,.0005); true(1,'e readings are on the drawn line and are not plotted points',.89<=.90 and 3.10<=3.12 and all(x not in (.90,3.10) for x,y in P1)); true(1,'e gradient of the drawn line is accepted',.108<g1<.116)
Ey=lambda g:4*pi**2*1.00/(g*A)
ck(1,'e E',Ey(g1),2.8e9,.05e9); ck(1,'e E, low gradient',Ey(.108),2.9e9,.05e9); ck(1,'e E, high gradient',Ey(.116),2.7e9,.05e9); ck(1,'e E from printed values',4*pi**2/(.111*1.26e-7),2.8e9,.05e9)
true(1,'e accepted gradients allow half a small square at each end',.108<g1-.005/2 and g1+.005/2<.116)
printed(1,'(0.347 − 0.102) ÷ (3.10 − 0.90) = 0.111&nbsp;','0.111 × 1.26{x10(-7)}','accept 0.108 to 0.116','= 2.8{x10(9)}&nbsp;Pa (accept 2.7{x10(9)} to 2.9{x10(9)}')
ck(1,'f % E',4.0+2*pd,9.0,.05); printed(1,'4.0 + 5.0 = 9.0%')
p2=.01/(2*dm)*100; g2=4.0*(ht/(mt/2))/(ht/mt)
ck(1,'g % diameter',p2,1.25,.005); ck(1,'g % A',2*p2,2.5,.05); ck(1,'g area ratio',(2*dm)**2/dm**2,4,1e-9); ck(1,'g time ratio',1/math.sqrt(4),.5,1e-9); ck(1,'g % gradient',g2,8.0,.05); ck(1,'g total',2*p2+g2,10.5,.05)
true(1,'g no reduction',2*p2+g2>4.0+2*pd); printed(1,'= 1.25%','2.5 + 8.0 = 10.5%','would not reduce'); true(1,'stress is safe for nylon (below 400 MPa)',9.81/A<4e8)

given(2,'(20.0 ± 0.5)&nbsp;mm','(0.090 ± 0.005)&nbsp;mm','470&nbsp;μF ± 5%','<i>L</i> = 0.80&nbsp;m','gradient is 3.0%','twice as wide')
w,d,C=20.0e-3,.090e-3,470e-6; gv,cv=D['FR2D_V']; P2=D['FR2D_S']; gs,cs=D['FR2D_SL']; mg,mc=fit(P2)
ck(2,'a line at 0',cv,1.79,.005); ck(2,'a line at 200 s',cv+200*gv,.12,.005); ck(2,'a drawn gradient',gv,-8.35e-3,.05e-3); ck(2,'a gradient from the printed readings',(.12-1.79)/200,-8.35e-3,.0005e-3); ck(2,'a RC from the printed gradient',1/8.35e-3,120,.5); ck(2,'a RC',-1/gv,120,.5); ck(2,'a R',-1/gv/C,2.6e5,.05e5)
true(2,'a accepted gradients cover half a small square at each end',-8.7e-3<gv-.05/200 and gv+.05/200<-8.0e-3)
true(2,'a accepted R',2.4e5<1/8.7e-3/C<1/8.0e-3/C<2.7e5); true(2,'a starts near 6 V',abs(math.exp(cv)-6)<.05)
printed(2,'= −8.35{x10(-3)}','= 120&nbsp;s','= 2.6{x10(5)}&nbsp;Ω (accept 2.4{x10(5)} to 2.7{x10(5)}','−8.0{x10(-3)} to −8.7{x10(-3)}')
ck(2,'a and right-hand graph agree at 0.80 m',math.log(2)*-1/gv,dict(P2)[.80],1)
ck(2,'b ln 2',math.log(2),.69,.005)
ck(2,'c drawn gradient',mg,gs,.005); ck(2,'c drawn intercept',mc,cs,.005); ck(2,'c line at 0.94 m',gs*.94+cs,96.4,.05); ck(2,'c gradient',mg,97,.5); ck(2,'c example triangle',(96.4-5.2)/.94,97,.5); true(2,'c reading is on the drawn line and is not at a plotted point',.94<=.95 and all(abs(x-.94)>1e-9 for x,y in D['FR2D_S']))
rho=lambda g:g*w*d/(.69*C)
ck(2,'c rho',rho(mg),.54,.005); ck(2,'c rho low',rho(94),.52,.005); ck(2,'c rho high',rho(100),.56,.005); ck(2,'c rho with ln 2',mg*w*d/(math.log(2)*C),.54,.005)
printed(2,'(96.4 − 5.2) ÷ (0.94 − 0) = 97&nbsp;','accept 94 to 100','= 0.54&nbsp;Ω&nbsp;m (accept 0.52 to 0.56')
pw,pt=.5/20*100,.005/.090*100
ck(2,'d % w',pw,2.5,.05); ck(2,'d % d',pt,5.6,.05); ck(2,'d total',3+5+pw+pt,16,.5); true(2,'d thickness is largest',pt>max(3,5,pw)); printed(2,'= 5.6% {M}; total = 3.0 + 5.0 + 2.5 + 5.6 = 16%')
true(2,'d eight layers: thickness no longer matters most',.005/(8*.090)*100<1)
Rx=lambda c:c/(.69*C)
ck(2,'e intercept',mc,5.2,.05); ck(2,'e extra R',Rx(mc),1.6e4,.05e4); ck(2,'e low',Rx(4),1.2e4,.05e4); ck(2,'e high',Rx(6),1.9e4,.05e4); printed(2,'Intercept = 5.2&nbsp;s (accept 4 to 6&nbsp;s)','= 1.6{x10(4)}&nbsp;Ω (accept 1.2{x10(4)} to 1.9{x10(4)}')
ck(2,'total resistance at 0.80 m from the other graph',rho(mg)*.8/(w*d)+Rx(mc),-1/gv/C,.05e5)
f=.69*C*(rho(mg)*.9/(2*w*d)+Rx(mc)); ck(2,'f line at 0.90 m',f,49,.5); true(2,'f accepted range',47<f<51); printed(2,'about 49&nbsp;s at <i>L</i> = 0.90&nbsp;m (accept 47 to 51&nbsp;s)')

given(3,'nuc(252,98,"Cf")','nuc(142,56,"Ba")','nuc(106,42,"Mo")','" + 4 "+nuc(1,0,"n")','0.60&nbsp;m','barium fragment takes 57.6&nbsp;ns','molybdenum fragment takes 43.0&nbsp;ns','1.2{x10(-15)}','about 190&nbsp;MeV','198&nbsp;MeV','7.465&nbsp;MeV for californium-252','8.311&nbsp;MeV for barium-142')
true(3,'equation balances',142+106+4==252 and 56+42==98)
vB,vM=.60/57.6e-9,.60/43.0e-9; MeV=1e6*e
ck(3,'a ratio of speeds',vM/vB,1.34,.005); ck(3,'a ratio of masses',142/106,1.34,.005); true(3,'a ratios agree within the precision of the times',57.55/43.05<142/106<57.65/42.95); printed(3,'{fr("57.6","43.0")} = 1.34','{fr("142","106")} = 1.34')
ck(3,'b v barium',vB,1.042e7,.0005e7); ck(3,'b v molybdenum',vM,1.395e7,.0005e7); ck(3,'b v barium, 3 figures',vB,1.04e7,.005e7); ck(3,'b v molybdenum, 3 figures',vM,1.40e7,.005e7)
mB,mM=56*1.673e-27+86*1.675e-27,42*1.673e-27+64*1.675e-27; EB,EM=.5*mB*vB**2,.5*mM*vM**2; ET=EB+EM
ck(3,'a mass of barium',mB,2.377e-25,.0005e-25); ck(3,'a mass of molybdenum',mM,1.775e-25,.0005e-25); ck(3,'a ratio of the calculated masses',mB/mM,1.34,.005)
ck(3,'b Ek barium',EB,1.29e-11,.005e-11); ck(3,'b Ek barium from the printed speed',.5*2.377e-25*1.042e7**2,1.29e-11,.005e-11); ck(3,'b Ek molybdenum',EM,1.73e-11,.005e-11); ck(3,'b Ek molybdenum from the printed speed',.5*1.775e-25*1.395e7**2,1.73e-11,.005e-11)
ck(3,'b total / J',ET,3.02e-11,.005e-11); ck(3,'b total / MeV',ET/MeV,189,.5); ck(3,'b total from the printed joules',3.02e-11/1.60e-13,189,.5); ck(3,'b sum of the printed energies',1.29e-11+1.73e-11,3.02e-11,1e-15); ck(3,'b total with 1.67e-27 for every nucleon / MeV',.5*1.67e-27*(142*vB**2+106*vM**2)/MeV,188,.5); ck(3,'b rounds to the value in the question',ET/MeV,190,5)
other=[.5*(a*v1*v1+b*v2*v2)/MeV for a,b in ((142*1.661e-27,106*1.661e-27),(142*1.67e-27,106*1.67e-27),(56*1.673e-27+86*1.675e-27,42*1.673e-27+64*1.675e-27)) for v1,v2 in ((vB,vM),(1.04e7,1.40e7),(1.042e7,1.395e7),(1.04e7,1.395e7),(1.042e7,1.40e7))]
true(3,'b other nucleon masses and rounded speeds stay in the accepted range',186.5<=min(other) and max(other)<189.5); true(3,'b speeds below 5% of c',max(vB,vM)<.05*3e8)
printed(3,'= 1.04{x10(7)}&nbsp;{si("m s^-1")} (1.042{x10(7)})','= 1.40{x10(7)}&nbsp;{si("m s^-1")} (1.395{x10(7)})','= 1.29{x10(-11)}&nbsp;J','= 1.73{x10(-11)}&nbsp;J {M}','total = 3.02{x10(-11)}&nbsp;J, and 3.02{x10(-11)} ÷ (1.60{x10(-13)})','= 189&nbsp;MeV {M} (accept 187 to 189&nbsp;MeV; 1.67{x10(-27)}&nbsp;kg for every nucleon gives 188&nbsp;MeV')
printed(3,'× 2.377{x10(-25)} × (1.042{x10(7)})<sup>2</sup>','× 1.775{x10(-25)} × (1.395{x10(7)})<sup>2</sup>','just after the split was 3.02{x10(-11)}&nbsp;J','8.85{x10(-12)} × 3.02{x10(-11)}')
rs=lambda E:56*42*e*e/(4*pi*eps*E); r0=rs(ET); R=lambda n:1.2e-15*n**(1/3)
ck(3,'c r',r0,1.8e-14,.05e-14); ck(3,'c r from the printed energy',rs(3.02e-11),1.8e-14,.05e-14); ck(3,'c r from 190 MeV',rs(190*MeV),1.8e-14,.05e-14); printed(3,'= 1.8{x10(-14)}&nbsp;m {M} (190&nbsp;MeV also gives 1.8{x10(-14)}')
ck(3,'d R barium',R(142),6.3e-15,.05e-15); ck(3,'d R molybdenum',R(106),5.7e-15,.05e-15); ck(3,'d gap',r0-R(142)-R(106),6e-15,.5e-15); ck(3,'d gap from printed values',1.8e-14-6.3e-15-5.7e-15,6e-15,1e-20); ck(3,'d gap from 190 MeV',rs(190*MeV)-R(142)-R(106),6e-15,.5e-15); true(3,'d gap is beyond the range of the strong nuclear force',r0-R(142)-R(106)>3e-15)
printed(3,'= 6.3{x10(-15)}&nbsp;m, and','= 5.7{x10(-15)}&nbsp;m {M}','= 6{x10(-15)}&nbsp;m {M}','about 3{x10(-15)}','so it did not act')
bC=252*7.465; bT=bC+198; bM=bT-142*8.311
ck(3,'e californium',bC,1881.2,.05); ck(3,'e fragments',bT,2079.2,.05); ck(3,'e molybdenum total',bM,899,.5); ck(3,'e molybdenum per nucleon',bM/106,8.48,.005); ck(3,'e from 899',899/106,8.48,.005)
true(3,'e early rounding stays in the accepted range',all(8.465<=(x-y)/106<8.485 for x in (2078,2079,2079.2) for y in (1180,1180.2)) and round((1880+198-1180)/106,2)==8.47)
true(3,'e released energy exceeds the kinetic energy of the fragments',198>ET/MeV)
printed(3,'= 1881&nbsp;MeV (1881.2)','1881.2 + 198 = 2079&nbsp;MeV (2079.2)','= 899&nbsp;MeV, and 899 ÷ 106 = 8.48&nbsp;MeV per nucleon {M} (accept 8.47&nbsp;MeV).'); ck(3,'a momentum of barium',mB*vB,2.48e-18,.005e-18); ck(3,'a momentum of molybdenum',mM*vM,2.48e-18,.005e-18); printed(3,'56 × 1.673{x10(-27)} + 86 × 1.675{x10(-27)} = 2.377{x10(-25)}&nbsp;kg','42 × 1.673{x10(-27)} + 64 × 1.675{x10(-27)} = 1.775{x10(-25)}&nbsp;kg','Both momenta are 2.48{x10(-18)}')

given(4,'5.3&nbsp;T','1.6{x10(8)}&nbsp;K',"'2.01355','3.01550','4.00151','1.00867'",'total of 1.0{x10(20)} deuterium and tritium nuclei, and 1.0{x10(20)} electrons','840&nbsp;{si("m^3")}','rate of 96&nbsp;MW','half of its initial value','kinetic energy of 3.5&nbsp;MeV')
dm4=2.01355+3.01550-4.00151-1.00867; Tk=1.6e8
ck(4,'a mass difference',dm4,.01887,5e-6); ck(4,'a energy',dm4*931.5,17.6,.05); printed(4,'= 0.01887&nbsp;u','= 17.6&nbsp;MeV')
ck(4,'b p',(1.0e20+1.0e20)*k*Tk,4.4e5,.05e5); printed(4,'= 2.0{x10(20)} {M}','= 4.4{x10(5)}&nbsp;Pa')
N4=(1.0e20+1.0e20)*840; U4=N4*1.5*k*Tk
ck(4,'c N',N4,1.68e23,.005e23); ck(4,'c internal energy',U4,5.6e8,.05e8); ck(4,'c internal energy, 3 figures',U4,5.56e8,.005e8); ck(4,'c energy lost',U4/2,2.78e8,.005e8); ck(4,'c time',U4/2/96e6,2.9,.05); ck(4,'c time from the printed energy',2.78e8/96e6,2.9,.05); ck(4,'c time from 5.6e8 J',5.6e8/2/96e6,2.9,.05); ck(4,'c time from the pressure in part b',1.5*4.4e5*840/2/96e6,2.9,.05); ck(4,'c internal energy from the pressure',1.5*4.4e5*840,5.5e8,.05e8); printed(4,'1.5 × 4.4{x10(5)} × 840 = 5.5{x10(8)}&nbsp;J')
printed(4,'= 1.68{x10(23)} {M}','= 5.6{x10(8)}&nbsp;J (5.56{x10(8)})','{fr(f"2.78{x10(8)}",f"96{x10(6)}")} = 2.9&nbsp;s {M}')
ck(4,'d energy of one helium nucleus',3.5e6*e,5.6e-13,.05e-13); ck(4,'d fusions each second',96e6/(3.5e6*e),1.7e20,.05e20); true(4,'d 3.5 MeV is the share that conserves momentum',abs(dm4*931.5*1.00867/(1.00867+4.00151)-3.5)<.05)
printed(4,'= 5.6{x10(-13)}&nbsp;J {M}','= 1.7{x10(20)}&nbsp;{si("s^-1")} {M}')
md=2.01355*u; vr=math.sqrt(3*k*Tk/md); rr=md*vr/(5.3*e)
ck(4,'e mass',md,3.34e-27,.005e-27); ck(4,'e rms speed',vr,1.41e6,.005e6); ck(4,'e radius',rr,5.6e-3,.05e-3); ck(4,'e radius from printed values',3.34e-27*1.41e6/(5.3*e),5.6e-3,.05e-3); ck(4,'e radius with 1.4e6',3.34e-27*1.4e6/(5.3*e),5.5e-3,.05e-3); ck(4,'e radius with 3.3e-27 and 1.4e6',3.3e-27*1.4e6/(5.3*e),5.4e-3,.05e-3)
printed(4,'= 3.34{x10(-27)}&nbsp;kg','= 1.41{x10(6)}','= 5.6{x10(-3)}&nbsp;m {M} (accept 5.4{x10(-3)} to 5.6{x10(-3)}')
print('differences in this section:', bad); total += bad


print('\ntotal differences:', total)
raise SystemExit(1 if total else 0)
