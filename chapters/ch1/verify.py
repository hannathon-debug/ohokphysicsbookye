"""Separate solutions for Chapter 1.

Every worked example and every question is recalculated here from the data in
the question, then compared with the value printed in the book. Run it after
any change to build.py:

    python chapters/ch1/verify.py

Each section was written as its own script, so each one defines its own small
helpers. A line that starts with DIFF means the book and the calculation
disagree.
"""
import pathlib
HERE = pathlib.Path(__file__).parent
total = 0


# ===================== 1.1 SI units and prefixes
print('\n===== 1.1 SI units and prefixes')
import math
from fractions import Fraction as Fr
bad=0
def ck(name,calc,book,sf):
    global bad
    ok=float(f'{calc:.{sf-1}e}')==float(f'{book:.{sf-1}e}'); bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name:<44} calc {calc:.5g}   book {book:.{sf}g}')
def true(name,cond):
    global bad
    bad+=not cond; print(f'{"ok  " if cond else "DIFF"} {name}')
class U:
    # powers of (kg, m, s, A, K, mol)
    def __init__(s,*p): s.p=tuple(map(Fr,p))
    def __mul__(a,b): return U(*(x+y for x,y in zip(a.p,b.p)))
    def __truediv__(a,b): return U(*(x-y for x,y in zip(a.p,b.p)))
    def __pow__(a,n): return U(*(x*Fr(n) for x in a.p))
    def __eq__(a,b): return a.p==b.p
kg,m,s,A,K=(U(*(i==j for j in range(6))) for i in range(5)); one=U(0,0,0,0,0,0)
N=kg*m/s**2; J=N*m; W=J/s; Pa=N/m**2; C=A*s; V=J/C; ohm=V/A; T=N/(A*m)
e,h,g=1.60e-19,6.63e-34,9.81
YEAR=365*24*3600

print('--- unit table and worked examples')
true('table: N, J, W, Pa',N==kg*m*s**-2 and J==kg*m**2*s**-2 and W==kg*m**2*s**-3 and Pa==kg*m**-1*s**-2)
true('table: V, ohm',V==kg*m**2*s**-3*A**-1 and ohm==kg*m**2*s**-3*A**-2)
true('Ex 1: J/(kg K) = m2 s-2 K-1',J/(kg*K)==m**2*s**-2*K**-1)
true('Ex 2a: density x speed^2 = Pa',(kg/m**3)*(m/s)**2==Pa)
true('Ex 2b: E/T = J K-1',J/K==kg*m**2*s**-2*K**-1)
true('Ex 3: at is not a length, at^2 is',(m/s**2)*s!=m and (m/s**2)*s**2==m)
true('text: gradient N/m, area N m = J, v-t area m',N*m==J and (m/s)/s==m*s**-2 and (m/s)*s==m)
true('text: 5000 pm > 0.5 nm',5000e-12>0.5e-9)
ck('text: 450 nm / m',450e-9,4.5e-7,2)
ck('Ex 4: power / W',3.0e-3/20e-9,1.5e5,2)
ck('Ex 5a: 90 km/h / m s-1',90e3/3600,25,2)
ck('Ex 5b: 2.7 g cm-3 / kg m-3',2.7e-3/(1e-2)**3,2.7e3,2)
ck('Ex 5c: seconds in a year',YEAR,3.15e7,3)
ck('Ex 5c: 0.025 per year / s-1',0.025/YEAR,7.9e-10,2)
ck('Ex 6a: 4.8 MeV / J',4.8e6*e,7.7e-13,2)
ck('Ex 6b: 5.6e-19 J / eV',5.6e-19/e,3.5,2)
ck('Ex 6c: heater / kW h',2.4*45/60,1.8,2)
ck('Ex 6c: heater / J',2400*45*60,6.5e6,2)
ck('1 kW h / J',1000*3600,3.6e6,2)
ck('Ex 7: gradient',3.0e-4/50,6.0e-6,2)
ck('Ex 7: alpha',3.0e-4/50/0.500,1.2e-5,2)
true('Ex 7: unit K-1',(m/K)/m==K**-1)

print('--- Exercise 1A')
rows={'A':(N*s,kg*m/s,kg*m*s**-2),'B':(J/s,W,kg*m**2*s**-2),'C':(W*s,J,kg*m**2*s**-2),'D':(Pa,J/m**2,kg*m**-1*s**-2)}
right=[k for k,(a,b,c) in rows.items() if a==c and b==c]
true(f'Q1 only correct row {right}, book C',right==['C'])
true('Q1 stated units: impulse kg m s-1, energy/area kg s-2',N*s==kg*m*s**-1 and J/m**2==kg*s**-2)
L={'a':5e6*1e-15,'b':50e-12,'c':0.5e-9,'d':5e-4*1e-3}
opts={'A':'abcd','B':'dcba','C':'cabd','D':'bcad'}
right=[k for k,o in opts.items() if [L[x] for x in o]==sorted(L.values())]
true(f'Q2 only correct list {right}, book D',right==['D'])
sw={'a':5e6*1e-15,'b':50e-9,'c':0.5e-12,'d':5e-4*1e-3}
true('Q2 swapping n and p gives C',sorted('abcd',key=sw.get)==list('cabd'))
Q={'A':5e3*0.2e-9,'B':20e-9*50e3,'C':4e-9*0.25e9,'D':0.5e6*2e-15}
right=[k for k,v in Q.items() if math.isclose(v,1e-3)]
true(f'Q3 only correct row {right}, book B',right==['B'])
for k,v in (('A',1e-6),('C',1),('D',1e-9)): ck(f'Q3 {k} / C',Q[k],v,1)
true('Q3 slips give 1 mC',all(math.isclose(x,1e-3) for x in (5e3*0.2e-6,4e-9*0.25e6,0.5e6*2e-9)))
ck('Q4a / J',320*3.6e6,1.15e9,3)
ck('Q4b time / h',320/48,6.67,3)
ck('Q4b distance / km',(320e3*3600/48e3)*(54e3/3600)/1e3,360,3)
ck('Q4c force / N',48e3/(54e3/3600),3200,2)
rate=5.4*1000*1.00e-3/60
ck('Q5a density',1.00e-3/1e-6,1000,3)
ck('Q5b mass per second',rate,0.090,2)
ck('Q5c c',9.5e3/(rate*(39-14)),4.2e3,2)
true('Q5c unit',W/((kg/s)*K)==J/(kg*K))
true('Q5d value too small, 25+273 = 298',9.5e3/(rate*298)<4.2e3 and 25+273==298)
lam=0.132/YEAR; act=lam*4.0e19
ck('Q6a decay constant / s-1',lam,4.19e-9,3)
ck('Q6a activity / Bq',act,1.7e11,2)
ck('Q6b 2.50 MeV / pJ',2.50e6*e/1e-12,0.400,3)
ck('Q6c power / W',act*2.50e6*e,0.067,2)
ck('Q6d / MeV',2.13e-13/e/1e6,1.33,3)
true('Q7a V/(l v) = kg s-2 A-1 = T',V/(m*m/s)==kg*s**-2*A**-1==T)
true('Q7b B^2/mu0 = N m-2',(N/(A*m))**2/(N/A**2)==N/m**2==J/m**3)
true('Q8a unit K m-1',(K/m)*m/K==one)
x=0.0342*1200/278
ck('Q8b exponent',x,0.148,3)
ck('Q8b pressure / kPa',101*math.exp(-x),87,2)
ck('Q8c wavelength / um',2.90e-3/278*1e6,10.4,3)
true('Q9a drag coefficient has no unit',N/((kg/m**3)*m**2*(m/s)**2)==one)
true('Q9d X, Y, Z',N==kg*m*s**-2 and N/(m/s)==kg*s**-1 and N/(m/s)**2==kg*m**-1)
grad=2.8/8.0e-2
ck('Q10b gradient',grad,35,2)
ck('Q10b k',g/grad**2,8.0e-3,2)
ck('Q10b k for gradient 36',g/36**2,7.6e-3,2)
ck('Q10b k for gradient 34',g/34**2,8.5e-3,2)
true('Q10b unit kg m-1',kg*(m/s**2)/(m/s)**2==kg*m**-1)
ck('Q10c k without 10^-2',g/(2.8/8.0)**2,80,2)
ar=5.0*1000*1e-6/100e3
ck('Challenge a / m2',ar,5.0e-8,2)
ck('Challenge a / mm2',ar/1e-6,0.050,2)
ck('Challenge c / W',ar*(90e3/3600)*34e6/1e-3,4.25e4,3)
print('differences in this section:', bad); total += bad


