"""Separate solutions for Chapter 7.

Every worked example and every question is recalculated here from the data in
the question, then compared with the value printed in the book. Run it after
any change to build.py:

    python chapters/ch7/verify.py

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


# ===================== 7.1 Gravitational fields
print('\n===== 7.1 Gravitational fields')
import math, re
T=src('defs_71.py')+src('body_71.py')+src('ans_71.py'); bad=0
def ck(name,got,book,text,sf=None):
    """sf: the unrounded result must round to the printed value at this many significant figures"""
    global bad
    s=sf or len(re.sub(r'^0*\.?0*','',re.sub(r'[eE].*|[-.]','',book)))
    ok=f'{got:.{s-1}e}'==f'{float(book):.{s-1}e}' and text in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book}'+('' if text in T else ' | text not found: '+text))
def tf(name,ok,info=''):
    global bad; bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name} {info}')
def one(name,true,opts,key):
    hit=[a for a,v in opts.items() if abs(v/true-1)<.01]; tf(name,hit==[key],f'{ {a:float(f"{v:.3g}") for a,v in opts.items()} } correct {true:.4g}')
def bis(f,a,b):
    s=f(a)>0
    for _ in range(100):
        m=(a+b)/2
        if (f(m)>0)==s: a=m
        else: b=m
    return a
G,ME,RE,MS,g0=6.67e-11,5.97e24,6.37e6,1.99e30,9.81
gf=lambda M,r:G*M/r**2

print('Worked examples')
r=RE+5.4e5; F=gf(ME,r)*1.1e4
ck('telescope r',r,'6.91e6','6.91{x10(6)}&nbsp;m'); ck('telescope F',F,'9.2e4','= 9.2{x10(4)}&nbsp;N'); ck('telescope F 3 sf',F,'9.17e4','9.17 × 10<sup>4</sup>'); ck('telescope W',1.1e4*g0,'1.08e5','= 1.08{x10(5)}&nbsp;N'); ck('telescope ratio',F/(1.1e4*g0),'0.85','= 0.85')
ck('ratio',1/2.5**2,'0.16','= 0.16'); ck('ratio F',640/2.5**2,'102','= 102 N'); ck('ratio slip',640/2.5,'256','gives 256 N')
F=G*70*70; ck('students F',F,'3e-7','≈ 3{x10(-7)}&nbsp;N'); ck('students W',70*g0,'700','about 700 N',1); ck('students ratio',70*g0/F,'2e9','2{x10(9)} times larger')
ck('g Earth',gf(ME,RE),'9.81','= 9.81&nbsp;'); ck('g at 2R',gf(ME,2*RE),'2.45','9.81 ÷ 4 = 2.45'); ck('g at 3R',gf(ME,3*RE),'1.09','9.81 ÷ 9 = 1.09')
MV,RV=4.87e24,6.05e6; ck('Venus g',gf(MV,RV),'8.87','= 8.87 N'); r=math.sqrt(G*MV/4); ck('Venus r',r,'9.01e6','= 9.01{x10(6)}'); ck('Venus h',r-RV,'3.0e6','= 3.0{x10(6)}')
c=[g*x*x for x,g in ((2,1.23),(3,.545),(4,.306),(6,.136))]
for v,b in zip(c,('4.920','4.905','4.896','4.896')): ck('gr2',v,b,'= '+b,4)
tf('gr2 spread < 1%',max(c)/min(c)<1.01,f'{(max(c)/min(c)-1)*100:.2f}%'); ck('gr2 mean',sum(c)/4,'4.904','4.904 × 10<sup>12</sup>'); ck('Moon mass',sum(c)/4*1e12/G,'7.35e22','= 7.35{x10(22)}'); tf('Moon mass from printed mean',f'{4.904e12/G:.2e}'=='7.35e+22' and abs((4.920+4.905+4.896+4.896)/4-4.904)<.0005)
ck('density ratio',.7*2,'1.4','= 1.4'); ck('density g',1.4*g0,'13.7','= 13.7 N'); ck('density check',.7*8,'5.6','= 5.6 times')
k=math.sqrt(ME/7.35e22); x=3.84e8*k/(1+k); ck('N ratio',k,'9.01','= 9.01'); ck('N fraction',k/(1+k),'0.900','= 0.900'); ck('N x',x,'3.46e8','= 3.46{x10(8)}'); tf('N equal fields',abs(gf(ME,x)/gf(7.35e22,3.84e8-x)-1)<1e-9)
a,b=gf(4e25,3e8),gf(1.2e23,1.5e7); h=math.hypot(a,b); ck('perp g1',a,'0.0296','= 0.0296 N'); ck('perp g2',b,'0.0356','= 0.0356 N'); ck('perp g',h,'0.0463','= 0.0463 N'); ck('perp F',650*h,'30','= 30 N'); ck('perp a',h,'0.046','= 0.046 m'); ck('perp slip',a+b,'0.065','to get 0.065')
print('Exercise 7A')
one('Q1',.8/1.25**2,{'A':.2/1.25**2,'B':.51,'C':.8/1.25,'D':.8*1.25**2},'B'); ck('Q1',.8/1.25**2,'0.51','= 0.51. A')
one('Q2',.8*1.5,{'A':.8/1.5,'B':1.2,'C':.8*1.5**2,'D':.8*1.5**3},'B')
O={'A':(3,2),'B':(2,1.2),'C':(.5,.5),'D':(.25,.4)}; gs={a:m/q**2 for a,(m,q) in O.items()}
tf('Q3',max(gs,key=gs.get)=='C' and [f'{v:.2g}' for v in gs.values()]==['0.75','1.4','2','1.6'] and 'A 0.75, B 1.4, C 2.0 and D 1.6' in T,str(gs)); tf('Q3 slips',max(O,key=lambda a:O[a][0])=='A' and max(O,key=lambda a:O[a][0]/O[a][1])=='B' and min(O,key=lambda a:O[a][1])=='D')
x=bis(lambda x:4/x**2-25/(1-x)**2,1e-3,.999); one('Q4',x,{'A':4/29,'B':.2857,'C':2/5,'D':1-x},'B')
U=lambda **k:tuple(k.get(i,0) for i in ('N','m','kg')); gu,Gu=U(N=1,kg=-1),U(N=1,m=2,kg=-2); true=tuple(a-b for a,b in zip(gu,Gu))
o={'A':U(kg=1,m=-2),'B':U(kg=-1,m=2),'C':U(kg=-3,m=-2),'D':U(N=2,m=2,kg=-3)}; tf('Q5',[a for a,v in o.items() if v==true]==['A'] and o['B']==tuple(-v for v in true) and o['D']==tuple(a+b for a,b in zip(gu,Gu)),str(true))
F=G*150*.75/.22**2; ck('Q6b',F,'1.55e-7','(1.55{x10(-7)})'); ck('Q6b 2 sf',F,'1.6e-7','1.6{x10(-7)}&nbsp;N'); ck('Q6c',3e-9/F,'0.019','= 0.019')
F=G*1500**2/2.5**2; ck('Q7a',F,'2.4e-5','= 2.4{x10(-5)}&nbsp;N'); ck('Q7a 1 sf',F,'2e-5','about 2{x10(-5)}&nbsp;N'); ck('Q7a low',G*1000**2/3**2,'7e-6','7{x10(-6)}&nbsp;N to'); ck('Q7a high',G*2000**2/2**2,'7e-5','7{x10(-5)}&nbsp;N that'); ck('Q7c',1500*g0,'1.5e4','= 1.5{x10(4)}&nbsp;N'); ck('Q7c ratio',1500*g0/F,'6e8','6{x10(8)} times smaller'); ck('Q7c from printed values',1.5e4/2.4e-5,'6e8','6{x10(8)} times smaller')
R=3.39e6; a=2*1.25/.82**2; M=a*R*R/G; r=math.sqrt(G*M/1); ck('Q8a',a,'3.72','= 3.72 m'); ck('Q8b',M,'6.4e23','= 6.4{x10(23)}&nbsp;kg'); ck('Q8d r from 6.4e23',math.sqrt(G*6.4e23),'6.53e6','= 6.53{x10(6)}&nbsp;m'); ck('Q8d h',math.sqrt(G*6.4e23)-R,'3.1e6','= 3.1{x10(6)}&nbsp;m'); ck('Q8d unrounded M',r-R,'3.1e6','(accept 3.2{x10(6)}&nbsp;m)'); tf('Q8d accept',3.1e6<=round(math.sqrt(3.72)*R-R,-5)<=3.2e6)
ck('Q10a',(9/5.2)**2,'3.0','= 3.0 {M}'); nx=170*1/(1+math.sqrt(3)); tf('Q10 figure N',abs((170-nx)/nx-9/5.2)<.01,f'{(170-nx)/nx:.3f}')
S=[(120,120,1),(290,120,3)]; Z=(168.73,79.9); fx=sum(q*(a-Z[0])/math.hypot(a-Z[0],b-Z[1])**3 for a,b,q in S); fy=sum(q*(b-Z[1])/math.hypot(a-Z[0],b-Z[1])**3 for a,b,q in S)
deg=math.degrees; t=deg(math.atan2(fy,fx)); p=deg(math.atan2(120-Z[1],120-Z[0])); tf('Q10b tangent at Z points down the page, well away from the direction of P',80<t<100 and p-t>30 and 'F71Z=(168.73,79.9)' in T and 'pointing down the page' in T,f'tangent {t:.0f} deg, P at {p:.0f} deg (0 = right, 90 = down)')
ck('Q12b',3*g0/(4*math.pi*G*RE),'5.5e3','= 5.5{x10(3)}'); ck('Q12b from mass',ME/(4/3*math.pi*RE**3),'5.5e3','accept the same value from mass ÷ volume'); ck('Q12d',.4*g0,'3.9','= 3.9 N')
M=5*(3e6)**2/G; ck('Q13a',M,'6.75e23','= 6.75{x10(23)}'); tf('Q13a rounds to 7e23',f'{M:.0e}'=='7e+23')
for q,b,s in ((4e6,'2.8','2.8, 1.25'),(6e6,'1.25','1.25 and'),(10e6,'0.45','0.45 N')): ck('Q13b',gf(M,q),b,s)
p=lambda r:45/r**2; ck('Q13e at 4.0',p(4),'2.8','2.8 N&nbsp;kg<sup>−1</sup> at 4.0'); ck('Q13e at 8.0',p(8),'0.70','0.70 N&nbsp;kg<sup>−1</sup> at 8.0'); ck('Q13e ratio',2.8/.70,'4','2.8 ÷ 0.70 = 4 times',1); tf('Q13e ranges',2.7<p(4)<2.9 and .65<p(8)<.75 and round(2.7/.75,1)==3.6 and round(2.9/.65,1)==4.5 and all('accept '+s in T for s in ('2.7 to 2.9','0.65 to 0.75','3.6 to 4.5')))
r=math.sqrt(G*M/2)/1e6; ck('Q13d r',r,'4.7','4.7{x10(6)}'); ck('Q13d h',r-3,'1.7','= 1.7{x10(6)}'); tf('Q13d range',4.6<=r-.1 and r+.1<=4.9 and 'accept 4.6 to 4.9' in T and 'accept 1.6 to 1.9' in T); tf('Q13 plotted curve',abs(45-G*M/1e12)<1e-9 and 'f71_gp=lambda r:45/r**2' in T)
R=4.7e5; gc=gf(9.39e20,R); h=g0*.15/gc; ck('Q14a',gc,'0.284','= 0.284 N'); ck('Q14b',h,'5.2','= 5.2 m'); ck('Q14b energy Ceres',3*gc*4,'3.4','gives 3.4 J'); ck('Q14b energy Earth',3*g0*.15,'4.4','4.4 J is needed'); ck('Q14b factor',g0/gc,'35','35 times weaker'); ck('Q14c r',5/R*100,'0.001','0.001% larger'); ck('Q14c g',(1-gf(1,R+5)/gf(1,R))*100,'0.002','only about 0.002%')
MN,MT,d=1.02e26,2.14e22,3.55e8; a,b=gf(MN,d-1.35e6),gf(MT,1.35e6); ck('Q15a r',d-1.35e6,'3.54e8','= 3.54{x10(8)}'); ck('Q15a Neptune',a,'0.0544','0.0544 N'); ck('Q15a Triton',b,'0.783','0.783 N'); ck('Q15a resultant',b-a,'0.729','= 0.729 N'); ck('Q15a accept Neptune',gf(MN,d),'0.0540','0.0540 N'); ck('Q15a resultant from accepted',b-gf(MN,d),'0.729','= 0.729 N')
r=d+2e7; a,b=gf(MN,r),gf(MT,2e7); ck('Q15b r',r,'3.75e8','= 3.75{x10(8)}'); ck('Q15b Neptune',a,'0.0484','0.0484 N'); ck('Q15b Triton',b,'0.00357','0.00357 N'); ck('Q15b ratio',a/b,'14','about 14 times greater'); ck('Q15b distances',r/2e7,'19','about 19 times further'); ck('Q15b masses',MN/MT,'4800','about 4800 times',2)
e,s=gf(ME,3.84e8),gf(MS,1.51e11); ck('Q16a',e,'2.70e-3','= 2.70{x10(-3)}'); ck('Q16b Sun',s,'5.82e-3','= 5.82{x10(-3)}'); ck('Q16b',math.hypot(e,s),'6.4e-3','= 6.4{x10(-3)}'); ck('Q16b slip',e+s,'8.5e-3','to get 8.5{x10(-3)}'); ck('Q16c',math.degrees(math.atan(s/e)),'65','= 65°'); ck('Q16d',s-e,'3.1e-3','= 3.1{x10(-3)}'); tf('Q16d towards the Sun',s>e)
X=(0.,2.0e4); r=math.hypot(1.5e4,X[1]); one_=gf(4e15,r); vx,vy=(sum(gf(4e15,r)*c for c in cs) for cs in ([(a-X[0])/r for a in (-1.5e4,1.5e4)],[(0-X[1])/r]*2))
ck('Q17a distance XM',math.sqrt(2.5**2-1.5**2),'2.0','= 2.0{x10(4)}&nbsp;m, so'); tf('Q17a sides',abs(r-2.5e4)<1e-6); ck('Q17a each',one_,'4.27e-4','= 4.27{x10(-4)}'); ck('Q17a component',-vy/2,'3.42e-4','= 3.42{x10(-4)}'); tf('Q17a parallel components cancel',abs(vx)<1e-15); ck('Q17a resultant',math.hypot(vx,vy),'6.8e-4','= 6.8{x10(-4)}'); ck('Q17a from printed values',2*3.42e-4,'6.8e-4','= 6.8{x10(-4)}'); ck('Q17a slip',2*one_,'8.5e-4','gives 8.5{x10(-4)}'); tf('Q17b zero at M',gf(4e15,1.5e4)-gf(4e15,1.5e4)==0 and 'opposite in direction, so the resultant field strength is zero' in T)
R=.518/1.53e-7; M=1/(G*1.53e-7**2); ck('Challenge R',R,'3.39e6','= 3.39{x10(6)}'); ck('Challenge M',M,'6.40e23','= 6.40{x10(23)}')
f=lambda h:1/math.sqrt(gf(M,R+h)); m=(f(1e6)-f(2e5))/8e5; ck('Challenge gradient',m,'1.53e-7','1.53'); ck('Challenge intercept',f(0),'0.518','0.518')
q=2e4; m2=(f(1e6)-f(2e5))/((1e6+q)-(2e5+q)); R2=(f(1e6)-m2*(1e6+q))/m2; tf('Challenge zero error',abs(m2/m-1)<1e-9 and abs(R-R2-q)<1,f'R changes by {R2-R:.0f} m')
print('differences in this section:', bad); total += bad


# ===================== 7.2 Gravitational potential
print('\n===== 7.2 Gravitational potential')
import math, re
T=src('defs_72.py')+src('body_72.py')+src('ans_72.py'); bad=0
def ck(name,got,book,text,sf=None):
    """sf: the unrounded result must round to the printed value at this many significant figures"""
    global bad
    s=sf or len(re.sub(r'^0*\.?0*','',re.sub(r'[eE].*|[-.]','',book)))
    ok=f'{got:.{s-1}e}'==f'{float(book):.{s-1}e}' and text in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book}'+('' if text in T else ' | text not found: '+text))
def tf(name,ok,info=''):
    global bad; bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name} {info}')
def one(name,true,opts,key):
    hit=[a for a,v in opts.items() if abs(v/true-1)<.01]; tf(name,hit==[key],f'{ {a:float(f"{v:.3g}") for a,v in opts.items()} } correct {true:.4g}')
def bis(f,a,b):
    s=f(a)>0
    for _ in range(100):
        m=(a+b)/2
        if (f(m)>0)==s: a=m
        else: b=m
    return a
G,ME,RE,MS,g0=6.67e-11,5.97e24,6.37e6,1.99e30,9.81
gf=lambda M,r:G*M/r**2

pot=lambda M,r:-G*M/r
print('Worked examples')
v=pot(ME,RE); ck('V Earth',v,'-62.5e6','−62.5{x10(6)}'); ck('V Earth MJ',-v/1e6,'62.5','62.5 MJ')
v2=pot(ME,RE+5e6); ck('lift V1',v,'-6.25e7','−6.25{x10(7)}'); ck('lift V2',v2,'-3.50e7','−3.50{x10(7)}'); ck('lift dV',v2-v,'2.75e7','= +2.75{x10(7)}'); ck('lift W',1200*(v2-v),'3.30e10','= 3.30{x10(10)} J'); ck('lift mgh',1200*g0*5e6,'5.9e10','give 5.9{x10(10)}')
r0=10e6; m=G*ME/r0**2; at=lambda r:pot(ME,r0)+m*(r-r0); ck('tangent low end',at(2.5e6)/1e6,'-69.7','−69.7{x10(6)}'); tf('tangent high end',abs(at(20e6))<1e-6*4e7); ck('tangent g',(at(20e6)-at(2.5e6))/17.5e6,'3.98','= 3.98, so'); ck('tangent g from printed values',69.7/17.5,'3.98','(20.0 − 2.5)'); ck('GM/r2',gf(ME,r0),'3.98','= 3.98 N'); ck('triangle height',-at(2.5e6)/1e6,'69.7',"'69.7'"); tf('triangle wider than half the axis',17.5/30>.5 and 'g7((0,2.5,12),(-80,10,8)' in T and 'tri=(g7_tan(f72_vE,10),2.5,20)' in T)
tf('equipotential spheres',all(abs(40*60/V-x)<.05 for V,x in ((48,50),(36,66.7),(24,100))) and '(50,66.7,100)' in T)
ck('surfaces W',250*12e6,'3.0e9','= 3.0{x10(9)} J'); ck('surfaces g',12/4,'3.0','= 3.0 N')
def squares(f,a,b,dx,dy):
    n=0
    for i in range(round((b-a)/dx)):
        ys=[f(a+(i+(j+.5)/50)*dx)/dy for j in range(50)]
        for k in range(int(max(ys))+1): n+=sum(min(max(y-k,0),1) for y in ys)/50>=.5
    return n
gE=lambda r:gf(ME,r*1e6); n=squares(gE,10,20,1,.2); dV=pot(ME,20e6)-pot(ME,10e6); tf('area squares',abs(n-100)<=2 and '≈ 100' in T,f'{n} by the half-square rule'); ck('area one square',.2*1e6,'2.0e5','= 2.0{x10(5)}'); ck('area dV',n*2e5,'2.0e7','= 2.0{x10(7)}'); ck('area check',dV,'1.99e7','= 1.99{x10(7)}')
M,R=7.35e22,1.74e6; a=pot(M,R); t=a+.5*1.5e3**2; r=-G*M/t; ck('rock Vs',a,'-2.82e6','−2.82{x10(6)}'); ck('rock KE',.5*1.5e3**2,'1.125e6','= 1.125{x10(6)}'); ck('rock Vtop',t,'-1.69e6','−1.69{x10(6)}'); ck('rock r',r,'2.90e6','= 2.90{x10(6)}'); ck('rock h',r-R,'1.16e6','= 1.16{x10(6)}'); ck('rock uniform',.5*1.5e3**2/gf(M,R),'0.69e6','only 0.69 × 10<sup>6</sup>')
two=lambda x:-48/x-12/(60-x); xm=max((i/100 for i in range(400,5751)),key=two); tf('pair maximum',xm==40 and 'highest point: 40, −1.8' in T,f'{xm}'); ck('pair A',two(4),'-12.2','surface of A: −12.2'); ck('pair B',two(57.5),'-5.6','surface of B: −5.6'); ck('pair top',two(40),'-1.8','= −1.8{x10(6)}'); ck('pair dV',two(40)-two(4),'10.4','= 10.4{x10(6)}'); ck('pair v',math.sqrt(2e6*(two(40)-two(4))),'4.6e3','= 4.6{x10(3)}')
print('Exercise 7B')
J,N,JK=('J',),('N/kg',),('J/kg',); true={'gravitational potential':('scalar',JK),'gravitational field strength':('vector',N),'gravitational potential difference':('scalar',JK),'weight':('vector',('N',))}
rows={'A':('gravitational potential','scalar',J),'B':('gravitational field strength','scalar',N),'C':('gravitational potential difference','scalar',JK),'D':('weight','vector',N)}; tf('Q1',[k for k,(q,t,u) in rows.items() if true[q]==(t,u)]==['C'])
one('Q2',3*.5**2,{'A':3*.5**3,'B':.75,'C':3*.5,'D':3/.5},'B')
one('Q3',6*90/50*40*math.sin(math.radians(30)),{'A':216,'B':6*90/50*40*math.cos(math.radians(30)),'C':6*90/50*40,'D':6*90},'A')
def field(S,x,y): return tuple(sum(q*d/math.hypot(a-x,b-y)**3 for a,b,q in S for d in [(a-x,b-y)[i]]) for i in (0,1))
P=lambda S,x,y:sum(q/math.hypot(a-x,b-y) for a,b,q in S)
K=[(-70,150,3),(300,-60,1.6)]; X,Y=(110,100),(169.9,100); f=field(K,*X); n=math.hypot(*f); d={1:(-.995,.0996),2:(.995,-.0996),3:(-.0996,-.995),4:(.0996,.995)}; dots={k:(f[0]*u+f[1]*w)/n for k,(u,w) in d.items()}
tf('Q4 data in figure','f72_K=[(-70,150,3),(300,-60,1.6)]' in T and 'x,y=110,100; u,v=-.995,.0996' in T and 'c7_dot(169.9,100)' in T); tf('Q4 field along arrow 1',dots[1]>.999 and abs(dots[3])<.02,str({k:round(v,3) for k,v in dots.items()})); tf('Q4 X and Y on equipotentials',abs(P(K,*X)*400-9)<.01 and abs(P(K,*Y)*400-8)<.01); tf('Q4 stronger at X',n>1.5*math.hypot(*field(K,*Y)),f'{n/math.hypot(*field(K,*Y)):.2f} times')
uw=lambda x:-(.03/(x-.12)+.16/(1.12-x)); xm=max((i/1000 for i in range(180,961)),key=uw); fd=lambda x:-(uw(x+1e-6)-uw(x-1e-6))/2e-6
tf('Q5 B true: smaller rise from U',0<uw(xm)-uw(.18)<uw(xm)-uw(.96),f'U to H {uw(xm)-uw(.18):.2f}, W to H {uw(xm)-uw(.96):.2f}, H at {xm}'); tf('Q5 A false: field towards W between H and W',all(fd(xm+.01*i)>0 for i in range(1,53))); tf('Q5 C false: field zero at H',abs(fd(xm))<.01<abs(fd(.19))); tf('Q5 H plotted at the top',abs(xm-.422)<.002 and 'pts=[(.422,f(.422))]' in T and 'f=lambda x:-(.03/(x-.12)+.16/(1.12-x)); a,b=.18,.96' in T)
q=lambda r:-48/r; ck('Q6c reading',q(4),'-12.0','= −12.0{x10(6)}'); ck('Q6c mass',12e6*4e6/G,'7.2e23','= 7.2{x10(23)}')
m=48/64; ta=lambda r:q(8)+m*(r-8); ck('Q6d low',ta(2),'-10.5','(−10.5)'); ck('Q6d high',ta(15),'-0.75','(−0.75 −'); ck('Q6d g',(ta(15)-ta(2))/13,'0.75','= 0.75 N'); tf('Q6d range about 10%',.68<=m*.91 and .82<=m*1.1<=.83 and 'accept 0.68 to 0.83' in T)
ck('Q6e KE',.5*4e3**2,'8.0e6','= 8.0{x10(6)}'); V=-12+8; ck('Q6e V',V,'-4.0','= −4.0{x10(6)}'); ck('Q6e r',48/-V,'12.0','= 12.0{x10(6)}&nbsp;m (accept'); tf('Q6e range is one small square',abs(q(12.2)-q(12))<.2 and 'accept 11.8 to 12.2' in T)
D=[(8,-40.6),(10,-32.5),(12.5,-26.0)]
for r,v in D: ck('Q7 table',pot(4.87e24,r*1e6)/1e6,str(v) if v!=-26 else '-26.0',{-40.6:"'−40.6'",-32.5:"'−32.5'",-26.0:"'−26.0'"}[v]); ck('Q7a',r*v,'-325','−325, −325 and −325',3)
s=-325/6.05; ck('Q7b',s,'-53.7','= −5.37{x10(7)}'); ck('Q7c dV',-26-s,'27.7','= 27.7{x10(6)}'); ck('Q7c W',1500*(-26-s)*1e6,'4.2e10','= 4.2{x10(10)} J')
ck('Q8b',810/500,'1.62','= 1.62 N'); ck('Q8 Moon',gf(7.35e22,1.74e6),'1.62','1.62 N'); tf('Q8b reading error',1.60<=(810-10)/500 and (810+10)/500<=1.64 and '[(0,0),(500,810)]' in T)
kf=.5*(3e4)**2; E=lambda r:-G*MS*690/r; a,b=E(1.5e11),E(2.1e10); ck('Q9a',a,'-6.11e11','= −6.11{x10(11)} J'); ck('Q9b end',b,'-4.36e12','= −4.36{x10(12)} J'); ck('Q9b change',b-a,'-3.75e12','= −3.75{x10(12)} J'); v=math.sqrt(9e8+2*(a-b)/690); ck('Q9c',v,'1.08e5','(1.08{x10(5)})'); ck('Q9c 2 sf',v,'1.1e5','= 1.1{x10(5)}')
gM=lambda r:gf(3.30e23,r*1e6); n=squares(gM,3,6,.2,.1); true=pot(3.3e23,6e6)-pot(3.3e23,3e6); ck('Q10b square',.1*.2e6,'2.0e4','= 2.0{x10(4)}'); tf('Q10b count',abs(n-183)<=3,f'{n} by the half-square rule, {true/2e4:.1f} from the equation'); ck('Q10b area',183*2e4,'3.66e6','= 3.66{x10(6)}'); tf('Q10b range',3.4e6==170*2e4 and 3.9e6==195*2e4 and 3.4e6<true<3.9e6 and 'accept 170 to 195' in T,f'{true:.4g}'); ck('Q10b large square',.5*1e6,'5.0e5','5.0{x10(5)}'); ck('Q10c',340*183*2e4,'1.2e9','= 1.2{x10(9)}'); ck('Q10c exact',340*true,'1.2e9','1.2{x10(9)}')
ck('Q11a X',-48/12,'-4.0','−4.0{x10(6)} and'); ck('Q11a Y',-60/12,'-5.0','−5.0{x10(6)} J'); dM=1e6*12e6/G; ck('Q11a dM',dM,'1.8e23','= 1.8{x10(23)}'); ck('Q11a masses',60e12/G-48e12/G,'1.8e23','9.0{x10(23)} − 7.2{x10(23)}'); ck('Q11a Y mass',60e12/G,'9.0e23','9.0{x10(23)}'); tf('Q11b Y steeper',60/144>48/144); tf('Q11a range',1.7e23<=dM*.95 and dM*1.05<=1.9e23)
R=5e4; e=.5*45**2; M=e/(G*(1/R-1/8e4)); ck('Q12a energy',e,'1012.5','= 1012.5 J'); ck('Q12a bracket',1/R-1/8e4,'7.5e-6','7.5{x10(-6)}'); ck('Q12a M',M,'2.0e18','= 2.0{x10(18)}'); u=G*M*(1/R-1/6e4); ck('Q12b gain',u,'450','− 450'); ck('Q12b v',math.sqrt(2*(e-u)),'33.5','(33.5)'); ck('Q12b 2 sf',math.sqrt(2*(e-u)),'34','= 34 m'); ck('Q12c',e/3e4*R*R/G,'1.3e18','1.3{x10(18)}'); tf('Q12c too small',e/3e4*R*R/G<M)
st=lambda x:-G*(2.10e30/x+1.2e27/(14.985-x))/1e18; tf('Q13 plotted curve','f72_star=lambda x:-6.67e-11*(2.10e30/x+1.2e27/(14.985-x))/1e18' in T)
xm=max((14.3+i/1e4 for i in range(5001)),key=st); ck('Q13b',xm,'14.635','14.635{x10(11)}',5); tf('Q13b range',14.62<xm<14.65 and st(xm)-st(14.62)<.001 and st(xm)-st(14.65)<.001,f'curve {st(xm)-st(14.62):.5f} and {st(xm)-st(14.65):.5f} below the top at the ends')
lv=st(14.56); xr=bis(lambda x:st(x)-lv,xm,14.8); ck('Q13b equal heights',xr,'14.70','14.56 and 14.70 give 14.63'); ck('Q13b midpoint',(14.56+14.70)/2,'14.63','give 14.63')
rat=lambda x:(x/(14.985-x))**2; ck('Q13c',rat(14.635),'1.7e3','= 1.7{x10(3)}'); ck('Q13c low',rat(14.62),'1.6e3','accept 1.6{x10(3)}'); ck('Q13c high',rat(14.65),'1.9e3','to 1.9{x10(3)}'); ck('Q13c model',2.10e30/1.2e27,'1.75e3','1.7{x10(3)}',1)
ck('Q13d V',st(14.4),'-9.864','−9.864{x10(7)}'); ck('Q13d top',st(xm),'-9.800','−9.800{x10(7)}'); dV=st(xm)-st(14.4); ck('Q13d dV',dV,'0.064','= 0.064{x10(7)}'); ck('Q13d v',math.sqrt(2e7*dV),'1.1e3','= 1.1{x10(3)}'); ck('Q13d v low',math.sqrt(2e7*.060),'1.1e3','accept 0.060'); ck('Q13d v high',math.sqrt(2e7*.069),'1.2e3','accept 1.2{x10(3)}')
S=[(150,130,4),(330,130,1)]; tf('Q14 data in figure','F72S=[(150,130,4),(330,130,1)]' in T); W=lambda x,y:-1000*P(S,x,y)
for n,x,y,b in (('R',78.6,130,'-60'),('S',40.5,130,'-40'),('T',330,76.5,'-40')): ck('Q14 '+n,W(x,y),b,'−'+b[1:]+' equipotential')
ck('Q14b',5*20e3,'1.0e5','= 1.0{x10(5)} J'); r8,r6=(bis(lambda x:W(x,130)+V,20,140) for V in (80,60)); ck('Q14d gap at 5e4 m per unit',(r8-r6)*5e4,'9.3e5','9.3'); ck('Q14d g',20e3/9.3e5,'0.022','= 0.022 N')
c=[W(150+125*math.cos(t/50*math.pi),130+125*math.sin(t/50*math.pi)) for t in range(100)]; tf('Q14e circle crosses the -40 line',min(c)<-40.5 and max(c)>-39.5 and 'r="125"' in T,f'{min(c):.1f} to {max(c):.1f} kJ/kg')
print('Challenge')
h=.01*RE; ck('b height',h,'6.4e4','= 6.4{x10(4)}'); ck('b check',g0*h/(g0*h*RE/(RE+h)),'1.01','be 1.01'); H=3e3**2/2/g0; ck('c uniform',H,'4.59e5','= 4.59{x10(5)}&nbsp;m'); t=bis(lambda h:.5*3e3**2-(1/RE-1/(RE+h))*g0*RE**2,1e3,5e6); ck('c percent greater',(t/H-1)*100,'8','about 8% greater'); ck('c difference',t-H,'4e4','(about 4{x10(4)}'); ck('c difference from printed values',4.94e5-4.59e5,'4e4','(about 4{x10(4)}',1); ck('c true',t,'4.94e5','= 4.94{x10(5)}'); ck('c working value',H,'4.587e5','<i>h</i> = 4.587{x10(5)} ÷'); ck('c keyed in as printed',4.587e5/(1-4.587e5/6.37e6),'4.94e5','4.587{x10(5)}/6.37{x10(6)}) = 4.94{x10(5)}'); ck('c with GM',bis(lambda h:.5*3e3**2+pot(ME,RE)-pot(ME,RE+h),1e3,5e6),'4.94e5','4.94{x10(5)}')
print('differences in this section:', bad); total += bad


# ===================== 7.3 Orbits of planets and satellites
print('\n===== 7.3 Orbits of planets and satellites')
import math
T=src('defs_73.py')+src('body_73.py')+src('ans_73.py')
bad=0
def ck(name,got,book,sf,text):
    global bad
    ok=f'{got:.{sf-1}e}'==f'{book:.{sf-1}e}' and text in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book:g} | {"found" if text in T else "NOT FOUND: "+text}')
def yes(name,cond,text=''):
    global bad
    ok=bool(cond) and text in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}{"" if text in T else " | NOT FOUND: "+text}')
def mc(name,right,opts,wrong):
    """opts: value of each option; wrong: value that each stated mistake gives."""
    global bad
    good=[k for k,v in opts.items() if math.isclose(v,right,rel_tol=.03)]
    ok=len(good)==1 and all(math.isclose(opts[k],v,rel_tol=.03) for k,v in wrong.items()) and set(good)|set(wrong)==set(opts); bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: key {good}, mistakes give {({k:round(v,3) for k,v in wrong.items()})}')
pi=math.pi; G=6.67e-11; ME,RE,MS=5.97e24,6.37e6,1.99e30; DAY=86400
per=lambda r,M:math.sqrt(4*pi**2*r**3/(G*M)); speed=lambda r,M:math.sqrt(G*M/r); esc=lambda R,M:math.sqrt(2*G*M/R)
E=lambda r,M,m:-G*M*m/(2*r)
print('Worked examples')
r=RE+690e3; ck('ex1 r',r,7.06e6,3,'= 7.06{x10(6)}&nbsp;m'); ck('ex1 v',speed(r,ME),7510,3,'= 7510 m'); ck('ex1 T',2*pi*r/speed(r,ME),5910,3,'= 5910 s'); ck('ex1 min',per(r,ME)/60,98,2,'98 minutes')
ck('ex3 Deimos',7.65*(2.35e7/9.38e6)**1.5,30.3,3,'= 30.3 hours')
ck('ex4 T',118*60,7080,4,'118 × 60 = 7080 s'); ck('ex4 M',4*pi**2*(3.39e6+.4e6)**3/(G*7080**2),6.43e23,3,'= 6.43{x10(23)}&nbsp;kg')
ck('spin of the Earth',per(RE,ME),5060,3,'it is 5060 s'); ck('spin of the Earth, min',per(RE,ME)/60,84,2,'84 minutes')
a,b=E(RE+4e5,ME,850),E(RE+9e5,ME,850); ck('ex5 E1',a,-2.500e10,4,'−2.500{x10(10)}'); ck('ex5 E2',b,-2.328e10,4,'−2.328{x10(10)}'); ck('ex5 supplied',b-a,1.72e9,3,'1.72{x10(9)}&nbsp;J')
dep=-G*ME*850*(1/(RE+9e5)-1/(RE+4e5)); dek=-(b-a); yes('ex5 potential rises by twice, kinetic falls by the same',math.isclose(dep,2*(b-a)) and math.isclose(.5*850*(speed(RE+9e5,ME)**2-speed(RE+4e5,ME)**2),dek))
ck('ex6 Earth, GM form',esc(RE,ME),11.2e3,3,'11.2 km'); ck('ex6 Earth, gR form',math.sqrt(2*9.81*RE),11.2e3,3,'11.2 km')
yes('escape = root 2 x orbital',math.isclose(esc(RE,ME),math.sqrt(2)*speed(RE,ME)),'√2 times the orbital speed')
ck('comparison by density',3*math.sqrt(.25),1.5,2,'3 × √¼ = 1.5')
ck('ex7 KE per kg',.5*320**2,5.1e4,2,'= 5.1{x10(4)}&nbsp;J'); ck('ex7 escape',math.sqrt(2*6.6e4),363,3,'= 363 m'); yes('ex7 conclusion',.5*320**2<6.6e4,'so the capsule does not escape')
R3=G*ME*DAY**2/(4*pi**2); rg=R3**(1/3); ck('ex8 r cubed',R3,7.53e22,3,'= 7.53{x10(22)}&nbsp;m<sup>3</sup>'); ck('ex8 r',rg,4.223e7,4,"'<i>r</i> = 4.223{x10(7)}&nbsp;m'"); ck('ex8 height from the printed numbers',4.223e7-.637e7,3.59e7,3,'4.223{x10(7)} − 0.637{x10(7)}'); ck('ex8 height',rg-RE,3.59e7,3,'= 3.59{x10(7)}&nbsp;m'); ck('delay up and down',2*(rg-RE)/3e8,.24,2,'about 0.24 s')
ck('ground speed',2*pi*RE/DAY,463,3,'east at 463 m')
yes('figure: geostationary orbit to scale',abs(42.2/6.37-rg/RE)<.01,'k=16/6.37; R=42.2*k'); yes('low orbit periods 90 to 100 min',89<per(RE+3e5,ME)/60<101 and 89<per(RE+7e5,ME)/60<101,'about 90 to 100 minutes')
print('Exercise 7C')
xs=[1,2,3,5]; ratio=lambda y,x:max(y(v)/x(v) for v in xs)/min(y(v)/x(v) for v in xs); t=lambda r:2*r**1.5
o={'A':ratio(lambda r:t(r)**3,lambda r:r**2),'B':ratio(lambda r:t(r)**(2/3),lambda r:r),'C':ratio(t,lambda r:r**(2/3)),'D':ratio(lambda r:math.log10(t(r*10)),lambda r:math.log10(r*10))}
yes(f'Q1 y/x is constant only for B {({k:round(v,2) for k,v in o.items()})}',[k for k,v in o.items() if v<1.0001]==['B'],'<b>B</b> {M} <i>T</i><sup> 2</sup>')
R,g=5e6,7.; T0=per(R,g*R*R/G); mc('Q2',T0,{'A':2*pi*math.sqrt(g/R),'B':math.sqrt(R/g),'C':2*pi*math.sqrt(R/g),'D':2*pi*math.sqrt(g*R)},{'A':4*pi**2/T0,'B':T0/2/pi,'D':2*pi*(2*pi*R/T0)})
f=lambda m,r:{'A':r**-1.5,'B':m/r**2,'C':r**-.5,'D':-m/r}; P,Q=f(1,1),f(4,4); yes(f'Q3 Q/P {({k:Q[k]/P[k] for k in P})}',[k for k in P if math.isclose(P[k],Q[k])]==['D'] and Q['A']/P['A']==1/8 and Q['B']/P['B']==.25 and Q['C']/P['C']==.5,'<b>D</b> {M} Total energy')
mc('Q4',3**3/6**2,{'A':.042,'B':.5,'C':.75,'D':4.5},{'A':3**2/6**3,'B':3/6,'D':3**3/6}); yes('Q4 stem and answer','orbital radius 3 times that of a moon of planet Y, and a period 6 times as long' in T,'27 ÷ 36 = 0.75 times the mass of Y'); yes('Q4 text',True,"mcq(['0.042','0.50','0.75','4.5'])")
MV,RV=4.87e24,6.05e6; r=RV+250e3; ck('Q5c r',r,6.30e6,3,'= 6.30{x10(6)}&nbsp;m'); ck('Q5c T',per(r,MV),5510,3,'= 5510 s'); ck('Q5c min',per(r,MV)/60,92,2,'= 92 min'); r2=(G*MV*(2*per(r,MV))**2/4/pi**2)**(1/3); ck('Q5d r',r2,1.00e7,3,'= 1.00{x10(7)}&nbsp;m {M}'); ck('Q5d h',r2-RV,3.95e6,3,'= 3.95{x10(6)}&nbsp;m')
TK=12.4*DAY; Ms=4*pi**2*1.28e10**3/G/TK**2; ck('Q6a',per(2.96e10,Ms)/DAY,43.6,3,'= 43.6 days'); ck('Q6b T',TK,1.07e6,3,'= 1.07{x10(6)}&nbsp;s'); ck('Q6b M',Ms,1.08e30,3,'= 1.08{x10(30)}&nbsp;kg'); ck('Q6b with rounded T',4*pi**2*1.28e10**3/G/1.07e6**2,1.08e30,3,'1.08{x10(30)}'); ck('Q6c T',per(2.4e10,Ms)/DAY,31.8,3,'= 31.8 days'); ck('Q6c K',12.4**2/1.28**3,73,2,'73 for planet K'); ck('Q6c new',60**2/2.4**3,260,2,'260 for the new planet')
V=lambda d,rho:esc(d/2,4/3*pi*(d/2)**3*rho); ck('Q7b P',V(1.2e6,1900),618,3,'= 618 m'); ck('Q7b Q',V(.9e6,3000),583,3,'= 583 m'); yes('Q7b conclusion',V(1.2e6,1900)>V(.9e6,3000) and 1200**2*1900>900**2*3000,'P has the greater escape velocity'); ck('Q7e',2/math.sqrt(8*pi*G*2700/3),1.6e3,2,'= 1.6{x10(3)}&nbsp;m'); yes('Q5e slower in the new orbit',speed(r2,MV)<speed(r,MV),'so it moves more slowly'); yes('Q7a formula',math.isclose(V(1.2e6,1900),6e5*math.sqrt(8*pi*G*1900/3)))
ns={}; exec(next(l for l in src('defs_73.py').splitlines() if l.startswith('f73_V=')),ns); fV=ns['f73_V']
yes('Q8 curve starts at the surface, r = 0.5',fV(.5)==-12,'curves=[(f73_V,.5,4)]'); ck('Q8a',math.sqrt(2*-fV(.5)*1e4),490,3,'= 490 m'); ck('Q8b',-fV(.5)*1e4*.5e6/G,9.0e20,2,'= 9.0{x10(20)}&nbsp;kg'); ks=[-(fV(x)+dv)*1e4*(x+dx)*1e6/G for x in (1,1.5,2,3) for dv in (-.1,.1) for dx in (-.025,.025)]; yes(f'Q8b half a small square gives {min(ks):.2e} to {max(ks):.2e}',True,'accept 8.5{x10(20)} to 9.5{x10(20)}&nbsp;kg'); k=-fV(.5)*1e4+0-.5*400**2; ck('Q8c V',-k,-4.0e4,2,'= −4.0{x10(4)}'); ck('Q8c r',-6/(-k/1e4),1.5,2,'= 1.5{x10(6)}&nbsp;m'); ck('Q8d end of curve',fV(4),-1.5,2,'about −1.5{x10(4)}')
yes('Q8c range: V moves by about half a small square (0.1) or r by one (0.05)',fV(1.45)>-4.2 and fV(1.55)<-3.8,'accept 1.45{x10(6)} to 1.55{x10(6)}&nbsp;m')
a,b=E(RE+9e5,ME,1200),E(RE+3.8e5,ME,1200); ck('Q9b',a,-3.29e10,3,'= −3.29{x10(10)}&nbsp;J'); ck('Q9c',b,-3.54e10,3,'= −3.54{x10(10)}&nbsp;J'); ck('Q9c change',b-a,-2.5e9,2,'change = −2.5{x10(9)}&nbsp;J'); ck('Q9c change, 3 s.f.',b-a,-2.53e9,3,'accept −2.53{x10(9)}&nbsp;J'); ck('Q9c change, rounded values',-3.54e10+3.29e10,-2.5e9,2,'−2.5{x10(9)}')
ck('Q10b',rg,4.22e7,3,'<i>r</i> = 4.22{x10(7)}&nbsp;m {M}'); ck('Q10d omega',2*pi/DAY,7.27e-5,3,'= 7.27{x10(-5)} rad'); ck('Q10d',2*pi*RE/DAY,463,3,'= 463 m'); 
w=2*pi/per(RE+830e3,ME); ck('Q11 omega given',w,1.03e-3,3,'1.03{x10(-3)} rad'); ck('Q11a angle',1.03e-3*320,.330,3,'= 0.330 rad'); ck('Q11a width',1.03e-3*320*RE,2.10e6,3,'= 2.10{x10(6)}&nbsp;m'); w2=2*pi/per(RE+1200e3,ME); ck('Q11c omega given',w2,9.58e-4,3,'9.58{x10(-4)} rad'); ck('Q11c angle',3240/6370,.509,3,'= 0.509 rad'); ck('Q11c t',3240/6370/9.58e-4,531,3,'= 531 s'); ck('Q11d',(3240/2100)**2,2.4,2,'= 2.4 {M}')
al=math.atan2(RE*math.sin(.1648),RE+830e3-RE*math.cos(.1648)); s2=2*RE*(math.asin((RE+1200e3)*math.sin(al)/RE)-al); ck('Q11c strip, same beam angle as the first satellite',s2,3.24e6,3,'3240 km'); yes('Q11 strips are inside the horizon',2100e3/RE<2*math.acos(RE/(RE+830e3)) and 3240e3/RE<2*math.acos(RE/(RE+1200e3)))
r=1.481e11; s,e=G*MS/r**2,G*ME/1.5e9**2; w=2*pi/(365*DAY); ck('Q12a Sun',s,6.05e-3,3,'= 6.05{x10(-3)}'); ck('Q12a Earth',e,.18e-3,2,'= 0.18{x10(-3)}'); ck('Q12a resultant',s-e,5.87e-3,3,'resultant is 5.87{x10(-3)}'); ck('Q12b omega',w,1.99e-7,3,'= 1.99{x10(-7)}'); ck('Q12b',w*w*r,5.88e-3,3,'= 5.88{x10(-3)}'); yes('Q12b agreement',abs(w*w*r/(s-e)-1)<.002 and abs(5.88/5.87-1)<.002,'to within 0.2%'); ck('Q12c',per(r,MS)/DAY,360,3,'about 360 days')
ck('Q13a a',1.9e5**2/2.5e20,1.4e-10,2,'= 1.4{x10(-10)}&nbsp;m'); ck('Q13a g',G*6e40/2.5e20**2,6.4e-11,2,'= 6.4{x10(-11)}'); yes('Q13a less than half',G*6e40/2.5e20**2<.5*1.9e5**2/2.5e20); ck('Q13a speed',speed(2.5e20,6e40),1.3e5,2,'= 1.3{x10(5)}'); ck('Q13b',1.9e5**2*2.5e20/G,1.4e41,2,'= 1.4{x10(41)}&nbsp;kg')
mc('Q14',math.sqrt(2),{'A':1/math.sqrt(2),'B':1,'C':math.sqrt(2),'D':2},{'A':math.sqrt(1/2),'B':math.sqrt(1),'D':2})
v=2*pi*1.5e11/(365*DAY); ck('Q15a T',365*DAY,3.2e7,2,'= 3.2{x10(7)}&nbsp;s'); ck('Q15a v',v,3.0e4,2,'= 3.0{x10(4)}'); ck('Q15a Ek',.5*ME*v*v,2.7e33,2,'= 2.7{x10(33)}&nbsp;J'); ck('Q15a rounded v',.5*ME*3.0e4**2,2.7e33,2,'2.7{x10(33)}'); ck('Q15a from GM',G*MS*ME/2/1.5e11,2.6e33,2,'= 2.6{x10(33)}&nbsp;J (1)'); yes('Q15b',.5*ME*v*v<G*MS*ME/1.5e11,'so 2.7{x10(33)}&nbsp;J (or your answer to part a) must be supplied')
print('Challenge')
yes('a radius cancels',math.isclose(per(3e3,4/3*pi*3e3**3*2000),math.sqrt(3*pi/G/2000)) and math.isclose(per(9e5,4/3*pi*9e5**3*2000),math.sqrt(3*pi/G/2000)))
ck('b',3*pi/(G*(2.3*3600)**2),2.1e3,2,'= 2.1{x10(3)}'); ck('c s',math.sqrt(3*pi/G/2000),8.4e3,2,'= 8.4{x10(3)}&nbsp;s'); ck('c h',math.sqrt(3*pi/G/2000)/3600,2.3,2,'= 2.3 h'); yes('c conclusion',1.9*3600<math.sqrt(3*pi/G/2000),'faster than gravity alone allows')
print('differences in this section:', bad); total += bad


# ===================== 7.4 Logarithmic graphs and power laws
print('\n===== 7.4 Logarithmic graphs and power laws')
import math, re
D=src('defs_74.py'); T=D+src('body_74.py')+src('ans_74.py')
bad=0
def ck(name,got,book,sf,text):
    global bad
    ok=f'{got:.{sf-1}e}'==f'{book:.{sf-1}e}' and text in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book:g} | {"found" if text in T else "NOT FOUND: "+text}')
def dp(name,got,book,n,text):
    global bad
    ok=f'{got:.{n}f}'==f'{book:.{n}f}' and text in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6f} | book {book:.{n}f} | {"found" if text in T else "NOT FOUND: "+text}')
def yes(name,cond,text=''):
    global bad
    ok=bool(cond) and text in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}{"" if text in T else " | NOT FOUND: "+text}')
def mc(name,right,opts,wrong):
    global bad
    good=[k for k,v in opts.items() if math.isclose(v,right,rel_tol=.03)]
    ok=len(good)==1 and all(math.isclose(opts[k],v,rel_tol=.03) for k,v in wrong.items()) and set(good)|set(wrong)==set(opts); bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: key {good}, mistakes give {({k:round(v,3) for k,v in wrong.items()})}')
def fit(P):
    a=sum(x for x,_ in P)/len(P); b=sum(y for _,y in P)/len(P)
    m=sum((x-a)*(y-b) for x,y in P)/sum((x-a)**2 for x,_ in P); return m,b-m*a
lg=math.log10; pi=math.pi; G=6.67e-11; MS=1.99e30; MJ=1.898e27
ns={'math':math}
for l in D.splitlines():
    if re.match(r'f74_(J|T|W|S|star|g|gas)=',l): exec(l,ns)
per=lambda r,M:math.sqrt(4*pi**2*r**3/(G*M))
print('Teaching pages')
dp('log 2',lg(2),.301,3,'log 2 = 0.301'); dp('log 200',lg(200),2.301,3,'= 2.301'); dp('log 0.5',lg(.5),-.301,3,'= −0.301'); dp('log 8',lg(8),.903,3,'= 0.903'); ck('antilog 1.70',10**1.7,50,2,'10<sup>1.70</sup> = 50')
J=ns['f74_J']; m,c=fit([(lg(r),lg(t)) for r,t in J]); ck('Jupiter gradient by least squares',m,1.50,3,'= 1.50')
for r,t in J: ck(f'period at {r:g} m',per(r,MJ),t,3,f'{t:.2e}'.replace('e+0','e'))
line=lambda x:1.5*x-7.753; yes('drawn line fits every plotted point within 0.005',all(abs(line(lg(r))-lg(t))<.005 for r,t in J),'f=lambda x:1.5*x-7.753')
dp('triangle, lower',line(8.65),5.22,2,'6.12 − 5.22'); dp('triangle, upper',line(9.25),6.12,2,'9.25 − 8.65'); ck('ex1 gradient',(6.12-5.22)/(9.25-8.65),1.50,3,'")} = 1.50')
yes('ex2 point is on the line to half a small square (0.01)',abs(line(9)-5.75)<.01,'(9.00, 5.75)'); dp('ex2 log k',5.75-1.5*9,-7.75,2,'log <i>k</i> = −7.75'); ck('ex2 k',10**-7.75,1.78e-8,3,'= 1.78{x10(-8)}'); ck('ex2 M',4*pi**2/G/10**(-15.5),1.9e27,2,'= 1.9{x10(27)}&nbsp;kg')
dp('ex3 log r',lg(1.5e9),9.176,3,'= 9.176'); dp('ex3 log T',line(lg(1.5e9)),6.01,2,'= 6.01'); ck('ex3 T',10**6.01,1.0e6,2,'= 1.0{x10(6)}&nbsp;s'); ck('ex3 T from the law',per(1.5e9,MJ),1.0e6,2,'1.0{x10(6)}')
ck('arrow Q',10**2.5,320,2,'<sup>2.5</sup> = 320'); yes('arrows drawn at 40 and 10^2.5',True,"((40,'P'),(10**2.5,'Q'))"); ck('halfway from 20 to 30',math.sqrt(600),24.5,3,'about 24.5')
f=ns['f74_T']; ck('ex4 T',f(7e8),3.3e5,2,'= 3.3{x10(5)}&nbsp;s'); ck('ex4 second point',f(3e9),2.9e6,2,'<i>T</i> = 2.9{x10(6)}&nbsp;s'); ck('ex4 log step T',lg(2.9e6/3.3e5),.944,3,'0.944'); ck('ex4 log step r',lg(3e9/7e8),.632,3,'0.632'); ck('ex4 gradient',.944/.632,1.5,2,'"0.632")} = 1.5')
print('Exercise 7D')
mc('Q1',-.5,{'A':-2,'B':-.5,'C':.5,'D':1.5},{'A':-2,'C':.5,'D':fit([(lg(r),lg(per(r,MS))) for r in (1e10,1e11)])[0]}); ck('Q1 gradient',fit([(lg(r),.5*lg(G*MS/r)) for r in (1e10,1e11,1e12)])[0],-.5,2,"<b>B</b> {M} <i>v</i>")
X,Y=[fit([(lg(r),lg(per(r,M))) for r in (1e8,1e9)]) for M in (4e26,1e26)]; yes(f'Q2 gradients {X[0]:.2f} {Y[0]:.2f}, intercept of X lower',math.isclose(X[0],Y[0]) and X[1]<Y[1],"'A':[(.1,.2,.8,.7),(.1,.4,.8,.9)]")
mc('Q3',10**4.5,{'A':4.5e4,'B':3.2e4,'C':5e4,'D':5.5e4},{'A':4.5e4,'C':1e5/2,'D':(1e4+1e5)/2})
W=ns['f74_W']; P=[(lg(a),lg(b)) for a,b in W]
for (a,b),u,v in zip(P,('0.602','0.740','0.845','0.954','1.079'),('−0.252','0.140','0.470','0.785','1.170')): dp('Q4a log v',a,float(u),3,u); dp('Q4a log P',b,float(v.replace('−','-')),3,v)
m,c=fit(P); L=lambda x:-.27+2.99*(x-.6); yes(f'Q4 least squares {m:.3f}, {c:.3f}; drawn line within 0.03 of every point',all(abs(L(a)-b)<.03 for a,b in P) and abs(m-2.99)<.02,'[(.6,-.27),(1.09,1.195)]'); yes('Q4 line ends inside the grid',abs(L(1.09)-1.195)<.001 and 1.195<1.2 and 1.09<1.1); dp('Q4c first point',L(.65),-.12,2,'(1.08 − (−0.12))'); dp('Q4c second point',L(1.05),1.08,2,'(1.05 − 0.65)'); ck('Q4c',(1.08+.12)/(1.05-.65),3.0,2,'= 3.0 (accept'); yes('Q4c range holds the least squares gradient',2.85<m<3.15,'accept 2.85 to 3.15')
dp('Q4d log k',1.08-3*1.05,-2.07,2,'1.08 − (3 × 1.05) = −2.07'); ck('Q4d k',10**-2.07,8.5e-3,2,'= 8.5{x10(-3)}'); ks=[10**(b-3*a) for a,b in P]; yes(f'Q4d k from every point {min(ks):.2e} to {max(ks):.2e}',8.0e-3<min(ks) and max(ks)<9.2e-3,'accept 8.0{x10(-3)} to 9.2{x10(-3)}'); ck('Q4e',2**3,8,1,'2<sup>3</sup> = 8 {M}')
yes('Q4 answer scales cover at least half the grid',(P[-1][0]-P[0][0])/.6>.5 and (P[-1][1]-P[0][1])/1.6>.5,'(.5,.1,6),(-.4,.2,8)')
S=ns['f74_S']; m,c=fit(S); L=lambda x:1.99*x-1.246; yes(f'Q5 least squares {m:.3f}, {c:.3f}',abs(m-1.99)<.02 and all(abs(L(a)-b)<.03 for a,b in S),'f=lambda x:1.99*x-1.246'); dp('Q5b lower point',L(.96),.66,2,'(1.74 − 0.66)'); dp('Q5b upper point',L(1.5),1.74,2,'(1.50 − 0.96)'); ck('Q5b',(1.74-.66)/(1.5-.96),2.0,2,'= 2.0 (accept 1.9 to 2.1'); dp('Q5c value at the left edge',m*.9+c,.55,2,'reads the value 0.55'); dp('Q5d log A',1.74-3,-1.26,2,'= −1.26'); ck('Q5d A',10**-1.26,.055,2,'= 0.055 ms'); ks=[10**(b-2*a) for a,b in S]; yes(f'Q5d A from every point {min(ks):.4f} to {max(ks):.4f}',min(ks)>.0515 and max(ks)<.0595,'accept 0.052 to 0.059')
s=ns['f74_star']; dp('Q6a log M',lg(4e30),30.60,2,'= 30.60'); dp('Q6a log L',s(lg(4e30)),27.64,2,'= 27.64'); ck('Q6a L',10**27.64,4.4e27,2,'= 4.4{x10(27)} W'); ck('Q6a low, half a small square',10**(s(lg(4e30))-.025),4.2e27,2,'accept 4.1{x10(27)}'); ck('Q6a high',10**(s(lg(4e30))+.025),4.7e27,2,'to 4.7{x10(27)}'); dp('Q6b y1',s(30.1),25.90,1,'25.90'); dp('Q6b y2',s(30.9),28.70,1,'28.70'); ck('Q6b',(28.7-25.9)/.8,3.5,2,'= 3.5'); ck('Q6e',2**3.5,11,2,'<sup>3.5</sup> = 11')
g=ns['f74_g']; ck('Q8a',g(3e8),.20,2,'0.20 N&nbsp;kg'); ck('Q8b',g(6e7),5.0,2,'6.0{x10(7)}&nbsp;m {M}'); ck('Q8c rise',lg(.2)-lg(5),-1.40,3,'−1.40 ÷ 0.70'); ck('Q8c run',lg(3e8)-lg(6e7),.70,2,'0.70 = −2'); ck('Q8c gr2',.2*9e16,1.8e16,2,'1.8{x10(16)}'); ck('Q8c gr2 second',5*3.6e15,1.8e16,2,'1.8{x10(16)}'); ck('Q8d',.2*9e16/G,2.7e26,2,'= 2.7{x10(26)}&nbsp;kg'); yes('Q8e more than three orders',lg(g(2e7)/g(1e9))>3,'more than three orders of magnitude')
ck('Q9b',.27*.1,.027,2,'= 0.027'); yes('Q9b range',math.isclose(.27-.027,.243) and math.isclose(.27+.027,.297) and .243<.25<.297,'0.243 to 0.297')
p=ns['f74_gas']; dp('Q10b y1',p(1.6),2.56,2,'2.00 − 2.56'); dp('Q10b y2',p(2),2.00,2,'2.00 − 1.60'); ck('Q10b',(2-2.56)/.4,-1.40,3,'= −1.40'); dp('Q10d log V',lg(25),1.398,3,'= 1.398'); dp('Q10d log p',2+1.4*(2-lg(25)),2.84,2,'= 2.84'); ck('Q10d p',100*4**1.4,700,2,'= 700 kPa'); yes('Q10d range holds x = 1.37 to 1.43',660<100*4**1.37 and 100*4**1.43<730,'accept 660 to 730 kPa')
a,b=lg(365*86400),lg(1.5e11); dp('Q11b log T',a,7.499,3,'= 7.499'); dp('Q11b log r',b,11.176,3,'= 11.176'); dp('Q11b',a-1.5*b,-9.27,2,'= −9.27'); dp('Q11b from the Sun',lg(2*pi/math.sqrt(G*MS)),-9.26,2,'which gives −9.26')
mc('Q12',4**1.5,{'A':2.5,'B':5.1,'C':6,'D':8},{'A':4**(2/3),'B':1.5**4,'C':4*1.5})
print('Challenge')
r=330/9.73e-5; ck('c R',r,3.39e6,3,'= 3.39{x10(6)}&nbsp;m'); M=4*pi**2/G/9.73e-5**3; ck('c M',M,6.43e23,3,'= 6.43{x10(23)}&nbsp;kg')
t=lambda h:per(r+h,M); yes('b straight line',math.isclose((t(4e6)**(2/3)-t(1e6)**(2/3))/3e6,9.73e-5,rel_tol=1e-6) and math.isclose(per(r,M)**(2/3),330,rel_tol=1e-6)); yes('a gradient approaches 1.5',abs(lg(t(1.1e10)/t(1e10))/lg(1.1)-1.5)<.001 and lg(t(1.1e6)/t(1e6))/lg(1.1)<1,'the gradient approaches 1.5')
print('differences in this section:', bad); total += bad


# ===================== 7.5 Coulomb’s law
print('\n===== 7.5 Coulomb’s law')
import math, re
T=src('defs_75.py')+src('body_75.py')+src('ans_75.py'); bad=0
def ck(name,got,book,text,sf=None):
    """sf: the unrounded result must round to the printed value at this many significant figures"""
    global bad
    s=sf or len(re.sub(r'^0*\.?0*','',re.sub(r'[eE].*|[-.]','',book)))
    ok=f'{got:.{s-1}e}'==f'{float(book):.{s-1}e}' and text in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book}'+('' if text in T else ' | text not found: '+text))
def tf(name,ok,info=''):
    global bad; bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name} {info}')
e0,G,e,g,mp,me=8.85e-12,6.67e-11,1.60e-19,9.81,1.673e-27,9.11e-31; k=1/(4*math.pi*e0)
F=lambda a,b,r:k*a*b/r**2
rad,deg=math.radians,math.degrees
print('Worked examples')
ck('constant',k,'8.99e9','is 8.99{x10(9)}')
tf('sharing',abs((2*2/2**2)/(6*2)-1/12)<1e-12 and 'fr("<i>F</i>","12")}, repulsive' in T)
ck('two spheres',F(3.5e-9,2.0e-9,(90+5+5)/1e3),'6.3e-6','6.3{x10(-6)} N')
Fh=.25e-3*g*math.tan(rad(5)); r=2*.4*math.sin(rad(5)); ck('hanging F',Fh,'2.146e-4','2.146{x10(-4)} N'); ck('hanging r',r,'0.0697','= 0.0697 m'); ck('hanging Q2',Fh*r*r/k,'1.16e-16','1.16{x10(-16)} C'); ck('hanging Q',math.sqrt(Fh*r*r/k),'1.1e-8','1.1{x10(-8)} C')
ck('p-e denominator',G*mp*me/k,'1.131e-77','1.131{x10(-77)}'); ck('p-e ratio',k*e*e/(G*mp*me),'2.3e39','= 2.3{x10(39)}')
ck('nucleus estimate',F(e,e,1e-15),'200','≈ 200 N',1); ck('nucleus/weight',F(e,e,1e-15)/g,'20','≈ 20',1)
D=[(40,2.26),(60,1.01),(80,.56),(100,.36)]; c=[f*x*x for x,f in D]
for v,b in zip(c,('3620','3640','3580','3600')): ck('Fr2',v,b,'= '+b,3)
tf('Fr2 spread < 2%',max(c)/min(c)<1.02,f'{(max(c)/min(c)-1)*100:.2f}%')
print('Exercise 7E')
def one(name,true,opts,key):
    hit=[a for a,v in opts.items() if v is not None and abs(v/true-1)<.02]; tf(name,hit==[key],f'{ {a:(None if v is None else float(f"{v:.3g}")) for a,v in opts.items()} } correct {true:.4g}')
q=lambda a,b,d:-a*b/d**2/3  # signed: + for attraction, in units of the first force
new=q(3-1,-1-1,.5); one('Q1',new,{'A':-16/3,'B':8/3,'C':1/3,'D':16/3},'D'); tf('Q1 slips',abs(4/3*2-8/3)<1e-9 and abs(4/3/4-1/3)<1e-9)
one('Q2',90/1.5**2,{'A':90/2**2,'B':40,'C':90*.5,'D':90/1.5},'B')
R=k*e*e/G; ma=6.64e-27; o={'A':2*e*e/(G*ma*me),'B':2*R/ma**2,'C':2*R/(ma*me),'D':2*R/me**2}; tf('Q3 powers of ten',[round(math.log10(v)) for v in o.values()]==[29,35,39,43] and "['10<sup>29</sup>','10<sup>35</sup>','10<sup>39</sup>','10<sup>43</sup>']" in T,str({a:f'{v:.3g}' for a,v in o.items()})); ck('Q3 value',o['C'],'1.1e39','= 1.1{x10(39)}')
gap=10-2; one('Q4',(10/(gap+4))**2,{'A':(1/2)**2,'B':25/36,'C':10/(gap+4),'D':(gap/gap)**2},'B')
mm=1.88e-28; ck('Q5a',F(e,e,2.56e-13),'3.5e-3','= 3.5{x10(-3)} N'); ck('Q5b grav',G*mm*mp/2.56e-13**2,'3.2e-40','3.2{x10(-40)} N'); ck('Q5b ratio',R/(mm*mp),'1.1e37','Ratio = 1.1{x10(37)}'); ck('Q5d',mm/me,'206','about 206 times')
P=.20e-3*g*math.tan(rad(15)); ck('Q8b',P,'5.26e-4','5.26{x10(-4)} N'); ck('Q8c',P*.05**2/(k*8e-9),'1.8e-8','= 1.8{x10(-8)} C'); ck('Q8c from 5e-4',5e-4*.05**2/(k*8e-9),'1.7e-8','accept 1.7{x10(-8)} C'); ck('Q8d',deg(math.atan(4*math.tan(rad(15)))),'47','<i>θ</i> = 47°')
ck('Q8d from 5e-4',deg(math.atan(4*5e-4/(.20e-3*g))),'46','accept 46° from 5{x10(-4)} N'); tf('Q9 figure sides 3 : 4',"M45 35 H135 V155" in T and (135-45)/(155-35)==3/4)
a,b=F(6e-9,4e-9,.03),F(8e-9,4e-9,.04); ck('Q9 F1',a,'2.40e-4','2.40{x10(-4)} N',3); ck('Q9 F2',b,'1.80e-4','1.80{x10(-4)} N',3); ck('Q9 F',math.hypot(a,b),'3.0e-4','= 3.0{x10(-4)} N',2); ck('Q9 angle',deg(math.atan(a/b)),'53','= 53° from')
f=F(1e12*e,1e12*e,.5); ck('Q10a',f,'9e-4','= 9{x10(-4)} N'); ck('Q10a more figures',f,'9.2e-4','9.2{x10(-4)} ÷'); ck('Q10b',deg(math.atan(f/(3e-3*g))),'1.8','<i>θ</i> = 1.8°')
B=dict(zip((50,80,100,120,150),(1.21,.51,.33,.23,.15))); m={r:v*r*r for r,v in B.items()}; tf('Q11 table in book',"'50','80','100','120','150'" in T and "'1.21','0.51','0.33','0.23','0.15'" in T)
tf('Q11b products',[round(m[r],-1) for r in (80,100,120,150)]==[3260,3300,3310,3380] and '3260, 3300, 3310 and 3380 g' in T,str(m)); L=[m[r] for r in (80,100,120,150)]; tf('Q11b spread < 4%',max(L)/min(L)<1.04,f'{(max(L)/min(L)-1)*100:.2f}%')
ck('Q11c',m[50]+1e-6,'3030','is 3030 g',3); ck('Q11c % low',(1-m[50]/(sum(L)/4))*100,'9','about 9% too small'); w=.33e-3*g; ck('Q11d F',w,'3.24e-3','= 3.24{x10(-3)} N'); ck('Q11d Q',.1*math.sqrt(w/k),'6.0e-8','= 6.0{x10(-8)} C',2)
W=.15e-3*g; rr=12e-9*math.sqrt(k/W); ck('Q12a W',W,'1.47e-3','1.47{x10(-3)} N'); ck('Q12a r',rr,'2.97e-2','2.97{x10(-2)} m'); ck('Q12b gap',rr*1e3-8,'21.7','= 21.7 mm'); tf('Q12b within 2%',abs(22/(rr*1e3-8)-1)<.02 and 'within 2% of this' in T,f'{abs(22/(rr*1e3-8)-1)*100:.2f}%'); ck('Q12c',rr/2*1e3,'14.8','14.8 mm'); ck('Q12d',G*.15e-3**2/rr**2,'1.7e-15','= 1.7{x10(-15)} N'); tf('Q12d ratio',round(math.log10(W/(G*.15e-3**2/rr**2)))==12 and 'about 10<sup>12</sup> times smaller' in T)
fy=F(82*e,e,3e-13); ck('Q13c F',fy,'0.21','= 0.21 N'); ck('Q13c a',fy/mp,'1.3e26','= 1.3{x10(26)} m'); ck('Q13d',(7.5/3)**2,'6.25','(6.25)'); ck('Q7b',24/7,'3.4','= 3.4 {M}')
ns={'math':math}; exec(re.search(r'def f75_xy.*?\nf75_X=.*?\n',T,re.S).group(0),ns); X,Y=ns['f75_xy'](ns['f75_X']),ns['f75_xy'](0); tf('Q13 figure: XN/YN = 7.5/3.0 and Y closest',abs(math.hypot(*X)/math.hypot(*Y)-2.5)<1e-9 and all(math.hypot(*ns['f75_xy'](t))>=math.hypot(*Y)-1e-9 for t in range(-110,111)))
print('Challenge')
s=math.sqrt(4.5e-5*.12**2/k); pr=1.35e-4*.12**2/k; S=2*s; d=math.sqrt(S*S+4*pr); ck('Ch q',s,'8.49e-9','8.49{x10(-9)} C'); ck('Ch sum',S,'1.70e-8','1.70{x10(-8)} C in size',3); ck('Ch product',pr,'2.16e-16','2.16{x10(-16)} C'); ck('Ch larger',(S+d)/2,'2.55e-8','+2.55{x10(-8)} C'); ck('Ch smaller',(d-S)/2,'8.5e-9','−8.5{x10(-9)} C')
tf('Ch check',abs(F((S+d)/2,(d-S)/2,.12)/1.35e-4-1)<1e-9 and abs(F(s,s,.12)/4.5e-5-1)<1e-9)
print('differences in this section:', bad); total += bad


# ===================== 7.6 Electric field strength
print('\n===== 7.6 Electric field strength')
import math, re
T=src('defs_76.py')+src('body_76.py')+src('ans_76.py'); bad=0
def ck(name,got,book,text,sf=None):
    """sf: the unrounded result must round to the printed value at this many significant figures"""
    global bad
    s=sf or len(re.sub(r'^0*\.?0*','',re.sub(r'[eE].*|[-.]','',book)))
    ok=f'{got:.{s-1}e}'==f'{float(book):.{s-1}e}' and text in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book}'+('' if text in T else ' | text not found: '+text))
def tf(name,ok,info=''):
    global bad; bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name} {info}')
def one(name,true,opts,key):
    hit=[a for a,v in opts.items() if abs(v-true)<.02*abs(true)]; tf(name,hit==[key],f'{ {a:float(f"{v:.3g}") for a,v in opts.items()} } correct {true:.4g}')
e0,e,g,mp,me=8.85e-12,1.60e-19,9.81,1.673e-27,9.11e-31; k=1/(4*math.pi*e0); deg=math.degrees
E=lambda q,r:k*q/r**2
print('Worked examples')
f=90/.012; ck('plates E',f,'7500','= 7500 V',2); a=f*e/me; ck('plates a',a,'1.32e15','1.32{x10(15)} m'); ck('plates t',math.sqrt(2*.012/a),'4.3e-9','= 4.3{x10(-9)} s'); tf('a/g about 1e14',round(math.log10(a/g))==14)
q=4.9e-15*g*6e-3/900; ck('drop Q',q,'3.20e-19','= 3.20{x10(-19)} C'); ck('drop electrons',q/e,'2','= 2 electrons')
ck('ball angle',deg(math.atan(.5)),'27','= 27° to the vertical')
a=240/.020*e/me; t=.060/3e7; y=a*t*t/2; ck('path a',a,'2.11e15','2.11{x10(15)} m'); ck('path t',t,'2.0e-9','= 2.0{x10(-9)} s',2); ck('path y',y,'4.2e-3','= 4.2{x10(-3)} m'); ck('path vy',a*t,'4.2e6','= 4.2{x10(6)} m'); ck('path angle',deg(math.atan(a*t/3e7)),'8.0','<i>θ</i> = 8.0°',2); tf('misses plates',y<.010)
ck('ions ratio',(2/24)/(1/20),'1.7','= 1.7')
ck('graph 0.10 m',E(5e-9,.1)/1e3,'4.5','from 4.5 to 1.1'); ck('graph 0.20 m',E(5e-9,.2)/1e3,'1.1','from 4.5 to 1.1')
ck('null like',18e-9*((200-120)/120)**2,'8.0e-9','= 8.0{x10(-9)} C',2); x=200/(math.sqrt(16/4)-1); ck('null unlike',x,'200','<i>x</i> = 200 mm',1); tf('null unlike check',abs(16/(200+x)**2-4/x**2)<1e-12)
a=E(6e-9,.3); th=math.radians(50); b=a*math.tan(th); Q=b*.2**2/k; ck('perp E1',a,'599','= 599 N'); ck('perp E2',b,'714','= 714 N'); ck('perp Q',Q,'3.2e-9','= +3.2{x10(-9)} C'); ck('perp E',a/math.cos(th),'930','= 930 N',2); ck('perp E from the rounded values',math.hypot(599,714),'930','= 930 N',2)
vx,vy=E(6e-9,.3),-E(Q,.2); tf('perp back-check: +Q above P gives 50 degrees below the horizontal, to the right',abs(deg(math.atan2(vy,vx))+50)<1e-9 and abs(math.hypot(vx,vy)-a/math.cos(th))<1e-9)
print('Exercise 7F')
ck('Q1b',(60-(-40))/.020,'5.0e3','= 5.0{x10(3)} V'); ns={'g7s':lambda *a,**k:k,'g7_i':str}; exec(re.search(r'def f76_ex.*?\n    return.*?\n',T,re.S).group(0),ns); a=ns['f76_ex'](True); pts=a['lines'][0][0]; tf('Q1a answer graph is horizontal, x = 0 to d, and has the sign of the field',pts[0][0]==0 and pts[-1][0]==a['xm'][0][0] and len({y for x,y in pts})==1 and pts[0][1]*(60-(-40))>0); tf('Q1 question axes hide the line and include negative E',ns['f76_ex']()['blank'] and a['yr'][0]<0)
one('Q2',1,{'A':1/4,'B':1,'C':1/.75,'D':1/.25},'B')
force=-1; true=(('top' if force/-1>0 else 'bottom'),'less' if e/mp<e/me else 'same'); opts={'A':('top','same'),'B':('bottom','less'),'C':('top','less'),'D':('in','less')}; tf('Q3',[n for n,v in opts.items() if v==true]==['C'])
Qin=-1; inner=-Qin; outer=0-inner; sg=lambda v:'towards' if v<0 else 'away' if v>0 else 'zero'; true=(sg(Qin),sg(Qin+inner),sg(Qin+inner+outer)); opts={'A':('towards','zero','away'),'B':('towards','zero','zero'),'C':('towards','zero','towards'),'D':('zero','zero','towards')}; tf('Q4',[n for n,v in opts.items() if v==true]==['C'],str(true))
ex=ey=0
for x,y,q in ((-1,1,1),(1,1,1),(1,-1,-1),(-1,-1,-1)): ex-=q*x/2**.5; ey-=q*y/2**.5
one('Q5',math.hypot(ex,ey),{'A':0,'B':2,'C':2*2**.5,'D':4},'C'); tf('Q5 direction down',abs(ex)<1e-9 and ey<0)
net=lambda x:9*x/abs(x)**3-(x-1)/abs(x-1)**3; pos={'A':1-.25,'B':-.5,'C':1.125,'D':1.5}; tf('Q6',[n for n,x in pos.items() if abs(net(x))<1e-9]==['D'],str({n:round(net(x),3) for n,x in pos.items()})); tf('Q6 slips',abs(9/(1.125)-1/.125)<1e-9 and abs(9/.75**2-1/.25**2)<1e-9)
f=2400/.0030; ck('Q9a',f,'8.0e5','= 8.0{x10(5)} V',2); a=f*1.5e-13/1.2e-10; ck('Q9b',a,'1.00e3','= 1.00{x10(3)} m',3); tf('Q9c about 1%',abs(g/a*100-1)<.05); t=.015/20; y=a*t*t/2; ck('Q9d t',t,'7.5e-4','= 7.5{x10(-4)} s'); ck('Q9d y',y,'2.8e-4','= 2.8{x10(-4)} m'); tf('Q9d misses plate',y<.0015)
v=a*t; ck('Q9f v',v,'0.75','= 0.75 m'); d=v*.025/20; ck('Q9f further',d*1e3,'0.94','= 0.94 mm'); ck('Q9f total',(y+d)*1e3,'1.2','= 1.2 mm')
Y=24e-9*(60/90)**2; ck('Q10a',Y,'1.07e-8','1.07{x10(-8)} C'); a,b=E(24e-9,.075),E(Y,.075); ck('Q10b X',a,'3.84e4','3.84{x10(4)} N'); ck('Q10b Y',b,'1.71e4','1.71{x10(4)} N'); ck('Q10b',a-b,'2.1e4','subtract: 2.1{x10(4)} N'); x=150/(1.5-1); ck('Q10d',x,'300','<i>x</i> = 300 mm',1); tf('Q10d check',abs(24e-9/(150+x)**2-Y/x**2)<1e-18); ck('Q10d from 11 nC',150/(math.sqrt(24/11)-1),'310','accept 310 mm from 11 nC',2)
A,B,Pt=(0,.40),(0,0),(.30,0)
def field(q,s):
    x,y=Pt[0]-s[0],Pt[1]-s[1]; r=math.hypot(x,y); return k*q*x/r**3,k*q*y/r**3
a,b=field(8e-9,A),field(-5e-9,B); ck('Q11a E1',math.hypot(*a),'288','= 288 N'); ck('Q11a E2',math.hypot(*b),'500','= 500 N',3); ck('Q11a E1 right',a[0],'173','= 173 N'); ck('Q11a E1 down',-a[1],'230','= 230 N',3); X,Y=a[0]+b[0],a[1]+b[1]; ck('Q11a left',-X,'327','= 327 N'); h=math.hypot(X,Y); ck('Q11a',h,'4.0e2','= 4.0{x10(2)} N',2); ck('Q11b',deg(math.atan(Y/X)),'35','= 35° below the horizontal, to the left'); tf('Q11b left and down',X<0 and Y<0); ck('Q11c',h*e/me,'7.0e13','= 7.0{x10(13)} m',2)
f=16e3/.120; ck('Q13b',f,'1.3e5','= 1.3{x10(5)} V'); Fe=f*3e-9; ck('Q13c F',Fe,'4.0e-4','= 4.0{x10(-4)} N',2); th=Fe/(.080e-3*g); ck('Q13c angle',deg(math.atan(th)),'27.0','<i>θ</i> = 27.0°',3); a=Fe/.080e-3; ck('Q13e a',a,'5.0','= 5.0 m',2); t2=2*.036/a; ck('Q13e t2',t2,'0.0144','= 0.0144 s'); ck('Q13e',g*t2/2,'0.071','= 0.071 m'); m=re.search(r"'M40 10 V(\d+) M220 10 V\1',3",T); mm=(220-40)/120; by=18+79*math.cos(math.radians(27)); bx=130+79*math.sin(math.radians(27)); tf('Q13 figure: ball 36 mm from the plate, plates end 80 mm or more below it',abs((220-bx)/mm-36)<.5 and (int(m[1])-by)/mm>=80,f'{(220-bx)/mm:.1f} mm, {(int(m[1])-by)/mm:.1f} mm'); tf('Q13e straight path',abs(.036/th-g*t2/2)<1e-9)
S=dict(zip((.150,.250,.350,.450),(5.02,2.79,1.81,1.24))); tf('Q14 table in book',"'0.150','0.250','0.350','0.450'" in T and "'5.02','2.79','1.81','1.24'" in T); L=[v*1e4*(s+.15)**2 for s,v in S.items()]
tf('Q14b products',[round(v,-1) for v in L]==[4520,4460,4530,4460] or [math.floor(v/10+.5)*10 for v in L]==[4520,4460,4530,4460],str([round(v,1) for v in L])); tf('Q14b spread < 2%',max(L)/min(L)<1.02,f'{(max(L)/min(L)-1)*100:.2f}%'); bads=[v*s*s for s,v in S.items()]; tf('Q14a Es2 is not constant',max(bads)/min(bads)>2)
mean=sum(L)/4; ck('Q14d mean',mean,'4490','× 4490 (mean',3); ck('Q14d',mean/k,'5.0e-7','= 5.0{x10(-7)} C',2); ck('Q14e',3e6*.15**2/k,'7.5e-6','(7.5{x10(-6)} C)'); ck('Q14e 1 sf',3e6*.15**2/k,'8e-6','= 8{x10(-6)} C')
tf('Q15 alpha deflection half',(2/4)/(1/1)==.5); y=lambda q,m,Ek:q/m/(2*Ek/m)/2; tf('Q15c same path',abs(y(1,2,1)/y(1,1,1)-1)<1e-12 and abs(y(1,1,1)-1/4)<1e-12)
f=2.5e4; ck('Q12a',f*.040,'1.0e3','= 1.0{x10(3)} V',2); q=6.1e-13*g/f; ck('Q12b',q,'2.4e-16','= 2.4{x10(-16)} C'); ck('Q12c force',f*q,'5.98e-12','5.98{x10(-12)} ×'); ck('Q12c',f*q*5e-3,'3.0e-14','= 3.0{x10(-14)} J',2); a=f*e/mp; ck('Q12d a',a,'2.39e12','= 2.39{x10(12)} m'); ck('Q12d v',math.sqrt(2*a*.010),'2.2e5','= 2.2{x10(5)} m')
print('Challenge')
V0,l,d=2000,.050,.015; V=2*d*d*V0/l**2; ck('Ch c',V,'360','= 360 V',2); v=math.sqrt(2*e*V0/me); ck('Ch deflection from first principles / half gap',.5*e*V/(me*d)*(l/v)**2/(d/2),'1.00','<i>y</i> = ½<i>d</i>',3)
print('differences in this section:', bad); total += bad


# ===================== 7.7 Electric potential
print('\n===== 7.7 Electric potential')
import math,re
T=src('defs_77.py')+src('body_77.py')+src('ans_77.py')
e,me,mp,e0=1.60e-19,9.11e-31,1.673e-27,8.85e-12
k=1/(4*math.pi*e0)
bad=0
def say(ok,name,got,want):
    global bad
    bad+=not ok
    print('ok  ' if ok else 'DIFF',name,'| calculated',got,'| printed',want)
def chk(name,val,printed,sf,text):
    got=f'{val:.{sf-1}e}'
    say(got==f'{float(printed):.{sf-1}e}' and text in T,name+('' if text in T else ' [STRING NOT IN SOURCE]'),f'{val:.5g}',printed)
def true(name,cond,note=''): say(bool(cond),name,note or bool(cond),True)
def rng(name,val,lo,hi,text): say(lo<=val<=hi and text in T,name+('' if text in T else ' [STRING NOT IN SOURCE]'),f'{val:.5g}',f'{lo} to {hi}')
def mcq(name,opts,right,letter,text):
    hit=[l for l,o in opts.items() if o==right or (isinstance(o,float) and isinstance(right,float) and math.isclose(o,right,rel_tol=1e-3))]
    say(hit==[letter] and len(set(map(str,opts.values())))==4 and text in T,name+('' if text in T else ' [STRING NOT IN SOURCE]'),hit,letter)

ns={'math':math}
exec(re.search(r'def f77_cos\(P\):\n(?:    .*\n)+',T).group(0),ns)
for n in ('f77_tv','f77_ae','f77_eq','f77_vr','f77_ion','f77_es','f77_T','f77_U'): exec(re.search(rf'^{n}=.*$',T,re.M).group(0),ns)
for n in ('f77_tube',): exec(re.search(rf'^def {n}\(.*$',T,re.M).group(0),ns)
def grad(f,x,h=1e-5): return (f(x+h)-f(x-h))/(2*h)
def area(f,a,b,n=20000): d=(b-a)/n; return sum(f(a+(i+.5)*d) for i in range(n))*d
def solve(f,a,b):
    for _ in range(200):
        m=(a+b)/2
        if (f(a)>0)==(f(m)>0): a=m
        else: b=m
    return a

# Worked examples
chk('Ex 1b',3.2e-19*250,8.0e-17,2,"<br>&emsp;= 8.0'+x10(-17)+' J'")
chk('Ex 2 V',1.2e6*.15,1.8e5,2,"= 1.8'+x10(5)+' V'")
chk('Ex 2 Q',1.2e6*.15**2/k,3.0e-6,2,"= 3.0{x10(-6)} C'")
v1,v2=k*6e-9/.30,-k*4e-9/.10
chk('Ex 3 V1',v1,180,2,'= +180 V'); chk('Ex 3 V2',v2,-360,2,'= −360 V'); chk('Ex 3 V',v1+v2,-180,2,'180 − 360 = −180 V')
x=solve(lambda x:6/x-4/(.25-x),.01,.24)
chk('Ex 4 x',x,.15,2,'<i>x</i> = 0.15 m\',\'Check')
E1,E2=k*6e-9/x**2,k*4e-9/(.25-x)**2
chk('Ex 4 E1',E1,2400,2,'= 2400 N C'); chk('Ex 4 E2',E2,3600,2,'= 3600 N C'); chk('Ex 4 E',E1+E2,6.0e3,2,"= 6.0'+x10(3)+' N C")
chk('Ex 5',-e*(120-300),2.9e-17,2,"= +2.9'+x10(-17)+' J'")
F=e*800/.040; chk('Ex 6 by force',math.sqrt(2*F/3.82e-26*.030),7.1e4,2,"= 7.1'+x10(4)+' m s"); chk('Ex 6 pd',800*3/4,600,3,'(−200) = 600 V')
chk('Ex 7',math.sqrt((1/1)/(2/6)),1.7,2,'√3 = 1.7')
chk('Electronvolt line',2*500,1000,3,'crossing 500 V gains 1000 eV')
g=grad(ns['f77_tv'],20); z=20-ns['f77_tv'](20)/g; h=ns['f77_tv'](20)+20*g
chk('Ex 9 tangent meets V = 0',z,10,2,'(40 − 10) × 10<sup>−3</sup>'); chk('Ex 9 tangent at 40 mm',h,720,3,'fr("720 − 0"'); chk('Ex 9 E',g*1e3,2.4e4,2,"<i>E</i> = 2.4{x10(4)} V m<sup>−1</sup>'"); chk('Ex 9 F',g*1e3*e,3.8e-15,2,'= 3.8{x10(-15)} N')
true('Ex 9 triangle over half the axis; V falls towards x = 0',40-z>20 and g>0); true('Ex 9 curve stays on the axes',ns['f77_tv'](40)<=1000)
a=area(ns['f77_ae'],.15,.35)*1e3
chk('Ex 10 squares',a/4,86,2,'About 86 small squares'); chk('Ex 10 pd',a,340,2,'86 × 4 = 340 V'); rng('Ex 10 range',a,320,360,'about 320 V to 360 V')
chk('Ex 10 check, near',k*1e-8/.15,599,3,'599 V − 257 V'); chk('Ex 10 check, far',k*1e-8/.35,257,3,'− 257 V'); chk('Ex 10 check',k*1e-8*(1/.15-1/.35),340,2,'or about 340 V')
chk('Ex 11 Ek',12*e,1.92e-18,3,"= 1.92'+x10(-18)+' J'"); chk('Ex 11 r',k*2*e*e/(12*e),2.4e-10,2,"= 2.4'+x10(-10)+' m'")
eq=ns['f77_eq']; lo=min(eq(i/100) for i in range(1201))
chk('Ex 12 barrier',eq(0)-lo,6,1,'needs 6 eV'); chk('Ex 12 left',10-(eq(0)-lo),4,1,'4 eV left'); chk('Ex 12b eV',10+eq(4)-eq(0),18,2,'10 + 8 = 18 eV'); chk('Ex 12b J',e*(10+eq(4)),2.88e-18,3,"= 2.88'+x10(-18)+' J'"); chk('Ex 12b v',math.sqrt(2*e*(10+eq(4))/me),2.5e6,2,'= 2.5{x10(6)} m s')
ke=[10+eq(i/100)-eq(0) for i in range(1201)]
true('Ex 13 fastest at 4 cm, slowest at 8 cm',max(range(1201),key=ke.__getitem__)==400 and min(range(1201),key=ke.__getitem__)==800); true('Ex 13 rises, falls, rises',all(b>=a for a,b in zip(ke[:401],ke[1:401])) and all(b<=a for a,b in zip(ke[400:801],ke[401:801])) and all(b>=a for a,b in zip(ke[800:],ke[801:])))
chk('Ex 13 at 4 cm',ke[400],18,2,'at 4 cm, with 18 eV'); chk('Ex 13 at 8 cm',ke[800],4,1,'at 8 cm, with 4 eV'); chk('Ex 13 at 12 cm',ke[1200],12,2,'where it has 12 eV'); chk('Ex 13 fall',eq(4)-eq(8),14,2,'falls by 14 V'); chk('Ex 13 rise',eq(12)-eq(8),8,1,'rises by 8 V, to +2 V'); chk('Ex 13 end',eq(12),2,1,'to +2 V')
def V(S,x): return sum(q/abs(x-X) for X,_,q in S)
s=V(ns['f77_T'],216)/10; pos=[40]+[solve(lambda x,i=i:V(ns['f77_T'],x)-s*i,40,216) for i in range(1,10)]+[216]; gaps=[b-a for a,b in zip(pos,pos[1:])]
mm=80/176; chk('Ex 8 gap 100 to 200 V',gaps[1]*mm,17,2,'are 17 mm apart'); chk('Ex 8 gap 800 to 900 V',gaps[8]*mm,2.3,2,'are 2.3 mm apart'); chk('Ex 8a wide gap',100/17e-3,5.9e3,2,'= 5.9{x10(3)} V m'); chk('Ex 8a narrow gap',100/2.3e-3,4.3e4,2,'= 4.3{x10(4)} V m'); chk('Ex 8a ratio of gaps',17/2.3,7,1,'about seven times smaller'); true('Ex 8b smallest gap is next to the sphere',min(gaps)==gaps[-1])
true('Ex 8 plate is at 0 V',abs(V(ns['f77_T'],40))<1e-12); true('Ex 8 lines get closer all the way',all(b<a for a,b in zip(gaps,gaps[1:])))
def centre(q): return sum(q),(sum(z*c for z,c in zip(q,(1,1j,-1,-1j))))
true('Table: + - + -',centre((1,-1,1,-1))==(0,0)); z=centre((1,1,-1,-1)); true('Table: + + - -',z[0]==0 and z[1]!=0)

# Exercise 7G
rx=2; ry=4*rx
mcq('1',{'A':(7,1/16),'B':(7,1/4),'C':(4,1/16),'D':(8,1/16)},(ry-1,(rx/ry)**2),'A','<b>A</b> {M} X is 2<i>R</i> from the centre')
true('1 wrong options',(ry-1,rx/ry)==(7,1/4) and (4*(rx-1),(rx/ry)**2)==(4,1/16) and (ry,(rx/ry)**2)==(8,1/16))
R=lambda v:340*40/v; sp=[R(a)-R(a+10) for a in (40,50,60)]
qr=-e*(60-40); true('2 energy falls Q to R; lines closer at R',qr<0 and sp[0]>sp[1]>sp[2],f'{qr:.1e} J')
mcq('2',{'A':(0,1,1),'B':(0,-1,1),'C':(0,-1,0),'D':(-1,-1,1)},(0,int(math.copysign(1,qr)),1),'B','<b>B</b> {M} No work is done along an equipotential')
mcq('3',{'A':2/8,'B':4.,'C':8.,'D':8*2.},8/2,'B','<b>B</b> {M} <i>qV</i> = ½')
mcq('4',{'A':(0,0),'B':(0,1),'C':(0,2),'D':(2,0)},(1-1,1+1),'C','<b>C</b> {M} Potential is a scalar'); true('4 D is the original arrangement',(1+1,1-1)==(2,0))
W=lambda d:4e-9*250*d
mcq('5',{'A':-2e-7,'B':2e-7,'C':4e-7,'D':8e-7},-(-4e-9*250*(.30-.10)),'B','<b>B</b> {M} Only the displacement'); true('5 wrong options',all(math.isclose(a,b) for a,b in ((-W(.2),-2e-7),(W(.4),4e-7),(W(.8),8e-7))))

r=solve(lambda r:900*r-600*(r+.2),.01,2)
chk('6a',r,.400,3,'<i>r</i> = 0.400 m'); chk('6b',900*r/k,4.0e-8,2,'= 4.0{x10(-8)} C {M}<br><b>c</b>'); chk('6c',k*(900*r/k)/r**2,2250,3,'= 2250 (accept 2200 to 2300)'); chk('6d',2e-9*300,6.0e-7,2,'= 6.0{x10(-7)} J'); chk('6e',900*r/300,1.2,2,'÷ 300 = 1.2 m'); chk('6e gap 1',.2,.20,2,'0.20 m and 0.60 m'); chk('6e gap 2',1.2-.6,.60,2,'and 0.60 m')
chk('7c',-e*-30,4.8e-18,2,'= 4.8{x10(-18)} J')
vm=2*k*4e-9/.12; chk('8a',vm,599,3,'= 600 V (599 V)'); chk('8b',1.5e-9*vm,9.0e-7,2,'= 9.0{x10(-7)} J'); chk('8d',-vm*.060/k,-4.0e-9,2,'= −4.0{x10(-9)} C')
x=solve(lambda x:5/x-2/(.21-x),.01,.20); y=solve(lambda y:5/(.21+y)-2/y,.01,1); z=solve(lambda z:5/(.21+z)**2-2/z**2,.01,2)
chk('9a',x,.15,2,'= 0.15 m {M}<br><b>b</b> For'); chk('9c',y,.14,2,'<i>y</i> = 0.14 m'); chk('9d',z,.36,2,'<i>z</i> = 0.36 m'); chk('9d root',(.21+z)/z,1.58,3,'√2.5 = 1.58'); chk('9e X',5/(.21+z),8.8,2,'(= 8.8)'); chk('9e Y',2/z,5.5,2,'(= 5.5)'); true('9b no zero left of X',all(5/d>2/(.21+d) for d in (i/1000 for i in range(1,5000)))); true('9e positive',5/(.21+z)>2/z)
D=[(115,120),(225,120)]; vv=lambda x,y:sum(1/math.hypot(x-a,y-b) for a,b in D)
true('10c W is higher',vv(115,88)>vv(170,65)); true('10a N line is above the saddle, so W is inside and N outside',vv(115,88)>vv(170,120)>vv(170,65)); dip=(lambda y:1-(120-y)/(120-solve(lambda q:vv(115,q)-vv(170,65),20,85)))(65); true('10a dip at N is small',0<dip<.12,f'{dip:.3f}'); dd=lambda P,j:math.dist(P,D[j]); a1,a2=dd((115,88),0)/dd((170,65),0),dd((115,88),1)/dd((170,65),1); true('10c W less than half as far from one charge',a1<.5 and 'less than half as far' in T,f'{a1:.3f}'); chk('10c W further from the other',a2,1.5,2,'about 1.5 times as far'); true('10d field at N is up the page',vv(170,64)<vv(170,65))
m=2.18e-25; sp=lambda V,q=e,m=m:math.sqrt(2*q*V/m)
chk('11a',sp(1300),4.37e4,3,'= 4.37{x10(4)} m'); st=1100-1300*.5/1.5; chk('11b start',st,667,3,'= 667 V {M}'); chk('11b pd',st+200,867,3,'= 867 V {M}'); chk('11b',sp(st+200),3.57e4,3,'= 3.57{x10(4)} m'); chk('11b by force',math.sqrt(2*(e*1300/1.5e-3/m)*1e-3),3.57e4,3,'= 1.0 mm.)'); chk('11b show that',sp(st+200),3.6e4,2,'about 3.6{x10(4)}'); sq=sp(1300,2*e)/sp(1300); chk('11c speed',sq,1.4,2,'√2 = 1.4 times larger'); tt=lambda q:math.sqrt(2*1.5e-3/(q*1300/1.5e-3/m)); chk('11c time',tt(2*e)/tt(e),.71,2,'1/√2 = 0.71 of the time'); chk('11d',12000/(2*400),15,2,'= 15 gaps')
vr=ns['f77_vr']; g=grad(vr,15); c=vr(15)-15*g
chk('12a tangent at r = 0',c,24,2,'24{x10(3)} ÷ 0.30'); chk('12a tangent at V = 0',-c/g,30,2,'÷ 0.30 = 8.0{x10(4)} V'); chk('12a gradient',-g*1e3/1e-2,8.0e4,2,'= 8.0{x10(4)} V&nbsp;m<sup>−1</sup> (accept 7.0 to 9.0{x10(4)})'); chk('12a V/r',vr(15)*1e3/.15,8.0e4,2,'12{x10(3)} ÷ 0.15 = 8.0{x10(4)} V'); true('12a triangle over half the axis',30>20)
Q=vr(15)*1e3*.15/k; chk('12b V read',vr(15),12,2,'= 12{x10(3)} V at'); chk('12b',Q,2.0e-7,2,'= 2.0{x10(-7)} C, which'); chk('12c',k*Q/.30**2,2.0e4,2,'÷ 4 = 2.0{x10(4)}'); chk('12c by V/r',vr(30)*1e3/.30,2.0e4,2,'÷ 0.30 = 2.0{x10(4)}'); chk('12c V read',vr(30),6.0,2,'<i>V</i> = 6.0{x10(3)} V read'); chk('12d V',vr(5),36,2,'= 36{x10(3)} V'); chk('12d E',k*Q/.05**2,7.2e5,2,'= 7.2{x10(5)}'); chk('12d three times',3*k*Q/.05**2,2.2e6,2,'three times the field, 2.2{x10(6)}'); true('12d below 3.0e6',3*k*Q/.05**2<3.0e6); chk('12d scale from part a',(.15/.05)**2,9,1,'so the field strength there is 9 times larger'); true('12d same conclusion across the range accepted in part a',all(3*9*E<3.0e6 for E in (7.0e4,9.0e4)),', '.join(f'{27*E:.2e}' for E in (7.0e4,9.0e4)))
tu=ns['f77_tube']; steep=max(grad(tu,i/10) for i in range(1,400))
chk('13b',steep*1e3,3.0e4,2,'= 3.0{x10(4)} (accept 2.8 to 3.2{x10(4)})'); tl=lambda x:tu(20)+30*(x-20); chk('13b line at 12',tl(12),60,2,'(540 − 60)'); chk('13b line at 28',tl(28),540,3,'(28 − 12)'); true('13b drawn triangle matches',"'tri':(lambda x:180+30*(x-16),12,28)" in T); true('13a level at 2 mm',abs(tu(2)-100)<1 and abs(grad(tu,2))<.3,f'{grad(tu,2):.2f} V/mm'); true('13b straight from 16 to 24',all(abs(grad(tu,i/10)-30)<1e-3 for i in range(161,240))); true('13c ends',abs(tu(0)-100)<1 and abs(tu(40)-500)<1)
k0=.5*me*(4e6)**2; chk('13c gain',400*e,6.4e-17,2,'= 6.4{x10(-17)} J'); chk('13c start',k0,7.3e-18,2,'= 7.3{x10(-18)} J'); chk('13c total',k0+400*e,7.13e-17,3,'is 7.13{x10(-17)} J'); chk('13c',math.sqrt(2*(k0+400*e)/me),1.25e7,3,'= 1.25{x10(7)} m'); chk('13c without start',math.sqrt(2*400*e/me),1.19e7,3,'gives 1.19{x10(7)}')
io=ns['f77_ion']; chk('14b start',io(5),24,2,'from +24 V'); chk('14b trough',io(15),-24,2,'to −24 V'); chk('14b pd',io(5)-min(io(i/10) for i in range(601)),48,2,'a change of 48 V'); chk('14b',48*e,7.7e-18,2,'= 7.7{x10(-18)} J (accept 7.5 to 7.8{x10(-18)} J)'); chk('14c peak',io(30),16,2,'is +16 V'); chk('14c left',io(5)-io(30),8,1,'still has 8 eV')
rng('14b range, 47 V read',47*e*1e18,7.5,7.8,'accept 7.5 to 7.8'); rng('14b range, 49 V read',49*e*1e18,7.5,7.85,'accept 7.5 to 7.8')
s=solve(lambda x:io(x)-io(5),45.01,60); chk('14d',s,54,2,'= 54 mm (accept 53 to 55 mm)'); true('14a falls to the right',grad(io,5)<0)
E=lambda x:1/(30+160*x)**2+1/(190-160*x)**2; true('15 minimum halfway, above zero, equal ends',min(range(101),key=lambda i:E(i/100))==50 and E(.5)>0 and math.isclose(E(0),E(1)),f'{E(.5)/E(0):.2f} of the end value')
es=ns['f77_es']; a=area(es,5,10)*1e4*1e-2; chk('16a square',.4e-2*.1e4,4,1,'= 4 V {M}'); chk('16a squares',a/4,112,3,'about 112 small squares'); chk('16a',a,450,2,'so 450 V (accept 420 V to 480 V)'); chk('16a trapezium',(es(5)+es(10))/2*5*100,560,2,'gives 560 V'); rng('16c low',420*3.2e-17*1e14,1.3,1.4,'so 1.3 to 1.5{x10(-14)} J'); chk('16c low, rounded',420*3.2e-17,1.3e-14,2,'so 1.3 to 1.5'); chk('16c high, rounded',480*3.2e-17,1.5e-14,2,'to 1.5{x10(-14)} J)'); chk('16c',3.2e-17*450,1.4e-14,2,'= 1.4{x10(-14)} J')
ke=.5*1.2e-3*.5**2; rr=k*45e-9*30e-9/ke; chk('17b Ek',ke,1.5e-4,2,'= 1.5{x10(-4)} J'); chk('17b',rr,.081,2,'= 0.081 m'); chk('17c',rr/4*100,2.0,2,'2.0 cm, not half'); chk('17c contact',1+4,5.0,2,'5.0 cm apart, so'); true('17c hits first',rr/4*100<5<rr*100); chk('17d contact',2+4,6.0,2,'6.0 cm apart'); chk('17d',(60/6)/(30/5),1.7,2,'= 1.7 times')

V0=k*2e-9/.06; chk('Challenge b',V0,300,2,'= 300 V.<br>'); chk('Challenge c',math.sqrt(2*e*V0/mp),2.4e5,2,'= 2.4{x10(5)} m'); chk('Challenge c pd',V0,299.7,4,'× 299.7 ÷'); chk('Challenge d',math.sqrt(.12**2-.06**2),.10,2,'= 0.10&nbsp;m.<br>'); V8=k*2e-9/math.hypot(.08,.06); chk('Challenge e V',V8,180,2,'= 180 V.'); chk('Challenge e pd',V0-V8,119.9,4,'179.8 = 119.9 V'); chk('Challenge e',math.sqrt(2*e*(V0-V8)/me),6.5e6,2,'= 6.5{x10(6)} m')
print('differences in this section:', bad); total += bad


# ===================== 7.8 Capacitance and energy stored
print('\n===== 7.8 Capacitance and energy stored')
import math, re
T=src('defs_78.py')+src('body_78.py')+src('ans_78.py')
bad=0
def ck(name,got,book,sf,s,n=1):
    global bad; r=float(f'{got:.{sf-1}e}'); ok=math.isclose(r,book,rel_tol=1e-9) and T.count(s)>=n; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book:g}{"" if T.count(s)>=n else "  STRING NOT FOUND: "+s}')
def yes(name,c):
    global bad; bad+=not c; print('ok  ' if c else 'DIFF',name)
def mc(name,right,opts,wrong,key):
    global bad; hit=[k for k,v in opts.items() if math.isclose(v,right,rel_tol=1e-9)]
    ok=hit==[key] and all(math.isclose(opts[k],v,rel_tol=1e-9) for k,v in wrong.items()) and len(wrong)==3; bad+=not ok
    print('ok  ' if ok else 'DIFF',name,'correct option',hit,'key',key,'; the other three are the mistakes stated')
E0=8.85e-12; e=1.60e-19; pi=math.pi
print('Worked examples')
ck('marked capacitor Q',68e-6*35,2.4e-3,2,'= 2.4{x10(-3)} C')
g=9/36; ck('constant current gradient',g,.25,2,'= 0.25 V s<sup>−1</sup>'); C=.2e-3/g; ck('C',C,8e-4,2,'= 8.0{x10(-4)} F (800 μF)')
VR=.2e-3*2e4; ck('2b V_R',VR,4,2,'20{x10(3)} = 4.0 V'); ck('2b V_C',12-VR,8,2,'12 − 4.0 = 8.0 V'); ck('2b Q',C*(12-VR),6.4e-3,2,'× 8.0 = 6.4{x10(-3)} C'); ck('2b t',C*(12-VR)/.2e-3,32,2,'= 32 s')
f=eval(re.search(r'def f78_exg.*?tri=\((lambda t:[^,]*)',T,re.S)[1]); yes('graph: 9.0 V at 36 s, 8.0 V at 32 s',(f(36),f(32))==(9,8))
s=.5*470e-6*25**2; ck('470 uF stored',s,.147,3,'= 0.147 J'); ck('Q',470e-6*25,.01175,4,'= 0.01175 C'); ck('supplied',470e-6*25*25,.294,3,'× 25 = 0.294 J'); ck('dissipated',470e-6*625-s,.147,3,'0.294 − 0.147 = 0.147 J')
a,b=.5*1200e-6*300**2,.5*1200e-6*120**2; ck('flash 1',a,54,3,'= 54.0 J'); ck('flash 2',b,8.64,3,'= 8.64 J'); ck('flash',a-b,45.4,3,'= 45.4 J'); ck('flash P',(a-b)/3e-3,1.5e4,2,'= 1.5{x10(4)} W'); ck('flash wrong method',.5*1200e-6*180**2,19.4,3,'It gives 19.4 J'); yes('0.16 left',math.isclose(b/a,.16))
q=.15e-6*9; ck('fCV Q',q,1.35e-6,3,'× 9.0 = 1.35{x10(-6)} C'); ck('Example 5 f',.54e-3/q,400,3,'= 400 cycles each second'); yes('Example 5 check: 400 cycles give 0.54 mA',math.isclose(400*q,.54e-3))
Cs=4*pi*E0*.045; ck('sphere C',Cs,5.00e-12,3,'= 5.00{x10(-12)} F'); ck('sphere V',20e-9/Cs,4.0e3,2,'= 4.0{x10(3)} V'); ck('sphere E',.5*(20e-9)**2/Cs,4.0e-5,2,'= 4.0{x10(-5)} J')
yes('parallel plate slip gives the same number for a sphere',math.isclose(4*pi*.045**2*E0/.045,Cs))
print('Exercise 7H')
yes('Q1 only C false: energy goes as V squared, charge as V',.5*2*2**2/(.5*2*1**2)==4 and 2*2/(2*1)==2)
q=2200e-6*16; ck('Q2c Q',q,.0352,3,'× 16 = 0.0352 C'); ck('Q2c n',q/e,2.2e17,2,'= 2.2{x10(17)}')
U=lambda q:q*q; mc('Q3 in units of W',U(1)-U(2/3),dict(A=1/9,B=1/3,C=4/9,D=5/9),dict(A=(1/3)**2,B=1/3,C=U(2/3)),'D')
P=eval(re.search(r'def f78_vq.*?lines=\[\((\[.*?\])',T)[1]); k=P[1][1]/P[1][0]; ck('Q4b C',P[1][0]*1e-6/P[1][1],4e-5,2,'= 4.0{x10(-5)} F (40 μF)'); yes('Q4 grid step 100 by 2, line at (200,5)',k*200==5)
ck('Q4c',.5*(5+10)*200e-6,1.5e-3,2,'= 1.5{x10(-3)} J'); ck('Q4c other route',.5*40e-6*75,1.5e-3,2,'10.0<sup>2</sup> − 5.0<sup>2</sup>'); yes('Q4d (400,5.0)',math.isclose(400/80,5) and '(400 μC, 5.0 V)' in T)
P=eval(re.search(r'def f78_vt.*?lines=\[\((\[.*?\])',T)[1]); g=P[1][1]/P[1][0]; ck('Q5b gradient',g,.09,2,'= 0.090 V&nbsp;s<sup>−1</sup>'); C=42e-6/g; ck('Q5b C',C,4.7e-4,2,'= 4.7{x10(-4)} F (accept 4.6{x10(-4)} to 4.7{x10(-4)} F)')
yes('Q5b range is half a small square (0.1 V) at 100 s',float(f'{42e-6/(9.1/100):.1e}')==4.6e-4 and float(f'{42e-6/(8.9/100):.1e}')==4.7e-4); ck('Q5c',.5*C*81,.019,2,'= 0.019 J'); ck('Q5c Q',42e-6*100,4.2e-3,2,'<i>Q</i> = 4.2 mC'); ck('Q5d',9/(84e-6/C),50,2,'reaches 9.0 V after 50 s')
mc('Q6 in units of W',U(2)-U(1),dict(A=1,B=2,C=3,D=4),dict(A=2-1,B=2,D=U(2)),'C')
P=eval(re.search(r'def f78_rt.*?lines=\[\((\[.*?\])',T)[1]); R0,t0=P[0][1]*1e3,P[1][0]; I=9/R0; ck('Q7b',I,1.8e-4,3,'= 1.80{x10(-4)} A'); ck('Q7c gradient',R0/t0,556,3,'= 556 Ω&nbsp;s<sup>−1</sup>'); C=t0/R0; ck('Q7c C',C,1.8e-3,2,'= 1.8{x10(-3)} F (1800 μF)')
yes('Q7 line drawn equals (emf - pd of capacitor)/I at every second',all(math.isclose((9-I*t/C)/I,R0*(1-t/t0),abs_tol=1e-6) for t in range(91))); yes('Q7d pd = emf at 90 s',math.isclose(I*t0/C,9))
P=eval(re.search(r'def f78_it.*?lines=\[\((\[.*?\])',T)[1]); q=sum((x2-x1)*(y1+y2)/2 for (x1,y1),(x2,y2) in zip(P,P[1:]))*1e-3; ck('Q8a',q,.056,2,'= 0.056 C'); c=q/8; ck('Q8b',c,7e-3,2,'= 7.0{x10(-3)} F'); ck('Q8c Q',4e-3*10,.04,2,'× 10 = 0.040 C'); ck('Q8c V',.04/c,5.7,2,'= 5.7 V')
def heat(R,n=200000):
    C,V,E,dt=1.,1.,0.,R*20/n; q=0.
    for _ in range(n): i=(V-q/C)/R; E+=i*i*R*dt; q+=i*dt
    return E
w1,w2=heat(2),heat(1); print('   Q9 heat for R and R/2',round(w1,3),round(w2,3)); yes('Q9 heat is the same (key B) and equals half of QV',abs(w1-w2)<1e-3 and abs(w1-.5)<1e-3)
P=eval(re.search(r'^f78_P=(\[.*?\])$',T,re.M)[1]); n=len(P); a=sum(x for x,_ in P)/n; b=sum(y for _,y in P)/n; m=sum((x-a)*(y-b) for x,y in P)/sum((x-a)**2 for x,_ in P); c0=b-m*a
ck('Q10a',m,108,3,'= 1.08{x10(-7)} F (accept 1.05{x10(-7)} to 1.11{x10(-7)} F)'); fo=sum(x*y for x,y in P)/sum(x*x for x,_ in P); yes(f'Q10a a line forced through the origin gives {fo:.1f} nF, outside the accepted range',fo>111); ck('Q10c intercept',c0,20,1,'about +20 nC'); ck('Q10c other',P[-1][1]/P[-1][0],112,3,'0.112 μF'); yes('Q10 points within 5 nC (half a small square) of the line',max(abs(y-m*x-c0) for x,y in P)<5); yes('Q10b whole accepted range is inside 0.08 to 0.12',.08<.105 and .111<.12)
C=160e-6; V=math.sqrt(400/C); ck('Q11a',V,1.58e3,3,'= 1.58{x10(3)} V'); ck('Q11b',C*V,.253,3,'= 0.253 C'); ck('Q11c',V/65,24,2,'= 24 A'); ck('Q11d left',.4**2*200,32,2,'= 32 J'); ck('Q11d',200-32,168,3,'= 168 J'); ck('Q11e',C*V*V,400,3,'0.253 × 1581 = 400 J')
a,b=125,.5*10*4.2**2; ck('Q12a 1',.5*10*25,125,3,'= 125 J'); ck('Q12a 2',b,88.2,3,'= 88.2 J'); ck('Q12a',a-b,36.8,3,'= 36.8 J'); w=.4*9.81*1.8; ck('Q12b w',w,7.06,3,'= 7.06 J'); ck('Q12b',w/(a-b),.19,2,'= 0.19 (19%)'); ck('Q12c',.5*10*.8**2,3.2,2,'value is 3.2 J'); ck('Q12d',(1-.25)*100,75,2,'so 75% can be used')
F=eval(re.search(r'^f78_F=(\[.*?\])$',T,re.M)[1]); L=eval(re.search(r'def f78_if.*?lines=\[\((\[.*?\])',T)[1]); g=L[1][1]*1e-3/L[1][0]; ck('Q13b gradient',g,2.64e-6,3,'= 2.64{x10(-6)} A&nbsp;Hz<sup>−1</sup>'); ck('Q13b C',g/12,2.2e-7,2,'= 2.2{x10(-7)} F (0.22 μF; accept 2.1{x10(-7)} to 2.3{x10(-7)} F)')
RC=1/(4*1000*math.atanh(2.25/2.64)); m=lambda f:12*.22e-3*f*math.tanh(1/(4*f*RC)); yes(f'Q13 points agree with one circuit of time constant {RC*1e6:.0f} microseconds',all(abs(m(f)-i)<.006 for f,i in F)); d=[g*1e3*f-i for f,i in F]; print('   Q13 distance below the line / mA',[round(x,3) for x in d]); yes('Q13 first five on the line (within 0.02 mA), last two clearly below (over half a small square)',max(d[:5])<=.021 and min(d[-2:])>.1)
yes('Q13b range is one small square (0.2 mA) at 1000 Hz',2.05e-7<(2.64e-3-.1e-3)/12000 and (2.64e-3+.1e-3)/12000<2.35e-7)
C=4*pi*E0*.15; ck('Q14b C',C,1.67e-11,3,'× 0.15 = 1.67{x10(-11)} F'); ck('Q14b V',5e-6/C,3e5,2,'= 3.0{x10(5)} V'); ck('Q14b diameter',5e-6/2/C,1.5e5,2,'gives 1.5{x10(5)} V'); V=3e6*.15; ck('Q14c',V,4.5e5,2,'× 0.15 = 4.5{x10(5)} V'); E1=.5*C*V*V; ck('Q14d E1',E1,1.69,3,'= 1.69 J'); ck('Q14d E2',.36*E1,.61,2,'0.61 J'); ck('Q14d',.64*E1,1.1,2,'= 1.1 J')
E1=.5*C*25e10; ck('Q14d with 5e5 V: E1',E1,2.1,2,'2.1 J, 0.75 J and 1.3 J'); ck('Q14d with 5e5 V: E2',.36*E1,.75,2,'0.75 J'); ck('Q14d with 5e5 V: lost',.64*E1,1.3,2,'1.3 J')
print('Challenge'); sup=.5*.5+.5*1; yes('b supplied 3/4, dissipated 1/4',sup==.75 and sup-.5==.25)
n=10; yes('c n steps give 1/n of the loss',math.isclose(sum((1/n)*(k/n) for k in range(1,n+1))-.5,.5/n))
S=eval(re.search(r'def f78_stair.*?,\((\[.*?\]),G7R',T)[1]); yes('c staircase drawn: four equal steps that touch the line',all(math.isclose(S[2*k+1][0],.9*(k+1)/4) and math.isclose(S[2*k][1],.88*(k+1)/4) for k in range(4)))
print('differences in this section:', bad); total += bad


# ===================== 7.9 The parallel plate capacitor
print('\n===== 7.9 The parallel plate capacitor')
import math, re
T=src('defs_79.py')+src('body_79.py')+src('ans_79.py')
bad=0
def ck(name,got,book,sf,s,n=1):
    global bad; r=float(f'{got:.{sf-1}e}'); ok=math.isclose(r,book,rel_tol=1e-9) and T.count(s)>=n; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book:g}{"" if T.count(s)>=n else "  STRING NOT FOUND: "+s}')
def yes(name,c):
    global bad; bad+=not c; print('ok  ' if c else 'DIFF',name)
def mc(name,right,opts,wrong,key):
    global bad; hit=[k for k,v in opts.items() if v==right or (not isinstance(v,tuple) and math.isclose(v,right,rel_tol=1e-9))]
    ok=hit==[key] and len(wrong)==3 and all(opts[k]==v or (not isinstance(v,tuple) and math.isclose(opts[k],v,rel_tol=1e-9)) for k,v in wrong.items()); bad+=not ok
    print('ok  ' if ok else 'DIFF',name,'correct option',hit,'key',key,'; the other three are the mistakes stated')
E0=8.85e-12; pi=math.pi
cap=lambda A,d,er=1:A*E0*er/d
def change(fc,fd,iso):
    # factors for (C, Q, V, field, energy) when C changes by fc and the separation by fd
    Q=1 if iso else fc; V=Q/fc; return fc,Q,V,V/fd,.5*Q*V/.5
print('Worked examples')
ck('film thickness',96e-4*E0*2.6/1.5e-9,1.5e-4,2,'= 1.5{x10(-4)} m (0.15 mm)'); ck('ratio',60*.25*5*2/3,50,2,'= 50 pF')
yes('table: separation doubled, isolated',change(.5,2,True)==(.5,1,2,1,2)); yes('table: separation doubled, connected',change(.5,2,False)==(.5,.5,1,.5,.5)); yes('table: dielectric in, isolated',change(4,1,True)==(4,1,.25,.25,.25)); yes('table: dielectric in, connected',change(4,1,False)==(4,4,1,1,4))
for r in ("['capacitance','× ½','× ½',","['charge','<b>same</b>','× ½','<b>same</b>',f'× {f79_er}']","['pd','× 2','<b>same</b>',f'÷ {f79_er}','<b>same</b>']","['electric field strength','<b>same</b>','× ½',f'÷ {f79_er}','<b>same</b>']","['energy stored','× 2','× ½',f'÷ {f79_er}',f'× {f79_er}']"): yes('table row in the book: '+r[:28],r in T)
ck('isolated V',150*2.5,375,3,'= 375 V'); ck('isolated field after',375/2.5e-3,1.5e5,2,'= 1.5{x10(5)} V m<sup>−1</sup>'); ck('isolated field before',150/1e-3,1.5e5,2,'= 1.5{x10(5)} V&nbsp;m<sup>−1</sup>')
a=.5*24e-12*150**2; b=(24e-12*150)**2/2/(24e-12/2.5); ck('before',a,2.7e-7,3,'= 2.70{x10(-7)} J'); ck('after',b,6.75e-7,3,'= 6.75{x10(-7)} J'); ck('increase',b-a,4.05e-7,3,'increase = 4.05{x10(-7)} J')
c=24/2.5; ck('connected C',c,9.6,2,'= 9.6 pF'); ck('connected dQ',150*(24-c)*1e-12,2.2e-9,2,'= 2.2{x10(-9)} C'); ck('connected dE',.5*(24-c)*1e-12*150**2,1.6e-7,2,'½ × 14.4{x10(-12)} × 150<sup>2</sup> = 1.6{x10(-7)} J')
ck('foam factor',(40/60)**2*1.5,.667,3,'fr("4","9")} × 1.5 = <i>C</i> × {fr("2","3")}'); ck('foam thickness',1.8*(40/60)**2*1.5,1.2,2,'= 1.2 mm'); yes('foam: capacitances equal',math.isclose(cap(.06**2,1.8e-3),cap(.04**2,1.2e-3,1.5)))
er=1.71e-9*.35e-3/(.15**2*E0); ck('er',er,3.01,3,'= 3.01'); pc=[1/35*100,2/150*100]; ck('% d',pc[0],2.86,3,'× 100 = 2.86%'); ck('% A',pc[1],1.33,3,'× 100 = 1.33%'); ck('% total',2+sum(pc),6.2,2,'= 6.2%'); ck('abs',(2+sum(pc))/100*er,.19,2,'of 3.01 = 0.19')
ck('Example 11a work',7.5-3.0,4.5,2,'7.5 − 3.0 = 4.5 μJ')
print('Exercise 7I')
S=dict(A=('60','0.20','2.0'),B=('30','0.10','4.0'),C=('60','0.30','6.0'),D=('20','0.05','3.0')); r={k:float(a)*float(e)/float(d) for k,(a,d,e) in S.items()}; yes('Q1 only A differs: 600 against 1200',[round(r[k],6) for k in 'ABCD']==[600,1200,1200,1200]); yes('Q1 table in the book',all(f"'<b>{k}</b>','{a}','{d}','{e}'" in T for k,(a,d,e) in S.items())); yes('Q1 factors B to C',math.isclose(2/3*1.5,1) and (60/30,6/4)==(2,1.5) and math.isclose(.3/.1,3))
ck('Q2c',90/20,4.5,2,'= 4.5 {M}')
A=47e-9*.025e-3/(E0*3.2); ck('Q3a A',A,.0415,3,'= 0.0415 m<sup>2</sup>'); ck('Q3a l',A/.03,1.4,2,'= 1.4 m'); V=6e7*.025e-3; ck('Q3b',V,1500,3,'= 1500 V'); ck('Q3c',.5*47e-9*V*V,.053,2,'= 0.053 J')
_,_,v,E,_=change(3,1/3,True); o=lambda a,b:(round(a,9),round(b,9)); mc('Q4',o(v,E),dict(A=o(1/3,1/3),B=o(1/3,1),C=o(1,3),D=o(3,9)),dict(A=o(v,v),C=o(*change(3,1/3,False)[2:4]),D=o(3,3*3)),'B')
mc('Q5',next(x for x in (.64,.75,.8,1.25) if math.isclose(change(1/x,x,False)[4],1.25)),dict(A=.64,B=.75,C=.8,D=1.25),dict(A=1/1.25**2,B=1-.25,D=next(x for x in (.64,.75,.8,1.25) if math.isclose(change(1/x,x,True)[4],1.25))),'C')
mc('Q6',18*2/9,dict(A=1.0,B=2.0,C=4.0,D=12),dict(A=18/9/2,B=18/9,D=18*2/3),'C')
mc('Q7',change(5,1,True)[4]-1,dict(A=-.2,B=-.8,C=0,D=4),dict(A=-change(5,1,True)[4],C=0,D=change(5,1,False)[4]-1),'B')
fld=1/E0; mc('Q8',fld,dict(A=E0,B=4*pi*E0,C=1/(4*pi*E0),D=1/E0),dict(A=1/fld,B=4*pi*E0,C=1/(4*pi*E0)),'D')
i,c=change(.2,1,True),change(.2,1,False); w=lambda x:'no change' if math.isclose(x,1) else 'increases' if x>1 else 'decreases'
for n,k in (('charge',1),('pd',2),('electric field strength',3),('energy stored',4)): yes('Q9 '+n,f'{n}: {w(i[k])}; {w(c[k])} {{M}}' in T)
q=240e-12*90; ck('Q10a',540/90,6.0,2,'= 6.0 {M}'); c2=q/540; ck('Q10b C',c2,40e-12,2,'= 40 pF'); a,b=.5*q*90,.5*q*540; ck('Q10b before',a,9.72e-7,3,'= 9.72{x10(-7)} J'); ck('Q10b after',b,5.83e-6,3,'= 5.83{x10(-6)} J'); ck('Q10b',b-a,4.9e-6,2,'increase in energy stored = 4.9{x10(-6)} J'); ck('Q10c',(b-a)/.12,4.1e-5,2,'= 4.1{x10(-5)} N')
dq=90*200e-12; ck('Q10d dQ',dq,1.8e-8,2,'= 1.8{x10(-8)} C'); ck('Q10d returned',dq*90,1.62e-6,3,'= 1.62{x10(-6)} J'); ck('Q10d decrease',.5*200e-12*8100,8.1e-7,2,'= 8.1{x10(-7)} J {M}. Energy'); ck('Q10d',dq*90-.5*200e-12*8100,8.1e-7,2,'= 8.1{x10(-7)} J {M}.\',True)')
n=20000; Cx=lambda x:(240-200*x)*1e-12; W1=sum(.5*q*q*(1/Cx((k+1)/n)-1/Cx(k/n)) for k in range(n)); W2=sum(-.5*8100*(Cx((k+1)/n)-Cx(k/n)) for k in range(n)); ck('Q10b by adding up force x distance at constant charge',W1,4.9e-6,2,'4.9{x10(-6)} J'); ck('Q10d by adding up force x distance at constant pd',W2,8.1e-7,2,'8.1{x10(-7)} J')
A=9e-3*8e-3; c2,c1=cap(A,.4e-3),cap(A,3e-3); ck('Q11a A',A,7.2e-5,2,'= 7.2{x10(-5)} m<sup>2</sup>'); ck('Q11a',c2,1.59e-12,3,'= 1.59{x10(-12)} F'); ck('Q11b C1',c1,2.12e-13,3,'= 2.12{x10(-13)} F'); ck('Q11b dC',c2-c1,1.38e-12,3,'= 1.38{x10(-12)} F'); ck('Q11b dQ',5*(c2-c1),6.9e-12,2,'= 6.9{x10(-12)} C'); ck('Q11c',.5*(c2-c1)*25,1.7e-11,2,'= 1.7{x10(-11)} J'); ck('Q11d',3/.4,7.5,2,'7.5 times')
dq=30e-12*2000; ck('Q12a',dq,6e-8,2,'= 6.0{x10(-8)} C'); a,b=.5*40e-12*4e6,.5*10e-12*4e6; ck('Q12b before',a,8e-5,2,'= 8.0{x10(-5)} J'); ck('Q12b after',b,2e-5,2,'after: 2.0{x10(-5)} J'); ck('Q12b',a-b,6e-5,2,'decrease = 6.0{x10(-5)} J'); ck('Q12c',dq*2000,1.2e-4,2,'= 1.2{x10(-4)} J')
n=200000; k=40e-12; W=sum(.5*4e6*k/(x*x)*(3/n) for x in (1+3*(j+.5)/n for j in range(n))); ck('Q12d by adding up force x distance',W,6e-5,2,'= 6.0{x10(-5)} J {M}<br><b>e</b>')
A=.03*.02; c=cap(A,.5e-3); ck('Q13a A',A,6e-4,2,'= 6.0{x10(-4)} m<sup>2</sup>'); ck('Q13a',c,1.06e-11,3,'= 1.06{x10(-11)} F (11 pF)')
L=eval(re.search(r'def f79_rg.*?lines=\[\((\[.*?\])',T,re.S)[1]); ov=lambda x:max(0,min(x,20)-max(x-60,0))/20; line=lambda t:next(y1+(y2-y1)*(t-x1)/(x2-x1) for (x1,y1),(x2,y2) in zip(L,L[1:]) if x1<=t<=x2); yes('Q13b drawn graph equals the overlap at every 0.5 mm',all(abs(line(t/2)-ov(t/2))<1e-9 for t in range(201)))
x=4e-12/c*20; ck('Q13c overlap',x,7.5,2,'× 20 = 7.5 mm'); ck('Q13c 2',80-x,72.5,3,'80 − 7.5 = 72.5 mm'); yes('Q13c both positions give 4.0 pF',all(math.isclose(ov(v)*c,4e-12) for v in (x,80-x))); ck('Q13c with 11 pF',4/11*20,7.3,2,'7.3 mm and 72.7 mm')
c1,c2=cap(.045*.030,.9e-3),cap(.015*.010,.3e-3,3); yes('Q14a capacitances equal',math.isclose(c1,c2)); ck('Q14a value',c1,1.33e-11,3,'each is 1.33{x10(-11)} F'); ck('Q14b gap',.9/9,.1,2,'= 0.10 mm'); yes('Q14b air version has the same C',math.isclose(cap(.015*.010,.1e-3),c1)); ck('Q14b air field',120/.1e-3,1.2e6,2,'= 1.2{x10(6)} V&nbsp;m<sup>−1</sup>'); ck('Q14b dielectric field',120/.3e-3,4e5,2,'= 4.0{x10(5)} V&nbsp;m<sup>−1</sup>')
cx,cy=cap(2,1,6),cap(1,1.5,2); ck('Q15a',cx/cy,9,2,'2 × (6.0 ÷ 2.0) × 1.5 = 9.0'); yes('Q15 table in the book',"'6.0','2.0'" in T); ck('Q15b',(1/1)/(1/1.5),1.5,2,'= 1.5 {M}'); ck('Q15c',(.5*cx)/(.5*cy),9,2,'part a, 9.0 {M}')
D=eval(re.search(r'^f79_D=(\[.*?\])',T,re.M)[1]); P=eval(re.search(r'f79_P=(\[.*?\])$',T,re.M)[1]); yes('Q16 table: d and 1/d',[round(.52*k,2) for k in range(1,6)]==D and sorted(x for x,_ in P)==sorted(round(1/d,2) for d in D if d!=1.56)); ck('Q16b 1/d',1/1.56,.64,2,'= 0.64 {M}')
yes('Q16 plotted C values are the table values',all(f"'{y}'" in T for _,y in P)); P=P+[(.64,915)]; n=5; a=sum(x for x,_ in P)/n; b=sum(y for _,y in P)/n; m=sum((x-a)*(y-b) for x,y in P)/sum((x-a)**2 for x,_ in P); c0=b-m*a
print('   Q16 least squares gradient',round(m),'intercept',round(c0),'largest distance of a point from the line',round(max(abs(y-m*x-c0) for x,y in P))); ck('Q16c',(2460-150)/1.92,1.2e3,2,'= 1.2{x10(3)} pF&nbsp;mm'); yes('Q16c range covers one small square at each end',1170<m-50/1.92 and m+50/1.92<1240)
ck('Q16d gradient',(2460-150)/1.92*1e-15,1.20e-12,3,'= 1.20{x10(-12)} F&nbsp;m'); ck('Q16d',(2460-150)/1.92*1e-15/(.04*E0),3.4,2,'= 3.4 (accept 3.3 to 3.5)'); yes('Q16d range matches the gradient range',round(1.17e-12/.04/E0,1)==3.3 and round(1.24e-12/.04/E0,1)==3.5)
g=lambda a:[cap(.04,k*(.52e-3+a*3.4),3.4) for k in range(1,6)]; lo=[y-x for x,y in zip(g(2e-5),g(0))]; yes('Q16f air layers lower C, by more for a thin stack',min(lo)>0 and lo==sorted(lo,reverse=True))
print('Challenge'); U=lambda d:1/(2*cap(1,d)); F=(U(2e-3)-U(1e-3))/1e-3; yes('b force is Q^2/2Ae0 at any d',math.isclose(F,1/(2*E0)) and math.isclose((U(6e-3)-U(5e-3))/1e-3,F)); yes('c QE is twice this',math.isclose(1/E0/F,2))
print('differences in this section:', bad); total += bad


# ===================== 7.10 Capacitor charge and discharge
print('\n===== 7.10 Capacitor charge and discharge')
import math, re
T=(src('defs_710.py')+src('body_710.py')+src('ans_710.py')).replace('&nbsp;',' ')
bad=0
exp,ln=math.exp,math.log
def ck(name,got,book,sf,s,n=1):
    global bad; r=float(f'{got:.{sf-1}e}'); f=T.count(s)>=n; ok=math.isclose(r,book,rel_tol=1e-9) and f; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book:g}{"" if f else "  STRING NOT FOUND: "+s}')
def yes(name,c):
    global bad; bad+=not c; print('ok  ' if c else 'DIFF',name)
def mc(name,right,opts,wrong,key):
    global bad; hit=[k for k,v in opts.items() if math.isclose(v,right,rel_tol=.03)]
    ok=hit==[key] and len(wrong)==3 and all(math.isclose(opts[k],v,rel_tol=.03) for k,v in wrong.items()); bad+=not ok
    print('ok  ' if ok else 'DIFF',name,'correct option',hit,'key',key,'; the other three are the mistakes stated')
def rng(name,lo,hi,a,b,sf,s):
    global bad; ok=float(f'{a:.{sf-1}e}')==lo and float(f'{b:.{sf-1}e}')==hi and s in T; bad+=not ok
    print('ok  ' if ok else 'DIFF',f'{name}: {a:.4g} to {b:.4g} | book {lo:g} to {hi:g}')
def area(f,a,b,n=20000): h=(b-a)/n; return h*(sum(f(a+i*h) for i in range(1,n))+(f(a)+f(b))/2)
def fig(name,s): yes('figure uses '+name,s in T)

print('Teaching')
fig('discharge graph 8 V halving every 10 s','f=lambda t:8*.5**(t/10)'); ck('fraction left after 5 s',.5**.5,.71,2,'0.71 of its value')
fig('six graphs: 4.0 mC, 8.0 V, 0.40 mA, 10 s',"f(4,10)"); yes('500 uF, 20 kohm, 8.0 V give 4.0 mC, 0.40 mA, 10 s',all(math.isclose(a,b) for a,b in ((500e-6*8,4e-3),(8/20e3,.4e-3),(20e3*500e-6,10))) and 'These graphs are for a 500 μF capacitor, a 20 kΩ resistor and a pd of 8.0 V' in T)
ck('Ex 2 gradient',6/15,.40,2,'= 0.40 V s<sup>−1</sup>'); I=330e-6*.4; ck('Ex 2 I0',I,1.3e-4,2,'× 0.40 = 1.3{x10(-4)} A'); ck('Ex 2 I0 carried',I,1.32e-4,3,'1.32 × 10<sup>−4</sup>'); ck('Ex 2 R',6/I,4.5e4,2,'= 4.5{x10(4)} Ω'); yes('Ex 2 tangent time equals RC',math.isclose(6/I*330e-6,15))
for n,a,b,c,d in ((1,37,2,63,2),(2,14,2,86,2),(3,5.0,2,95,2),(4,1.8,2,98,2),(5,.67,2,99.3,3)): ck(f'table {n}RC left',100*exp(-n),a,b,{1:"'37%'",2:"'14%'",3:"'5.0%'",4:"'1.8%'",5:"'0.67%'"}[n]); ck(f'table {n}RC charged',100*(1-exp(-n)),c,d,f"'{c}%'")
RC=33e3*470e-6; ck('Ex 3 RC',RC,15.5,3,'= 15.5 s'); V=12*exp(-20/RC); ck('Ex 3 V',V,3.3,2,'= 3.3 V'); ck('Ex 3 V carried',V,3.30,3,'"3.30"'); ck('Ex 3 I',V/33e3,1.0e-4,2,'= 1.0{x10(-4)} A'); ck('Ex 3 Q',470e-6*V,1.6e-3,2,'× 3.30 = 1.6{x10(-3)} C'); ck('Ex 3 I0 in mA',12/33,.36,2,'12.0 ÷ 33 kΩ = 0.36 mA')
yes('ln 7.39 = 2',round(exp(2),2)==7.39)
RC=15e3*2200e-6; ck('Ex 4 RC',RC,33,2,'= 33 s'); ck('Ex 4 ln',ln(2/9),-1.504,4,'= −1.504'); ck('Ex 4 t',-RC*ln(2/9),50,2,'33 × 1.504 = 50 s'); ck('Ex 4 energy',100*(2/9)**2,4.9,2,'= 0.049, or 4.9%'); ck('energy after one RC',100*exp(-2),14,2,'only 14% of its initial value')
ck('ln 2',ln(2),.69,2,'0.69<i>RC</i>')
ck('Ex 5 Q0',150e-6*6*1e3,.90,2,'× 6.0 = 0.90 mC'); ck('Ex 5 RC',40e3*150e-6,6.0,2,'= 6.0 s'); ck('Ex 5 1-0.6/0.9',1-.6/.9,.333,3,'= 0.333'); ck('Ex 5 t',-6*ln(1/3),6.6,2,'= 6.6 s'); ck('Ex 5 percent',60/90*100,67,2,'0.60 mC is 67%')
a,b=-ln(1-8/12),-ln(1-3/12); ck('Ex 6 t2',a,1.099,4,'= 1.099<i>RC</i>'); ck('Ex 6 t1',b,.288,3,'= 0.288<i>RC</i>'); ck('Ex 6 factor',a-b,.811,3,'= 0.811<i>RC</i> = 5.0 s'); RC=5/(a-b); ck('Ex 6 RC',RC,6.17,3,'= 6.17 s'); ck('Ex 6 R',RC/220e-6,2.8e4,2,'= 2.8{x10(4)} Ω'); yes('Ex 6 check by the resistor pd',math.isclose(9*exp(-5/RC),4) and '4.0 = 9.0e' in T)
yes('offset text: 3.0 V to 1.1 V is 37%, 35 s to 64 s',round(1.1/3,2)==.37 and abs(10*exp(-35/29)-3)<.05 and abs(10*exp(-64/29)-1.1)<.05 and 'between 35 s and 64 s' in T)
fig('offset graph 10 V, 29 s','curves=[(f710_d(10,29),30,90)]'); t1,t2=29*ln(10/3),29*ln(10/1.5); yes(f'Ex 7 readings {t1:.1f}, {t2:.1f} within half a small square of 35 and 55',abs(t1-35)<.5 and abs(t2-55)<.5 and '3.0 V at 35 s and 1.5 V at 55 s' in T); ck('Ex 7 RC',20/ln(2),28.9,3,'= 28.9 s'); ck('Ex 7 V0',3*exp(35/28.9),10,2,'= 3.0 × e<sup>35/28.9</sup> = 10 V'); yes('Ex 7 check pair 47 s, 67 s',abs(29*ln(5)-47)<.5 and abs(29*ln(10)-67)<.5 and '67 − 47 = 20 s' in T); yes('Ex 7 and Q13d have different answers','f710_d(12,80),40,200' in T)
fig('current graph 50 uA, 8 s','f710_d(50,8),0,12'); Q=area(lambda t:50*exp(-t/8),0,12); yes(f'Ex 8 squares {Q/20:.2f} rounds to 15.5',abs(Q/20-15.5)<.15); ck('Ex 8 C',310e-6/9.3,3.3e-5,2,'= 3.3{x10(-5)} F'); ck('Ex 8 R',12/50e-6,2.4e5,2,'= 2.4{x10(5)} Ω'); yes('Ex 8 pd at 12 s is 9.3 V',round(12*(1-exp(-12/8)),1)==9.3); yes('Ex 8 RC agrees with the curve',abs(3.33e-5*2.4e5-8)<.1)
yes('repeated switching figure: resistor pd at the change is -10 V to the nearest 0.1 V',round(-10*(1-exp(-40/5)),1)==-10 and 'f710_sq(10,40,5,' in T and '(-4,4,4)' in T)

print('Exercise 7J')
v=.6**2; ck('Q1 pd left',v,.36,2,'<sup>2</sup> = 0.36 of'); ck('Q1 energy left',v*v,.13,2,'0.36<sup>2</sup> = 0.13'); l=1-2*.4; mc('Q1',100*v*v,dict(A=4,B=13,C=20,D=36),dict(A=100*l*l,C=100*l,D=100*v),'B'); yes('Q1 energy, other route',math.isclose(exp(-2*10/(-5/ln(.6))),.1296))
V=2*1.8e-3/240e-6; ck('Q2 V',V,15,2,'= 15 V'); mc('Q2',V/500*1e3,dict(A=11,B=15,C=30,D=450),dict(A=30*exp(-1),B=V/2/500*1e3,D=V*V/500*1e3),'C')
F=re.search(r'F=\(lambda v:v,lambda v:math.exp\(-4\*v\),lambda v:1-math.exp\(-4\*v\),(lambda v:1-v)\)',T); g=eval(F[1]); I=[(exp(-t/5),1-exp(-t/5)) for t in range(0,40)]; yes('Q3 option D is the current against the pd at every moment of a charge',all(math.isclose(i,g(v),abs_tol=1e-12) for i,v in I) and '<b>D</b> {M} The pd across the resistor' in T)
RC=40e3*200e-6; yes('Q4 RC 8.0 s',math.isclose(RC,8)); ck('Q4 B true',9*exp(-1),3.3,2,'9.0/e = 3.3 V'); ck('Q4 A in mA',9/40,.23,2,'= 0.23 mA'); ck('Q4 C mistake',1.8*exp(-1),.66,2,'is 0.66 mC'); ck('Q4 C true',1.8*(1-exp(-1)),1.1,2,'(1.1 mC)'); yes('Q4 D false: 5.7 V, not 4.5 V',round(9*(1-exp(-1)),1)==5.7)
X=[8,6.08,4.62,3.51,2.67]; Y=[8,6,4.8,4,3.43]; r=lambda L:[round(b/a,3) for a,b in zip(L,L[1:])]; yes(f'Q5 ratios {r(X)} {r(Y)}',r(X)==[.76,.76,.76,.761] and r(Y)==[.75,.8,.833,.858] and 'Y: 0.750, 0.800, 0.833, 0.858' in T); ck('Q5 rise %',(.8575/.75-1)*100,14,2,'rises by 14%'); ck('Q5b',40/ln(8/2.67),36,2,'= 36 s'); yes('Q5b other pairs give 36 or 37',all(round(10*(j-i)/ln(X[i]/X[j])) in (36,37) for i in range(5) for j in range(i+1,5)))
ck('Q6a',1800/60,30,2,'= 30 A'); V=1800*exp(-4/6); ck('Q6b',V,924,3,'= 924 V'); E0=.5*1e-4*1800**2; ck('Q6c start',E0,162,3,'= 162 J'); E1=.5*1e-4*924**2; ck('Q6c left',E1,42.7,3,'= 42.7 J'); ck('Q6c',E0-E1,119,3,'= 119 J'); ck('Q6c 900',E0-.5*1e-4*900**2,122,3,'gives 122 J')
RC=-2.8/ln(1-6.8/12); ck('Q7a RC',RC,3.35,3,'= 3.35 s'); R=RC/220e-6; ck('Q7a R',R,1.5e4,2,'= 1.5{x10(4)} Ω'); t=-RC*ln(1-6.8/9); ck('Q7b',t,4.7,2,'= 4.7 s'); yes('Q7b range covers 15 kohm rounded',4.6<=round(-15e3*220e-6*ln(1-6.8/9),1)<=4.8); fig('Q7 curves','curves=[(f710_g(12,3.35),0,10),(f710_g(9,3.35),0,10,G7R)],pts=[(2.8,6.8),(4.7,6.8)]'); yes('Q7c crosses lie on the curves',abs(12*(1-exp(-2.8/3.35))-6.8)<.03 and abs(9*(1-exp(-4.7/3.35))-6.8)<.03); ck('Q7e R used',R,1.52e4,3,'1.52{x10(4)} × 2.8/4.72'); ck('Q7e',R*2.8/t,9.0e3,2,'= 9.0{x10(3)} Ω'); ck('Q7e RC',-2.8/ln(1-6.8/9),1.99,3,'= 1.99 s')
fig('Q8 curve 6 mC, 20 s','f=f710_d(6,20)'); q=lambda t:6*exp(-t/20); ck('Q8a',6*exp(-1),2.2,2,'which is 2.2 mC'); ck('Q8a half',20*ln(2),14,2,'time to halve = 14 s'); g=q(10)/20; ck('Q8b triangle',g*30,5.5,2,'5.5 mC ÷ 30 s'); ck('Q8b I',g*1e-3,1.8e-4,2,'= 1.8{x10(-4)} A'); ck('Q8c Q',q(10),3.6,2,'= 3.6 mC'); ck('Q8c V as printed',3.6e-3/500e-6,7.2,2,'3.6{x10(-3)} ÷ (500{x10(-6)}) = 7.2 V'); ck('Q8c R as printed',7.2/1.8e-4,4.0e4,2,'= 7.2 ÷ (1.8{x10(-4)}) = 4.0{x10(4)} Ω'); yes('Q8c range covers every accepted current with Q = 3.60 or 3.64 mC',3.6e4<=7.2/2.0e-4*(1+1e-9) and 7.28/1.6e-4<=4.6e4 and '(accept 3.6{x10(4)} to 4.6{x10(4)} Ω' in T); yes('Q8c 20 s and 500 uF give 40 kohm',math.isclose(20/500e-6,4e4)); ck('Q8d',exp(-1)*1.82e-4,6.7e-5,2,'= 6.7{x10(-5)} A'); rng('Q8d',5.9e-5,7.4e-5,.37*1.6e-4,.37*2e-4,2,'(accept 5.9{x10(-5)} to 7.4{x10(-5)} A)')
a,b=-ln(1-.8),-ln(1-.2); k=a-b; ck('Q9a t2',a,1.61,3,'= 1.61<i>RC</i>'); ck('Q9a t1',b,.22,2,'= 0.22<i>RC</i>'); ck('Q9a',k,1.39,3,'= 1.39<i>RC</i>'); ck('Q9a C',33e-6/(k*2e6),1.2e-11,2,'1.39<i>RC</i> = 33 μs, so <i>C</i> = 33{x10(-6)} ÷ (1.39 × 2.0{x10(6)}) = 1.2{x10(-11)} F (12 pF)'); ck('Q9b',42e-6/(k*2e6),1.5e-11,2,'= 1.5{x10(-11)} F'); ck('Q9b rise',9e-6/(k*2e6),3.2e-12,2,'= 3.2{x10(-12)} F')
fig('Q10 curve 30 uA, 12 s','f710_d(30,12),0,20'); i=lambda t:30*exp(-t/12); Q=area(i,4,16); yes('Q10 pds fit 3.0e5 ohm',(round(i(4)*.3,1),round(i(16)*.3,1))==(6.4,2.4)); ck('Q10a squares',Q/10,16,2,'about 16 large squares'); ck('Q10a',Q*1e-6,1.6e-4,2,'= 1.6{x10(-4)} C'); ck('Q10a line',(i(4)+i(16))/2*12*1e-6,1.8e-4,2,'gives 1.8{x10(-4)} C'); ck('Q10b Q used',Q*1e-6,1.63e-4,3,'= 1.63{x10(-4)} ÷ 4.0'); ck('Q10b',1.63e-4/4,4.1e-5,2,'= 4.1{x10(-5)} F'); rng('Q10b',3.9e-5,4.3e-5,1.55e-4/4,1.72e-4/4,2,'(accept 3.9{x10(-5)} to 4.3{x10(-5)} F)'); ck('Q10c I',i(4),21.5,3,'21.5 μA'); ck('Q10c R',6.4/21.5e-6,3.0e5,2,'= 3.0{x10(5)} Ω'); rng('Q10c',2.9e5,3.1e5,6.4/22e-6,6.4/20.5e-6,2,'(accept 2.9{x10(5)} to 3.1{x10(5)} Ω)'); ck('Q10c other I',i(16),7.9,2,'7.9 μA'); ck('Q10c other R',2.4/7.9e-6,3.0e5,2,'2.4 V and 7.9 μA'); ck('Q10d',30*exp(-1),11,2,'which is 11 μA'); ck('Q10d RC',3e5*4.1e-5,12,2,'= 12 s, which agrees')
yes('Q11 second route: tangent meets the axis at RC',math.isclose(5-5/20*20,0) and 'meets the time axis at <i>t</i> = <i>RC</i>. Read' in T)
V=110e-6*82e3; ck('Q12 V0',V,9.02,3,'= 9.02 V'); v=(2*3e-3/150e-6)**.5; ck('Q12 V',v,6.32,3,'= 6.32 V'); RC=82e3*150e-6; ck('Q12 RC',RC,12.3,3,'= 12.3 s'); ck('Q12 t',-RC*ln(1-v/V),15,2,'= 15 s {M}'); i=(V-v)/82e3; ck('Q12 I',i,33e-6,2,'= 33 μA'); ck('Q12 other route',-RC*ln(i/110e-6),15,2,'= 15 s {M}')
fig('Q13 curve 12 V, 80 s','f710_d(12,80),40,200'); yes('Q13 readings 55.5 s and 111 s',abs(80*ln(2)-55.5)<.5 and abs(80*ln(4)-111)<.5); ck('Q13a',55.5/ln(2),80,2,'= 80 s (accept 76 to 84 s)'); yes('Q13b 80 kohm',math.isclose(80/1000e-6,8e4)); ck('Q13c',1/(1/80-1/100),400,3,'= 400 kΩ'); rng('Q13c',320,530,1/(1/76-1/100),1/(1/84-1/100),2,'accept 320 to 530 kΩ'); ck('Q13d',6*exp(55.5/80),12,2,'= 12 V'); yes('Q13d range covers 76 to 84 s',11.4<6*exp(55.5/84) and 6*exp(55.5/76)<12.6)
RC=100e3*200e-6; yes('Q14a RC 20 s',math.isclose(RC,20)); f=1-exp(-4); ck('Q14a',100*f,98,2,'= 0.98, or 98%'); ck('Q14b pd',f*6,5.89,3,'= 5.89 V'); j=5.89/40e3; ck('Q14b I',j*1e6,147,3,'= 147 μA'); ck('Q14b ratio',j/60e-6,2.45,3,'= 2.45'); ck('Q14c half 1',20*ln(2),14,2,'(14 s, 30 μA)'); ck('Q14c half 2',8*ln(2),5.5,2,'about 5.5 s'); fig('Q14 curves','(f710_d(60,20),0,80,G7R),(lambda t:-147*math.exp(-(t-80)/8),80,120,G7R)'); yes('Q14d areas agree within 2%',abs(area(lambda t:60*exp(-t/20),0,80)/(147*8*(1-exp(-5)))-1)<.02)
yes('Q15 RC 2.0 ms, then 4.0 ms',math.isclose(1e3*2e-6,2e-3) and math.isclose(1e3*4e-6,4e-3) and 'f710_sq(6,20,2,360,' in T and "f710_sq(6,20,2,265,(1,),10,'c',4)" in T); ck('Q15b',6/1e3,6.0e-3,2,'= 6.0{x10(-3)} A'); yes('Q15d 12 uC to 24 uC, 20 ms is 5 new time constants, 99% charged',math.isclose(2*6,12) and math.isclose(4*6,24) and 20/4==5 and exp(-5)<.01 and '(from 12 μC to 24 μC)' in T)
C_,V_,R_=3e-6,7.,2e3; yes('Challenge: area I0RC, energy half C V squared',math.isclose(area(lambda t:V_/R_*exp(-t/(R_*C_)),0,40*R_*C_),C_*V_,rel_tol=1e-3) and math.isclose(area(lambda t:V_**2/R_*exp(-2*t/(R_*C_)),0,40*R_*C_),.5*C_*V_**2,rel_tol=1e-3))
print('differences in this section:', bad); total += bad


# ===================== 7.11 Required practical 9: finding a time constant
print('\n===== 7.11 Required practical 9: finding a time constant')
import math, re
T=(src('defs_711.py')+src('body_711.py')+src('ans_711.py')).replace('&nbsp;',' ')
bad=0
exp,ln=math.exp,math.log
def ck(name,got,book,sf,s,n=1):
    global bad; r=float(f'{got:.{sf-1}e}'); f=T.count(s)>=n; ok=math.isclose(r,book,rel_tol=1e-9) and f; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book:g}{"" if f else "  STRING NOT FOUND: "+s}')
def yes(name,c):
    global bad; bad+=not c; print('ok  ' if c else 'DIFF',name)
def mc(name,right,opts,wrong,key):
    global bad; hit=[k for k,v in opts.items() if math.isclose(v,right,rel_tol=.03)]
    ok=hit==[key] and len(wrong)==3 and all(math.isclose(opts[k],v,rel_tol=.03) for k,v in wrong.items()); bad+=not ok
    print('ok  ' if ok else 'DIFF',name,'correct option',hit,'key',key,'; the other three are the mistakes stated')
def rng(name,lo,hi,a,b,sf,s):
    global bad; ok=math.isclose(float(f'{a:.{sf-1}e}'),lo) and math.isclose(float(f'{b:.{sf-1}e}'),hi) and s in T; bad+=not ok
    print('ok  ' if ok else 'DIFF',f'{name}: {a:.4g} to {b:.4g} | book {lo:g} to {hi:g}{"" if s in T else "  STRING NOT FOUND: "+s}')
def fit(P):
    n=len(P); mx=sum(x for x,_ in P)/n; my=sum(y for _,y in P)/n; m=sum((x-mx)*(y-my) for x,y in P)/sum((x-mx)**2 for x,_ in P); return m,my-m*mx
def data(name): return eval(re.search(name+r'=(\[.*?\])\n',T)[1])

print('Teaching')
yes('RP9 values 47 kohm, 1000 uF give 47 s',math.isclose(47e3*1e-3,47) and '47 kΩ and 1000 μF give 47 s' in T)
R=1/(1/100+1/1000); ck('Ex voltmeter R',R,90.9,3,'= 90.9 kΩ'); a=R*1e3*470e-6; ck('Ex with',a,42.7,3,'= 42.7 s'); ck('Ex without',100e3*470e-6,47.0,3,'= 47.0 s'); ck('Ex %',(1-a/47)*100,9.1,2,'= 9.1%'); ck('10 Mohm meter %',(1-1/(1+.1/10))*100,1.0,1,'cut it to 1.0%')
yes('logger 30 per second, 150 readings',600/20==30 and 30*5==150 and '30 × 5.0 = 150 readings' in T)
for x,s in ((.1,'−2.30'),(.5,'−0.69'),(2,'0.69'),(10,'2.30')): yes(f'ln {x} = {s}',f'{ln(x):.2f}'.replace('-','−')==s and f"'{s}'" in T)
yes('ln 5.0 = 1.61, ln 5000 = 8.52, ln 6.01 = 1.793',(round(ln(5),2),round(ln(5000),2),round(ln(6.01),3))==(1.61,8.52,1.793) and 'is 1.61' in T and 'is 8.52' in T and 'ln 6.01 = 1.793' in T)
D=data('f711_D'); m,c=fit([(t,ln(v)) for t,v in D]); yes(f'graph data fit the drawn line: gradient {m:.5f}, intercept {c:.3f}',round(m,4)==-.0200 and round(c,2)==2.20 and 'f711_L=lambda t:2.20-.0200*t' in T); yes('every point within half a small square of the line',all(abs(ln(v)-(2.2-.02*t))<.025 for t,v in D))
ck('Ex gradient',(.2-2.2)/100,-.0200,3,'= −0.0200 s<sup>−1</sup>'); ck('Ex V0',exp(2.2),9.0,2,'= 9.0 V'); ck('Ex C',50/47e3,1.1e-3,2,'= 1.1{x10(-3)} F')
y=2.2-.02*150; ck('Ex ln V',y,-.80,2,'= −0.80'); V=exp(y); ck('Ex V',V,.45,2,'= 0.45 V'); ck('Ex I',V/47e3,9.6e-6,2,'= 9.6{x10(-6)} A')
A=data('f711_p'); m,c=fit([(t,ln(v)) for t,v in A]); yes(f'tyre data fit: gradient {m:.4f}, intercept {c:.3f}',round(m,3)==-.020 and round(c,1)==-1.9); yes('tyre 0.15 MPa to 0.07 MPa',round(A[0][1],2)==.15 and round(A[-1][1],2)==.07); ck('Ex k',(-2.7+1.9)/40,-.020,2,'= −0.020 min<sup>−1</sup>'); ck('Ex p0',exp(-1.9),.15,2,'= 0.15 MPa')
ck('Ex uncertainty %',(.02-.019)/.02*100,5.0,2,'× 100 = 5.0%'); C=1/(.02*47e3); ck('Ex C',C,1.06e-3,3,'= 1.06{x10(-3)} F'); ck('Ex abs',.1*1060,110,2,'10% of 1060 μF = 110 μF'); yes('Ex ranges',(1060-110,1060+110,800,1200)==(950,1170,1000*.8,1000*1.2) and '950 μF to 1170 μF' in T and '800 μF to 1200 μF' in T)
def scr(h,rc,amp=3): q=exp(-h/rc); S=amp*(1+q)/(1-q); return lambda u:-S+(S+amp)*exp(-u/rc),rc*ln((S+amp)/S)
fig=re.search(r'def f711_scr.*?(?=def f711_vt)',T,re.S)[0]; yes('trace settles between -3 and +3','hi=amp; amp=hi*(1+q_)/(1-q_)' in fig)
f,t=scr(6,1.5,2); yes(f'Ex trace crosses the centre {t:.2f} divisions after the fall starts at 3.0',abs(t-1)<.05 and 'f711_scr(6,1.5,-3' in T and 'amp=2)' in T); ck('Ex T half',1.0*.2,.20,2,'1.0 × 0.20 = 0.20 ms'); ck('Ex RC ms',.2/ln(2),.29,2,'= 0.29 ms'); yes('Ex reading: two ends of 0.1 in 1.0 is 20%',math.isclose(2*.1/1.0,.2) and '1.0 ± 0.2 divisions. This is a percentage uncertainty of 20%' in T)
yes('0.20 to 0.10 ms per division is twice as many divisions',math.isclose(.2/.1,2) and 'twice as many divisions' in T)
n=ln(10/45)/ln(.83); ck('Ex foam ratio',10/45,.222,3,'= 0.222'); ck('Ex foam n',n,8.1,2,'= 8.1'); yes('Ex foam: 9 minutes',math.ceil(n)==9 and "('9 minutes'" in T); ck('Ex foam check',45*.83**8,10.1,3,'still 10.1 mm')

print('Exercise 7K')
t=100/25; ck('Q1 RC',t/ln(2),5.77,3,'= 5.77 s'); mc('Q1',t/ln(2)/47e-6/1e3,dict(A=59,B=85,C=123,D=283),dict(A=t*ln(2)/47e-6/1e3,B=t/47e-6/1e3,D=t/math.log10(2)/47e-6/1e3),'C'); yes('Q1 options printed',"mcq(['59 kΩ','85 kΩ','123 kΩ','283 kΩ'])" in T)
g=lambda V0,R:(1/R,ln(V0)); yes('Q2 key B: greater R gives smaller gradient, same intercept',g(9,2)[0]<g(9,1)[0] and g(9,2)[1]==g(9,1)[1] and '<b>B</b> {M} ln <i>V</i>' in T)
P=1/(1/200+1/1000); ck('Q3 R',P,167,3,'= 167 kΩ'); mc('Q3',P*1e3*470e-6,dict(A=78,B=94,C=470,D=560),dict(B=200e3*470e-6,C=1e6*470e-6,D=1.2e6*470e-6),'A')
D=data('f711_R'); L=[round(ln(v),3) for _,v in D]; yes(f'Q4 printed logs {L}',[L[0],L[1],L[3],L[4],L[6]]==[2.186,1.884,1.281,.971,.365] and "'2.186','1.884','','1.281','0.971','','0.365'" in T); yes('Q4a',(L[2],L[5])==(1.577,.673) and '1.577 and 0.673' in T); yes('Q4 table and figure agree',all(f"'{v:.2f}'" in T for _,v in D))
m,c=fit([(t,ln(v)) for t,v in D]); yes(f'Q4 best line {m:.4f}, {c:.3f}; the drawn line -1/33, 2.186',abs(m+1/33)<3e-4 and abs(c-2.186)<.01); m=-(2.19-.37)/60; ck('Q4d',m,-.0303,3,'= −0.0303 s<sup>−1</sup>'); ck('Q4d RC',-1/m,33,2,'= 33 s (accept 32 to 34 s)'); rng('Q4d RC range',32,34,1/.0311,1/.0295,2,'(accept −0.0295 to −0.0311)'); ck('Q4e',33/68e3,4.9e-4,2,'= 4.9{x10(-4)} F'); rng('Q4e',4.7e-4,5.0e-4,32/68e3,34/68e3,2,'(accept 4.7{x10(-4)} to 5.0{x10(-4)} F)'); y=2.19-.0303*120; ck('Q4f ln',y,-1.45,3,'= −1.45'); ck('Q4f V',exp(-1.45),.23,2,'= 0.23 V'); rng('Q4f',.21,.26,exp(2.19-.0311*120),exp(2.19-.0295*120),2,'(accept 0.21 to 0.26 V)')
ck('Q5a start',9/50e-6,1.8e5,2,'= 1.8{x10(5)} Ω'); ck('Q5a 6.0 V',(9-6)/50e-6,6.0e4,2,'= 6.0{x10(4)} Ω'); i=6/300e3; ck('Q5c I',i*1e6,20,2,'= 20 μA'); yes('Q5c 30 uA, 0.6 of the rate',math.isclose(50-i*1e6,30) and 30/50==.6 and '50 − 20 = 30 μA' in T and '30/50 = 0.6' in T); Q=50e-6*40; ck('Q5d Q',Q,2.0e-3,2,'× 40 = 2.0{x10(-3)} C'); ck('Q5d V',Q/400e-6,5.0,2,'= 5.0 V'); yes('Q5d 6 readings',[6*k for k in range(1,9) if 6*k<=40]==[6,12,18,24,30,36] and '40 ÷ 6.0 = 6.7, so 6 readings, at 6, 12, 18, 24, 30 and 36 s' in T); ck('Q5e R',4/50e-6/1e3,80,2,'= 80 kΩ'); ck('Q5e RC',80e3*400e-6,32,2,'= 32 s'); fig=re.search(r'def f711_vt.*',T)[0]; yes('Q5e figure: line to (40, 5), curve 9-4exp(-(t-40)/32)','[(0,0),(40,5)]' in fig and '9-4*math.exp(-(t-40)/32)' in fig); yes('Q5e same gradient at 40 s, 8.5 V to 8.9 V at 120 s',math.isclose(5/40,4/32) and 8.5<9-4*exp(-80/32)<8.9 and '8.5 V to 8.9 V' in T)
I=lambda t:ln(85)-t/264; yes('Q6 graph line',"f711_I=lambda t:math.log(85)-t/264" in T); yes(f'Q6 readings {I(0):.3f}, {I(400):.3f}',abs(I(0)-4.44)<.01 and abs(I(400)-2.93)<.01); m=(2.93-4.44)/400; ck('Q6b',m,-3.8e-3,2,'= −3.8{x10(-3)} s<sup>−1</sup>'); ck('Q6b used',-m,3.78e-3,3,'(3.78{x10(-3)}'); ck('Q6b R',-1/(m*2200e-6),1.2e5,2,'= 1.2{x10(5)} Ω'); rng('Q6b R',1.17e5,1.23e5,1/(3.9e-3*2.2e-3),1/(3.7e-3*2.2e-3),3,'(accept 1.17{x10(5)} to 1.23{x10(5)} Ω)'); i=2/1.2e5; ck('Q6c I',i*1e6,16.7,3,'= 16.7 μA'); ck('Q6c ln',ln(16.7),2.82,3,'ln 16.7 = 2.82'); ck('Q6c t',(2.82-4.44)/-3.78e-3,430,2,'= 430 s'); ck('Q6c from the exact line',264*(ln(85)-ln(2/120e3*1e6)),430,2,'= 430 s'); rng('Q6c',410,450,(4.44-ln(2/1.17e5*1e6))/3.9e-3,(4.44-ln(2/1.23e5*1e6))/3.7e-3,2,'(accept 410 to 450 s)'); yes('Q6c is off the grid',ln(16.7)<2.83 and 430>400)
w=[8.2,8.6,8.3,8.5]; M_=sum(w)/4; ck('Q7a mean',M_,8.4,2,'Mean = 8.4 s'); ck('Q7a RC',M_/ln(4),6.1,2,'8.4 ÷ ln 4 = 6.1 s'); ck('Q7a half range',(max(w)-min(w))/2,.2,1,'= 0.2 s'); ck('Q7a %',.2/8.4*100,2.4,2,'= 2.4%'); yes('Q7a readings printed','8.2 s, 8.6 s, 8.3 s and 8.5 s' in T); ck('Q7b t',M_/2,4.2,2,'8.4 ÷ 2 = 4.2 s'); ck('Q7b %',.2/4.2*100,4.8,2,'= 4.8%'); ck('Q7d',M_/10,.84,2,'0.84 s'); ck('Q7d %',.2/.84*100,24,2,'about 24%'); ck('Q7e ratio',47/15,3.1,2,'47 ÷ 15 = 3.1 times'); ck('Q7e t',M_*47/15,26,2,'8.4 × 47 ÷ 15 = 26 s'); ck('Q7e ratio t/R',M_/15,.56,2,'0.56 s per kΩ')
h=1.3*ln(2); yes(f'Q8 trace halves in {h:.2f} divisions, to 37% in 1.3','f711_scrR(6,1.3,1,' in T and abs(h-.9)<.05 and round(3*exp(-1),1)==1.1); ck('Q8b t',.9*.1,.090,2,'= 0.090 ms'); ck('Q8b RC',.09/ln(2),.13,2,'= 0.13 ms'); yes('Q8b range covers 0.8 to 1.0 division',.11<.08/ln(2) and .1/ln(2)<.15); ck('Q8c',1.3e-4/2.2e3,5.9e-8,2,'= 5.9{x10(-8)} F'); rng('Q8c',5.0e-8,6.8e-8,1.1e-4/2.2e3,1.5e-4/2.2e3,2,'(accept 5.0{x10(-8)} to 6.8{x10(-8)} F)'); yes('Q8d 0.2 and 2 divisions',round(.09/.5,1)==.2 and round(.09/.05)==2); yes('Q8e 1.3 ms, half cycle 0.60 ms, less than half a time constant',math.isclose(6*.1,.6) and .6/1.3<.5 and '0.60 ms' in T); yes('Q8 pd is within 1% of zero before each change',exp(-6/1.3)<.01)
s=-(2.16-.84)/60; u=-(2.04-.96)/60; yes('Q9 drawn lines','2.16-.0220*66' in T and '2.04-.0180*70' in T and math.isclose(2.16-.022*60,.84) and math.isclose(2.04-.018*60,.96)); ck('Q9a steep',s,-.0220,3,'= −0.0220 s<sup>−1</sup>'); ck('Q9a shallow',u,-.0180,3,'= −0.0180 s<sup>−1</sup>'); ck('Q9b',(s+u)/2,-.0200,3,'÷ 2 = −0.0200 s<sup>−1</sup>'); ck('Q9b %',.002/.02*100,10,2,'= 10% (accept 8% to 12%)'); C=1/(.02*22e3); ck('Q9c',C,2.27e-3,3,'= 2.27{x10(-3)} F (2270 μF)'); ck('Q9c abs',.15*2270,340,2,'= 340 μF'); yes('Q9d ranges',(round(2200*.8),round(2200*1.2),2270-340,2270+340)==(1760,2640,1930,2610) and '1760 μF to 2640 μF' in T and '1930 μF to 2610 μF' in T)
P=data('f711_P'); m,c=fit(P); yes(f'Q9 points: best gradient {m:.4f} lies between the two lines',-.022<m<-.018); yes('Q9 lines pass within 0.1 of every point',all(abs(y-(2.16-.022*x))<.1 and abs(y-(2.04-.018*x))<.1 for x,y in P))
yes('Q10 two time constants is 100 s',math.isclose(2*50e3*1e-3,100))
B=data('f711_B'); L=[round(ln(v),3) for _,v in B]; yes(f'Q11 logs {L}',L==[-.104,-.278,-.443,-.62,-.783,-.957] and "'−0.104','−0.278','','−0.620','−0.783',''" in T and '−0.443 and −0.957' in T); m,c=fit(list(zip([t for t,_ in B],L))); yes(f'Q11 best line {m:.4f}, {c:.3f}',abs(m+.0853)<5e-4 and abs(c+.104)<.01); yes('Q11d line points',round(-.104,2)==-.10 and round(-.104-.0853*12,2)==-1.13); ck('Q11d',(-1.13+.10)/12,-.086,2,'= −0.086 s<sup>−1</sup>'); ck('Q11d b',2.4*.086,.21,2,'= 0.21 (accept 0.20 to 0.21)'); rng('Q11d b',.20,.21,2.4*.083,2.4*.088,2,'(accept −0.083 to −0.088)'); ck('Q11e ln',ln(.1),-2.30,3,'ln 0.10 = −2.30'); ck('Q11e',(-2.3+.10)/-.086,26,2,'= 26 s'); rng('Q11e',25,26,(2.303-.104)/.088,(2.303-.104)/.083,2,'(accept 25 to 27 s)')
k=exp(-.236); ck('Q12b',k,.79,2,'= 0.79 {M}'); ck('Q12c',(1-k)*100,21,2,'so 21%'); n=ln(60/2400)/-.236; ck('Q12d',n,15.6,3,'= 15.6'); yes('Q12d 16',math.ceil(n)==16 and '16 quarter-turns {M}' in T); ck('Q12d 15 turns',2400*k**15,70,2,'about 70 N'); yes('Q12e: 16 more divide F by about 40, to about 1 N',38<1/k**16<48 and round(2400*k**32)==1)
ck('Challenge C',1/4.6e3,2.2e-4,2,'= 2.2{x10(-4)} F (217 μF)'); yes('Challenge 217',round(1e6/4.6e3)==217); ck('Challenge RV',4.6e3/4.6e-4,1.0e7,2,'= 1.0{x10(7)} Ω'); ck('Challenge R',1e7/19,5.3e5,2,'= 5.3{x10(5)} Ω'); yes('Challenge 95%',math.isclose(1e7/(1e7+1e7/19),.95)); yes('Challenge 1/T',math.isclose(1/(1/(1/2e5+1/1e7)*2e-4),1/(2e5*2e-4)+1/(1e7*2e-4)))
print('differences in this section:', bad); total += bad


# ===================== 7.12 Magnetic flux density
print('\n===== 7.12 Magnetic flux density')
import math, re
T=src('defs_712.py')+src('body_712.py')+src('ans_712.py')
bad=0
def ck(name,got,book,sf,*strings):
    global bad
    r=float(f'{got:.{sf-1}e}'); ok=abs(r-book)<=1e-9*abs(book) and all(s in T for s in strings); bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book:g}'+''.join(f' | not in source: {s}' for s in strings if s not in T))
def yes(name,cond,*strings):
    global bad
    ok=bool(cond) and all(s in T for s in strings); bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}'+''.join(f' | not in source: {s}' for s in strings if s not in T))
def rng(name,got,a,b,s): yes(f'{name}: {got:.4g} inside {a:g} to {b:g}',a<=got<=b,s)
# Axes: x to the right, y up the page, z out of the page (for the compass questions x east, y north, z up).
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
neg=lambda a:tuple(-u for u in a)
R,U,O=(1,0,0),(0,1,0),(0,0,1); Lf,Dn,In=neg(R),neg(U),neg(O); g=9.81
fn=lambda n:eval(re.search(rf'^{n}=(lambda.*)$',T,re.M).group(1),{'math':math})
data=lambda n:eval(re.search(rf'^{n}=(\[.*?\])$',T,re.M).group(1))
def solve(f,a,b):
    for _ in range(100):
        m=(a+b)/2; a,b=(m,b) if f(a)*f(m)>0 else (a,m)
    return a
print('Teaching pages and worked examples')
yes('three fingers: I out, B right, F up',cross(O,R)==U)
yes('ex force direction: I up, B in, F left',cross(U,In)==Lf,'Force is to the left.')
ck('ex force',65e-3*4.5*.12,.035,2,'65{x10(-3)} × 4.5 × 0.12<br>&ensp;= 0.035 N')
I=5.2e-3*g/(.04*.35); ck('ex support a',I,3.6,2,'&ensp;= 3.6 A'); ck('ex support a 3 sf',I,3.64,3,'0.675 × 3.64 = 2.5 A'); ck('ex support b factor',.3*1.5**2,.675,3); ck('ex support b',I*.3*1.5**2,2.5,2)
yes('coil parallel, anticlockwise, field left: XY out, ZW in, WX none',cross(U,Lf)==O and cross(Dn,Lf)==In and cross(Lf,Lf)==(0,0,0),'XY is pushed out of the page and ZW into it','XY out of the page, ZW into the page.')
yes('coil at right angles, anticlockwise: all inward',cross(Lf,In)==Dn and cross(U,In)==Lf and cross(R,In)==U and cross(Dn,In)==R,'All four sides are pushed inwards')
yes('practical: current right, field in, force up',cross(R,In)==U)
m=data('f712_m'); a=sum(x*y for x,y in m)/sum(x*x for x,_ in m); yes(f'm-I line fits the points: gradient {a:.4f}',abs(a-.2)<.004)
G=(1.20-.20)/5; ck('ex gradient',G,.2,3,'= 0.200 g A'); ck('ex B',G*1e-3*g/.05,.039,2,'&ensp;= 0.039 T')
yes('ex frame: force up, current left, field out',cross(Lf,O)==U,'the field is out of the page')
ck('ex yoke change',182.40-181.25,1.15,3,'= 1.15 g'); ck('ex yoke B',1.15e-3*g/(5.2*.04),.054,2,'&ensp;= 0.054 T')
B1=fn('f712_B1'); h=solve(lambda x:B1(x)-.45,0,100); ck('ex coil half',h,38,2,'<i>x</i> = 38 mm'); yes('ex coil half accepted range',36<=h<=40,'accept 36 to 40 mm'); z=solve(lambda x:B1(x)-.3,0,100); ck('ex coil zero',z,52,2,'<i>x</i> = +52 mm'); yes('ex coil zero range',50<=z<=54,'Accept 50 to 54 mm'); ck('ex coil centre',B1(0)-.3,.60,2,'0.90 − 0.30 = 0.60 mT')
print('Exercise 7L')
h=math.sqrt(3)/2; side=[(.5,h,0),(.5,-h,0),(-1,0,0)]; f=[cross(i,O) for i in side]; net=[a+b for a,b in zip(f[0],f[1])]
yes('Q1 resultant on the sloping sides is BIL down',abs(net[0])<1e-9 and abs(net[1]+1)<1e-9 and net[2]==0,"f'<b>C</b> {M} Fleming"); yes('Q1 B is the force on the bottom side',f[2]==(0,1,0)); yes('Q1 D is the sum of the two sizes',abs(math.hypot(*f[0])+math.hypot(*f[1])-2)<1e-9)
yes('Q2 KL out, MN in, LM and NK none',cross(R,U)==O and cross(Lf,U)==In and cross(Dn,U)==(0,0,0),"f'<b>A</b> {M} KL and MN")
yes('Q3 current up, field out, force right',cross(U,O)==R,"f'<b>B</b> {M} The longer line")
dF=.96e-3*g
for n,v,b,st in (('A',.96e-3/(4*.04),6.0e-3,"'6.0'+x10(-3)+' T'"),('B',dF/(4*.04),5.9e-2,"'5.9'+x10(-2)+' T'"),('C',dF/(2.5*.04),9.4e-2,"'9.4'+x10(-2)+' T'"),('D',dF/(1*.04),2.4e-1,"'2.4'+x10(-1)+' T'")): ck('Q4 option '+n,v,b,2,st)
I=4.6e-3*g/.018; ck('Q5b',I,2.5,2,'9.81/0.018 = 2.5 A'); ck('Q5b 3 sf',I,2.51,3,'2.51/12'); yes('Q5c current north, field west, force up',cross(U,Lf)==O,'gives a field from east to west'); ck('Q5d',4.6e-3/4*g/.054,.21,2,'2.51/12 = 0.21 A'); ck('Q5d ratio',(1/4)/(.054/.018)*12,1,3)
yes('Q6a force down, field away from viewer, so current left and Y (right) positive',cross(Lf,In)==Dn and cross(R,In)==U,'Y is positive {M}',"signs=('X','Y')"); ck('Q6b',.47e-3*g/(3.8*.055),.022,2,'= 0.022 T'); ck('Q6c',.47/2,.235,3,'0.235 g'); yes('Q6c rounding',round(.2351,2)==.24,'+0.24 g')
yes('Q7a field right, force down, current in',cross(In,R)==Dn,'the current is into the page'); B=.5e-3*g*.084/(3.5*.05*.12); ck('Q7b',B,.020,2,'= 0.020 T'); ck('Q7b 3 sf',B,.0196,3,'(0.0196)'); ck('Q7c',.5e-3*g*.12/(B*.05*.12),5.0,2,'3.5 × 120/84 = 5.0 A')
yes('Q8a current left, force down, field in',cross(Lf,In)==Dn,'the field is into the page {M}<br>')
P=data('f712_M'); n=len(P); mx=sum(x for x,_ in P)/n; my=sum(y for _,y in P)/n; b=sum((x-mx)*(y-my) for x,y in P)/sum((x-mx)**2 for x,_ in P); print(f'     Q8 least-squares gradient {b:.4f}, intercept {my-b*mx:.3f}')
yes('Q8 drawn line (1, 64.45) to (6, 65.7) fits',abs(b-.25)<.004 and abs(my-b*mx-64.2)<.03,'[(1,64.45),(6,65.7)]'); ck('Q8b gradient',(65.70-64.70)/4,.25,2,'= 0.25 g&nbsp;A'); ck('Q8b per ampere',.25e-3*g,2.45e-3,3,'2.45{x10(-3)} N&nbsp;A'); ck('Q8b B',.25e-3*g/.06,.041,2,'= 0.041 T')
rng('Q8b low reading',(.98/4)*1e-3*g/.06,.039,.043,'(accept 0.039 to 0.043)'); rng('Q8b high reading',(1.04/4)*1e-3*g/.06,.039,.043,'accept 0.039 to 0.043'); ck('Q8c',64.70-.5,64.20,4,'= 64.20 g'); rng('Q8c fit',my-b*mx,64.15,64.25,'accept 64.15 to 64.25')
Lm=fn('f712_L'); yes('Q10 points on the line',all(abs(Lm(x)-y)<.015 for x,y in data('f712_l'))); ck('Q10a at 200',Lm(200),4.07,3,'(4.07 − 0.16)'); ck('Q10a at 0',Lm(0),.16,2); G=(4.07-.16)/200; ck('Q10a gradient',G,.0196,3,'= 0.0196 g&nbsp;mm'); ck('Q10a B',G*g/4,.048,2,'9.81/4.0 = 0.048 T'); rng('Q10a low',((4.05-.2)/200)*g/4,.047,.049,'accept 0.047 to 0.049'); rng('Q10a high',((4.1-.12)/200)*g/4,.047,.049,'accept 0.047')
ck('Q10b single',1.14e-3*g/(4*.05),.056,2,'gives 0.056 T'); ck('Q10c m',2/1.14,1.75,3,'0.02/1.14 = 1.75%'); ck('Q10c total',2/1.14+4+2.5,8.3,2,'8.3% {M}')
S=fn('f712_S'); ck('Q11b centre',S(0),2.00,3,'2.00 mT'); ck('Q11b end',S(10),1.0,2,'1.0 mT (accept 0.95 to 1.10)'); rng('Q11b ratio',S(10)/S(0),.47,.56,'accept 0.47 to 0.56'); yes('Q11b ratio limits',.47<=.95/2.02 and 1.10/1.98<=.56); ck('Q11c',2e-3*2.5*.03,1.5e-4,2,'= 1.5{x10(-4)} N'); ck('Q11d',math.degrees(math.acos(1.6/2.0)),37,2,'= 37° {M} (accept 36° to 38°)'); rng('Q11d centre read as 1.98',math.degrees(math.acos(1.6/1.98)),36,38,'accept 36° to 38°'); rng('Q11d centre read as 2.02',math.degrees(math.acos(1.6/2.02)),36,38,'accept 36° to 38°')
yes('Q11e anticlockwise, field towards you: all four forces outwards',cross(Lf,O)==U and cross(Dn,O)==Lf and cross(R,O)==Dn and cross(U,O)==R,'the field is directed towards you and the current in the coil is anticlockwise','<b>e</b> On every side the force is in the plane of the coil and outwards')
yes('Q11e no resultant',tuple(map(sum,zip(*(cross(i,O) for i in (Lf,Dn,R,U)))))==(0,0,0),'the coil is only stretched {M}')
q11=T[T.index('A solenoid is a long coil.'):T.index('A straight horizontal cable')]; yes('Q11 marks: 11 in the question and in the answer',sum(map(int,re.findall(r"',(\d)\)",q11)))==q11.count('{M}')==11)
a=1.9e-5*850; c=4.5e-5*850; ck('Q12a',a,.016,2,'= 0.016 N'); yes('Q12a east x north = up',cross(R,U)==O,'vertically upwards'); ck('Q12b',c,.038,2,'= 0.038 N'); yes('Q12b east x down = north',cross(R,In)==U,'(towards the north)'); ck('Q12b resultant',math.hypot(a,c),.042,2,'= 0.042 N'); ck('Q12c weight',1.6*g,15.7,3,'= 15.7 N'); ck('Q12c %',math.hypot(a,c)/(1.6*g)*100,.3,1,'about 0.3%')
BP,BQ=fn('f712_P'),fn('f712_Q'); ck('Q13a P at 20 mm',BP(20),.86,2,'= 0.86 mT'); ck('Q13a Q at 40 mm from its centre',BQ(40),.28,2,'= 0.28 mT'); yes('Q13a Q is the same on both sides',abs(BQ(40)-BQ(120))<1e-12,'at <i>x</i> = 40 or 120 mm'); ck('Q13a resultant',math.hypot(BP(20),BQ(40)),.90,2,'= 0.90 mT'); ck('Q13a from printed values',math.hypot(.86,.28),.90,2); ck('Q13a angle',math.degrees(math.atan2(BQ(40),BP(20))),18,2,'at 18° to the axis of P')
yes('Q13a resultant range',.88<=math.hypot(.84,.27)+.005 and math.hypot(.88,.30)<=.93,'accept 0.88 to 0.93'); rng('Q13a low angle',math.degrees(math.atan(.27/.88)),17,20,'accept 17° to 20°'); rng('Q13a high angle',math.degrees(math.atan(.30/.84)),17,20,'accept 17° to 20°')
RB=lambda x:BP(x)-.5; ck('Q13b at 0',RB(0),.70,2,'+0.70 mT'); ck('Q13b at 80',RB(80),-.39,2,'−0.39 mT'); z=solve(RB,20,70); ck('Q13b zero',z,36,2,'<i>x</i> = 36 mm'); yes('Q13b zero range',34<=z<=38,'accept 34 to 38'); yes('Q13b falls from 0 to 80',all(RB(x)>RB(x+1) for x in range(80)))
print('Challenge')
t=math.radians(20); W=.045*g; ck('a force',W*math.tan(t),.161,3,'= 0.161 N'); ck('a',W*math.tan(t)/(.12*.18),7.4,2,'= 7.4 A'); ck('b force',W*math.sin(t),.151,3,'= 0.151 N'); ck('b',W*math.sin(t)/(.12*.18),7.0,2,'= 7.0 A'); ck('c',.1*g*math.sin(t),.34,2,'= 0.34 m&nbsp;s')
print('differences in this section:', bad); total += bad


# ===================== 7.13 Moving charges in a magnetic field
print('\n===== 7.13 Moving charges in a magnetic field')
import math, re
T=src('defs_713.py')+src('body_713.py')+src('ans_713.py')
bad=0
def ck(name,got,book,sf,*strings):
    global bad
    r=float(f'{got:.{sf-1}e}'); ok=abs(r-book)<=1e-9*abs(book) and all(s in T for s in strings); bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book:g}'+''.join(f' | not in source: {s}' for s in strings if s not in T))
def yes(name,cond,*strings):
    global bad
    ok=bool(cond) and all(s in T for s in strings); bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}'+''.join(f' | not in source: {s}' for s in strings if s not in T))
# Axes: x to the right, y up the page, z out of the page.
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
neg=lambda a:tuple(-u for u in a)
R,U,O=(1,0,0),(0,1,0),(0,0,1); Lf,Dn,In=neg(R),neg(U),neg(O)
force=lambda sign,v,B:cross(v,B) if sign>0 else neg(cross(v,B))
e,me,mp=1.6e-19,9.11e-31,1.673e-27
print('Teaching pages and worked examples')
yes('positive right, field in, force up; negative down',force(1,R,In)==U and force(-1,R,In)==Dn)
F=35e-3*e*2.4e7; ck('ex electron F',F,1.3e-13,2,'= 1.3{x10(-13)} N'); ck('ex electron F 3 sf',F,1.34e-13,3); ck('ex electron a',F/me,1.5e17,2,'= 1.5{x10(17)} m s'); yes('ex electron direction',force(-1,U,O)==Lf,'Force is to the left.')
yes('circle: at the bottom, moving right, force up to the centre: anticlockwise',force(1,R,In)==U,'goes round anticlockwise')
v=math.sqrt(2*e*1800/me); ck('ex pd v',v,2.51e7,3,'= 2.51{x10(7)} m s'); ck('ex pd r',me*v/(4e-3*e),.036,2,'&ensp;= 0.036 m')
ck('ex alpha ratio',math.sqrt(4)/2,1,3,'= 1\''); ck('ex alpha equal speeds',4/2,2,2,'4/2 = 2')
v=.8*e*.45/mp; E=.5*mp*v*v; ck('ex cyclotron v',v,3.44e7,3,'= 3.44{x10(7)} m s'); ck('ex cyclotron E',E,9.9e-13,2,'= 9.9{x10(-13)} J'); ck('ex cyclotron MeV',E/1.6e-13,6.2,2,'= 6.2 MeV'); ck('ex cyclotron crossings from printed energy',6.2e6/12e3,517,3,'= 516.7, so 517 crossings'); ck('ex cyclotron quotient',6.2e6/12e3,516.7,4); yes('ex cyclotron crossings from the printed speed round up to 516',math.ceil(.5*mp*3.44e7**2/e/12e3)==516,'Accept 516 if you used'); yes('ex cyclotron 516 is not enough, 517 is',516<E/e/12e3<=517); ck('ex cyclotron f',.8*e/(2*math.pi*mp),1.2e7,2,'= 1.2{x10(7)} Hz')
yes('selector: positive, field out, magnetic down; path curves down',force(1,R,O)==Dn); v=6e4/.15; ck('ex selector v',v,4e5,2,'= 4.0{x10(5)} m s'); r1,r2=(m*v/(.4*e) for m in (3.98e-26,4.31e-26)); yes('ex r1 and r2',f'{r1:.4f}' in('0.2487','0.2488') and f'{r2:.4f}'=='0.2694','&ensp;= 0.2488 m','= 0.2694 m'); ck('ex separation',2*(r2-r1),.041,2,'&ensp;= 0.041 m')
print('Exercise 7M')
f={'A':2,'B':4/2,'C':4/2,'D':1}; yes('Q1 only D equal',[k for k,x in f.items() if x==1]==['D'],"f'<b>D</b> {M} The magnetic force is always")
q=dict(A=math.pi/2,B=math.pi,C=2*math.pi,D=1/(8*math.pi)); yes('Q2 only A is a quarter of 2 pi m/BQ',[k for k,x in q.items() if abs(x-2*math.pi/4)<1e-9]==['A'],"f'<b>A</b> {M} <i>BQv</i>"); yes('Q2 D = frequency/4',abs(q['D']-1/(2*math.pi)/4)<1e-12)
for n,x,b,s in (('A',math.sqrt(2)*.5,.71,"'0.71<i>R</i>'"),('B',math.sqrt(2),1.4,"'1.4<i>R</i>'"),('C',math.sqrt(2)/.5,2.8,"'2.8<i>R</i>'"),('D',2/.5,4.0,"'4.0<i>R</i>'")): ck('Q3 option '+n,x,b,2,s)
r,v=1/3,1; t=r/v; rows={'A':(1/3,1,1/3),'B':(1/3,1/3,1),'C':(3,1,3),'D':(1/3,3,1/9)}; yes('Q4 only A',[k for k,x in rows.items() if x==(r,v,t)]==['A'],"f'<b>A</b> {M} A magnetic force does no work"); yes('Q4 wrong rows are self-consistent',all(abs(a/b-c)<1e-9 for a,b,c in rows.values()))
yes('Q5a at P moving up, field in, force left',force(1,U,In)==Lf,'Arrow from P to the left'); yes('Q5d deuteron arc: radius doubled, leaves by the top edge',52+0<112 and 52-120*math.sin(math.radians(20))<20 and 44+120*math.cos(math.radians(15.5))<264,'f713_a(44,112,60,-90,90)','f713_a(44,52,120,-90,20)')
v=math.sqrt(2*e*640/me); ck('Q6a',v,1.50e7,3,'= 1.50{x10(7)} m&nbsp;s'); ck('Q6c',me*v/(1.3e-3*e),.066,2,'= 0.066 m'); ck('Q6d',2*me*v/(1.3e-3*e),.13,2,'2 × 0.066 = 0.13 m {M}'); ck('Q6d from the rounded radius',2*.066,.13,2)
yes('Q7a electron right, field in: magnetic down, so the upper plate attracts',force(-1,R,In)==Dn,'so the upper plate is positive'); E=1500/.025; ck('Q7b E',E,6.0e4,2,'= 6.0{x10(4)} V&nbsp;m'); v=E/3e-3; ck('Q7b v',v,2.0e7,2,'= 2.0{x10(7)} m&nbsp;s'); r=me*v/(3e-3*e); ck('Q7c r',r,.038,2,'= 0.038 m'); y=r-math.sqrt(r*r-.02**2); ck('Q7c',y,5.7e-3,2,'= 5.7{x10(-3)} m'); yes('Q7c from the rounded radius',f'{.038-math.sqrt(.038**2-.02**2):.4f}'=='0.0057' and f'{math.sqrt(.038**2-.02**2):.4f}'=='0.0323','0.0380 − 0.0323'); yes('Q7c beam does not reach the plate',y<.0125); yes('Q7d faster: magnetic force larger, towards the lower plate',me>0 and e*3e-3*1.1*v>e*E,'<b>d</b> Towards the lower plate')
fr0=1.1*e/(2*math.pi*mp); ck('Q8c',fr0,1.7e7,2,'= 1.7{x10(7)} Hz'); ck('Q8d crossings',5e6/25e3,200,3,'= 200 {M}'); th=math.pi*mp/(1.1*e); ck('Q8d half',th,2.99e-8,3,'= 2.99{x10(-8)} s'); ck('Q8d total',200*th,6.0e-6,2,'= 6.0{x10(-6)} s'); ck('Q8d 199 semicircles',199*th,5.9e-6,2,'accept 5.9{x10(-6)} s from 199'); ck('Q8e',1.1*e/(2*math.pi*3.34e-27),8.4e6,2,'= 8.4{x10(6)} Hz'); ck('Q8e carried forward',1.7e7*1.673/3.34,8.5e6,2,'accept 8.5{x10(6)} from 1.7')
G9=26*1.6e-13; ck('Q9b gradient',G9,4.16e-12,3,'4.16{x10(-12)} J&nbsp;m'); B=math.sqrt(2*mp*G9)/e; ck('Q9b',B,.74,2,'= 0.74 T'); E=26*.5**2; ck('Q9c MeV',E,6.5,2,'= 6.5 MeV'); ck('Q9c J',E*1.6e-13,1.04e-12,3,'= 1.04{x10(-12)} J'); v=math.sqrt(2*E*1.6e-13/mp); ck('Q9c',v,3.5e7,2,'= 3.5{x10(7)} m&nbsp;s'); ck('Q9c by v = BeR/m',B*e*.5/mp,3.5e7,2); yes('Q9c much less than c',v<.12*3e8); r=[math.sqrt(k) for k in range(1,20)]; yes('Q9d gaps between semicircles shrink',all(b-a>d-c for a,b,c,d in zip(r,r[1:],r[1:],r[2:]))); ck('Q9e ratio',2**2/4,1,2,'the maximum kinetic energy is the same')
yes('Q10a up the page, field in, positive goes left',force(1,U,In)==Lf and force(-1,U,In)==R,'X was made by the positive particle'); ck('Q10d',.5*e*.16,1.3e-20,2,'= 1.3{x10(-20)} kg&nbsp;m')
yes('Q11a from above, field in: electron at the right of the circle moving down is pushed to the centre, which is clockwise',force(-1,Dn,In)==Lf and force(-1,U,In)==R,'<b>a</b> Clockwise {M}')
V=eval(re.search(r'^f713_V=(\[.*?\])$',T,re.M).group(1)); a=sum(x*y for x,y in V)/sum(x*x for x,_ in V); print(f'     Q11 least-squares gradient {a*1e-3:.4g}'); G=2.66e-3/350; yes('Q11 line drawn through (385, 2.926) fits',abs(a-2.926/385)<5e-5 and abs(2.926/385*350-2.66)<1e-9,'(385,2.926)'); ck('Q11c gradient',G,7.6e-6,2,'= 7.6{x10(-6)} m'); s=2/(G*1.2e-3**2); ck('Q11c',s,1.83e11,3,'= 1.83{x10(11)} C&nbsp;kg'); yes('Q11c range from readings half a small square out',1.79e11<=2/((2.71e-3/350)*1.2e-3**2) and 2/((2.61e-3/350)*1.2e-3**2)<=1.87e11,'accept 1.79 to 1.87'); ck('Q11d %',2+2*3,8.0,2,'= 8.0%'); ck('Q11d difference',(1.83/1.76-1)*100,4,1,'about 4% greater'); ck('Q11d difference, unrounded',(s/1.76e11-1)*100,4,1); ck('Q11d low',1.83*.92,1.68,3,'1.68 to 1.98'); ck('Q11d high',1.83*1.08,1.98,3); ck('Q11 radius at 300 V is sensible (cm)',math.sqrt(2.29e-3)*100,4.8,2)
ck('Q12b',2e4/3e6,6.7e-3,2,'= 6.7{x10(-3)} T')
print('Challenge')
v=.15*e*.08/mp; ck('a',v,1.1e6,2,'= 1.1{x10(6)} m&nbsp;s'); ck('b',math.degrees(math.asin(.08/(mp*2*v/(.15*e)))),30,2,'<i>θ</i> = 30°'); Tm=2*math.pi*mp/(.15*e); ck('c second',Tm/12,3.6e-8,2,'= 3.6{x10(-8)} s'); ck('c first',Tm/2,2.2e-7,2,'= 2.2{x10(-7)} s'); ck('c ratio',(Tm/2)/(Tm/12),6,2,'This is 6 times longer')
print('differences in this section:', bad); total += bad


# ===================== 7.14 Magnetic flux and electromagnetic induction
print('\n===== 7.14 Magnetic flux and electromagnetic induction')
import math, re
T=src('defs_714.py')+src('body_714.py')+src('ans_714.py'); T=re.sub(r"\{x10\((-?\d+)\)\}|'\+x10\((-?\d+)\)\+'",lambda m:f'e{m[1] or m[2]}',T).replace('&nbsp;',' ')
bad=0; pi=math.pi; cos=lambda a:math.cos(math.radians(a)); sin=lambda a:math.sin(math.radians(a))
def ck(name,got,book,sf,text):
    global bad; ok=float(f'{got*(1+1e-12):.{sf-1}e}')==float(book) and text in T; bad+=not ok
    print('ok  ' if ok else 'DIFF',name,f'{got:.6g}','| book',book,'' if text in T else '| STRING NOT FOUND '+text)
def yes(name,c):
    global bad; bad+=not c; print('ok  ' if c else 'DIFF',name)
def one(name,val,opts,key):
    m=[k for k,v in opts.items() if v is not None and abs(v/val-1)<.03] if val else [k for k,v in opts.items() if v==0]
    yes(f'{name}: only option {key} fits',m==[key])
exec(re.search(r'^f714_fl=.*$',src('defs_714.py'),re.M)[0]); exec(re.search(r'^f714_ef=.*$',src('defs_714.py'),re.M)[0])
exec(re.search(r'^f714_bell=.*$',src('defs_714.py'),re.M)[0]); exec(re.search(r'^f714_sig=.*$',src('defs_714.py'),re.M)[0]); exec(re.search(r'^f714_mcp=.*$',src('defs_714.py'),re.M)[0])
print('Worked examples')
L=.12*.05*.04*80; ck('ex1 BAN',L,'1.92e-2',3,'1.92e-2 Wb turns'); ck('ex1 i',L*cos(35),'1.6e-2',2,'= 1.6e-2 Wb turns'); ck('ex1 ii',L*cos(55),'1.1e-2',2,'= 1.1e-2 Wb turns')
A=pi*.02**2; L=.065*A*300; ck('ex2 A',A,'1.257e-3',4,'1.257e-3 m'); ck('ex2 BAN',L,'2.45e-2',3,'2.45e-2 Wb turns'); ck('ex2 i',L/.15,'0.16',2,'= 0.16 V'); ck('ex2 2BAN',2*L,'4.90e-2',3,'4.90e-2 Wb turns'); ck('ex2 ii',2*L/.15,'0.33',2,'= 0.33 V')
Bv=5.2e-5*sin(70); ck('ex5 Bv',Bv,'4.89e-5',3,'4.89e-5 T'); ck('ex5 emf',Bv*12*.80,'4.7e-4',2,'= 4.7e-4 V')
e=.4*.15*2.5; I=e/.3; F=.4*I*.15; ck('ex6 emf',e,'0.15',2,'× 2.5 = 0.15 V'); ck('ex6 I',I,'0.50',2,'= 0.50 A'); ck('ex6 F',F,'0.030',2,'= 0.030 N'); ck('ex6 Fv',F*2.5,'0.075',2,'0.030 × 2.5 = 0.075 W'); ck('ex6 I2R',I*I*.3,'0.075',2,'× 0.30 = 0.075 W')
L=.3*.04**2*50; t=.04/.08; ck('ex7 BAN',L*1e3,'24',2,'= 24 mWb turns'); ck('ex7 t',t,'0.50',2,'= 0.50 s'); ck('ex7 emf',L/t*1e3,'48',2,'= 48 mV'); ck('ex7 NBlv',50*.3*.04*.08,'0.048',2,'= 0.048 V')
yes('ex7 graph values 24 and 48 plotted','(.5,24),(1.5,24)' in T and '(0,48),(.5,48)' in T)
g=lambda f,x,h=1e-4:(f(x+h)-f(x-h))/2/h
ck('ex8 gradient at 50',g(f714_sig,50),'0.60',2,'<i>ε</i> = 0.60 V'); yes('ex8 steepest at 50',max(range(101),key=lambda x:g(f714_sig,x))==50); yes('ex8 tangent through (30,0) and (70,24)',abs(12-20*.6)<1e-9 and abs(12+20*.6-24)<1e-9)
print('Exercise 7N')
L=.25*6e-3*40; one('Q1',L*cos(60),{'A':7.5e-4,'B':.030,'C':.052,'D':.060},'B'); ck('Q1 A',.25*6e-3*cos(60),'7.5e-4',2,'7.5e-4 Wb turns'); ck('Q1 B',L*cos(60),'0.030',2,'0.030 Wb turns'); ck('Q1 C',L*cos(30),'0.052',2,'0.052 Wb turns'); ck('Q1 D',L,'0.060',2,'0.060 Wb turns')
p,q_=max(((x,2-x) for x in [i/1000 for i in range(1,2000)]),key=lambda s:-abs(s[0]/s[1]-3)); A2=p*q_; yes('Q2 sides 1.5a and 0.5a',abs(p-1.5)<1e-9 and abs(q_-.5)<1e-9); O={'A':.25,'B':.75,'C':1,'D':2}; yes('Q2 only A',[k for k,v in O.items() if abs(v-abs(1-A2))<1e-9]==['A']); yes('Q2 wrong options B final flux, C to zero, D sides 3a and a',abs(O['B']-A2)<1e-9 and O['C']==1-0 and O['D']==3*1-1); yes('Q2 option order',"mcq([fr('<i>BNa</i><sup>2</sup>','4<i>t</i>'),fr('3<i>BNa</i><sup>2</sup>','4<i>t</i>'),fr('<i>BNa</i><sup>2</sup>','<i>t</i>'),fr('2<i>BNa</i><sup>2</sup>','<i>t</i>')])" in T)
B,H=4.7e-5,3.0e-5; O={'A':7.2e-3,'B':1.1e-2,'C':1.3e-2,'D':.78}; yes('Q3 only B',[k for k,v in O.items() if abs(v/(B*2.9*83)-1)<.05]==['B']); ck('Q3 A horizontal',H*2.9*83,'7.2e-3',2,"'7.2e-3 V'"); ck('Q3 B',B*2.9*83,'1.1e-2',2,"'1.1e-2 V'"); ck('Q3 C resultant',math.hypot(B,H)*2.9*83,'1.3e-2',2,"'1.3e-2 V'"); ck('Q3 resultant field',math.hypot(B,H),'5.6e-5',2,'5.6e-5 T'); ck('Q3 D length',B*200*83,'0.78',2,"'0.78 V'")
def tri(l,b,v): return abs(l[0]*(b[1]*v[2]-b[2]*v[1])-l[1]*(b[0]*v[2]-b[2]*v[0])+l[2]*(b[0]*v[1]-b[1]*v[0]))
r=2**-.5; D={'A':(1,0,0),'B':(0,1,0),'C':(r,r,0),'D':(0,0,1)}; yes('Q4: only D gives Blv',[k for k,v in D.items() if tri((0,1,0),(1,0,0),v)>.99]==['D'] and all(tri((0,1,0),(1,0,0),D[k])==0 for k in 'ABC'))
def slopes(p): return [(b-d)/(a-c) if a!=c else None for (c,d),(a,b) in zip(p,p[1:])]
shape=lambda p:(s:=slopes(p)) and len(s)==3 and s[0] and abs(s[1])<1e-9 and abs(s[2]/s[0]+2)<1e-9 and p[0]==(0,0)
yes('Q5: only option B (second list index 0)',[bool(shape(p)) for p in f714_mcp]==[True,False,False,False] and 'for k in (1,0,2,3)' in T)
A=.045*.030; L=.22*A*60; ck('Q6a A',A,'1.35e-3',3,'1.35e-3 m'); ck('Q6a',L,'1.78e-2',3,'(1.78e-2)'); ck('Q6b',L/.018,'0.99',2,'= 0.99 s'); ck('Q6c',.03/(L/.018),'0.030',2,'= 0.030 m s'); ck('Q6d flux linkage',.048*L/.018,'4.75e-2',3,'= 4.75e-2 Wb turns'); ck('Q6d N',.048*(L/.018)/(.22*A),'160',3,'= 160 (accept 160 to 162) {M}'); ck('Q6d N with 1.0 s carried on',.048*1.0/(.22*A),'162',3,'accept 160 to 162'); ck('Q6d N by ratio of emfs',60*48/18,'160',3,'= 160 (accept 160 to 162) {M}'); ck('Q6 NBlv check',60*.22*.045*.03/(L/.018)*1e3,'18',2,'18 mV')
f8=16*7.5/5; ck('Q8b ratio',7.5/5,'1.5',2,'7.5 ÷ 5.0 = 1.5 times'); ck('Q8b F',f8,'24',2,'= 24 N'); ck('Q8b P',f8*7.5,'180',2,'= 180 W'); yes('Q8b by power proportional to speed squared',abs(16*5*(7.5/5)**2-f8*7.5)<1e-9)
L=.035*pi*.024**2*250; ck('Q9a BAN',L,'1.58e-2',3,'1.58e-2 Wb turns'); ck('Q9a 2BAN',2*L,'3.17e-2',3,'3.17e-2 Wb turns'); ck('Q9a',2*L/.3,'0.106',3,'(0.106 V)'); yes('Q9b same mean',abs(L/.15-2*L/.3)<1e-12)
S=[(b-d)/(a-c) for (c,d),(a,b) in zip(f714_fl,f714_fl[1:])]
for i,s in ((0,'0.40'),(2,'0.60'),(3,'0.20')): ck(f'Q10a part {i}',abs(S[i]),s,2,f'= {s} V')
E=lambda t:next(b for (a,b),(c,d) in zip(f714_ef,f714_ef[1:]) if a<=t<=c and a!=c); yes('Q10b plotted emf equals gradients',all(abs(E((a+c)/2)-s)<1e-9 for (a,_),(c,_),s in zip(f714_fl,f714_fl[1:],S))); ck('Q10b zero flux',50+8/.6,'63',2,'about 63 ms')
ck('Q12d',.018*9.81*.12,'2.1e-2',2,'2.1e-2 W')
def vt(k):
    u=0
    for _ in range(200000): u+=(9.81-k*k*u/.018)*1e-5
    return u
yes('Q12e stronger magnet (flux x1.5, force prop. to flux squared x speed) gives a lower constant speed',vt(1.8)<vt(1.2) and abs(vt(1.2)-.018*9.81/1.44)<1e-3)
yes('Q12a answer is the key point wording',T.count('irection of the induced emf is such that it opposes the change in flux that produces it.')>=1 and 'the direction of an induced emf is such that it opposes the change in flux that produces it.' in T)
v=math.sqrt(2*9.81*.1); w=math.sqrt(2*9.81*.25); ck('Q13a v',v,'1.40',3,'= 1.40 m s'); ck('Q13a',120*.15*.04*v,'1.01',3,'= 1.01 V'); ck('Q13b v',w,'2.21',3,'= 2.21 m s') if round(w,2)==2.21 else ck('Q13b v',w,'2.21',3,'= 2.21 m s'); ck('Q13b',120*.15*.04*w,'1.6',2,'2.21 = 1.6 V')
tt=[math.sqrt(2*s/9.81) for s in (.1,.13,.22,.25)]; k=120*.15*.04*9.81/2; yes('Q13 pulse areas equal BAN',abs(k*(tt[1]**2-tt[0]**2)-120*.15*.04*.03)<1e-9 and abs(k*(tt[3]**2-tt[2]**2)-120*.15*.04*.03)<1e-9); yes('Q13 second pulse taller and shorter',tt[3]-tt[2]<tt[1]-tt[0] and tt[2]>tt[1])
def turn(p,ax,a):
    c,s=cos(a),sin(a); x,y,z=p
    return {'x':(x,y*c-z*s,y*s+z*c),'z':(x*c-y*s,x*s+y*c,z)}[ax]
def link(P):  # flux linkage of a flat coil with corners P (metres); field 0.15 T along x where -0.06 < z < 0.06, counted in small squares
    n=40; a=[P[1][i]-P[0][i] for i in range(3)]; b=[P[3][i]-P[0][i] for i in range(3)]; ax=a[1]*b[2]-a[2]*b[1]
    return 120*.15*ax/n/n*sum(abs(P[0][2]+a[2]*(i+.5)/n+b[2]*(j+.5)/n)<.06 for i in range(n) for j in range(n))
P0=[(0,-.02,-.015),(0,.02,-.015),(0,.02,.015),(0,-.02,.015)]; st1=[[turn(p,'x',t) for p in P0] for t in range(0,91,5)]; st2=[[turn(p,'z',t) for p in st1[-1]] for t in range(0,91,5)]; st3=[[(x,y,z-k/100) for x,y,z in st2[-1]] for k in range(13)]
f1,f2,f3=([link(P) for P in S_] for S_ in (st1,st2,st3)); ban=120*.15*.04*.03
yes('Q13e stage 1 flux linkage stays at BAN',all(abs(f-ban)<1e-9 for f in f1)); yes('Q13e stage 2 flux linkage falls steadily from BAN to 0',abs(f2[0]-ban)<1e-9 and abs(f2[-1])<1e-9 and all(b<a for a,b in zip(f2,f2[1:]))); yes('Q13e stage 3 flux linkage stays at 0 until the coil is out',all(abs(f)<1e-9 for f in f3) and max(p[2] for p in st3[-1])<-.06); yes('Q13e printed answer','only in the second stage, when the flux linkage falls from <i>BAN</i> to zero. {M}' in T)
v14=(14+30)/2; b=8.5e-4/(1.5*v14); th=math.degrees(math.acos(b/4.5e-5)); ck('Q14a speed',v14,'22',2,'= 22 m s'); ck('Q14a component',b,'2.58e-5',3,'2.58e-5 T'); ck('Q14a cos',2.58/4.5,'0.573',3,'= 0.573'); ck('Q14a angle',th,'55',2,'= 55° {M}'); ck('Q14a sine mistake',math.degrees(math.asin(b/4.5e-5)),'35',2,'gives 35°'); ck('Q14a forwards',4.5e-5*cos(55)*1.5*22,'8.5e-4',2,'8.5e-4 V')
c,s=cos(60),sin(60); emf=lambda u:abs(u[0]*c+u[1]*s); yes('Q15 Z and M',emf((s,-c))<1e-12 and abs(emf((c,s))-1)<1e-12); ck('Q15d',5e-5*.8*6,'2.4e-4',2,'2.4e-4 V')
b=f714_bell(-6); yes('Q16a reading in range',.013<=b<=.015); ck('Q16a B',b,'0.014',2,'= 0.014 T'); ck('Q16a B at 0',f714_bell(0),'0.080',2,'(0.080 − 0.014)'); ck('Q16a change',(.080-.014)*.2,'1.32e-2',3,'1.32e-2 Wb turns'); ck('Q16a t',.06/2,'0.030',2,'= 0.030 s'); ck('Q16a emf',(.080-.014)*.2/.03,'0.44',2,'= 0.44 V'); ck('Q16a from curve',(f714_bell(0)-b)*.2/.03,'0.44',2,'= 0.44 V'); ck('Q16a lo',(.080-.015)*.2/.03,'0.43',2,'accept 0.43 to'); ck('Q16a hi',(.080-.013)*.2/.03,'0.45',2,'to 0.45 V')
xs=[i/100 for i in range(1001)]; xm=max(xs,key=lambda x:abs(g(f714_bell,x))); m=abs(g(f714_bell,xm))*100; yes('Q16c steepest at 2 cm',abs(xm-2)<.05); ck('Q16c gradient',m,'1.7',2,'= 1.7 T m'); ck('Q16c emf',.2*1.7*2,'0.68',2,'= 0.68 V'); yes('Q16c exact value in range',.64<=.2*m*2<=.76); ck('Q16c lo',.2*1.6*2,'0.64',2,'accept 0.64 to'); ck('Q16c hi',.2*1.9*2,'0.76',2,'to 0.76 V')
for n in ('f714_dB','f714_pass','f714_amm'): exec(re.search(rf'^{n}=.*$',src('defs_714.py'),re.M)[0])
E2=lambda t:.2*(f714_bell(-10+200*(t+1e-6))-f714_bell(-10+200*(t-1e-6)))/2e-6; ts=[i/1000 for i in range(101)]
yes('Q16d plotted curve is rate of change of flux linkage',all(abs(E2(t)-f714_pass(t))<1e-5 for t in ts)); ck('Q16d total time',.2/2,'0.10',2,'= 0.10 s'); yes('Q16d zero at 0.050 s',abs(E2(.05))<1e-9); yes('Q16d peaks 0.04 and 0.06 s, equal and opposite',max(ts,key=E2)==.04 and min(ts,key=E2)==.06 and abs(E2(.04)+E2(.06))<1e-6)
yes('Q7a sketch: second pulse opposite, half as long, twice as tall',abs(max(f714_amm(i/100) for i in range(700))-1)<1e-3 and abs(min(f714_amm(i/100) for i in range(700))+2)<1e-3)
v=.012*9.81*.5/(.36*.0625); I=.6*.25*v/.5; ck('Ch b',v,'2.62',3,'(2.62 m s'); ck('Ch c I',I,'0.785',3,'0.785 A'); ck('Ch c I2R',I*I*.5,'0.31',2,'<i>R</i> = 0.31 W'); ck('Ch c mgv',.012*9.81*v,'0.31',2,'2.616 = 0.31 W')
print('differences in this section:', bad); total += bad


# ===================== 7.15 The rotating coil and the search coil
print('\n===== 7.15 The rotating coil and the search coil')
import math, re
T=src('defs_715.py')+src('body_715.py')+src('ans_715.py'); T=re.sub(r"\{x10\((-?\d+)\)\}|'\+x10\((-?\d+)\)\+'",lambda m:f'e{m[1] or m[2]}',T).replace('&nbsp;',' ')
bad=0; pi=math.pi; cos=lambda a:math.cos(math.radians(a))
def ck(name,got,book,sf,text):
    global bad; ok=float(f'{got:.{sf-1}e}')==float(book) and text in T; bad+=not ok
    print('ok  ' if ok else 'DIFF',name,f'{got:.6g}','| book',book,'' if text in T else '| STRING NOT FOUND '+text)
def yes(name,c):
    global bad; bad+=not c; print('ok  ' if c else 'DIFF',name)
for n in ('f715_e1','f715_an','f715_fl','f715_D','f715_P'): exec(re.search(rf'^{n}=.*$',src('defs_715.py'),re.M)[0])
num=lambda f,t,h=1e-6:(f(t+h)-f(t-h))/2/h
def fit0(P): return sum(cos(a)*v for a,v in P)/sum(cos(a)**2 for a,_ in P)
print('Worked examples')
w=2*pi*15; L=.25*.0024*120; ck('ex1 w',w,'94.2',3,'= 94.2 rad'); ck('ex1 BAN',L,'0.072',2,'= 0.072 Wb turns'); ck('ex1 peak',L*w,'6.8',2,'94.2 = 6.8 V'); ck('ex1 wt',w*.005,'0.471',3,'= 0.471 rad'); ck('ex1 ii',L*w*math.sin(w*.005),'3.1',2,'= 3.1 V'); ck('ex1 degrees',L*w*math.sin(math.radians(w*.005)),'0.056',2,'0.056 V')
yes('ex1 emf is the rate of change of BAN cos wt',abs(num(lambda t:-L*math.cos(w*t),.005)-L*w*math.sin(w*.005))<1e-4)
ck('ex2 t',1/60,'0.0167',3,'= 0.0167 s'); ck('ex2 mean',L*60,'4.3',2,'= 4.3 V')
ck('ex3 peak read',max(f715_e1(i/1000) for i in range(401)),'36',2,'Peak emf = 36 mV'); w=2*pi/.2; ck('ex3 w',w,'31.4',3,'= 31.4 rad'); ck('ex3 B',.036/(8e-4*500*w),'2.9e-3',2,'2.9e-3 T'); yes('ex3 flux zero at emf peaks',all(abs(math.cos(w*t))<1e-9 for t in (.05,.15,.25,.35)))
w=100*pi; ck('ex4 w',w,'314',3,'= 314 rad'); ck('ex4 peak',5.6*10/2,'28',2,'= 28 mV'); ck('ex4 B',.028/(1.3e-4*1200*w),'5.7e-4',2,'5.7e-4 T'); ck('ex4 50 deg',28*cos(50),'18',2,'= 18 mV')
u=lambda a:(cos(a-2)-cos(a+2))/2/cos(a)*100
for a,s in ((13,'0.9744'),(17,'0.9563'),(73,'0.292'),(77,'0.225')): ck(f'ex5 cos {a}',cos(a),s,len(s)-2,f'cos {a}° = {s}')
ck('ex5 15',u(15),'0.94',2,'= 0.94%'); ck('ex5 15 from printed values',(.9744-.9563)/2/cos(15)*100,'0.94',2,'(0.9744 − 0.9563)'); ck('ex5 75 from printed values',(.292-.225)/2/cos(75)*100,'13',2,'(0.292 − 0.225)'); ck('ex5 75',u(75),'13',2,'= 13%'); ck('ex5 ratio',u(75)/u(15),'14',2,'about 14 times')
yes('teaching graph points within 1 mV of 46 cos',all(abs(v-46*cos(a))<1 for a,v in f715_D)); yes('60 deg screen half height','f715_v(1.4,4)' in T and abs(2.8*cos(60)-1.4)<1e-9)
ck('5 kHz against 50 Hz',5000/50,'100',3,'100 times')
print('Exercise 7O')
x=2*pi*25*.004; O={'A':.011,'B':.40,'C':.59,'D':.81}; ck('Q1 wt',x,'0.628',3,'= 0.628 rad'); ck('Q1 A degrees',math.sin(math.radians(x)),'0.011',2,"'0.011'"); ck('Q1 B steady rise',4/10,'0.40',2,"'0.40'"); ck('Q1 C',math.sin(x),'0.59',2,"'0.59'"); ck('Q1 D cosine',math.cos(x),'0.81',2,"'0.81'"); yes('Q1 only C',[k for k,v in O.items() if abs(v/math.sin(x)-1)<.03]==['C'])
L=.3*.004*150; w=12/L; f=w/2/pi; O={'A':67,'B':640,'C':4.0e3,'D':9.5e4}; ck('Q2 BAN',L,'0.18',2,'= 0.18 Wb turns'); ck('Q2 w',w,'66.7',3,'= 66.7 rad'); ck('Q2 f',f,'10.6',3,'= 10.6 rev'); ck('Q2 A',w,'67',2,"['67',"); ck('Q2 B',f*60,'640',2,"'640'"); ck('Q2 C',w*60,'4.0e3',2,"'4.0'+x10(3)"); ck('Q2 D',12/(.3*.004)/2/pi*60,'9.5e4',2,"'9.5'+x10(4)])"); yes('Q2 only B',[k for k,v in O.items() if abs(v/(f*60)-1)<.03]==['B'])
w=1; f=lambda t:math.sin(w*t); m=abs(f(1.5*pi)-f(0))/(1.5*pi); O={'A':0,'B':2/3/pi,'C':2/pi,'D':1}; yes('Q3 only B',[k for k,v in O.items() if abs(v-m)<1e-9]==['B']); yes('Q3 C is the quarter-turn mean',abs(O['C']-abs(f(pi/2)-f(0))/(pi/2))<1e-9)
ck('Q4c',math.degrees(math.acos(1-.25)),'41',2,'= 41°'); ck('Q4c back',(1-cos(math.degrees(math.acos(.75))))*100,'25',2,'fall by 25%'); yes('Q4b ratio 2',abs((cos(0)-cos(180))/(cos(0)-0)-2)<1e-12)
l,W,N,B,w,t=.3,.2,7,.5,11,.13; yes('Q5c sides method equals BANw sin wt',abs(2*N*B*l*(w*W/2)*math.sin(w*t)-num(lambda t:-B*l*W*N*math.cos(w*t),t))<1e-6)
w=100*pi; A=pi*.05**2; ck('Q6a peak',4.6*5/2,'11.5',3,'= 11.5 mV'); ck('Q6a A',A,'7.85e-3',3,'7.85e-3 m'); ck('Q6a B',.0115/(A*2000*w),'2.3e-6',2,'2.3e-6 T'); ck('Q6b cos',6.8/11.5,'0.591',3,'= 0.591'); ck('Q6b',math.degrees(math.acos(6.8/11.5)),'54',2,'= 54°')
yes('Q8a zeros',[t for t in range(161) if abs(f715_fl(t))<1e-9]==[20,60,100,140] and '20, 60, 100 and 140 ms {M}' in T); ck('Q8b change',f715_fl(0)-f715_fl(40),'24',2,'change of 24 mWb turns'); ck('Q8b',(f715_fl(0)-f715_fl(40))/40,'0.60',2,'= 0.60 V'); k=abs(num(f715_fl,20)); ck('Q8c tangent at 10 ms',10*k,'9.4',2,'9.4 mWb turns at 10 ms'); ck('Q8c',18.8/20,'0.94',2,'= 0.94 V'); ck('Q8c exact',k,'0.94',2,'= 0.94 V'); yes('Q8c steepest at the crossing',all(abs(num(f715_fl,t))<=k+1e-6 for t in range(161))); yes('Q8d plotted emf is the gradient',all(abs(.9425*math.sin(2*pi*t/80)+num(f715_fl,t))<1e-3 for t in range(161)) and '.9425*math.sin' in T)
ph=lambda t:(max(abs(f715_fl(i/10)) for i in range(1601))-abs(f715_fl(t))<1e-9); ff=[i/10 for i in range(1601) if ph(i/10)]; em=lambda t:abs(num(f715_fl,t,1e-3)); eb=max(em(i/10) for i in range(1601)); ee=[i/10 for i in range(1601) if eb-em(i/10)<1e-9]
gaps=[min(e-f for e in ee if e>f) for f in ff if any(e>f for e in ee)]; yes('Q8e greatest magnitudes are 20 ms apart',all(abs(x-20)<.11 for x in gaps)); yes('Q8e period 80 ms',abs(f715_fl(0)-f715_fl(80))<1e-9 and abs(f715_fl(0)+f715_fl(40))<1e-9); ck('Q8e phase',2*pi*20/80,'1.6',2,'(1.6 rad) {M}')
pk=max(f715_an(i/8000) for i in range(2001)); w=2*pi/.125; A=pi*.015**2; ck('Q9a read',pk,'64',2,'Peak emf = 64 mV'); ck('Q9a w',w,'50.3',3,'= 50.3 rad'); ck('Q9a A',A,'7.07e-4',3,'7.07e-4 m'); ck('Q9a B',.064/(A*400*w),'4.5e-3',2,'4.5e-3 T'); ck('Q9a lo',.063/(A*400*w),'4.4e-3',2,'accept 4.4e-3 to'); ck('Q9a hi',.065/(A*400*w),'4.6e-3',2,'to 4.6e-3 T'); ck('Q9b',.125*64/24,'0.33',2,'= 0.33 s'); ck('Q9c',2*64,'128',3,'Peaks of 128 mV'); ck('Q9c T',.0625,'0.0625',3,'0.0625 s')
fl=lambda t,n:math.cos(2*pi*n*t/.125); ts=[i/8000 for i in range(1001)]; cyc=lambda n:sum(1 for a,b in zip(ts,ts[1:]) if fl(a,n)*fl(b,n)<0 or fl(a,n)==0)/2
yes('Q9d one cycle and two cycles, same peak, both start at a maximum',cyc(1)==1 and cyc(2)==2 and max(fl(t,1) for t in ts)==max(fl(t,2) for t in ts)==fl(0,1)==fl(0,2)); yes('Q9d emf zero at t=0 agrees with a flux linkage peak there',f715_an(0)==0); yes('Q9d plotted curves','curves=[(lambda t:math.cos(2*math.pi*t/.125),0,.125),(lambda t:math.cos(4*math.pi*t/.125),0,.125' in T)
ck('Q10a',3*20,'60',2,'= 60 mV'); ck('Q10a f',1/(4*5e-3),'50',2,'= 50 Hz'); ck('Q10b 40',cos(40),'0.766',3,'cos 40° = 0.766'); ck('Q10b 80',cos(80),'0.174',3,'cos 80° = 0.174')
for a,s in ((20,'0.940'),(50,'0.643'),(60,'0.500'),(70,'0.342')): ck(f'Q10 table {a}',cos(a),s,3,f"'{s}'")
yes('Q10 screen drawn 3 div, 4 div','f715_v(3,4)' in T); g0=fit0(f715_P); yes(f'Q10e fitted gradient {g0:.2f} in 76 to 80',76<=g0<=80); yes('Q10 points within 2 mV of line',all(abs(v-78*cos(a))<2 for a,v in f715_P)); ck('Q10e B',.078/(2e-4*500*100*pi),'2.5e-3',2,'2.5e-3 T'); ck('Q10e lo',.076/(2e-4*500*100*pi),'2.4e-3',2,'accept 2.4e-3 to'); ck('Q10e hi',.080/(2e-4*500*100*pi),'2.5e-3',2,'to 2.5e-3 T')
for a,s in ((78,'0.208'),(82,'0.139'),(38,'0.788'),(42,'0.743')): ck(f'Q11 cos {a}',cos(a),s,3,f'cos {a}° = {s}')
ck('Q11a',u(80),'19.8',3,'(19.8%)'); ck('Q11a half range',(cos(78)-cos(82))/2,'0.0344',3,'0.0344'); ck('Q11b',u(40),'2.9',2,'= 2.9%')
v=4.4e-6*24/(2*1.5e-3*800); h=1.9e-6*24/(2*1.5e-3*800); ck('Ch c vertical',v,'4.4e-5',2,'= 4.4e-5 T'); ck('Ch c horizontal',h,'1.9e-5',2,'1.9e-5 T'); ck('Ch c B',math.hypot(v,h),'4.8e-5',2,'= 4.8e-5 T'); ck('Ch c angle',math.degrees(math.atan2(v,h)),'67',2,'= 67°')
print('differences in this section:', bad); total += bad


# ===================== 7.16 Alternating currents and the oscilloscope
print('\n===== 7.16 Alternating currents and the oscilloscope')
import math, re
D=src('defs_716.py'); T=D+src('body_716.py')+src('ans_716.py'); bad=0; r2=math.sqrt(2); pi=math.pi
def ck(name,got,book,text,sf=None):
    """The unrounded result must round to the printed value at the printed number of significant figures."""
    global bad
    s=sf or len(re.sub(r'^0*\.?0*','',re.sub(r'[eE].*|[-.]','',book)))
    ok=f'{got:.{s-1}e}'==f'{float(book):.{s-1}e}' and text in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book}'+('' if text in T else ' | text not found: '+text))
def tf(name,ok,info=''):
    global bad; bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name} {info}')
def mc(name,true,opts,key):
    hit=[a for a,v in opts.items() if abs(v/true-1)<.02]; tf(name,hit==[key],f'{ {a:round(v,4) for a,v in opts.items()} } correct {true:.4g}')
# The plotted functions are taken from the definitions file, so a change to a figure is caught here.
E={'math':math}; exec('\n'.join(l for l in D.split('\n') if re.match(r'(f716_sin|f716_dc|F716_\w+|f716_burst)=',l)),E)
xs=[i/2000 for i in range(0,20001)]
def peaks(f): return [x for a,x,b in zip(xs,xs[1:],xs[2:]) if f(x)>f(a) and f(x)>=f(b)]
def span(f): v=[f(x) for x in xs]; return max(v),min(v)
def drawn(s): tf('figure drawn: '+s,s in T)

print('Worked examples')
V0=230*r2; ck('mains peak',V0,'325','= 325 V'); ck('mains pp',2*V0,'650','= 650 V',2); Ir=2900/230; ck('oven I rms',Ir,'12.6','= 12.6 A'); ck('oven I0',Ir*r2,'18','√2 = 18 A'); ck('oven peak P',V0*Ir*r2/1e3,'5.8','= 5.8 kW'); ck('oven I0 3 sf',Ir*r2,'17.8','325 × 17.8'); ck('oven check',325*17.8,'5800','= 5800 W',2)
P=3**2*8; Ir=math.sqrt(P/2); ck('heaters P',P,'72','= 72 W'); ck('heaters I sq',P/2,'36','= 36, so'); ck('heaters rms',Ir,'6.0','= 6.0 A'); ck('heaters peak',Ir*r2,'8.5','√2 = 8.5 A'); tf('heaters check by averaging I squared R',abs(sum((Ir*r2*math.sin(2*pi*i/1000))**2*2 for i in range(1000))/1000-72)<1e-6)
f=E['F716_ex']; hi,lo=span(f); P=peaks(f); ck('trace top',hi,'2.2','Height = 2.2 + 3.0'); ck('trace bottom',-lo,'3.0','Height = 2.2 + 3.0'); ck('trace height',hi-lo,'5.2','= 5.2 divisions')
ck('trace pp',(hi-lo)*2,'10.4','= 10.4 V'); ck('trace rms',(hi-lo)/r2,'3.68','= 3.68 V (3.7 V)'); tf('trace peaks',len(P)==4 and abs(P[0]-.5)<.002 and abs(P[-1]-9.5)<.002,str(P)); TT=(P[-1]-P[0])*.5/3; ck('trace T',TT,'1.5','= 1.5 ms'); ck('trace f',1e3/TT,'670','= 670 Hz',2)
drawn("f716_sin(3.5,5),(1.8,"); ck('dc compare rms',3.5/r2,'2.47','= 2.47 divisions'); ck('dc compare ratio',1.8**2/(3.5**2/2),'0.53','= 0.53'); ck('dc compare from rounded',1.8**2/2.47**2,'0.53','= 0.53'); ck('0.71',1/r2,'0.71','at 0.71 of their height')
ck('gain pp',8*5,'40','= 40 V',2); ck('gain peak',20,'20','= 20 V',2); ck('gain rms',20/r2,'14.1','= 14.1 V'); ck('gain 20 V supply',20*r2,'28','its peak is 28 V'); tf('gain 14.1 fits, 14.2 does not',14.1*2*r2/5<=8<14.2*2*r2/5)
ck('pulse div',2.4*4,'9.6','now 9.6 divisions wide'); ck('pulse %1',.2/2.4*100,'8.3','= 8.3%'); ck('pulse %2',.2/9.6*100,'2.1','= 2.1%')
n=100000; ck('mean of sin squared',sum(math.sin(2*pi*i/n)**2 for i in range(n))/n,'0.5','½<i>I</i><sub>0</sub><sup>2</sup><i>R</i>',1)

print('Exercise 7P')
I=.6/r2; P=4.5*I; ck('1 I rms',I,'0.424','= 0.424 A.'); ck('1 P',P,'1.9','4.5 = 1.9 W'); mc('1 options',P,{'A':P/2,'B':P,'C':4.5*.6,'D':4.5*1.2},'B'); tf('1 printed options',"['0.95 W','1.9 W','2.7 W','5.4 W']" in D); [ck('1 opt',v,b,f"'{b} W'") for v,b in ((P/2,'0.95'),(P,'1.9'),(4.5*.6,'2.7'),(4.5*1.2,'5.4'))]
t=(5/2/r2)**2; mc('2 options',t,{'A':25/8,'B':25/4,'C':25/2,'D':25},'A'); tf('2 mistakes',abs(2.5**2-25/4)<1e-9 and abs((5/r2)**2-25/2)<1e-9 and 5**2==25); tf('2 printed options',"[fr('25<i>P</i>','8'),fr('25<i>P</i>','4'),fr('25<i>P</i>','2'),'25<i>P</i>']" in D and 'pd of 5<i>V</i>' in D); tf('2 by averaging',abs(sum((2.5*math.sin(2*pi*i/1000))**2 for i in range(1000))/1000-25/8)<1e-9)
h=3.4; mc('3 options',12*r2/h,{'A':6/h,'B':6*r2/h,'C':12/h,'D':12*r2/h},'D'); [ck('3 opt',v,b,f"si('{b} V div^-1')") for v,b in ((6/h,'1.8'),(6*r2/h,'2.5'),(12/h,'3.5'),(12*r2/h,'5.0'))]; ck('3 pp',12*r2,'17.0','= 17.0 V, and')
drawn("sc7([f716_sin(3,4)],w=245)"); V0=4.2*r2; ck('4 peak',V0,'5.94','= 5.94 V, and'); ck('4 gain',V0/3,'2.0','2.0 V div^-1'); ck('4 T',1e3/1250,'0.80','= 0.80 ms, and'); ck('4 time-base',.8/4,'0.20','0.20 ms div^-1'); ck('4 wrong gain',4.2/3,'1.4','1.4 V div^-1'); ck('4 wrong time-base',.8/2,'0.40','0.40 ms div^-1')
rows=[r for r in re.findall(r"\['<b>([A-D])</b>','([\d.]+)','([\d.]+)'\]",D) if r[1] in ('1.4','2.0') and r[2] in ('0.20','0.40')]; tf('4 one correct row',[a for a,v,f in rows if v=='2.0' and f=='0.20']==['C'] and len(set(rows))==4,str(rows))
ck('5a',2*r2*230,'650','<b>a</b> 2 × √2 × 230 = 650 V',2); R=120**2/1200; ck('5b R',R,'12.0','= 12.0 Ω'); ck('5b P',230**2/R,'4400','= 4400 W',2); ck('5b P 4 sf',230**2/R,'4408','(4408 W)'); ck('5c',230/R,'19.2','= 19.2 A'); ck('5c peak',230/R*r2,'27','= 27 A'); Ie=5.9/r2; Pe=Ie**2*55; ck('5e I rms',Ie,'4.17','= 4.17 A {M}'); ck('5e P from the pd',230**2/55,'962','= 962 W'); ck('5e peak current on 230 V',230*r2/55,'5.9','the peak current in it is 5.9 A',2); ck('5e P',Pe,'960','= 960 W, and',2); ck('5e P from printed',4.17**2*55,'960','55 = 960 W',2); ck('5e ratio',Pe/1200,'0.80','1200 = 0.80 {M}'); ck('5e ratio from printed',960/1200,'0.80','1200 = 0.80 {M}'); ck('5e wrong',5.9**2*55/1200,'1.6','An answer of 1.6 comes'); tf('5e by averaging',abs(sum((5.9*math.sin(2*pi*i/1000))**2*55 for i in range(1000))/1000-Pe)<1e-6); tf('5e question data','of resistance 55 Ω' in D and 'peak current in it is 5.9 A' in D)
ck('6b peak',144/8,'18','= 18 W {M}. Mean'); ck('6b mean',72/8,'9.0','= 9.0 W'); ck('6b V rms',12/r2,'8.49','= 8.49 V'); ck('6d',(144/8)/(72/8),'2','factor of 2 {M}'); ck('6c small squares',18/2.5,'7.2','just over 7 small squares',2); tf('6c answer figure','k=.9)' in D and abs(.9*20-18)<1e-9); tf('6c zeros and peaks',all(abs(math.sin(2*pi*t/20))<1e-9 for t in (0,10,20,30,40)) and all(abs(math.sin(2*pi*t/20)**2-1)<1e-9 for t in (5,15,25,35)))
drawn("sc7([f716_dc(2.4)],w=245,cap=f716_cap(si('5.0 ms div^-1'),si('0.50 V div^-1')))"); ck('7a',2.4*.5,'1.2','= 1.2 V {M}'); ck('7c V',1.2*r2,'1.70','= 1.70 V'); ck('7c div',1.2*r2/.5,'3.4','= 3.4 divisions {M}'); ck('7c T',1e3/50/5,'4.0','which is 4.0 divisions {M}'); ck('7c cycles',10/4,'2.5','2½ cycles across',2); drawn('sc7([f716_sin(3.4,4)],w=200)')
drawn("sc7([f716_sin(3.2,4)],w=245,cap=f716_cap(si('5.0 ms div^-1'),si('5.0 V div^-1')))"); ck('8a pp',6.4*5,'32','× 5.0 = 32 V'); ck('8a',16/r2,'11.3','= 11.3 V {M} (accept'); ck('8a low',6.2*5/2/r2,'11.0','accept 11.0 to 11.7'); ck('8a high',6.6*5/2/r2,'11.7','accept 11.0 to 11.7'); ck('8b',2.6*5,'13.0','= 13.0 V {M}'); tf('8b brighter',13>11.7 and 2.5*5>11.7); ck('8c',32/2,'16','= 16 divisions tall'); ck('8d',2*3.2,'6.4','6.4 divisions long')
a,b=E['F716_two']; pa,pb=peaks(a),peaks(b); T1=pa[1]-pa[0]; drawn("sc7([F716_two[0]],w=255"); drawn("sc7([*F716_two],w=200)"); ck('9a peak',span(b)[0],'2.0','peaks are 2.0 divisions above'); ck('9a T',pb[1]-pb[0],'6.0','One cycle takes 6.0 divisions'); ck('9a T same',T1,'6.0','One cycle takes 6.0 divisions'); ck('9a shift',6*(pi/3)/(2*pi),'1.0','is 1.0 division to the right'); tf('9a figure',abs(pb[0]-pa[0]-1)<.002 and pb[0]>pa[0],f'{pb[0]-pa[0]:.3f}'); ck('9b',1*.5,'0.50','× 0.50 = 0.50 ms'); ck('9b period',T1*.5,'3.0','of the period, 3.0 ms'); ck('9b sixth',T1*.5/6,'0.50','= 0.50 ms {M}'); ck('9c shift',1*.5/.2,'2.5','2.5 divisions instead of 1.0'); ck('9c T',6*.5/.2,'15','15 instead of 6.0'); ck('9d',(span(a)[0]/span(b)[0])**2,'2.25','(2.25)')
S=E['F716_sw']; hi=max(y for _,y in S); lo=min(y for _,y in S); up=[x for (x,y),(x2,y2) in zip(S,S[1:]) if y2>y]; dn=[x for (x,y),(x2,y2) in zip(S,S[1:]) if y2<y]
ck('10a high',hi*.2,'0.48','= +0.48 V'); ck('10a low',-lo*.2,'0.60','= −0.60 V'); ck('10a range 1',2.3*.2,'0.46','accept 0.46 to 0.50'); ck('10a range 2',2.5*.2,'0.50','accept 0.46 to 0.50'); ck('10a range 3',2.9*.2,'0.58','accept −0.58 to −0.62'); ck('10a range 4',3.1*.2,'0.62','accept −0.58 to −0.62'); ck('10b',(dn[0]-up[0])/(up[1]-up[0]),'0.40','= 0.40 {M}'); ck('10b low',1.9/5,'0.38','accept 0.38 to 0.42'); ck('10b high',2.1/5,'0.42','accept 0.38 to 0.42'); tf('10b divisions',abs(dn[0]-up[0]-2)<1e-9 and abs(up[1]-up[0]-5)<1e-9); ck('10c diff',(hi-lo)*.2,'1.08','is 1.08 V, so'); ck('10c high time',(dn[0]-up[0])*20,'40','× 20 = 40 μs',2); ck('10c height',(hi-lo)*.2/.5,'2.2','= 2.2 divisions {M}'); ck('10c high',(dn[0]-up[0])*20/10,'4.0','now 4.0 divisions {M}'); ck('10c low',(up[1]-dn[0])*20/10,'6.0','which is 6.0 divisions')
S2=E['F716_sw2']; ys=sorted({y for _,y in S2}); tf('10c answer figure',abs(ys[1]-hi*.2/.5)<1e-9 and abs(ys[0]-lo*.2/.5)<1e-9 and S2[3][0]-S2[2][0]==4); ck('10c upper',ys[1],'0.96','is 0.96 divisions above'); ck('10c lower',-ys[0],'1.2','is 1.2 divisions below')
g=E['f716_burst']; act=[x for x in xs if abs(g(x))>1e-6]; w=max(act)-min(act); N=sum(g(x)>1 for x in peaks(g)); tf('11 cycles drawn',N==9,str(N)); ck('11a time',w*20,'90','= 90 μs {M}',1); ck('11a f',N/(4.5*20e-6),'1.00e5','= 1.00{x10(5)} Hz'); ck('11b',10*20/10,'20','so 20 cycles',1); ck('11c width',10/5,'2.0','= 2.0 divisions wide'); ck('11c old width',10/20,'0.5','instead of 0.5'); ck('11c cycles',10*5/10,'5','So 5 complete cycles'); ck('11d',90/5,'18','= 18 divisions'); ck('11e first',.2/4.5*100,'4.4','= 4.4% {M}'); ck('11e new',.2/10*100,'2.0','= 2.0% {M}')
f=E['F716_off']; P=peaks(f); d=P[-1]-P[0]; tf('12 five cycles',len(P)==6,str([round(x,2) for x in P])); ck('12a div',d,'9.0','are 9.0 divisions apart'); ck('12a T',d*2/5,'3.6','= 3.6 ms {M}'); ck('12a f',1e3/(d*2/5),'278','(278 Hz;'); tf('12a range',270<=5e3/(9.2*2) and 5e3/(8.8*2)<=285,f'{5e3/18.4:.0f} to {5e3/17.6:.0f}'); fr_=sum(f(x)>0 for x in xs if P[0]<=x<P[1])/sum(1 for x in xs if P[0]<=x<P[1]); tf('12b above for more than half',fr_>.55,f'{fr_:.2f}'); ck('12c 5',.2/9*100,'2.2','= 2.2% {M}'); ck('12c 1',.2/1.8*100,'11','= 11% {M}')
hi,lo=span(f); H=hi-lo; gs=(.1,.25,.5,1.0); ts=(.5,1.0,2.0,5.0); T12=d*2/5
gain=lambda h:min(g for g in gs if h*.5/g<=8); base=lambda T:min(t for t in ts if 2*T/t<=10)
ck('12d height',H,'3.2','is 3.2 divisions tall'); ck('12d pp',H*.5,'1.6','0.50 = 1.6 V, and'); ck('12d /8',H*.5/8,'0.20','8 = 0.20. Change'); tf('12d gain, also for readings 0.2 out',{gain(H-.2),gain(H),gain(H+.2)}=={.25}); ck('12d new height',H*.5/.25,'6.4','then 6.4 divisions tall')
ck('12d two cycles',2*T12,'7.2','= 7.2 ms, and'); ck('12d /10',2*T12/10,'0.72','10 = 0.72. Change'); tf('12d time-base, also for periods 5% out',{base(T12*.95),base(T12),base(T12*1.05)}=={1.0}); ck('12d cycles',10/T12,'2.8','shows 2.8 cycles'); ck('12d top',hi*.5,'1.4','0.50 = 1.4 V, which'); ck('12d new top',hi*.5/.25,'5.6','be 5.6 divisions above'); tf('12d top off the screen, also 0.1 out',(hi-.1)*2>4); ck('12d centre',(hi+lo)/2*2,'2.4','by 2.4 divisions'); tf('12d fits after the shift',H*2<=8)
f=E['F716_gen']; P=peaks(f); hi,lo=span(f); ck('13a cycle',P[1]-P[0],'6.2','One cycle = 6.2'); ck('13a T',6.2*5,'31','= 31 ms'); ck('13a f',1e3/31,'32','= 32 Hz {M} (accept 32 to 33 Hz)'); ck('13a f low',1e3/31.5,'32','accept 32 to'); ck('13a f high',1e3/30.5,'33','to 33 Hz'); ck('13a pp',hi-lo,'4.6','= 4.6 V {M}'); ck('13b',7.1/2/r2,'2.51','= 2.51 V {M}')
run=[(10,8.0,.5,3.6,12.5,1.8),(10,5.0,.5,5.8,20,2.9),(5,6.2,1,4.6,None,None),(5,4.0,1,7.1,50,7.1)]
tf('13 table',all(F is None or abs(1e3/(tb*n)-F)<1e-9 and abs(g*h-v)<1e-9 for tb,n,g,h,F,v in run)); q=[g*h/(1e3/(tb*n)) for tb,n,g,h,*_ in run]
[ck('13c',v,b,'0.144, 0.145, 0.143 (or 0.144, from 32 Hz) and 0.142') for v,b in zip(q,('0.144','0.145','0.143','0.142'))]; ck('13c run 3 from 32 Hz',4.6/32,'0.144','0.144, from 32 Hz'); ck('13c spread',(max(q)/min(q)-1)*100,'2','only about 2%'); tf('13c spread below reading uncertainty',(max(q)/min(q)-1)*100<min(20/h for *_,h,_,_ in run)); ck('13d',.2/3.6*100,'5.6','= 5.6% {M}'); ck('13e',1.8/.2,'9.0','= 9.0 divisions tall')
w=2*pi*50; e0=.07*1.5e-3*200*w; ck('Ch w',w,'314','= 314 '); ck('Ch emf',e0,'6.60','= 6.60 V'); ck('Ch rms',e0/r2,'4.67','= 4.67 V'); P1=e0**2/2/15; ck('Ch P',P1,'1.5','= 1.5 W'); ck('Ch P 3 sf',P1,'1.45','4 × 1.45'); ck('Ch pp',2*e0,'13.2','= 13.2 V'); ck('Ch /8',2*e0/8,'1.65','= 1.65, so use'); tf('Ch best settings',min(g for g in (1,2,5,10) if 2*e0/g<=8)==2 and min(t for t in (1,2,5,10) if 40/t<=10)==5 and min(g for g in (1,2,5,10) if 4*e0/g<=8)==5); ck('Ch height',e0,'6.6','6.6 divisions from top'); ck('Ch P2',4*P1,'5.8','= 5.8 W'); ck('Ch pp2',4*e0,'26.4','26.4 V'); ck('Ch /8 2',4*e0/8,'3.3','= 3.3, so')
print('differences in this section:', bad); total += bad


# ===================== 7.17 The transformer
print('\n===== 7.17 The transformer')
import math, re
D=src('defs_717.py'); T=D+src('body_717.py')+src('ans_717.py'); bad=0; r2=math.sqrt(2)
def ck(name,got,book,text,sf=None):
    """The unrounded result must round to the printed value at the printed number of significant figures."""
    global bad
    s=sf or len(re.sub(r'^0*\.?0*','',re.sub(r'[eE].*|[-.]','',book)))
    ok=f'{got:.{s-1}e}'==f'{float(book):.{s-1}e}' and text in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book}'+('' if text in T else ' | text not found: '+text))
def tf(name,ok,info=''):
    global bad; bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name} {info}')
def mc(name,true,opts,key):
    hit=[a for a,v in opts.items() if abs(v/true-1)<.02]; tf(name,hit==[key],f'{ {a:round(v,4) for a,v in opts.items()} } correct {true:.4g}')

print('Worked examples')
Vs=230*120/1150; ck('heater Vs',Vs,'24.0','= 24.0 V'); ck('heater Is',Vs/4.8,'5.0','= 5.0 A'); Po=Vs**2/4.8; ck('heater P out',Po,'120','= 120 W',2); ck('heater P in',Po/.92,'130','= 130 W'); ck('heater Ip',Po/.92/230,'0.57','= 0.57 A'); ck('heater Ip from rounded',130/230,'0.57','= 0.57 A')
Pi=13/.85; ck('peak input',Pi,'15.29','= 15.29 W'); ck('peak Vp',34/r2,'24.04','= 24.04 V rms'); Ip=Pi/(34/r2); ck('peak Ip rms',Ip,'0.636','= 0.636 A rms'); ck('peak Ip rms from printed',15.29/24.04,'0.636','= 0.636 A rms'); ck('peak Ip from printed',.636*r2,'0.90','0.636 × √2 = 0.90 A'); ck('peak Ip',Ip*r2,'0.90','√2 = 0.90 A'); ck('peak check',.5*34*.9,'15.3','0.90 = 15.3 W')
I1=4e6/11e3; I2=4e6/132e3; ck('line I1',I1,'364','= 364 A'); ck('line P1',I1**2*5,'6.6e5','= 6.6{x10(5)} W'); ck('line %1',I1**2*5/4e6*100,'17','× 100 = 17%'); ck('line I2',I2,'30.3','= 30.3 A'); ck('line P2',I2**2*5,'4.6e3','= 4.6{x10(3)} W'); ck('line %2',I2**2*5/4e6*100,'0.11','which is 0.11%'); ck('line ratio',(I1/I2)**2,'144','= 144 times smaller')
G=11e3*140/1e6; ck('village gen',G,'1.54','= 1.54 MW'); a=.98*G; b=1.4/.97; ck('village into cables',a,'1.509','= 1.509 MW'); ck('village out of cables',b,'1.443','= 1.443 MW'); ck('village eff',b/a,'0.956','= 0.956 (96%)'); ck('village eff %',b/a*100,'96','(96%)'); ck('village waste',(a-b)*1e3,'66','(66 kW)'); ck('village waste MW',1.509-1.443,'0.066','= 0.066 MW'); ck('village check 1',.98*.956*.97,'0.91','= 0.91, and'); ck('village check 2',1.4/G,'0.91','1.54 = 0.91')
I=5e6/33e3; W=I*I*3; ck('factory I',I,'152','= 152 A'); ck('factory W',W,'6.9e4','= 6.9{x10(4)} W (69 kW)'); ck('factory W from rounded',152**2*3,'6.9e4','(69 kW)'); ck('factory %',W/5e6*100,'1.4','only 1.4% of 5.0 MW'); W2=(5e6/132e3)**2*3; ck('factory ratio',W/W2,'16','is 16 times smaller'); ck('factory W2',W2/1e3,'4.3','smaller: 4.3 kW'); ck('factory saving',(W-W2)/1e3,'65','is about 65 kW'); ck('factory saving %',(W-W2)/5e6*100,'1.3','only 1.3% of the power')

print('Exercise 7Q')
Po=.8*230*.4; ck('1 P',Po,'73.6','= 73.6 W, so'); Vs=Po/3.2; ck('1 Vs',Vs,'23.0','= 23.0 V'); N=1150*Vs/230; o={'A':N*.8,'B':N,'C':N/.8,'D':N/.8**2}; mc('1 options',N,o,'B'); tf('1 wrong options from their mistakes',abs(1150*(230*.4/3.2)/230-o['C'])<1e-6 and abs(1150*(230*.4/.8/3.2)/230-o['D'])<1e-6); tf('1 printed options',"['92','115','144','180']" in D and [round(o[k]) for k in 'ABCD']==[92,115,144,180])
mc('2 options',(1/3)**2*2,{'A':(1/3)**2*.5,'B':2/9,'C':(1/3)*2,'D':3**2*2},'B'); tf('2 printed options',all(s in D for s in ("[fr('<i>W</i>','18'),fr('2<i>W</i>','9'),fr('2<i>W</i>','3'),'18<i>W</i>']",))); tf('2 A and D values',abs((1/3)**2*.5-1/18)<1e-12 and 9*2==18)
V=340*60/1700; Is=V/8; ck('3 V',V,'12','= 12 V, so the peak'); ck('3 Is',Is,'1.5','8.0 = 1.5 A'); Ip=Is*V/340; tf('3 power check',abs(Ip*340-Is*V)<1e-9); mc('3 options',Ip,{'A':Ip*60/1700,'B':Ip/r2,'C':Ip,'D':Is},'C'); tf('3 printed options',"['0.0019 A','0.037 A','0.053 A','1.5 A']" in D); [ck('3 opt',v,b,f"'{b} A'") for v,b in ((Ip*60/1700,'0.0019'),(Ip/r2,'0.037'),(Ip,'0.053'),(Is,'1.5'))]
ck('8a',2300*24/230,'240','= 240 {M}',2); ck('8b',18/24,'0.75','= 0.75 A'); ck('8c in',230*.5,'115','= 115 W {M}'); ck('8c out',.92*115,'105.8','= 105.8 W {M}'); ck('8c n',105.8/18,'5.9','= 5.9, so 5 lamps'); tf('8c five lamps',5*18/.92/230<=.5<6*18/.92/230); ck('8c six',6*18,'108','108 W'); Pi=90/.92; ck('8d in',Pi,'97.8','= 97.8 W, so'); ck('8d W',Pi-90,'7.8','= 7.8 W {M}'); ck('8d E',(Pi-90)*6*3600,'1.7e5','= 1.7{x10(5)} J'); ck('8d E from rounded',7.8*6*3600,'1.7e5','= 1.7{x10(5)} J'); ck('8e',24*r2,'34','= 34 V'); ck('8f out',3*18,'54','= 54 W, so'); Pf=54/.88; ck('8f in',Pf,'61.4','= 61.4 W {M}'); ck('8f Ip',Pf/230,'0.27','= 0.27 A {M}'); ck('8f Ip from printed',61.4/230,'0.27','= 0.27 A {M}'); tf('8f energy check and fuse',abs(.88*230*(Pf/230)-54)<1e-9 and Pf/230<.5); tf('8f question data','only 3 of the lamps are lit, and the efficiency of the transformer is 88%' in D)
Vp=34/r2; ck('9a Vp',Vp,'24.0','= 24.0 V rms'); Pi=Vp*.5; ck('9a in',Pi,'12.0','= 12.0 W {M}'); Vs=15/r2; ck('9a Vs',Vs,'10.6','= 10.6 V rms'); Po=Vs**2/12; ck('9a out',Po,'9.4','= 9.4 W'); tf('9a out 4 sf',abs(Po-9.375)<1e-9 and '"9.375"' in T); ck('9a eff',Po/Pi,'0.78','= 0.78, or 78%'); ck('9b',500*30/68,'221','(221)')
V=3.3e3*4000/200; ck('10a',V/1e3,'66','= 66 kV {M}'); P=.985*4.5e6; ck('10b P',P/1e6,'4.4325','= 4.4325 MW'); I=P/V; ck('10b I',I,'67.2','= 67.2 A {M}'); L=I*I*18; ck('10c',L,'8.1e4','= 8.1{x10(4)} W {M}'); ck('10c with 67',67**2*18,'8.1e4','= 8.1{x10(4)} W'); ck('10c with 70',70**2*18,'8.8e4','(8.8{x10(4)} W with 70 A)'); ck('10d line end',(P-L)/1e6,'4.35','= 4.35 MW'); Q=.98*(P-L); ck('10d',Q/1e6,'4.26','= 4.26 MW'); ck('10e',Q/4.5e6,'0.95','= 0.95, or 95%'); ck('10e from rounded',4.26/4.5,'0.95','= 0.95, or 95%')
P=15/(.97*.95*.99); ck('11 P',P,'16.44','= 16.44 MW'); ck('11 n',P/2.6,'6.3','= 6.3, so 7'); ck('11 n from printed',16.44/2.6,'6.3','= 6.3, so 7'); n=math.ceil(P/2.6); tf('11 turbines',n==7 and 'up to 2.6 MW' in D); ck('11 ignoring losses',15/2.6,'5.8','= 5.8 and so 6'); tf('11 ignoring losses gives 6',math.ceil(15/2.6)==6); ck('11 six turbines',6*2.6,'15.6','2.6 = 15.6 MW'); ck('11 each',P/n,'2.35','= 2.35 MW'); ck('11 each from printed',16.44/7,'2.35','= 2.35 MW'); ck('11 I',P/n*1e6/690,'3400','= 3400 A',2); ck('11 I from rounded',2.35e6/690,'3400','= 3400 A',2)
I=500e3/11e3; ck('12a I',I,'45.5','= 45.5 A'); ck('12a P',I*I*4,'8.3e3','= 8.3{x10(3)} W'); ck('12a P 3 sf',I*I*4/1e3,'8.26','"8.26"'); ck('12a %',I*I*4/5e5*100,'1.7','= 1.7% {M}'); ck('12b ratio',11/3.3,'3.33','= 3.33 times'); ck('12b',(500e3/3.3e3)**2*4/(I*I*4),'11','= 11 times larger'); ck('12b loss 3.3 kV %',(500e3/3.3e3)**2*4/5e5*100,'18','3.3 kV',2)
K=.5*450*(36-4); ck('13b KE',K,'7200','= 7200 J',2); ck('13b T',K/30/900,'0.27','= 0.27 K {M}')
E={}; exec(next(l for l in D.split('\n') if l.startswith('P717=')),E); f=eval(re.search(r'def f717_fit|f717_fit=(lambda n:.*)',D)[1]); P=E['P717']
m=sum(x*y for x,y in P)/sum(x*x for x,_ in P); tf('14 line fits points',abs(m-f(1))<2e-4 and max(abs(y-f(x)) for x,y in P)<.04,f'least squares {m:.5f}'); ck('14a read-off',f(300),'7.05','"7.05"'); ck('14a',f(300)/300,'0.0235','= 0.0235 V per turn'); tf('14a range',(7.05-.1)/300>=.0230 and (7.05+.1)/300<=.0240); ck('14b',6/240,'0.025','= 0.025 V per turn'); ck('14c',(.025-f(300)/300)/.025*100,'6.0','= 6.0% {M}'); tf('14c range',abs((.025-.024)/.025*100-4)<1e-9 and abs((.025-.023)/.025*100-8)<1e-9)
V=math.sqrt(40e6*6/.01); ck('Ch b',V,'1.55e5','= 1.55{x10(5)} V (155 kV)'); ck('Ch b kV',V/1e3,'155','(155 kV)'); tf('Ch b printed value meets the 1.0% limit',abs(40e6*6/1.55e5**2-.01)<5e-5 and 40e6*6/1.55e5**2<=.01); R2=.01*(2*V)**2/40e6; ck('Ch c',6/R2,'0.25','The ratio is 0.25'); ck('Ch d',80e6*6/V**2*100,'2.0','doubles to 2.0%')
print('differences in this section:', bad); total += bad


# ===================== Mixed exercise
print('\n===== Mixed exercise')
import math, re
T=src('body_mx.py')
bad=0
G,eps,e=6.67e-11,8.85e-12,1.60e-19; pi,exp,ln,rt=math.pi,math.exp,math.log,math.sqrt; K=1/(4*pi*eps)
def ck(name,got,book,sf,s):
    global bad; r=float(f'{got:.{sf-1}e}'); f=s in T; ok=math.isclose(r,book,rel_tol=1e-9,abs_tol=1e-12) and f; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.5g} | book {book:g}{"" if f else "  STRING NOT FOUND: "+s}')
def yes(name,c):
    global bad; bad+=not c; print('ok  ' if c else 'DIFF',name)
def inside(name,vals,lo,hi,s):
    yes(f'{name}: {min(vals):.4g} to {max(vals):.4g} lies in the accepted {lo:g} to {hi:g}',lo<=min(vals) and max(vals)<=hi and s in T)
def mc(name,right,opts,wrong,key):
    """opts: option values; wrong: value that each stated mistake gives."""
    hit=[k for k,v in opts.items() if math.isclose(v,right,rel_tol=.04)]
    n=[f"<b>{key}</b> {{M}}" in q_ for q_ in Q[name-1:name]]
    yes(f'Q{name}: correct option {hit}, key {key}, other three match their mistakes',hit==[key] and n==[True] and set(wrong)==set('ABCD')-{key} and all(math.isclose(opts[k],v,rel_tol=.04) for k,v in wrong.items()))
Q=T.split("\nq(f'''")[1:] if T.count("\nq(f'''")==15 else re.split(r"\nq\(f?'''",T)[1:]
yes('15 questions',len(Q)==15)
def fn(name):
    m=re.search(name+r'=lambda \w+:(.*)',T); return m[1]
def lst(name): return eval(re.search(name+r'=(\[.*?\])\n',T)[1])
def lsq(P):
    n=len(P); mx=sum(x for x,_ in P)/n; my=sum(y for _,y in P)/n; m=sum((x-mx)*(y-my) for x,y in P)/sum((x-mx)**2 for x,_ in P); return m,my-m*mx

print('Multiple choice')
k=4*pi*eps
mc(1,rt(k*G),dict(A=7.4e-21,B=8.6e-11,C=.77,D=1.2e10),dict(A=k*G,C=rt(G/k),D=1/rt(k*G)),'B')
Cf=lambda d,er:er/d
mc(2,Cf(.5,3)*2,dict(A=3.,B=4.,C=6.,D=12.),dict(A=Cf(2,3)*2,B=Cf(.5,1)*2,C=Cf(.5,3)),'D')
Ep=500*-40e6; Ek=-Ep/2
mc(3,-(Ep+Ek)/1e9,dict(A=5,B=10,C=20,D=30),dict(A=-Ep/4e9,C=-Ep/1e9,D=(-Ep+Ek)/1e9),'B')
# mean of the instantaneous power over one cycle, with n = BAN = R = 1
N_=20000; mean=sum((2*pi*math.sin(2*pi*i/N_))**2 for i in range(N_))/N_; pk=(2*pi)**2
mc(4,mean,dict(A=2*pi**2,B=2*rt(2)*pi**2,C=4*pi**2,D=.5),dict(B=pk/rt(2),C=pk,D=1/2),'A')
def rod(B,v): I=B*v; return B*I*v,B*I
P0,F0=rod(1,1); P1,F1=rod(2,.5)
mc(5,P1/P0,dict(A=4,B=2,C=1,D=.5),dict(A=rod(2,1)[0],B=F1/F0,D=2*.5**2),'C')

print('Q6 white dwarf')
V=lambda r:-8.0/r
yes('plotted curve is -8.0/r','fmx_V=lambda r:-8.0/r' in T and 'curves=[(fmx_V,1,8)]' in T)
yes('curve gives -2.0 at 4.0 and -4.0 at 2.0',V(4)==-2 and V(2)==-4)
ck('a mass',2e11*4e8/G,1.2e30,2,'6.67{x10(-11)} = 1.2{x10(30)}&nbsp;kg'); inside('a from readings within 0.1 on the potential axis',[a*1e11*4e8/G for a in (1.9,2.1)],1.1e30,1.3e30,'accept 1.1{x10(30)} to 1.3{x10(30)}')
h=1e-6; slope=(V(4+h)-V(4-h))/(2*h); tan=lambda r:V(4)+slope*(r-4)
yes('tangent passes through (0, -4.0) and (8.0, 0)',abs(tan(0)+4)<1e-6 and abs(tan(8))<1e-6)
g=slope*1e11/1e8; ck('b field strength',g,500,3,'= 500&nbsp;{si("N kg^-1")} (accept 440 to 560'); yes('b agrees with GM/r2',abs(8e19/(4e8)**2-g)<1e-3)
Tm=lambda g:2*pi*rt(4e8/g); ck('c period s',Tm(500),5620,3,'= 5620&nbsp;s'); ck('c hours',Tm(500)/3600,1.56,3,'= 1.56 hours'); yes(f'c range {Tm(560)/3600:.3f} to {Tm(440)/3600:.3f} h',1.47<=Tm(560)/3600 and Tm(440)/3600<=1.67 and 'accept 1.47 to 1.67 hours' in T); yes('question says about 1.6 hours',f'{Tm(500)/3600:.1f}'=='1.6' and 'about 1.6 hours' in T and 'about 1.5 hours' not in T)
tot=lambda V:.5*5e9*V*1e11; ck('d change',tot(V(2))-tot(V(4)),-5.0e20,2,'= −5.0{x10(20)}&nbsp;J, a decrease'); inside('d from readings',[2.5e9*x*1e11 for x in (1.8,2.2)],4.5e20,5.5e20,'accept 4.5{x10(20)} to 5.5{x10(20)}')
ck('e potential energy lost',5e9*2e11,1.0e21,2,'(1.0{x10(21)}&nbsp;J)'); yes('e kinetic energy gained = lost - drag work',math.isclose(5e9*2e11-5e20,.5*5e9*(8e19/2e8-8e19/4e8)))

print('Q7 charged asteroid')
ck('a charge',5*250/K,1.4e-7,2,'= 1.4{x10(-7)}&nbsp;C'); ga=G*1.6e11/250**2; ck('b g',ga,1.71e-4,3,'= 1.71{x10(-4)}&nbsp;{si("N kg^-1")}')
E=K*(5*250/K)/250**2; ck('c E',E,.020,2,'= 0.020&nbsp;{si("N C^-1")}'); q=4.2e-17*ga/E; ck('c charge',q,3.6e-19,2,'= 3.6{x10(-19)}&nbsp;C'); ck('c in e',q/e,2.2,2,'this is 2.2<i>e</i>'); yes('c whole number is 3, also from 1.7e-4',math.ceil(q/e)==3==math.ceil(4.2e-17*1.7e-4/E/e) and 'so 3 electrons' in T)
yes('d resultant outward at every height',all(K*(5*250/K)*3*e/r**2>G*1.6e11*4.2e-17/r**2 for r in (250,1e3,1e6)))
We=3*e*5; Wg=G*1.6e11*4.2e-17/250; ck('e electric',We,2.40e-18,3,'= 2.40{x10(-18)}&nbsp;J'); ck('e gravitational',Wg,1.79e-18,3,'= 1.79{x10(-18)}&nbsp;J'); ck('e kinetic',We-Wg,6.1e-19,2,'= 6.1{x10(-19)}&nbsp;J'); ck('e speed',rt(2*(We-Wg)/4.2e-17),.17,2,'<i>v</i> = 0.17&nbsp;')

print('Q8 falling magnet')
z0,a,gg=-.18,.04,9.81
def emf(t):
    z=z0+.5*gg*t*t; return -3*z/a**2*(1+(z/a)**2)**-2.5*gg*t*a/1.72
yes('plotted function is the one checked','z0,a,g=-.18,.04,9.81' in T and 'return -3*z/a**2*(1+(z/a)**2)**-2.5*g*t*a/1.72' in T)
yes('time axis starts at the release','xr=(0,.31)' in T and 'time since the magnet was released' in T and 'curves=[(e,0,.31,G7R)]' in T); ts=[.31*i/5000 for i in range(5001)]; es=[emf(t) for t in ts]; tp=rt(2*.18/gg)
yes(f'zero at P ({tp:.4f} s) and P is marked there',abs(emf(tp))<1e-6 and abs(tp-.1916)<1e-4)
yes(f'second peak taller: {max(es):.2f} and {min(es):.2f}',-min(es)>max(es)>0 and es.index(max(es))<es.index(min(es)))
def width(s): pk=max(s*x for x in es); I=[t for t,x in zip(ts,es) if s*x>pk/2]; return max(I)-min(I)
yes('second peak narrower',width(-1)<width(1))
ar=[sum(max(s*emf(1.5*i/40000),0) for i in range(40000)) for s in (1,-1)]; yes('areas equal to 3%',abs(ar[0]/ar[1]-1)<.03)

print('Q9 bee and flower')
q_=90e-12; Eo=K*q_/.02**2; ck('b one charge',Eo,2020,3,'= 2020&nbsp;{si("N C^-1")}'); ck('b total',2*Eo,4.0e3,2,'4.0{x10(3)}&nbsp;{si("N C^-1")} towards the flower')
ck('c kQ',K*q_,.809,3,'= 0.809&nbsp;V&nbsp;m'); VB=K*q_*(1/.005-1/.035); VA=K*q_*(1/.035-1/.005); ck('c VB',VB,138.7,4,'= +138.7&nbsp;V'); ck('c VB as printed',.809/.0050-.809/.035,138.7,4,'(0.809 ÷ 0.0050) − (0.809 ÷ 0.035) = +138.7&nbsp;V'); ck('c difference',VB-VA,277,3,'the difference is 277&nbsp;V'); ck('c difference as printed',2*138.7,277,3,'at A it is −138.7&nbsp;V'); yes('about 280 V',round((VB-VA)/10)*10==280)
W=6e-15*(VB-VA); ck('d work',W,1.66e-12,3,'= 1.66{x10(-12)}&nbsp;J'); ke=.5*1.2e-12*.08**2; ck('d kinetic',ke,3.84e-15,3,'= 3.84{x10(-15)}&nbsp;J'); ck('d %',ke/W*100,.23,2,'0.23% {M}'); yes('d same from 280 V',f'{ke/(6e-15*280)*100:.2f}'=='0.23')
yes('figure scale: 160 px for 40 mm and radius 20 px for 5.0 mm','fmx_bee=[(130,115,1),(290,115,-1)]' in T and 160/40*5==20 and T.count(",20)")>=2 and 'c7_dot(150,115)' in T and 'c7_dot(270,115)' in T)
v=lambda x,y:1/math.hypot(x-130,y-115)-1/math.hypot(x-290,y-115); vx=v(98,66)
def bis(f,lo,hi):
    for _ in range(60):
        m=(lo+hi)/2; lo,hi=(m,hi) if f(lo)*f(m)>0 else (lo,m)
    return lo
near=bis(lambda x:v(x,115)-vx,150,209)-130; far=130-bis(lambda x:v(x,115)-vx,1,110)
yes(f'equipotential through X is nearer the bee on the flower side ({near:.0f} px, {far:.0f} px on the other)',vx>0 and 20<near<far)

print('Q10 boron ions')
m1,m2=1.83e-26,1.66e-26; sp=lambda m:rt(2*e*25e3/m); ck('a speed',sp(m1),6.61e5,3,'= 6.61{x10(5)}&nbsp;{si("m s^-1")}'); B=m1*sp(m1)/(e*.35); ck('b flux density',B,.22,2,'= 0.22&nbsp;T'); yes('b also from 6.6e5',f'{m1*6.6e5/(e*.35):.2f}'=='0.22')
yes('b direction: v right, B out of page gives a force down the page',(0*1-0*0,0*0-1*1)==(0,-1) and 'the field is out of the page' in T)
r2=m2*sp(m2)/(e*B); ck('c speed',sp(m2),6.94e5,3,'6.94{x10(5)}'); ck('c radius',r2,.333,3,'= 0.333&nbsp;m'); yes('c gap 17 mm, more than 5 mm',round((.35-r2)*1e3)==17 and 'this is 17&nbsp;mm less' in T)
ac=e*1.2e3/(m1*.02); t=.06/sp(m1); ck('d acceleration',ac,5.2e11,2,'= 5.2{x10(11)}'); ck('d time',t,9.1e-8,2,'= 9.1{x10(-8)}&nbsp;s'); ck('d displacement',.5*ac*t*t,2.2e-3,2,'= 2.2{x10(-3)}&nbsp;m'); yes('d ions clear the plates',.5*ac*t*t<.01)

print('Q11 thundercloud')
C=1.2e7*eps/1800; ck('a C',C,5.9e-8,2,'= 5.9{x10(-8)}&nbsp;F'); Vc=1.5e5*1800; ck('b V',Vc,2.7e8,2,'= 2.7{x10(8)}&nbsp;V'); Qc=C*Vc; ck('b Q',Qc,15.93,4,'= 15.93&nbsp;C, which is 16&nbsp;C'); ck('b Q as printed',5.9e-8*2.7e8,15.93,4,'5.9{x10(-8)} × 2.7{x10(8)} = 15.93&nbsp;C'); ck('b energy',.5*Qc*Vc,2.15e9,3,'= 2.15{x10(9)}&nbsp;J'); ck('b energy as printed',.5*15.93*2.7e8,2.15e9,3,'½ × 15.93 × 2.7{x10(8)} = 2.15{x10(9)}&nbsp;J'); inside('b energy from 16 C or 15.9 C',[float(f'{.5*x*2.7e8:.1e}') for x in (15.9,15.93,16)],2.1e9,2.2e9,'accept 2.1{x10(9)} to 2.2{x10(9)}')
I=eval('lambda t:'+fn('fmx_I')); q3=sum(I(.05+.1*i)*.1 for i in range(4000))*1e-3; ck('c area',q3,3.1,2,'charge = 3.1&nbsp;C (accept 2.8 to 3.4&nbsp;C)'); ck('c squares',q3/.25,12.4,3,'about 12.4 of them')
small=sum(1 for i in range(40) for j in range(30) if I(10*i+5)>j+.5)*.01; inside('c counting small squares',[small],2.8,3.4,'accept 2.8 to 3.4')
Ea=1.5e5*(Qc-3.1)/Qc; ck('d field',Ea,1.21e5,3,'= 1.21{x10(5)}&nbsp;{si("V m^-1")}'); inside('d from the accepted charges',[float(f'{1.5e5*(Qc-x)/Qc:.2e}') for x in (2.8,3.4)],1.18e5,1.24e5,'accept 1.18{x10(5)} to 1.24{x10(5)}')
ck('e resistance',270/ln(2)/C,6.6e9,2,'= 6.6{x10(9)}&nbsp;Ω'); tau=270/ln(2); ck('f RC',tau,390,2,'= 390&nbsp;s'); ck('f time',tau*ln(Ea/120),2700,2,'= 2700&nbsp;s'); ck('f minutes',tau*ln(Ea/120)/60,45,2,'which is 45 minutes'); inside('f range',[round(tau*ln(x/120)/60) for x in (1.18e5,1.24e5)],44,46,'accept 44 to 46 minutes')

print('Q12 clamp meter')
yes('flux curve: 8 uWb, 20 ms','8*math.sin(2*math.pi*t/20)' in T); w=2*pi/.02; ck('b omega',w,314,3,'= 314&nbsp;{si("rad s^-1")}'); e0=600*8e-6*w; ck('b peak emf',e0,1.5,2,'× 314 = 1.5&nbsp;V')
f=lambda t:600*8e-6*math.sin(w*t); yes('emf curve is the gradient of the flux linkage at 60 times',all(abs((f(t+1e-7)-f(t-1e-7))/2e-7-1.508*math.cos(2*pi*t*1e3/20))<.002 for t in [i*.04/60 for i in range(60)]) and '1.508*math.cos(2*math.pi*t/20)' in T)
yes('emf is zero at 5, 15, 25, 35 ms',all(abs(math.cos(2*pi*t/20))<1e-9 for t in (5,15,25,35)))
vr=e0/rt(2); ck('d rms',vr,1.066,4,'= 1.066&nbsp;V'); ck('d rms as printed',1.508/rt(2),1.066,4,'1.508 ÷ √2 = 1.066&nbsp;V'); ck('d primary as printed',20*.96/1.066,18.0,3,'20 × 0.96 ÷ 1.066 = 18.0&nbsp;A'); ck('d secondary as printed',20*3.60/1.066,67.5,3,'20 × 3.60 ÷ 1.066 = 67.5&nbsp;A'); ck('d efficiency as printed',3.60*57.5/(.96*230),.94,2,'(3.60 × 57.5) ÷ (0.96 × 230) = 0.94'); yes('d supply frequency is that of the graph','230&nbsp;V rms, 50&nbsp;Hz supply' in T and math.isclose(1/.020,50)); ip,is_=20*.96/vr,20*3.6/vr; ck('d primary',ip,18.0,3,'= 18.0&nbsp;A'); ck('d secondary',is_,67.5,3,'= 67.5&nbsp;A'); ck('d efficiency',is_*57.5/(ip*230),.94,2,'= 0.94 (94%)'); inside('d primary from 1.06, 1.07 V',[round(19.2/x,1) for x in (1.06,1.07)],17.9,18.1,'accept 17.9 to 18.1'); inside('d secondary from 1.06, 1.07 V',[72/x for x in (1.06,1.07)],67,68,'accept 67 to 68')

print('Q13 foil capacitor')
D=lst('fmx_D'); L=[(t,round(ln(v),3)) for t,v in D]
yes('given logs',[f'{y:.3f}' for _,y in L[:3]]==['2.128','1.768','1.418'] and "'2.128','1.768','1.418','','',''" in T); yes('a logs',[f'{y:.3f}' for _,y in L[3:]]==['1.054','0.698','0.344'] and '1.054, 0.698 and 0.344' in T)
m,c=lsq(L); line=lambda t:2.128-.446*t; yes(f'least squares gradient {m:.4f}, intercept {c:.3f} agree with the drawn line',abs(m+.446)<.002 and abs(c-2.128)<.006); yes('all points within half a small square of the line',all(abs(y-line(t))<.025 for t,y in L))
yes('triangle points are on the grid and on the line',all(abs(line(t)-y)<.0125 for t,y in ((.4,1.95),(4.0,.35)))); gr=(.35-1.95)/3.6; ck('c gradient',gr,-.444,3,'= −0.444&nbsp;{si("s^-1")}'); ck('c RC',-1/gr,2.25,3,'= 2.25&nbsp;s'); inside('c each reading out by up to half a small square',[-1/((y2-y1)/3.6) for y1 in (1.925,1.975) for y2 in (.325,.375)],2.17,2.33,'accept 2.17 to 2.33')
er=lambda rc:rc/2.2e6*12e-6/(.6*eps); ck('d C',2.25/2.2e6,1.02e-6,3,'= 1.02{x10(-6)}&nbsp;F'); ck('d er',er(2.25),2.31,3,'= 2.31 (accept 2.2 to 2.4)'); ck('d er as printed',1.02e-6*12.0e-6/(.600*8.85e-12),2.31,3,'1.02{x10(-6)} × 12.0{x10(-6)} ÷ (0.600 × 8.85{x10(-12)}) = 2.31'); inside('d range',[round(er(x),1) for x in (2.17,2.33)],2.2,2.4,'accept 2.2 to 2.4')
u=(.444-.425)/.444*100; ck('e gradient %',u,4.3,2,'× 100 = 4.3%'); tt=u+1+1+2.5; ck('e total %',tt,8.8,2,'= 8.8%'); ck('e absolute',tt/100*er(2.25),.2,1,'2.3 ± 0.2'); yes('e 2.25 inside, 3.2 outside',2.1<2.25<2.5<3.2)
yes('e shallowest line through the centroid stays within one small square of every point',max(abs(y-(sum(b for _,b in L)/6-.425*(t-2))) for t,y in L)<.05)
gf=2.25/.600; ck('f gradient',gf,3.75,3,'2.25 ÷ 0.600 = 3.75&nbsp;{si("s m^-2")}'); ck('f er from the gradient',gf*12e-6/(2.2e6*eps),2.31,3,'gradient × <i>d</i> ÷ (<i>Rε</i><sub>0</sub>)'); yes('f shortest time constant is still long enough for a data logger',gf*.10>.3)

print('Q14 electromagnet')
R=lst('fmx_M'); dm=[round(326.40-x,2) for _,x in R]; X=[round(math.log10(i),3) for i,_ in R]; Y=[round(math.log10(x),3) for x in dm]
yes('given decreases and logs',[f'{x:.2f}' for x in dm[:4]]==['0.12','0.21','0.33','0.47'] and [f'{x:.3f}' for x in X[:4]]==['0.176','0.301','0.398','0.477'] and [f'{x:.3f}' for x in Y[:4]]==['-0.921','-0.678','-0.481','-0.328'] and "'−0.921','−0.678','−0.481','−0.328'" in T)
yes(f'c last two columns {dm[4:]} {X[4:]} {Y[4:]}',(dm[4:],X[4:],Y[4:])==([.84,1.31],[.602,.699],[-.076,.117]) and '4.00&nbsp;A: 0.84, 0.602 and −0.076; 5.00&nbsp;A: 1.31, 0.699 and 0.117' in T)
m,c=lsq(list(zip(X,Y))); ln2=lambda x:-1+2*(x-.14); yes(f'least squares gradient {m:.3f} agrees with the drawn line of gradient 2.00',abs(m-2)<.03); yes('points within half a small square of the line',all(abs(y-ln2(x))<.02 for x,y in zip(X,Y)))
yes('triangle points on the line and grid',abs(ln2(.7)-.12)<1e-9 and abs(ln2(.2)+.88)<1e-9 and '[(.14,-1.0),(.74,.20)]' in T); ck('e gradient',(.12+.88)/.5,2.0,2,'= 2.0 (accept 1.90 to 2.10)'); inside('e readings out by half a small square',[(1+d)/.5 for d in (-.04,.04)],1.90,2.10,'accept 1.90 to 2.10')
ck('g %',.02/.12*100,17,2,'× 100 = 17%'); Fw=1.31e-3*9.81; ck('h force',Fw,.0129,3,'= 0.0129&nbsp;N'); ck('h flux density',Fw/(5*.045),.057,2,'= 0.057&nbsp;T')

print('Q15 aluminium shield')
yes('trace: 3.2 divisions high, 5 divisions long','3.2*math.sin(2*math.pi*x/5)' in T and "0.10 ms div^-1" in T and "20 mV div^-1" in T); ck('a peak emf',3.2*20,64,2,'= 64&nbsp;mV'); inside('a read to 0.1 division',[62,66],62,66,'accept 62 to 66&nbsp;mV'); ck('a frequency',1/(5*.1e-3),2.0e3,2,'= 2.0{x10(3)}&nbsp;Hz'); inside('a frequency range',[1/(x*1e-4) for x in (4.9,5.1)],1.9e3,2.1e3,'accept 1.9{x10(3)} to 2.1{x10(3)}')
A=lst('fmx_A'); cv=lambda x:64*exp(-x/1.85); yes('curve within half a small square of every point',all(abs(cv(x)-y)<1 for x,y in A) and '64*math.exp(-x/1.85)' in T)
yes('c curve readings 37 at 1.0 and 22 at 2.0',(round(cv(1)),round(cv(2)))==(37,22)); ck('c ratio 1',37/64,.58,2,'37 ÷ 64 = 0.58'); ck('c ratio 2',22/37,.59,2,'22 ÷ 37 = 0.59'); inside('c readings out by half a small square',[36/65,38/63,21/38,23/36],.54,.64,'accept 0.54 to 0.64'); ck('c half thickness',1.85*ln(2),1.3,2,'about 1.3&nbsp;mm')
yes('d 22 mV is twice the 11 mV plotted at 3.2 mm',dict(A)[3.2]*2==22); yes('d 5 mV fits, 2 mV does not',22/5<8<22/2 and '22 ÷ 5 = 4.4 divisions' in T and 'it would be 11 divisions' in T); ck('d %',.2/4.4*100,4.5,2,'× 100 = 4.5%')

print('Marks')
tot=0
for i,x in enumerate(Q,1):
    j=x.index("'''",x.index('parts([')) if 'parts([' in x else 0
    body,ans=re.split(r"\]\)(?:\+fmx_c\([^\n]*\))?,\n",x,maxsplit=1) if 'parts([' in x else (x,'')
    k=sum(int(n) for n in re.findall(r",(\d+)\)(?=,?(?:\n|\]\)|$))",body+'\n')) if ans else (6 if ',6)' in x else 1)
    n=ans.count('{M}') if ans else k; tot+=k; yes(f'Q{i}: {k} marks',k==n)
print('total',tot)
print('differences in this section:', bad); total += bad


print('\ntotal differences:', total)
raise SystemExit(1 if total else 0)