# ===================== 1.2 Errors in measurements
print('\n===== 1.2 Errors in measurements')
import math
bad=0
def chk(name,calc,book,dp):
    global bad
    ok=round(calc+1e-9*(1 if calc>0 else -1),dp)==book; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}')
mean=lambda v:sum(v)/len(v)
hr=lambda v:(max(v)-min(v))/2
div5,div1=5/50,1/50
chk('Ex a zero error, 0-5 A',3*div5,0.3,1); chk('Ex a zero error, 0-1 A',3*div1,0.06,2); chk('Ex a current',2.70-3*div5,2.40,2)
chk('Ex b mass',48.5+0.4,48.9,1); chk('Ex b wrong sign',48.5-0.4,48.1,1)
X=[9.42,9.45,9.43,9.46]; Y=[9.6,10.1,9.7,9.9]
chk('Ex X mean',mean(X),9.44,2); chk('Ex Y mean',mean(Y),9.8,1); chk('Ex X range',2*hr(X),0.04,2); chk('Ex Y range',2*hr(Y),0.5,1); chk('Ex X offset',9.81-mean(X),0.4,1)
car=[.642,.655,.638,.649]
chk('Ex car mean',mean(car),0.646,3); chk('Ex car with anomaly',mean(car+[.581]),0.633,3); chk('Ex car range',2*hr(car),0.017,3); chk('Ex car gap',min(car)-.581,0.057,3)
for n,v,m in (('accurate precise',[9.78,9.80,9.81,9.82,9.84],9.81),('precise only',[9.50,9.52,9.53,9.54,9.56],9.53),('accurate mean',[9.55,9.70,9.83,9.92,10.05],9.81),('neither',[9.85,9.95,10.10,10.20,10.30],10.08)): chk('Fig '+n,mean(v),m,2)
opts={'A':3.40,'B':3.56,'C':3.64,'D':3.80}
true=3.60-(-2*div5)
chk('Q1 current',true,3.80,2)
print('Q1 correct options:',[k for k,v in opts.items() if abs(v-true)<1e-9])
for k,why,v in (('A','wrong sign',3.60-2*div5),('B','inner scale and wrong sign',3.60-2*div1),('C','inner scale',3.60+2*div1)): chk(f'Q1 option {k} ({why})',v,opts[k],2)
chk('Q2 P mean',mean([644,645,646,647,648]),646,0); chk('Q2c centre',633-15,618,0)
chk('Q3b spread %',(2.32-2.30)/2.31*100,1,0); chk('Q3b method difference %',(2.31-2.17)/2.31*100,6,0)
print('Q3c closest to 2.16:',min((2.31,2.30,2.32,2.17),key=lambda v:abs(v-2.16)))
E,m,dT=1e4,1,4.0
print('Q3d loss raises c:',E/(m*dT)>(E*.93)/(m*dT))
line=mean([.482,.479,.485,.478]); chk('Q4a mean',line,0.481,3); chk('Q4a corrected',line+.014,0.495,3)
chk('Q5a equilibrium x midway (walls 20, 540)',(370+190)/2,(20+540)/2,1); chk('Q5d % error in T',(1-19/20)*100,5,1)
chk('Q6b reading',60+3*2,66,0); chk('Q6b mistake',60+3*1,63,0)
x=5.0*90/(300-5.0); chk('Q8c shift / mm',x,1.5,1); chk('Q8c error / kPa',x/2.0*5,3.8,1)
for d,I,b in ((.1,13.9,.139),(.2,4.18,.167),(.3,2.00,.180),(.4,1.18,.189)): chk(f'Q9 Id2 at {d}',I*d*d,b,3)
up=lambda f:all(f(a)<f(b) for a,b in zip((.1,.2,.3),(.2,.3,.4)))
print('Q9b trend rises with background light:',up(lambda d:(.14/d**2+.05)*d*d),' with distance offset:',up(lambda d:.2*d*d/(d+.02)**2))
W=6.1-3.4; chk('Challenge weight',W,2.7,1); chk('Challenge zero error',3.4-W,0.7,1); chk('Challenge corrected weight',W/1.04,2.6,1)
print('differences in this section:', bad); total += bad


# ===================== 1.3 Uncertainty in a measurement
print('\n===== 1.3 Uncertainty in a measurement')
import math
bad=0
def chk(name,calc,book,dp):
    global bad
    ok=round(calc+1e-9,dp)==book; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}')
mean=lambda v:sum(v)/len(v)
hr=lambda v:(max(v)-min(v))/2
pc=lambda u,v:u/v*100
chk('Text fractional',1/64,0.016,3); chk('Text %',pc(1,64),1.6,1)
chk('Ex thermometer',pc(.5,36),1.4,1); chk('Ex ruler',pc(1,24),4.2,1); chk('Ex ammeter',pc(.01,.35),2.9,1)
chk('Ex voltmeter',.01*6.35+.02,0.08,2)
t=[1.34,1.38,1.28,1.35,1.31]; chk('Ex trolley mean',mean(t),1.332,3); chk('Ex trolley half range',hr(t),0.05,2); chk('Ex trolley %',pc(hr(t),mean(t)),3.8,1)
chk('Ex T',26.4/40,0.660,3); chk('Ex T unc',.2/40,0.005,3); chk('Ex 40 osc %',pc(.2,26.4),0.76,2); chk('Ex 1 osc %',pc(.2,26.4/40),30,0)
chk('Ex range 1 A',pc(.02,.6),3,0); chk('Ex range 5 A',pc(.1,.6),17,0)
chk('Text subtraction',20.4-18.9,1.5,1); chk('Ex density /1e3',50.7e-3/((52.0-45.5)*1e-6)/1e3,7.8,1)
chk('Ex spring low',25*.95,23.75,2); chk('Ex spring high',25*1.05,26.25,2); chk('Ex spring % diff',pc(1.1,25),4.4,1)
ov=lambda a,da,b,db:abs(a-b)<=da+db
print('Fig P overlaps:',ov(25,1.25,26.1,.6),' Q overlaps:',ov(25,1.25,27.6,.5))
o={'A':.03,'B':.07,'C':.10,'D':.37}; u=.015*4.80+.03
print('Q1 correct options:',[k for k,v in o.items() if round(u,2)==v]); chk('Q1 A digits only',3*.01,.03,2); chk('Q1 B percentage only',.015*4.8,.07,2); chk('Q1 D digits as tenths',.015*4.8+.3,.37,2)
s={'A':(1,.01),'B':(15,.01),'C':(50,.1),'D':(200,1)}; r={k:pc(d,n*.26) for k,(n,d) in s.items()}
print('Q2 percentages:',{k:round(v,2) for k,v in r.items()},'smallest:',min(r,key=r.get))
f=[8.42,8.35,8.51,8.46,8.38]; chk('Q3a mean',mean(f),8.42,2); chk('Q3b half range',hr(f),0.08,2); chk('Q3b %',pc(hr(f),mean(f)),0.95,2)
p=mean(f)/4; chk('Q3d prediction',p,2.11,2); chk('Q3d prediction unc',hr(f)/4,0.02,2); chk('Q3d % difference',pc(2.21-p,p),5,0); chk('Q3d % unc',pc(.05,2.21),2.3,1)
print('Q3d agree:',ov(p,hr(f)/4,2.21,.05))
g=[33.42,33.18,33.61,33.30]; T=mean(g)/25; chk('Q4a mean',mean(g),33.38,2); chk('Q4a half range',hr(g),0.215,3); chk('Q4a %',pc(hr(g),mean(g)),0.64,2)
chk('Q4b T',T,1.335,3); chk('Q4b unc',hr(g)/25,0.009,3); chk('Q4c quarter turn %',pc(hr(g)/100,mean(g)/100),0.64,2); chk('Q4d one',pc(.2,T),15,0); chk('Q4d 25',pc(.2,mean(g)),0.6,1); chk('Q4e T',33/25,1.32,2); chk('Q4e change',T-33/25,0.015,3)
D=43.4-38.6; chk('Q5a distance',D,4.8,1); chk('Q5b %',pc(1,D*10),2.1,1); chk('Q5c spacing',D*10/8,6.0,1); chk('Q5c unc',1/8,0.13,2)
P=4.02*11.5; k=.350*4.19e3; chk('Q6a power',P,46.2,1); chk('Q6b rise',P*120/k,3.78,2); chk('Q6c with 46 W',46*120/k,3.76,2); chk('Q6c 2 sf',46*120/k,3.8,1); chk('Q6d change %',pc(4-P*120/k,P*120/k),6,0)
a=.01*84.6+.3; b=.01*.08+.03
chk('Q7b unc mA',a,1.1,1); chk('Q7b unc A',b,0.03,2); chk('Q7c %',pc(a,84.6),1.4,1); chk('Q7c % 19.99 A',pc(b,.08),39,0); chk('Q7d 1 A',pc(20,84.6),24,0); chk('Q7d 100 mA',pc(2,84.6),2.4,1)
for F,x,e,q in ((2,18.2,3.6,.56),(4,21.7,7.1,.56),(6,25.6,11.0,.55),(8,29.2,14.6,.55),(10,32.6,18.0,.56)): chk(f'Q8 extension {F} N',x-14.6,e,1); chk(f'Q8 ratio {F} N',F/(x-14.6),q,2)
m=52.36-51.84; chk('Q9b mass',m,0.52,2); chk('Q9b energy /1e4',m*1e-3*42e6/1e4,2.18,2); chk('Q9b power',m*1e-3*42e6/300,73,0); chk('Q9d with zero error',(52.31-51.79)*1e-3*42e6/300,73,0); print('Q9e mass ratio',30/5.0)
chk('Q10a % diff',pc(.04,1.52),2.6,1); chk('Q10b unc',.03*1.48,0.044,3); chk('Q10b low',1.48*.97,1.44,2); chk('Q10b high',1.48*1.03,1.52,2)
B=[1.45,1.46,1.45,1.44]; chk('Q10d mean',mean(B),1.45,2); chk('Q10d half range',hr(B),0.01,2); chk('Q10d %',pc(hr(B),mean(B)),0.7,1)
print('Q10 A agrees:',ov(1.48,.03*1.48,1.52,.02),' B agrees:',ov(mean(B),hr(B),1.52,.02))
n=math.ceil(.15/.005/1.4); print('Challenge n:',n,'(book 22)'); chk('Challenge b',pc(.15,15*1.4),0.71,2); chk('Challenge c limit',.005*21,0.105,3); chk('Challenge c %',pc(.01,21),0.05,2)
print('differences in this section:', bad); total += bad


# ===================== 1.4 Combining uncertainties
print('\n===== 1.4 Combining uncertainties')
import math
bad=0
def ck(name,got,book,tol):
    global bad; ok=abs(got-book)<=tol; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book:g}')
pc=lambda u,v:u/v*100
pi=math.pi
print('Worked examples')
ck('ex1 rise',27.0-21.5,5.5,1e-9); ck('ex1 %',pc(.5+.5,27.0-21.5),18,.5); ck('ex1 single %',pc(.5,21.5),2,.5)
R=4.62/.35; pR=pc(.05,4.62)+pc(.01,.35); ck('ex2 R',R,13.2,.05); ck('ex2 %',pR,3.9,.05); ck('ex2 abs',R*pR/100,.5,.05)
rho=lambda m,d:m/(4/3*pi*(d/20)**3)
r=rho(8.37,12.7); pr=pc(.01,8.37)+3*pc(.1,12.7)
ck('ex3 density',r,7.80,.005); ck('ex3 %',pr,2.5,.05); ck('ex3 d^3 %',3*pc(.1,12.7),2.36,.005); ck('ex3 abs',r*pr/100,.2,.05)
hi,lo=rho(8.38,12.6),rho(8.36,12.8); ck('ex4 max',hi,8.00,.005); ck('ex4 min',lo,7.61,.005); ck('ex4 half diff',(hi-lo)/2,.2,.05)
E=1.20e4*2.50/(pi*(.23e-3)**2); pE=4+.2+2*pc(.01,.46)
ck('ex5 E/1e11',E/1e11,1.81,.005); ck('ex5 %',pE,8.5,.05); ck('ex5 abs',E*pE/1e13,.15,.005); ck('ex5 largest',E*(1+pE/100)/1e11,1.96,.005); assert E*(1+pE/100)<2.0e11
print('Exercise 1D')
c={'A':2.0,'B':.5,'C':2*1.4,'D':2.5}; print('Q1',c,'key',max(c,key=c.get)); assert max(c,key=c.get)=='C'
o={'A':.5*(3-2),'B':.5*(2+3),'C':2+3,'D':2*(2+3)}; print('Q2 options from (subtract, correct, no root, times 2):',o); assert list(o.values())==[.5,2.5,5,10]
pV=2*pc(.1,28.4)+pc(.05,1.85); V=pi*.0284**2/4*1.85e-3; rh=3.16e-3/V; pt=pV+pc(.01,3.16)
ck('Q3a',pV,3.4,.05); ck('Q3b V/1e-6',V*1e6,1.17,.005); ck('Q3b density',rh,2700,5); ck('Q3b %',pt,3.7,.05); ck('Q3b abs',rh*pt/100,100,5); ck('Q3c stack %',pc(.05,18.5),.27,.005)
t=[1.84,1.79,1.87,1.82,1.83]; mt=sum(t)/5; hr=(max(t)-min(t))/2; A=2*1.2/mt**2; pA=pc(.002,1.2)+2*pc(hr,mt)
ck('Q4a mean',mt,1.83,1e-6); ck('Q4a %',pc(hr,mt),2.2,.05); ck('Q4b a',A,.717,.0005); ck('Q4b %',pA,4.5,.05); ck('Q4b abs',A*pA/100,.03,.005); ck('Q4c top',A*(1+pA/100),.75,.005); ck('Q4c % diff',pc(.8-A,A),12,.5); ck('Q4c % diff of 0.80',pc(.8-A,.8),10,.5)
x=168-152; k=2/(x/1000); ck('Q5b k',k,125,1e-6); ck('Q5b %',pc(2,x)+1,13.5,1e-6); xm=2/.04; ck('Q5c x/mm',xm,50,1e-6); ck('Q5c F',k*xm/1000,6.25,1e-6)
dT=36.0-19.5; cc=11.8*4.15*300/(.998*dT); ps=[pc(.1,11.8),pc(.05,4.15),pc(.001,.998),pc(1,dT)]
ck('Q6a',ps[3],6.1,.05); ck('Q6b c',cc,892,.5); ck('Q6b %',sum(ps),8.2,.05); ck('Q6b abs',cc*sum(ps)/100,73,.5); ck('Q6c %',sum(ps[:3])+ps[3]/2,5,.5)
s=104/(pi*.12e-3*1480**4); p7=3.5+1.7+8; ck('Q7a',p7,13.2,1e-6); ck('Q7b',s*1e8,5.75,.005); ck('Q7b abs',s*p7*1e6,.76,.005); ck('Q7d low',s*(1-p7/100)*1e8,5.0,.05); ck('Q7b 2 sf',round(s*1e8,1),5.7,1e-9); ck('Q7d high',s*(1+p7/100)*1e8,6.5,.05)
l=lambda W,s,D:W/8*s*1e-6/D*1e9
L=l(21.5,.40,1.80); p8=pc(.5,21.5)+pc(.02,.4)+pc(.01,1.8); hi,lo=l(22,.42,1.79),l(21,.38,1.81)
ck('Q8a',L,597,.5); ck('Q8b %',p8,7.9,.05); ck('Q8b abs',L*p8/100,47,.5); ck('Q8c max',hi,645,.5); ck('Q8c min',lo,551,.5); ck('Q8c half',(hi-lo)/2,47,.5); assert lo<633<hi and L*(1-p8/100)<633<L*(1+p8/100)
vx,vy=math.sqrt(2.1e11/7.85e3),math.sqrt(7e10/2.7e3); ck('Q9 X',vx/1e3,5.17,.005); ck('Q9 Y',vy/1e3,5.09,.005); ck('Q9 X %',pc(vx-5000,vx),3,.5); ck('Q9 Y %',pc(vy-2500,vy),51,.5); ck('Q9b %',pc(vy-5000,vy),2,.5)
f=lambda u,v:1/(1/u+1/v)
F=f(30,45); p1=pc(.5,30)+pc(.5,45)+pc(1,75); ck('Ch a f',F,18,1e-6); ck('Ch a %',p1,4.1,.05); ck('Ch a abs',F*p1/100,.7,.05)
hi,lo=f(30.5,45.5),f(29.5,44.5); ck('Ch b max',hi,18.26,.005); ck('Ch b min',lo,17.74,.005); ck('Ch b half',(hi-lo)/2,.26,.005)
du,dv=pc(.5,30)/100/30,pc(.5,45)/100/45; ck('Ch d',(du+dv)*F*F,.26,.005); ck('Ch d %',pc(du+dv,1/F),1.4,.05)
print('differences in this section:', bad); total += bad


# ===================== 1.5 Uncertainties and graphs
print('\n===== 1.5 Uncertainties and graphs')
import math, re, pathlib
bad=0
def ck(name,got,book,tol):
    global bad; ok=abs(got-book)<=tol; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book:g}')
pi=math.pi; src=(pathlib.Path(__file__).parent/'build.py').read_text(encoding='utf-8')
pts=lambda n:eval(re.search(rf'^{n}=(\[.*?\])$',src,re.M).group(1))
def fit(P):
    n=len(P); a=sum(p[0] for p in P)/n; b=sum(p[1] for p in P)/n
    m=sum((x-a)*(y-b) for x,y in P)/sum((x-a)**2 for x,_ in P); return m,b-m*a
def worst(P,e):
    S=[]
    for i,(x1,y1) in enumerate(P):
        for j,(x2,y2) in enumerate(P[i+1:],i+1):
            for s in (1,-1):
                m=(y2+s*e-y1+s*e)/(x2-x1); c=y1-s*e-m*x1
                if all(abs(y-m*x-c)<=e+1e-9 for x,y in P): S.append((m,c,i,j))
    return max(S),min(S)
print('Worked examples')
G=(38-23)/(8-2); ck('ex6 gradient',G,2.5,1e-9); ck('ex6 k',1/(G/100),40,1e-9); ck('ex6 L0',38-G*8,18,1e-9)
print('   ex6 residuals',[round(y-G*x-18,2) for x,y in eval(re.search(r"def f15_len.*?pts=(\[.*?\])",src,re.S).group(1))])
h=[.180/4,.411/9,.722/16]; ck('ex8 a',h[0],.0450,5e-5); ck('ex8 b',h[1],.0457,5e-5); ck('ex8 c',h[2],.0451,5e-5); assert (max(h)-min(h))/min(h)<.02
V=pts('V15'); S,W=worst(V,.2); print('   steepest bars',S[2]+1,S[3]+1,'shallowest bars',W[2]+1,W[3]+1); assert (S[2],S[3],W[2],W[3])==(0,5,1,5)
ck('ex9 steepest',S[0],.57,1e-6); ck('ex9 shallowest',W[0],.45,1e-6); B=(S[0]+W[0])/2; ck('ex9 best',B,.51,1e-6); ck('ex9 least-squares gradient',fit(V)[0],.51,.005); ck('ex9 %',(S[0]-B)/B*100,12,.5)
ck('ex10 steepest c',S[1],.88,1e-6); ck('ex10 shallowest c',W[1],1.20,1e-6); ck('ex10 steepest c read to half a square',round(S[1]/.05)*.05,.90,1e-9); ck('ex10 best c',(.90+1.20)/2,1.05,1e-9); ck('ex10 least-squares c',fit(V)[1],1.05,.02); ck('ex10 abs',(1.20-.90)/2,.15,1e-9)
m=(V[5][1]-.2-V[0][1]-.2)/5; miss=abs(V[0][1]+.2+m*1-V[1][1]); print('   first-top to last-bottom line misses bar 2 by',round(miss-.2,3)); assert miss>.2
ck('ex11 F',.85*B,.43,.005); p=1.2+(S[0]-B)/B*100; ck('ex11 %',p,13,.5); ck('ex11 abs',.85*B*p/100,.06,.005)
print('Exercise 1E')
lam=lambda E:1/math.sqrt(E)
Es=[1,2,4,9]; o={'A':[lam(E)/math.sqrt(E) for E in Es],'B':[lam(E)*E for E in Es],'C':[lam(E)**2*E for E in Es],'D':[1/lam(E)/E for E in Es]}
good=[k for k,v in o.items() if max(v)-min(v)<1e-9]; print('Q1 y/x constant only for',good); assert good==['C']
k0,c0,F0,F1,F2=2.5,18,2,3,8; L1,L2=c0+k0*F1,c0+k0*F2; g=(L2-L1)/(F2-F1)
o={'A':L1-F1/g,'B':L1-(F1-F0)*g,'C':L1-F1*g,'D':L2-F1*g}; print('Q2',o,'true',c0,'; value at drawn axis',c0+k0*F0); assert [k for k,v in o.items() if abs(v-c0)<1e-9]==['C'] and o['B']==c0+k0*F0
g=2.4/(5-.8); ck('Q3b gradient',g,.571,.0005); ck('Q3b m',1/g,1.75,1e-6); ck('Q3c',-g*.8,-.46,.005)
v=[.80,1.14,1.38,1.61]; r=[a/math.sqrt(n) for n,a in enumerate(v,1)]; print('   v/sqrt n',[round(x,3) for x in r]); ck('Q4a spread %',(max(r)-min(r))/min(r)*100,1,.5); ck('Q4b k',sum(r)/4,.80,.005)
ck('Q4c',1.32*60,79,.5); ck('Q4c',.95*120,114,.01); ck('Q4c %',(.95*120/(1.32*60)-1)*100,44,.5); a,b=1.32*math.sqrt(60),.95*math.sqrt(120); ck('Q4d',a,10.2,.05); ck('Q4d',b,10.4,.05); ck('Q4d %',(b/a-1)*100,2,.5)
L=lambda f:340/4/f-.03
ck('Q5a L200',L(200),.395,1e-6); ck('Q5a L500',L(500),.14,1e-6); ck('Q5a',L(200)*200,79,.1); ck('Q5a',L(500)*500,70,.1); ck('Q5a %',(79/70-1)*100,13,.5); ck('Q5a 800',L(800)*800,61,.1)
ck('Q5c 1/600 (e-3)',1e3/600,1.7,.05); st=(5-1.25)/3; print('   equal 1/f steps give',[round(1e3/(1.25+i*st)) for i in range(4)]); ck('Q5c third',1e3/3.75,267,.5)
P=pts('S15'); S,W=worst(P,.06); print('   steepest bars at',P[S[2]][0],P[S[3]][0],'shallowest at',P[W[2]][0],P[W[3]][0]); assert (S[2],S[3],W[2],W[3])==(1,5,0,4)
print('   smallest gap from other bar ends:',[round(sorted(.06-abs(y-m*x-c) for x,y in P)[2],3) for m,c in (S[:2],W[:2])],'s^2 (1 small square = 0.02)')
ck('Q6b steepest',S[0],1.75,1e-6); ck('Q6b shallowest',W[0],1.40,1e-6); B=(S[0]+W[0])/2; ck('Q6c best',B,1.58,.0051); ck('Q6 least-squares gradient',fit(P)[0],1.58,.02); u=(S[0]-W[0])/2; ck('Q6c %',u/B*100,11,.5)
ck('Q6c low tolerance',(1.70-1.45)/(1.70+1.45)*100,8,.5); ck('Q6c high tolerance',(1.80-1.35)/(1.80+1.35)*100,14,.5)
k=4*pi**2/B; ck('Q6d k',k,25,.5); ck('Q6d abs',k*u/B,3,.5); ck('Q6e c1',S[1],-.005,1e-6); ck('Q6e c2',W[1],.14,1e-6); ck('Q6e m0',(S[1]+W[1])/2/B,.04,.005)
S2,W2=worst(P[:-1],.06); print('Q6f without last point: steepest',round(S2[0],3),'shallowest',round(W2[0],3),'best',round((S2[0]+W2[0])/2,3)); assert S2[0]>S[0]+.05 and abs(W2[0]-W[0])<1e-9
vs=[8,12,16,20,24,28]; d=[10.5,18.6,30.4,43.0,59.5,76.7]; q=[round(a/b,2) for a,b in zip(d,vs)]; print('   d/v',q); assert [y for _,y in pts('D15')]==q
m,c=fit(list(zip(vs,q))); ck('Q7d intercept',c,.71,.005); ck('Q7e gradient',m,.073,.0005); ck('Q7e a',1/(2*.073),6.8,.06); ck('Q7e a from least squares',1/(2*m),6.85,.35); ck('Q7e read-off',(2.90-.71)/30,.073,1e-6); ck('Q7f',.71+2*.073*15,2.90,.005)
T=lambda x:2.01*x+.08; g=(T(1)-T(.5))/.5; ck('Q8a',g,2.01,1e-6); ck('Q8b g',4*pi**2/g**2,9.8,.05); ck('Q8b range',4*pi**2/2.05**2,9.4,.05); ck('Q8b range',4*pi**2/1.97**2,10.2,.05); ck('Q8c',T(1)-g,.08,1e-6)
f2=fit([(x,2*pi*math.sqrt((x*x+.03)/9.81)) for x in (.5,.6,.7,.8,.9,1)]); print('   Q8d alternative, l too small by 3 cm: gradient',round(f2[0],3),'intercept',round(f2[1],3),'g',round(4*pi**2/f2[0]**2,2)); assert f2[0]<2.006 and f2[1]>0
ck('Q10a',12.4,12.4,0); s=21.2-12.4; ck('Q10b spring',s,8.8,1e-6); ck('Q10b hook',12.4-s,3.6,1e-6); one=lambda F:12.4+1.5*F; two=lambda F:12+(14.6+1.5*F-10)/2*4
ck('Q10 right-scale intercept',two(0),21.2,1e-6); ck('Q10 one at 6 N',one(6),21.4,1e-6); ck('Q10 two at 6 N',two(6),39.2,1e-6); ck('Q10c',(one(6)-one(0))/6,1.5,1e-6); ck('Q10c',(two(6)-two(0))/6,3.0,1e-6)
P=pts('P15')[:6]; k=sum(x*y for x,y in P)/sum(x*x for x,_ in P)*1e3; ck('Q11b k (fit through origin)',k,160,1); print('   residuals / N',[round(y-.16*x,2) for x,y in P],'then',[round(y-.16*x,2) for x,y in pts('P15')[6:]]); ck('Q11c % diff',(160/150-1)*100,6.7,.05); ck('Q11d bar N',2*.05*6.0,.60,1e-9); ck('Q11d squares',2*.05*6.0/.2,3,1e-9)
b=(6.4+5.4)/2; ck('Ch a v',2/(b*1e-3),339,.5); ck('Ch a %',.5/b*100,8.5,.05); ck('Ch a abs',2/(b*1e-3)*.5/b,30,2); ck('Ch b best',25.1-b*4,1.5,1e-6); ck('Ch b steep',25.1-6.4*4,-.5,1e-6); ck('Ch b shallow',25.1-5.4*4,3.5,1e-6)
print('differences in this section:', bad); total += bad


# ===================== 1.6 Estimation and orders of magnitude
print('\n===== 1.6 Estimation and orders of magnitude')
import math
bad=0
def ck(name,calc,book,sf):
    global bad
    ok=float(f'{calc:.{sf-1}e}')==float(f'{book:.{sf-1}e}'); bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name:<44} calc {calc:.5g}   book {book:.{sf}g}')
def true(name,cond):
    global bad
    bad+=not cond; print(f'{"ok  " if cond else "DIFF"} {name}')
def lead(v): return v/10**math.floor(math.log10(v))
def om(name,v,n):
    # a leading figure between 2.5 and 6 would make the nearest power arguable
    true(f'{name}: {v:.3g} -> 10^{n}, leading figure {lead(v):.2f}',round(math.log10(v))==n and not 2.5<lead(v)<6)
e,g,me=1.60e-19,9.81,9.11e-31

print('--- teaching pages')
om('watch out: 8.8e-6',8.8e-6,-5)
for n,v,k in (('proton diameter',1.7e-15,-15),('atom',1e-10,-10),('bacterium 1 um',1e-6,-6),('paper',1e-4,-4),('person',1.7,0),('Everest',8849,4),('Earth diameter',2*6.37e6,7),('Earth-Sun',1.50e11,11)): om(n,v,k)
ck('table: day / s',24*3600,9e4,1); ck('table: year / s',365*24*3600,3e7,1); ck('table: 70 mph / m s-1',70*1609/3600,30,1)
ck('Ex heel pressure / Pa',70*g/1e-2**2,7e6,1); om('Ex heel',70*g/1e-4,7)
clip=math.pi*0.50e-3**2*0.10*7800
ck('Ex paper clip / kg',clip,6.1e-4,2); ck('Ex paper clip, 1 mm2 = 1e-3 m2',math.pi*0.50**2*1e-3*0.10*7800,0.61,2)
ck('Ex apple weight / N',0.10*g,0.98,2); ck('Ex apple upthrust / N',1.2*1.0e-4*g,1.2e-3,2); ck('Ex apple ratio',1.2*1.0e-4/0.10,1.2e-3,2)
ck('Ex Sun/Earth diameter ratio',1.3e6**(1/3),109,3); ck('  check with data sheet radii, volume ratio',(6.96e8/6.37e6)**3,1.3e6,2)

print('--- Exercise 1F')
o={'A':20/0.10,'B':20/(0.10*1e-3),'C':20/(0.10*1e-6),'D':20/(0.10*1e-9)}
for k,n in zip('ABCD',(2,5,8,11)): om(f'Q1 {k}',o[k],n)
E=3e20*e
ck('Q2 energy / J',E,48,2); ck('Q2 height / m',E/(0.4*g),12,2)
for k,v,n in (('A (grams)',E/(400*g),-2),('B',E/(0.4*g),1),('C (MeV)',3e20*1.6e-13/(0.4*g),7),('D (eV)',3e20/(0.4*g),20)): om(f'Q2 {k}',v,n)
true('Q2 same order for 0.2 to 1.0 kg',all(round(math.log10(E/(k*g)))==1 for k in (0.2,0.3,0.45,0.6,1.0)))
r=6.2e14
ck('Q3 ratio of radii',r**(1/3),8.5e4,2)
for k,v,n in (('A',r**(1/3),5),('B (square root)',r**.5,7),('C (no root)',r,15),('D (cube)',r**3,44)): om(f'Q3 {k}',v,n)
W1,F1=me*g,e*1.5e4
ck('Q4a weight / N',W1,8.9e-30,2); ck('Q4a electric force / N',F1,2.4e-15,2); ck('Q4a ratio',F1/W1,3e14,1)
W2,F2=2.0e-15*g,3.2e-19*1.5e4
ck('Q4b weight / N',W2,2.0e-14,2); ck('Q4b electric force / N',F2,4.8e-15,2); ck('Q4b ratio',W2/F2,4,1)
ck('Q5a / m',(640-150)/4.9,100,3); true('Q5c 92 and 100 both 10^2',round(math.log10(92))==round(math.log10(100))==2)
t=(600+8*110)*g
ck('Q6a / N',t,1.45e4,3); om('Q6b',t,4)
k1,k2=11e-3/0.500**3,1.1/50.0**3
ck('Q7a k / m-2',k1,0.088,2); om('Q7a',k1,-1); ck('Q7b k / cm-2',k2,8.8e-6,2); om('Q7b',k2,-5); ck('Q7c k2 in m-2',k2/1e-2**2,0.088,2)
ck('Q8a / J',0.3*4200*80,1.0e5,2); om('Q8a',0.3*4200*80,5)
for a,b in ((0.2,75),(0.2,95),(0.4,75),(0.4,95)): om(f'Q8a with {a} kg, {b} K',a*4200*b,5)
ck('Q8b supplied / J',3.0e3*55,1.65e5,3); true('Q8b supplied > minimum',3.0e3*55>0.4*4200*95)
area=4*math.pi*6.37e6**2; wt=1.01e5*area; mass=wt/g; n=mass/4.8e-26; b=5e-4*1.2/4.8e-26
ck('Challenge a area',area,5.10e14,3); ck('Challenge a weight',wt,5.15e19,3); ck('Challenge a mass',mass,5.25e18,3)
ck('Challenge a molecules',n,1.1e44,2); om('Challenge a',n,44); ck('Challenge b',b,1.25e22,3); om('Challenge b',b,22)
ck('Challenge c fraction',b/n,1.1e-22,2); ck('Challenge c',b*b/n,1.4,2)
print('differences in this section:', bad); total += bad


# ===================== Mixed exercise
print('\n===== Mixed exercise')
import math,re
from fractions import Fraction as Fr
pi=math.pi; bad=0
def ck(name,got,book,tol):
    global bad; ok=abs(got-book)<=tol*(1+1e-9); bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book:g}')
def true(name,cond):
    global bad; bad+=not cond; print(f'{"ok  " if cond else "DIFF"} {name}')
def key(n,opts,right,book):
    global bad; hits=[k for k,v in opts.items() if v==right]; ok=hits==[book]; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} Q{n} options {opts} | correct {hits} | book {book}')
pc=lambda u,v:u/v*100
half=lambda x:(max(x)-min(x))/2
mean=lambda x:sum(x)/len(x)
power=lambda v:round(math.log10(v))
yr=365*24*3600

v=38e-3/yr; ck('Q1 speed / nm/s',v*1e9,1.20,.005); ck('Q1 % ',pc(2,38),5.3,.05); ck('Q1 abs / nm/s',v*1e9*2/38,.06,.005)
key(1,{'A':(round(38/yr*1e6,2),round(2/yr*1e6,2),'um'),'B':(round(v*1e9,2),round(2e-3/yr*1e9,2),'nm'),'C':(round(v*1e9,2),2.0,'nm'),'D':(round(38e6/(365*24*60),1),round(2e6/(365*24*60),1),'nm')},(1.2,.06,'nm'),'B')

a,b,c=pc(.1,1.2),pc(.5,40),pc(.2,8)
ck('Q2 rho %',a,8.3,.05); ck('Q2 r %',2*b,2.5,1e-9); ck('Q2 v %',3*c,7.5,1e-9)
key(2,{'A':round(2*b+3*c),'B':round(a+b+c),'C':round(a+2*b+3*c),'D':round(3*(a+b+c))},round(a+2*b+3*c),'C')

# base units as (kg, m, s, K, mol)
mul=lambda *u:tuple(map(sum,zip(*u))); inv=lambda u:tuple(-x for x in u)
Pa=(1,-1,-2,0,0); m3=(0,3,0,0,0); K=(0,0,0,1,0); mol=(0,0,0,0,1)
grad=mul(Pa,m3,inv(K))
key(3,{'A':('g*n',mul(grad,mol)),'B':('g',grad),'C':('g/n',(1,2,-3,-1,-1)),'D':('g/n',(1,2,-2,-1,-1))},('g/n',mul(grad,inv(mol))),'D')

rho,beaker=.9,50.; M1,M2=(beaker+rho*V+2 for V in (20,60)); g=round((M2-M1)/40,9); c0=round(M1-20*g,9)
key(4,{'A':(rho,beaker),'B':(rho,beaker+2),'C':('greater',beaker),'D':('greater',beaker+2)},(g,c0),'B')

E=1.2*yr
key(5,{'A':power(E/3.6e6),'B':power(E/6e4),'C':power(E/3600),'D':power(E)},1,'A')
ck('Q5 kW h',E/3.6e6,10,.6); true('Q5 60 to 80 beats/min give the same power',all(power(1.2*n*365*24*60/3.6e6)==1 for n in (60,70,80)))

Q=4.5*3600; E=Q*3.85; m=[.022,.021,.022,.023]
ck('Q6a',Q,1.62e4,1); ck('Q6b J',E,6.24e4,50); ck('Q6b kW h',E/3.6e6,.0173,5e-5); ck('Q6c mean',mean(m),.022,1e-12); ck('Q6c %',pc(half(m),mean(m)),4.5,.05); ck('Q6d',E/3.6e6/.022*100,79,.5)

vol=25*10*1.5; E=vol*1000*4200
ck('Q7a volume',vol,375,1e-9); ck('Q7a J',E,1.6e9,.05e9); true('Q7a every accepted size gives 10^9',all(power(25*w*d*4.2e6)==9 for w in (8,10,15) for d in (1,1.5,2)))
ck('Q7b kW h',E/3.6e6,440,5); ck('Q7b cost',440*.3,130,5); ck('Q7b factor',130/10,13,.01); true('Q7b smallest accepted pool still costs more than 10 pounds',25*8*1*4.2e6/3.6e6*.3>10); ck('Q7c %',pc(1,1),100,0)

C=pi*318
ck('Q8a',1/318,.0031,5e-5); ck('Q8b mm',C,999,.5); ck('Q8b abs',pi*1,3,.5); ck('Q8c 5 m',pc(1,5),20,1e-9); ck('Q8c 100 m',pc(1,100),1,1e-9); ck('Q8d first wheel',64*C/1000,64,.1); ck('Q8d % diff',pc(67-64*C/1000,64*C/1000),5,.5)

t=[31.58,31.70,31.62,31.66]; T=mean(t)/20; g=4*pi**2*.6/T**2; p=pc(.002,.6)+2*pc(half(t),mean(t))
ck('Q9a period',mean(t)/20,1.58,.005); ck('Q9a swings',30.05/1.58,19.0,.05); ck('Q9b mean',mean(t),31.64,1e-9); ck('Q9b half range',half(t),.06,1e-9); ck('Q9c T',T,1.582,1e-9); ck('Q9c g',g,9.46,.005)
ck('Q9d D %',pc(.002,.6),.33,.005); ck('Q9d T %',pc(half(t),mean(t)),.19,.001); ck('Q9d total',p,.71,.005); ck('Q9d abs',g*p/100,.07,.005); ck('Q9e low',9.46-.07,9.39,1e-9); ck('Q9e high',9.46+.07,9.53,1e-9)
t0=20*2*pi*math.sqrt(.6/9.81); ck('Q9e time',t0,31.1,.05); ck('Q9e difference',mean(t)-t0,.6,.05)

D=[6,8,10,12]; t=[121,50.2,26.3,14.9]; s2=[a*b**2 for a,b in zip(t,D)]; s3=[a*b**3 for a,b in zip(t,D)]
for x,y in zip(s2,[4360,3210,2630,2150]): ck('Q10a tD^2',x,y,5)
for x,y in zip(s3,[2.61,2.57,2.63,2.57]): ck('Q10a tD^3 /1e4',x/1e4,y,.0051)
ck('Q10a tD^2 ratio',max(s2)/min(s2),2,.05); ck('Q10a tD^3 spread %',pc(max(s3)-min(s3),mean(s3)),2,.5)
d=(mean(s3)/60)**(1/3); ck('Q10b',3*pc(.1,6),5.0,.001); ck('Q10c mean /1e4',mean(s3)/1e4,2.60,.005); ck('Q10c D^3',mean(s3)/60,433,.5); ck('Q10c D',d,7.6,.05); true('Q10c any one row gives 7.5 or 7.6',all(round((x/60)**(1/3),1) in (7.5,7.6) for x in s3))
ck('Q10d %',3*pc(.1,7.6),3.9,.05); ck('Q10d % unrounded',3*pc(.1,d),4.0,.05); ck('Q10d s',.6*3*pc(.1,d),2.4,.05); ck('Q10d needed %',pc(1,60)/3,.56,.005); ck('Q10d needed mm',d*pc(1,60)/300,.04,.005)

t2=.38e3/2**5; u2=.01e3/32; vol=5.6e-3/1250; t3=vol/(1.5*.3)*1e6; ps=[pc(.1,5.6),pc(.002,1.5),pc(.001,.3),1]
ck('Q11b',t2,11.9,.05); ck('Q11b abs',u2,.3,.05); ck('Q11c volume',vol,4.48e-6,1e-12); ck('Q11c',t3,9.96,.005)
for n,x,y in zip(['mass','length','width'],ps,[1.8,.13,.33]): ck('Q11d '+n,x,y,.05)
ck('Q11d total',sum(ps),3.3,.05); ck('Q11d total from rounded values',1.8+.13+.33+1,3.3,.05); ck('Q11e %',pc(u2,t2),2.6,.05)
ck('Q11e low 2',t2-u2,11.6,.05); ck('Q11e high 2',t2+u2,12.2,.05); ck('Q11e low 3',t3*(1-sum(ps)/100),9.6,.05); ck('Q11e high 3',t3*(1+sum(ps)/100),10.3,.05); ck('Q11e maker low',10*.95,9.5,1e-9); ck('Q11e maker high',10*1.05,10.5,1e-9)

t=[.71,.66,.98]; ck('Q12 mean',mean(t),.78,.005); ck('Q12 speed',2/mean(t),2.5532,5e-5); ck('Q12 mean without 0.98',mean(t[:2]),.685,1e-9); ck('Q12 speed without 0.98',2/.685,2.9,.05); ck('Q12 % one',pc(.2,.7),30,2); ck('Q12 % ten',pc(.2,7),3,.2); ck('Q12 tape %',pc(1,200),.5,1e-9)

R=[(.25,[54,62,59,57],58),(.2,[70,78,75,73],74),(.167,[84,92,91,85],88)]
for r,x,y in R: ck(f'Q13a mean {r}',mean(x),y,1e-9); ck(f'Q13a half range {r}',half(x),4,1e-9)
ck('Q13a 1/r',1/.2,5.0,1e-9); ck('Q13a 1/r',1/.167,5.99,.005)
pts=[(1,16),(2,30),(3,46),(4,58),(5,74),(6,88)]
# the extreme gradients found from every pair of bar ends, not from the answer
ends=[(x,y+e) for x,y in pts for e in (-4,4)]
fits=[]
for i,(x1,y1) in enumerate(ends):
    for x2,y2 in ends[i+1:]:
        if x2>x1:
            m=Fr(y2-y1,x2-x1)
            if all(abs(m*(x-x1)+y1-y)<=4 for x,y in pts): fits.append(m)
hi,lo=float(max(fits)),float(min(fits)); best=(hi+lo)/2
ck('Q13c steepest',hi,16.0,1e-9); ck('Q13c shallowest',lo,12.8,1e-9); ck('Q13c best',best,14.4,1e-9); ck('Q13c %',pc(hi-best,best),11,.5)
ck('Q13c tolerance low %',pc(15.7-13.1,28.8),9,.05); ck('Q13c tolerance high %',pc(16.3-12.5,28.8),13,.25)
gam=lambda m:m*1e-6*1000*9.81/2; ck('Q13d',gam(best),.071,5e-4); ck('Q13d low',gam(14.1),.069,5e-4); ck('Q13d high',gam(14.8),.073,5e-4)

g,w=(6.5-2)/500,(6.4-2.1)/500; pg=pc(g-w,g); A=96; rho=1/(g*A); m0,mw=2/g-100,2.1/w-100; tot=pg+pc(.1,12)+pc(.1,8)
ck('Q14b best',g,.0090,1e-9); ck('Q14b worst',w,.0086,1e-9); ck('Q14b %',pg,4.4,.05)
ck('Q14c best',m0,122,.5); ck('Q14c worst',mw,144,.5); ck('Q14c difference',mw-m0,22,.5); ck('Q14c intercept',2-100*g,1.1,1e-9); ck('Q14c intercept worst',2.1-100*w,1.24,1e-9)
ck('Q14d g/cm^3',rho,1.16,.005); ck('Q14d kg/m^3',rho*1000,1160,5); ck('Q14d 12.0 %',pc(.1,12),.83,.005); ck('Q14d 8.0 %',pc(.1,8),1.25,1e-9); ck('Q14d total',tot,6.5,.05); ck('Q14d abs',.065*1160,75,.5); ck('Q14d abs unrounded, to 1 sf',rho*10*tot,80,5)
box=[(150,2.5),(250,3.3),(350,4.3),(450,5.2),(550,6.0)]
n=5; mx=mean([x for x,_ in box]); my=mean([y for _,y in box]); ls=sum((x-mx)*(y-my) for x,y in box)/sum((x-mx)**2 for x,_ in box)
ck('Q14 least-squares gradient of the plotted points',ls,.0089,.0001); true('Q14 both lines lie within 0.1 cm of every point',all(abs(q-(k+c*p))<.101 for p,q in box for k,c in ((1.1,g),(1.24,w))))

S=HERE/'build.py'; P=HERE/'papers.md'
want=set()
for l in open(P).read().split('## 1.1 SI')[1].split('# General skills')[0].splitlines():
    k=re.match(r'\| Paper (\w+) (?:June 20(\d\d)|(Specimen)) (\S+) \|',l)
    if k: want.add((k[1],k[2] or 'S',k[4]))
got=set()
for s in re.findall(r'pp\([\'"](.*?)[\'"]\)',open(S).read()):
    for g_ in s.split(' | '):
        n_,l=g_.split(': ')
        for e in l.split(', '):
            y,*qs=e.split(' '); got|={(n_,y,q) for q in qs}
print(f'past paper questions: {len(want)} in papers.md, {len(got)} in the tables; missing {sorted(want-got)}; extra {sorted(got-want)}')
bad+=want!=got
print('differences in this section:', bad); total += bad


print('\ntotal differences:', total)
raise SystemExit(1 if total else 0)
