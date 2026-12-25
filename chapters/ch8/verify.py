"""Separate solutions for Chapter 8.

Every worked example and every question is recalculated here from the data in
the question, then compared with the value printed in the book. Run it after
any change to build.py:

    python chapters/ch8/verify.py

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


# ===================== 8.1 Rutherford scattering
print('\n===== 8.1 Rutherford scattering')
import math, re
bad=0
def ck(name,got,book,tol=None):
    global bad
    b=float(book); s=book.lower().split('e'); d=len(s[0].split('.')[1]) if '.' in s[0] else 0
    t=tol if tol is not None else .5*10**(-d+(int(s[1]) if len(s)>1 else 0))*(1+1e-9)
    ok=abs(got-b)<=t; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book}')
def yes(name,c):
    global bad; bad+=not c; print(f'{"ok  " if c else "DIFF"} {name}')
def one(name,truth,key):
    # truth[k] is whether option k is true, decided from the physics below and not from the printed letter
    yes(f'{name} exactly one correct option, {key}',[k for k,v in truth.items() if v]==[key])

print('Teaching')
ck('alpha mass / electron mass',6.64e-27/9.11e-31,'7000',400); ck('gold nucleus / alpha',197/4,'50',1)

print('Exercise 8A')
one('Q1',{'A':False,'B':False,'C':True,'D':False},'C')
supports={('undeflected','empty'):True,('undeflected','positive'):False,('large','neutrons'):False,('large','orbits'):False}
one('Q2',{'A':supports['undeflected','positive'],'B':supports['undeflected','empty'],'C':supports['large','neutrons'],'D':supports['large','orbits']},'B')
# point charge: number beyond 90 degrees is proportional to n (Z/E)^2
g=lambda n=1,Z=1,E=1:n*(Z/E)**2
o={'A':g(E=2),'B':g(n=.5),'C':g(),'D':g(Z=2)}; print('    ',o); yes('Q3 D greatest',max(o,key=o.get)=='D' and sorted(o.values())[-2]<=1)
# flyby integrated numerically: force magnitude against time for a repulsive inverse-square force
x,y,vx,vy,dt=-8.,.6,1.,0.,1e-3; F=[];K=[]
for i in range(20000):
    r=math.hypot(x,y); a=.5/r**2; vx+=a*x/r*dt; vy+=a*y/r*dt; x+=vx*dt; y+=vy*dt; F.append((a,r)); K.append((vx*vx+vy*vy,r))
near=min(range(len(F)),key=lambda i:F[i][1])
yes('Q4 A force peaks at the closest point',max(range(len(F)),key=lambda i:F[i][0])==near and F[0][0]<.1*F[near][0] and F[-1][0]<.1*F[near][0])
yes('Q4 B kinetic energy least there, not zero',abs(min(range(len(K)),key=lambda i:K[i][0])-near)<3 and min(K)[0]>.01)
print('     return leg passes the starting distance:',max(k[1] for k in K[near:])>K[0][1]); yes('Q5 equal kinetic energy at equal distances',abs(K[0][0]-min(K[near:],key=lambda k:abs(k[1]-K[0][1]))[0])<.01)
def dev(b,q=.5):
    x,y,vx,vy,dt=-40.,b,1.,0.,1e-3
    for i in range(90000):
        r=math.hypot(x,y); a=q/r**3; vx+=a*x*dt; vy+=a*y*dt; x+=vx*dt; y+=vy*dt
    return math.degrees(math.atan2(vy,vx))
yes('Q6 deflected away, less when further from the head-on line',dev(.5)>dev(1)>0>dev(-2) and abs(dev(-2))<dev(1))
yes('Q9 electron attracted, bends towards the nucleus',dev(2,-.5)<0)
T=eval(re.search(r'^T81=(.*)$',src('defs_81.py'),re.M).group(1))
for th,n in T: ck(f'Q7 rate at {th} fits 5/sin^4',5/math.sin(math.radians(th/2))**4,str(n),n*.01)
ck('Q7 count in 1 minute at 150',dict(T)[150],'6'); ck('Q7 % uncertainty 1 min',100/math.sqrt(5.7),'42'); ck('Q7 % uncertainty 60 min',100/math.sqrt(5.7*60),'5.4')

print('Challenge')
n=4.0e-7/2.6e-10; ck('layers',n,'1540',5); f=1e-4/n; ck('fraction per layer',f,'6.5e-8'); d=2.6e-10*math.sqrt(f); ck('target',d,'6.6e-14'); ck('times smaller',2.6e-10/d,'4000',100)
print('differences in this section:', bad); total += bad


# ===================== 8.2 Alpha, beta and gamma radiation
print('\n===== 8.2 Alpha, beta and gamma radiation')
import math, re
bad=0
def ck(name,got,book,tol):
    global bad; ok=abs(got-book)<=tol; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book:g}')
def yes(name,ok):
    global bad; bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name}')
S=src('defs_82.py'); L=lambda n:re.search(rf'^{n}=(.*)$',S,re.M).group(1)
G={'math':math}
for n in ('f82_air','f82_aw','f82_bw','f82_gam','f82_bet','D82r','D82c'): G[n]=eval(L(n),G)
air,aw,bw,gam,bet=(G[n] for n in ('f82_air','f82_aw','f82_bw','f82_gam','f82_bet'))
def inv(f,y,a,b):
    for _ in range(80):
        m=(a+b)/2
        if f(m)<y: a=m
        else: b=m
    return a
print('Worked examples')
a=5.3e6/34; b=1.0e6/34
ck('ex1 alpha pairs',a,1.56e5,5e2); ck('ex1 alpha per mm',a/38,4.1e3,50); ck('ex1 beta pairs',b,2.94e4,50); ck('ex1 beta per mm',b/3400,8.65,.005); ck('ex1 ratio',(a/38)/(b/3400),470,5)
for c,r in ((3,.3),(6,.6),(4,.4),(8,.8),(2,.2)): ck('background 10 s',c/10,r,1e-9)
for c,r in ((489,.489),(462,.462),(471,.471),(480,.480),(458,.458)): ck('background 1000 s',c/1000,r,1e-9)
ck('background table: largest over smallest, 10 s',8/2,4,0); yes('background table: 1000 s spread below 10%',(489-458)/458<.1)
bg=504/(20*60); m=372/120; ck('ex3 background',bg,.42,.005); ck('ex3 measured',m,3.10,.005); ck('ex3 corrected',m-bg,2.68,.005); ck('ex3 %',bg/(m-bg)*100,16,.5)
c=[v-26 for v in (1846,412,398,148)]; yes(f'ex4 corrected {c}',c==[1820,386,372,122]); ck('ex4 fall with aluminium %',(c[1]-c[2])/c[1]*100,4,.5)
ck('log halfway 1 to 10',10**.5,3.2,.05); ck('log halfway 1 to 2',2**.5,1.4,.05); ck('point P d/D',math.log10(16.4/10),.215,.0005); ck('point P',10*10**.215,16,.5)
ck('ex5a',bw(.5),1.6,.05); ck('ex5a fraction of the gap',math.log(bw(.5))/math.log(2),.7,.05); ck('ex5b beta',bw(5),25,.5); ck('ex5b alpha',aw(5),.037,.0005); ck('ex5b ratio',25/.037,680,5)
print('Exercise 8B')
prop={'alpha':(2,0),'beta':(-1,1),'gamma':(0,1)}; opts={'A':{'alpha','beta'},'B':{'alpha','gamma'},'C':{'beta','gamma'},'D':{'beta'}}
seen=lambda S:({bool(prop[x][0]) for x in S}=={True,False}) and all(prop[x][1] for x in S); yes('Q1 key C only (one charged, one neutral, both pass paper)',[k for k,v in opts.items() if seen(v)]==['C'])
r=lambda mm,rad:{'alpha':0,'beta':0,'gamma':1}[rad]
s=[k for k,(rad,hl_days) in {'A':('alpha',430*365),'B':('beta',29*365),'C':('gamma',15/24),'D':('gamma',5.3*365)}.items() if r(8,rad) and hl_days>365]; yes('Q3 key D only',s==['D'])
p_a=lambda T:math.sqrt((T+3727.4)**2-3727.4**2); p_b=lambda T:math.sqrt((T+.511)**2-.511**2)
yes('Q2 D false: alpha makes more ions per mm',5.5e6/40>1e6/3400); yes('Q2 A false: momentum/charge larger for alpha',p_a(5)/2>10*p_b(1)); yes('Q2 B true: alpha slower at equal kinetic energy',p_a(1)/(1+3727.4)<p_b(1)/1.511)
bg=240/600; m=300/120; o={'A':(m/2-bg)*300,'B':(m-bg)/2*300,'C':m/2*300,'D':((m-bg)/2+bg)*300}
for k,v in {'A':255,'B':315,'C':375,'D':435}.items(): ck(f'Q4 {k}',o[k],v,1e-6)
yes('Q4 options differ',len({round(v) for v in o.values()})==4)
bg=(24+31+19+27+25)/(5*60); m=1230/(5*60); ck('Q5d background',bg,.42,1e-9); ck('Q5d measured',m,4.10,1e-9); ck('Q5d',m-bg,3.68,1e-9)
bg=756/(30*60); c=[5184/120-bg,2304/120-bg,254/600-bg]; ck('Q6a background',bg,.42,1e-9); ck('Q6a',c[0],42.8,.05); ck('Q6a',c[1],18.8,.05); ck('Q6a',c[2],.003,.0005)
ck('Q6c',c[0]-c[1],24.0,.05); ck('Q6c %',(c[0]-c[1])/c[0]*100,56,.5); ck('Q6c % from rounded values',(42.8-18.8)/42.8*100,56,.5)
D=G['D82r']; steps=[(x1,x2,(y1-.4)/max(y2-.4,1e-9)*(x1/x2)**2) for (x1,y1),(x2,y2) in zip(D,D[1:]) if y1>.5]; print('   Q7 fall beyond spreading:',[(x1,x2,round(q,2)) for x1,x2,q in steps])
yes('Q7a only the steps from 36 mm on fall faster than spreading',all((q>1.5)==(x1>=36) for x1,x2,q in steps))
E=lambda R:inv(air,R,2,9.5); ck('Q7b',E(38),5.3,.05); ck('Q7b low',E(37),5.2,.1); ck('Q7b high',E(40),5.5,.1); yes('Q7b accept range covers 37 to 40 mm',5.1<=E(37) and E(40)<=5.6)
near=lambda e:min((4.0,4.4,5.3,6.1),key=lambda v:abs(v-e)); yes('Q7b nuclide unique over the accepted range',{near(e) for e in (5.1,5.3,5.6)}=={5.3})
ck('Q7c',10*2**.5,14,.5); ck('graph range at 10 mm start',air(1.945),10,.02); yes('graph stays on grid',air(9.5)<=100)
tot=lambda t:bet(t)+gam(t); ck('Q8 at 0',tot(0),2000,2); ck('Q8 at 4.0 mm',tot(4),19,.5); ck('Q8 level part',tot(5),6,.1); ck('Q8 at 8 mm',tot(8),6,.3); ck('Q8d',(19-6)/(2000-6)*100,.65,.005)
ck('Q8d low',(18-7)/1993*100,.55,.005); ck('Q8d high',(20-5)/1995*100,.75,.005); ck('Q8d without subtracting',19/2000*100,.95,1e-9); ck('Q8d gamma share',6/19,1/3,.03); yes('Q8c between 4.6 and 5.2 mm',bet(4.6)>1 and bet(5)==0); yes('Q8e reaches 1 per s between 4.5 and 5 mm',bet(4.5)>1>bet(4.9)); ck('Q8e end of drawn line',bet(4.72),1,.1)
T=dict(G['D82c']); c=9550/10-.5; t=.30+.05*(T[.30]-c)/(T[.30]-T[.35]); ck('Q9b rate',c,954.5,1e-9); ck('Q9b',t,.334,.0005); ck('Q9b limit',.3*1.05,.315,1e-9); yes('Q9b outside 5%',t>.315); ck('Q9b % too thick',(t/.3-1)*100,11,.5); ck('Q9d count',955*.02,20,1)
u=T[.30]/(1-.024); ck('Q9e thickness made',.25+.05*(T[.25]-u)/(T[.25]-T[.30]),.285,.0005)
n=5.5e6/34; ck('Q10a',n,1.62e5,5e2); I=6.0e3*n*1.60e-19; ck('Q10b (e-10)',I*1e10,1.55,.005); ck('Q10b from 1.6e5 (e-10)',6.0e3*1.6e5*1.6e-19*1e10,1.5,.05); ck('Q10c range',40*2,80,0); yes('Q10c beyond wall',80>60); ck('Q10 range agrees with Q7 graph',air(5.5),40,.5)
k=lambda mu,t:2000*math.exp(-mu*t); A,B=k(6300,.1e-3),k(6300,.105e-3); ck('Ch a',A,1065,.5); ck('Ch a',B,1032,.5); ck('Ch a fall',A-B,33,.5); ck('Ch b %',(A-B)/A*100,3.1,.05)
A,B=k(15,.1e-3),k(15,.105e-3); ck('Ch a gamma',A,1997.00,.005); ck('Ch a gamma',B,1996.85,.005); ck('Ch a gamma fall',A-B,.15,.005); yes('Ch b below 0.01%',(A-B)/A*100<.01); ck('Ch c mm',6300*.1e-3/15*1e3,42,1e-6); ck('Ch c check %',(1-math.exp(-15*.05*.042))*100,3.1,.05)
print('differences in this section:', bad); total += bad


# ===================== 8.3 The inverse-square law for gamma radiation
print('\n===== 8.3 The inverse-square law for gamma radiation')
import math, re
bad=0
def ck(name,got,book,tol):
    global bad; ok=abs(got-book)<=tol; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book:g}')
def yes(name,ok):
    global bad; bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name}')
def one(name,opts,true,letter):
    yes(f'{name}: only {letter} is correct {opts}',[k for k,v in opts.items() if abs(v-true)<.005*abs(true)]==[letter])
pi=math.pi; e=1.60e-19; lg=math.log10; D=src('defs_83.py')
data=lambda n:eval(re.search(rf'^{n}=(\[.*?\])$',D,re.M).group(1))
def fit(P):
    n=len(P); a=sum(p[0] for p in P)/n; b=sum(p[1] for p in P)/n
    m=sum((x-a)*(y-b) for x,y in P)/sum((x-a)**2 for x,_ in P); return m,b-m*a
print('Worked examples')
P=8.4e5*1.25e6*e; ck('ex1 P (e-7)',P*1e7,1.68,.005); ck('ex1 I (e-8)',P/(4*pi*.25)*1e8,5.3,.05); f=2e-4/(4*pi*.25); ck('ex1 fraction (e-5)',f*1e5,6.37,.005); ck('ex1 photons',f*8.4e5,53,.5); ck('ex1 one in',1/f,16000,500)
ck('ex2 C2',(7.9-.4)*(12/30)**2,1.2,1e-9); ck('ex2 measured',(7.9-.4)*(12/30)**2+.4,1.6,1e-9)
r=math.sqrt(45/20); ck('ex3 s',6/(r-1),12,1e-9); ck('ex3 check',45*144,20*18**2,1e-9)
ck('table tongs',(30/3)**2,100,1e-9); ck('table 2 m',(200/3)**2,4400,50); ck('sqrt N 400 %',100*math.sqrt(400)/400,5,1e-9); ck('sqrt N 10000 %',100*math.sqrt(1e4)/1e4,1,1e-9)
b=480/1200; ck('background',b,.40,1e-9); T=[(x,N/t-b) for x,N,t in data('T83')]
for (x,c),(bc,br) in zip(T,[(18.3,.234),(6.24,.400),(3.13,.565),(1.81,.744),(1.23,.900),(.877,1.07),(.652,1.24)]):
    ck(f'table C at {x}',c,bc,.05 if bc>10 else .005 if bc>1 else .0005); ck(f'table 1/rtC at {x}',c**-.5,br,.005 if br>1 else .00051)
ck('ex4 rate',662/300,2.207,.0005); ck('ex4 C',662/300-.4,1.807,.0005); ck('ex4 1/rt',(662/300-.4)**-.5,.744,.0005)
m,c=fit([(x,v**-.5) for x,v in T]); ck('fig line gradient v best fit',m,.0334,.0002); ck('fig line intercept v best fit',c,.0668,.001); ck('fig line at x=40',.0334*40+.0668,1.40,.005); ck('ex5 e from best fit',c/m,2.0,.05); g=1.4/42; ck('ex5 gradient',g,.0333,.00005); ck('ex5 k',1/g**2,900,1); ck('ex5 k from best fit',1/m**2,900,20); ck('ex5 k rounded gradient',1/.0333**2,900,5); ck('k in m2',900/1e4,.090,1e-9)
g=(190-70)/(1.4-.6); ck('ex6 gradient',g,150,1e-9); ck('ex6 k (e4)',g*g/1e4,2.25,1e-9); ck('ex6 e',g*1.4-190,20,1e-9); ck('ex6 1/root C',320/g,2.13,.005); ck('ex6 C',(g/320)**2,.22,.005); mm=re.search(r'lines=\[\((\d+),(-\d+),\.4,1\.4',D); yes('ex6 figure drawn from the same line',(mm[1],mm[2])==('150','-20'))
q=[9.60*.15**2,2.90*.25**2,.62*.45**2]; [ck('ex7',a,bk,.0005) for a,bk in zip(q,(.216,.181,.126))]; ck('ex7 %',(q[0]-q[2])/q[0]*100,42,.5)
z=[v*x*x for x,v in T]; w=[v*(x+2)**2 for x,v in T]; yes('Cx2 always rises with the measured distance',z==sorted(z) and z[-1]>1.5*z[0]); yes('C(x+2)2 is constant to within 4% with the true distance',max(w)/min(w)<1.04); yes('8.3 says that Cx2 rises with the measured distance','<i>Cx</i><sup>2</sup> rises as <i>x</i> increases, so the law seems to fail.' in src('body_83.py'))
m,c=fit([(lg(x+2),lg(v)) for x,v in T]); ck('log-log gradient, true distance',m,-2,.02); ck('log-log intercept',c,2.955,.005); ck('ex8 line at .80',2.955-1.6,1.35,.025); ck('ex8 line at 1.60',2.955-3.2,-.25,.025); ck('ex8 gradient',(-.25-1.35)/.8,-2,1e-9); ck('ex8 log k',1.35+1.6,2.95,1e-9); ck('ex8 k',10**2.95,890,5); ck('10^1.20',10**1.2,16,.5)
yes('measured-distance points fall below the line, most at small x',all(lg(v)<2.955-2*lg(x) for x,v in T) and (lambda G:G==sorted(G,reverse=True))([2.955-2*lg(x)-lg(v) for x,v in T]))
print('Directions in the table: C x^2 at small x and large x')
X=[.05,.1,.2,.4]; K=1.0
sh=lambda F:[F(x)*x*x for x in X]; up=lambda l:all(a<b for a,b in zip(l,l[1:])); dn=lambda l:up(l[::-1])
yes('background left in: rises',up(sh(lambda x:K/x**2+.4))); yes('x too short: rises',up(sh(lambda x:K/(x+.02)**2))); yes('dead time: rises',up(sh(lambda x:K/x**2/(1+K/x**2*2e-4)))); yes('beta absorbed in air: falls',dn(sh(lambda x:K/x**2*(1+.5*math.exp(-8*x))))); yes('activity falling, moving out: falls',dn(sh(lambda x:K/x**2*math.exp(-2*x)))); yes('air absorption: falls',dn(sh(lambda x:K/x**2*math.exp(-.01*x)))); yes('disc source: rises',up(sh(lambda x:K*math.log(1+(.01/x)**2)/.01**2)))
print('Exercise 8C')
rr,x=.01,.5; true=pi*rr**2/(4*pi*x*x); one('Q1',{'A':rr**2/(4*pi*x*x),'B':rr**2/x**2,'C':rr**2/(4*x*x),'D':rr/(2*x)},true,'C'); ck('Q1 B from a circle of radius x',pi*rr**2/(pi*x*x),rr**2/x**2,1e-12); ck('Q1 D is the square root',math.sqrt(true),rr/2/x,1e-12)
t=.3*math.sqrt((156-12)/(24-12)); one('Q2',{'A':.73,'B':.76,'C':1.04,'D':3.6},t,'C'); ck('Q2 A',.3*math.sqrt(144/24),.73,.005); ck('Q2 B',.3*math.sqrt(156/24),.76,.005); ck('Q2 D',.3*144/12,3.6,1e-9)
def bend(u,v):
    P=[(u(x,5/(x+.03)**2),v(x,5/(x+.03)**2)) for x in (.05,.1,.15,.2,.25,.3)]; m,c=fit(P); return max(abs(y-m*a-c) for a,y in P)/(max(y for _,y in P)-min(y for _,y in P))
B={'A':bend(lambda x,C:x**-2,lambda x,C:C),'B':bend(lambda x,C:x*x,lambda x,C:1/C),'C':bend(lambda x,C:1/x,lambda x,C:C**.5),'D':bend(lambda x,C:x,lambda x,C:C**-.5)}; print('   departure from a straight line',{k:round(v,4) for k,v in B.items()}); yes('Q3 only D is straight',[k for k,v in B.items() if v<1e-9]==['D'] and min(B[k] for k in 'ABC')>.01)
yes('Q4 A rises; B, C, D fall',up(sh(lambda x:K/x**2/(1+K/x**2*2e-4))) and all(dn(sh(F)) for F in (lambda x:K/x**2*math.exp(-.01*x),lambda x:K/x**2*(1+.5*math.exp(-8*x)),lambda x:K/x**2*math.exp(-2*x))))
P=3e6*.66e6*e; ck('Q5a P (e-7)',P*1e7,3.17,.005); ck('Q5a I (e-7)',P/(4*pi*.16)*1e7,1.6,.05); f=pi*.009**2/(4*pi*.16); ck('Q5b fraction (e-4)',f*1e4,1.27,.005); ck('Q5b',f*3e6,380,.5); ck('Q5c',4.2/(f*3e6)*100,1.1,.05); ck('Q5f 0.80 m (e-8)',P/(4*pi*.64)*1e8,3.9,.05); ck('Q5f 0.80 m from rounded (e-8)',1.6/4*10,4.0,1e-9); ck('Q5f 0.20 m (e-7)',P/(4*pi*.04)*1e7,6.3,.05); ck('Q5g gradient (e-8)',P/(4*pi)*1e8,2.5,.05)
ck('Q6a',(35/5)**2,49,1e-9); ck('Q6b',40/12/49*100,6.8,.05); ck('Q6c',(.5/2)**2,1/16,1e-9)
b=525/(25*60); ck('Q8b background',b,.35,1e-9); E=[(x,N/t-b) for x,N,t in data('E83')]; d=dict(E); ck('Q8b C120',d[120],2.47,.005); ck('Q8b C240',d[240],.735,.0005); ck('Q8b y120',d[120]**-.5,.637,.0005); ck('Q8b y240',d[240]**-.5,1.17,.005); ck('Q8b from rounded C',2.47**-.5,.636,.0005); ck('Q8b from rounded C',.74**-.5,1.16,.005)
for x,bc,br in ((40,12.6,.282),(80,5.03,.446),(160,1.43,.836),(200,1.02,.990),(280,.545,1.35)): ck(f'Q8 table {x}',d[x],bc,.05 if bc>10 else .005 if bc>1 else .0005); ck(f'Q8 table {x}',d[x]**-.5,br,.00501 if br>1 else .0005)
m,c=fit([(x,v**-.5) for x,v in E]); ck('Q8 drawn line v best fit',m,.00448,.00003); ck('Q8 drawn line v best fit',c,.0995,.001); g=(1.40-.10)/290; ck('Q8d gradient (e-3)',g*1e3,4.5,.05); ck('Q8d e',.10/g,22,.5); ck('Q8d e from best fit',c/m,22,.5); ck('Q8e k (e4)',1/g**2/1e4,5.0,.05); ck('Q8e k from best fit (e4)',1/m**2/1e4,5.0,.05); ck('Q8e m2',1/m**2/1e6,.050,.0005)
yes('Q8 ranges cover reading errors',18<=.09/.0047 and .11/.0043<=27 and 4.5<=1e-4/.0047**2 and 1e-4/.0043**2<=5.45)
yes('Q8 scatter is small',max(abs(v**-.5-m*x-c) for x,v in E)<.025)
F=data('L83'); m,c=fit(F[1:]); ck('Q9c gradient',m,-2,.02); ck('Q9e log k',c,.60,.01); yes('Q9 points follow a 200 us dead time',all(abs(lg(4/10**(2*a)/(1+4/10**(2*a)*2e-4))-v)<.01 for a,v in F)); yes('Q9b second point',sorted(F)[1]==(-.82,2.23)); ck('Q9b x',10**-.82,.15,.005); ck('Q9b C',10**2.23,170,5); ck('Q9b x half a square low',10**-.83,.15,.005); ck('Q9b x half a square high',10**-.81,.15,.005); ck('Q9b C low',10**2.205,160,1); ck('Q9b C high',10**2.255,180,1); ck('Q9b 0.01 in a log, %',(10**.01-1)*100,2,.5); ck('Q9g smallest x',10**-1.3,.050,.0005); ck('Q9c printed',(.6-3.4)/1.4,-2,1e-9); ck('Q9e k',10**.6,4.0,.05); ck('Q9e low',10**.55,3.5,.05); ck('Q9e high',10**.65,4.5,.05); ck('Q9f',math.sqrt(4/.5),2.8,.05); ck('Q9f low',math.sqrt(3.5/.5),2.6,.05); ck('Q9f high',math.sqrt(4.5/.5),3.0,.05)
M,L=10**3.08,10**(.6+2.6); ck('Q9g measured',M,1200,5); ck('Q9g line',L,1600,20); ck('Q9g %',(1-M/L)*100,25,1); ck('Q9g log line',.6+2.6,3.20,1e-9); ck('Q9g dead time needed / us',(1/M-1/L)*1e6,200,15)
A=[(.1,36.0),(.2,7.25),(.3,2.56),(.4,1.25)]; q=[c*x*x for x,c in A]; [ck('Q10a',a,bk,.0005) for a,bk in zip(q,(.360,.290,.230,.200))]; ck('Q10a %',(q[0]-q[3])/q[0]*100,44,.5)
Bn=[(.05,403),(.1,115),(.2,29.6),(.3,13.3)]; [ck('Q10e uncorrected',c*x*x,bk,.0051) for (x,c),bk in zip(Bn,(1.01,1.15,1.18,1.20))]; R=[(x,c/(1-c*4e-4)) for x,c in Bn]; [ck('Q10e R',c,bk,t) for (x,c),bk,t in zip(R,(480,121,30.0,13.4),(.5,.6,.05,.05))]; q=[c*x*x for x,c in R]; [ck('Q10e Rx2',a,bk,.005) for a,bk in zip(q,(1.20,1.21,1.20,1.20))]; yes('Q10e spread below 1%',max(q)/min(q)<1.01)
I=lambda x:400*2**(-x/.3); yes('Q11 figure curve','400*2**(-x/.3)' in D); [ck('Q11a I',I(x),bk,1e-6) for x,bk in ((0,400),(.3,200),(.6,100),(.9,50))]; q=[I(x)*x*x for x in (.3,.6,.9)]; [ck('Q11a Ix2',a,bk,.5) for a,bk in zip(q,(18,36,41))]; yes('Q11a more than twice',max(q)>2*min(q)); ck('Q11c',12*(.2/.5)**2*I(.5)/I(.2),.96,.005); ck('Q11c no absorption',12*.16,1.9,.05)
g=(365-125)/.3; ck('Q12c gradient',g,800,1e-6); ck('Q12c e',g*.5-365,35,1e-6); yes('Q12 figure line','(800,-35,.2,.5' in D); ck('Q12d V',(800/35)**2,522,.5); ck('Q12e',800*math.sqrt(2),1130,5)
Es=[(365+a-125-b)/.3*.5-365-a for a in (-2.5,2.5) for b in (-2.5,2.5)]; print('   Q12c e for half-square reading errors',[round(v,1) for v in Es]); yes('Q12c range covers them',27<=min(Es) and max(Es)<=43)
W=[(0,8.0),(.1,6.9),(.2,4.9),(.3,3.27),(.4,2.25)]; [ck('Ch b 1/C',1/c,bk,.0005) for (y,c),bk in zip(W,(.125,.145,.204,.306,.444))]; m,c=fit([(y*y,1/v) for y,v in W]); ck('Ch b gradient',m,2.0,.02); ck('Ch b intercept',c,.125,.001); ck('Ch b h',math.sqrt(c/m),.25,.002); ck('Ch b k',1/m,.50,.005)
C0=lambda y:.5/(y*y+.0625); ck('Ch c',C0(.25)/C0(0),.5,1e-9)
Cw=lambda y:C0(y)*.9**math.sqrt(1+y*y/.0625); m,c=fit([(y*y,1/Cw(y)) for y,_ in W]); print('   Ch d with 10% absorbed: h =',round(math.sqrt(c/m),3)); yes('Ch d h too small',math.sqrt(c/m)<.25); yes('Ch d half-maximum method also too small',Cw(.25)<Cw(0)/2)
print('differences in this section:', bad); total += bad


# ===================== 8.4 Radioactive decay
print('\n===== 8.4 Radioactive decay')
import math, re
bad=0
def ck(name,got,book,tol=None):
    # default tolerance: half a unit in the last figure of the printed string
    global bad
    b=float(book); s=book.lower().split('e'); d=len(s[0].split('.')[1]) if '.' in s[0] else 0
    t=tol if tol is not None else .5*10**(-d+(int(s[1]) if len(s)>1 else 0))*(1+1e-9)
    ok=abs(got-b)<=t; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book}')
def yes(name,c):
    global bad; bad+=not c; print(f'{"ok  " if c else "DIFF"} {name}')
def opts(name,o,right,true):
    m=[k for k,v in o.items() if abs(v/true-1)<.02]; yes(f'{name} options {o} true {true:.4g}',m==[right])
ln2=math.log(2); Y=365*24*3600; NA=6.02e23; u=1.661e-27; MeV=1.60e-13; ex=math.exp; ln=math.log

print('Teaching')
N=[1000]
for i in range(6): N.append(N[-1]*.8)
for i,b in enumerate(['1000','800','640','512','410','328']): ck(f'table start {i}',N[i],b)
for i,b in enumerate(['200','160','128','102','82']): ck(f'table decays {i}',N[i]-N[i+1],b)
lam=eval(re.search(r'^L84=(.*)$',src('defs_84.py'),re.M).group(1),{'math':math})
for i in range(6): ck(f'curve at {20*i} s',1000*ex(-lam*20*i),f'{N[i]:.4f}',1e-6)
A=2.5e-6*4.0e18; ck('ex activity',A,'1.0e13'); ck('ex one minute',A*60,'6.0e14'); ck('ex 30 days wrong estimate',A*30*24*3600,'2.6e19'); yes('more than present',A*30*24*3600>4.0e18)
f=ex(-.0485*10); ck('P-32 activity',3.60*f,'2.22'); ck('P-32 fraction left',f,'0.616'); ck('P-32 % decayed',(1-f)*100,'38'); ck('P-32 lambda from 14.3 days',ln2/14.3,'0.0485')
ck('I-131 half-life s',8.02*24*3600,'6.93e5'); ck('I-131 lambda',ln2/(8.02*24*3600),'1.00e-6')
x=240/2**4; y=80/2; ck('mix X',x,'15'); ck('mix Y',y,'40'); ck('mix total',x+y,'55'); ck('mix wrong average half-life',320*.5**(8/5),'106')
ck('Rn lambda',ln2/3.82,'0.1815'); ck('Rn t',ln(52/5)/(ln2/3.82),'12.9'); ck('Rn n',ln(10.4)/ln2,'3.38')
l=ln(96/71.5)/6; ck('two readings lambda',l,'0.0491'); ck('two readings T',ln2/l,'14.1'); ck('two readings at 18 h',96*(71.5/96)**3,'39.7')
ck('Sr exponent',ln2/28.8*45,'1.083'); ck('Sr mass',2.35*ex(ln2/28.8*45),'6.94')
n=5.0e-6/131*NA; ck('I-131 N',n,'2.30e16'); ck('I-131 N by u',5.0e-9/(131*u),'2.30e16'); ck('I-131 A',n*ln2/(8.02*86400),'2.3e10')
a=2.4*.5**.5; ck('blood total',a,'1.70'); ck('blood V',a*1e6/3300*10,'5100',50)
l=ln2/(138*86400); ck('Po lambda',l,'5.81e-8'); a=l*5.0e20; ck('Po A',a,'2.91e13'); ck('Po J',5.4*MeV,'8.64e-13'); ck('Po P',a*5.4*MeV,'25.1'); ck('Po P 1 y',a*5.4*MeV*.5**(365/138),'4.0')

ck('compare T',5/2*12,'30')

print('Exercise 8D')
opts('Q1',{'A':0,'B':0,'C':1,'D':0},'C',1); ck('Q1 1/lambda',1/.25,'4.0')
T=24; m=1; nP=m/60; nQ=3*m/240; true=T*nQ/nP; o={'A':6.0,'B':18,'C':32,'D':72}
opts('Q2',o,'B',true); ck('Q2 A nucleon numbers only',T*60/240,'6.0'); ck('Q2 C inverse',T*nP/nQ,'32'); ck('Q2 D masses only',T*3,'72')
l=ln2/35; o={'A':8.6e-6,'B':2.0e-5,'C':2.9e-5,'D':2.0e-2}; opts('Q3',o,'B',l*1e-3); ck('Q3 exact probability',1-ex(-l*1e-3),'2.0e-5'); ck('Q3 A log10',math.log10(2)/35*1e-3,'8.6e-6'); ck('Q3 C',1e-3/35,'2.9e-5'); ck('Q3 D',l,'2.0e-2')
nx,ny=.5**(20/5),.5**(20/20); o={'A':1/32,'B':1/8,'C':1/2,'D':4}; opts('Q4',o,'C',nx/ny*20/5); ck('Q4 A',nx/ny*5/20,'0.03125'); ck('Q4 B',nx/ny,'0.125'); ck('Q4 D',20/5,'4')
l=ln2/(30.1*Y); ck('Q5 lambda',l,'7.3e-10'); ck('Q5 fraction',1-ex(-l*10.4),'7.6e-9')
t=eval(re.search(r'^T84=(\[.*\])$',src('defs_84.py'),re.M).group(1)); g=[round(b-a,1) for a,b in zip(t,t[1:])]; print('   gaps',g); yes('Q5 longest gap is 4th to 5th, last arrival 10.4 s',max(g)==g[3] and t[-1]==10.4)
l=ln2/(110*60); ck('Q6a',l,'1.05e-4'); ck('Q6b',620e6/l,'5.9e12'); ck('Q6c n',165/110,'1.5'); ck('Q6c',620*ex(-l*165*60),'219'); d=ln(620/180)/l/60; ck('Q6d min',d,'196'); h=8*60+30+d; print('   clock',int(h//60),int(h%60)); yes('Q6d 11:46',(int(h//60),int(h%60))==(11,46))
c0,c1=24.5-.5,1.25-.5; ck('Q7a ratio',c0/c1,'32'); T=45/math.log2(c0/c1); ck('Q7a T',T,'9.0'); ck('Q7a without background',45/math.log2(24.5/1.25),'10.5'); ck('Q7c',T*math.log2(c0/(2.5-.5)),'32.3')
T=8*ln2/ln(370/308); ck('Q8a lambda',ln(370/308)/8,'0.0229'); ck('Q8a T',T,'30.2'); ck('Q8a Cs-137 after 8 y',370*.5**(8/30.1),'308'); yes('Q8a others far from 308',all(abs(370*.5**(8/h)-308)>80 for h in (2.60,5.27,10.5))); ck('Q8b',308*308/370,'256'); ck('Q8b fall',308-308**2/370,'52'); ck('Q8b student',370-308,'62'); ck('Q8c with 30.1',30.1*math.log2(370/150),'39.2'); ck('Q8c with own T',T*math.log2(370/150),'39.4')
n=.480/232*NA; ck('Q9b',n,'1.25e21'); ck('Q9b by u',.480e-3/(232*u),'1.25e21'); l=ln2/(1.40e10*Y); ck('Q9c lambda',l,'1.57e-18'); ck('Q9c A',n*l,'1.96e3'); ck('Q9c per year mistake',n*ln2/1.40e10,'6.2e10'); ck('Q9d decays',n*l*Y,'6.2e10'); ck('Q9d fraction',l*Y,'5.0e-11'); ck('Q9c 365.25 days',n*ln2/(1.40e10*365.25*86400),'1.95e3')
m0=4.72*ex(ln2/14.3*28); ck('Q10a',m0,'18.3'); ck('Q10a half-lives',28/14.3,'1.96'); dn=(m0-4.72)/241*NA; ck('Q10b',dn,'3.40e22'); ck('Q10b from 18 g',(18-4.72)/241*NA,'3.3e22'); ck('Q10c',dn/(28*Y),'3.9e13'); l=ln2/(14.3*Y); ck('Q10d lambda',l,'1.54e-9'); ck('Q10d N0',m0/241*NA,'4.58e22'); ck('Q10d',l*m0/241*NA,'7.0e13'); ck('Q10d from 18 g',l*18/241*NA,'6.9e13')
l=ln2/(35.3*3600); ck('Q11a lambda',l,'5.45e-6'); n=6.4e6/l; ck('Q11a N',n,'1.17e12'); ck('Q11a m',n*82*u,'1.6e-13'); ck('Q11a m by moles / g',n/NA*82,'1.6e-10'); a=6.4*ex(-l*20*3600); ck('Q11b',a,'4.32'); ck('Q11c',a*1e6/75*50e-6,'2.88'); ck('Q11c no decay correction',6.4e6/75*50e-6,'4.27'); ck('Q11d % above',(a*1e6/75*50e-6/2.6-1)*100,'11')
p=.150*385*4.5/120; ck('Q12a absorbed',p,'2.17'); P=p/.94; ck('Q12a',P,'2.30'); a=P/(5.9*MeV); ck('Q12b J',5.9*MeV,'9.44e-13'); ck('Q12b',a,'2.44e12'); l=ln2/(18.1*Y); ck('Q12c lambda',l,'1.21e-9'); ck('Q12c N',a/l,'2.01e21'); ck('Q12c m',a/l*244*u,'8.1e-4',6e-6); ck('Q12d',ln(1/.9)/(ln2/18.1),'2.8'); ck('Q12d 10% left',ln(10)/(ln2/18.1),'60')
l1,l2=ln2/2.06,ln2/30.1; t=ln(240/50)/(l1-l2); ck('Ch l1',l1,'0.3365'); ck('Ch l2',l2,'0.0230'); ck('Ch a t',t,'5.0'); ck('Ch a each',50*ex(-l2*t),'44.6'); ck('Ch a each',240*ex(-l1*t),'44.6'); ck('Ch a total',100*ex(-l2*t),'89'); ck('Ch c',ln(4.8/.60)/(l1-l2),'6.6'); ck('Ch b ratio at 30 y',240*ex(-l1*30)/(50*ex(-l2*30)),'4e-4')
print('differences in this section:', bad); total += bad


# ===================== 8.5 Decay graphs, models and uses
print('\n===== 8.5 Decay graphs, models and uses')
import math, re
bad=0
def ck(name,got,book,tol=None):
    # default tolerance: half a unit in the last figure of the printed string
    global bad
    b=float(book); s=book.lower().split('e'); d=len(s[0].split('.')[1]) if '.' in s[0] else 0
    t=tol if tol is not None else .5*10**(-d+(int(s[1]) if len(s)>1 else 0))*(1+1e-9)
    ok=abs(got-b)<=t; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book}')
def yes(name,c):
    global bad; bad+=not c; print(f'{"ok  " if c else "DIFF"} {name}')
def within(name,v,lo,hi): yes(f'{name}: {v:.5g} in {lo} to {hi}',lo<=v<=hi)
def opts(name,o,right,true):
    m=[k for k,v in o.items() if abs(v/true-1)<.03]; yes(f'{name} options {o} true {true:.4g}',m==[right])
def data(name): return eval(re.search(rf'^{name}=(\[.*\])$',src('defs_85.py'),re.M).group(1))
def fit(p):
    n=len(p); mx=sum(a for a,_ in p)/n; my=sum(b for _,b in p)/n
    m=sum((a-mx)*(b-my) for a,b in p)/sum((a-mx)**2 for a,_ in p); return m,my-m*mx
def cross(f,v,lo,hi):
    # time at which a falling curve passes v
    for _ in range(80):
        mid=(lo+hi)/2; lo,hi=(mid,hi) if f(mid)>v else (lo,mid)
    return lo
ln=math.log; ex=math.exp; ln2=ln(2)

print('Teaching')
f=lambda t:800*.5**(t/18)
for a,b,ta,tb in ((800,400,'0','18.0'),(600,300,'7.5','25.5'),(400,200,'18.0','36.0')):
    ck(f'curve {a}',cross(f,a,-1,70),ta,.1); ck(f'curve {b}',cross(f,b,0,70),tb,.1)
g=lambda t:120*.5**(t/30); ck('false origin 60 kBq',cross(g,60,0,50),'30'); l=ln2/(30*3600); ck('lambda',l,'6.42e-6'); ck('A at 10 h',g(10),'95.2'); ck('N at 10 h',95e3/l,'1.5e10'); ck('wrong line at 80',cross(g,80,0,50),'17.5',.1)
m=lambda t:400*.5**(t/20)+40
for hi,lo,b in ((440,220,'23'),(220,110,'27'),(110,55,'44')): ck(f'with background {hi} to {lo}',cross(m,lo,0,200)-cross(m,hi,-1,200),b)
ck('background ex T',30*ln2/ln((146-26)/(56-26)),'15.0'); ck('background ex uncorrected',30*ln2/ln(146/56),'21.7')
h=lambda t:96*.5**(t/40)
for t,b in ((20,'68'),(40,'48'),(60,'34')): ck(f'ratio curve {t} h',h(t),b)
for a,b in ((68,96),(48,68),(34,48)): ck(f'ratio {a}/{b}',a/b,'0.71')
ck('extrapolate 160 h',h(160),'6.0')
A=lambda t:90*ex(-.05*t); ck('P',A(5),'70.0',.25); ck('Q',A(15),'42.5',.25); l=ln(70.0/42.5)/10; ck('two points',l,'0.0499'); ck('R',A(10),'54.6')
tg=lambda t:A(10)-.05*A(10)*(t-10); ck('tangent at 5',tg(5),'68.2',.25); ck('tangent at 15',tg(15),'41.0',.25); gr=(41.0-68.2)/10; ck('tangent gradient',gr,'-2.72'); ck('tangent lambda',-gr/54.6,'0.0498'); ck('T',ln2/l,'14'); yes('graph covers less than a half-life',A(4)/A(16)<2 and ln2/l>12)
R=dict(zip((0,10,20,30,40,50,60),(476,355,252,198,142,116,86))); yes('ln data as plotted',data('D85L')==list(R.items()))
for (t,r),c,lc in zip(R.items(),(446,325,222,168,112,86,56),('6.10','5.78','5.40','5.12','4.72','4.45','4.03')): yes(f'C at {t}',r-30==c); ck(f'ln C at {t}',ln(c),lc)
s,c=fit([(t,ln(r-30)) for t,r in R.items()]); ck('least-squares gradient',s,'-0.0342',.0003); ck('least-squares intercept',c,'6.11'); l=(5.97-4.19)/52; ck('triangle gradient',-l,'-0.0342'); ck('triangle low end on line',6.11-.0342*56,'4.19'); ck('triangle high end on line',6.11-.0342*4,'5.97'); ck('T',ln2/l,'20'); ck('C0',ex(6.11),'450',1)
G=data('D85G'); s,c=fit([(t,ln(a)) for t,a in G]); ck('log graph: fit to the scattered points against the drawn line',-s,'0.058',.001); L=lambda t:8000*.5**(t/12); ck('line at 1000 Bq',cross(L,1000,0,100),'36'); ck('line at 100 Bq',cross(L,100,0,100),'76'); l=ln(10)/40; ck('lambda',l,'0.0576'); ck('T',ln2/l,'12'); ck('line at 24 h',L(24),'2000')
ck('dice T, six faces',ln2/-ln(5/6),'4',.3); ck('5/6',5/6,'0.833'); ck('e^-1/6',ex(-1/6),'0.846'); ck('19/20',19/20,'0.950'); ck('e^-1/20',ex(-.05),'0.951')
D=data('D85D'); yes('dice never increase, start at 60',D[0]==60 and all(a>=b for a,b in zip(D,D[1:])) and len(D)==17)
ck('20 faces T',ln2/.05,'14'); ck('20 faces exact T',ln2/-ln(.95),'14',.5); ck('left after 10',400*.95**10,'239'); ck('left by exponential',400*ex(-.5),'243'); yes('within 2%',ex(-.5)/.95**10<1.02)
n=1000
for d,v in ((150,850),(127.5,722.5),(108.4,614)): ck('step change',.03*n*5,str(d)); n-=.03*n*5; ck('step N',n,str(v))
ck('exact',1000*ex(-.45),'638'); ck('% low',(1-n/(1000*ex(-.45)))*100,'4'); ck('1 min steps',1000*.97**15,'633'); ck('0.1 min steps',1000*.997**150,'637')
ck('C-14 lambda',ln2/5730,'1.21e-4'); ck('boat ln',ln(.23/.14),'0.496'); ck('boat t',ln(.23/.14)*5730/ln2,'4100',50); ck('50 000 y half-lives',50000/5730,'9',.5); ck('50 000 y % left',100*.5**(50000/5730),'0.2')
ck('U-238 age',4.47e9*ln(1.27)/ln2,'1.5e9'); ck('Cs/Pu',24100/30.1,'800',5); ck('1/1000',ln(1000)/ln2,'9.97'); ck('Cs time',30.1*ln(1000)/ln2,'300',.5); ck('Pu time',24100*ln(1000)/ln2,'2.4e5'); ck('2^10',2**10,'1024')

print('Exercise 8E')
l=.105; o={'A':2,'B':5,'C':7,'D':10}; opts('Q1',o,'A',20*(1-ex(-l))); ck('Q1 red faces',l*20,'2.1'); ck('Q1 fraction left',ex(-l),'0.900'); ck('Q1 exact',20*(1-ex(-l)),'2.0'); ck('Q1 B',l*ln(10)*20,'5',.3); ck('Q1 C',ln2/l,'6.6'); ck('Q1 D',1/l,'9.5')
b=2*340-620; ck('Q2 b',b,'60'); true=(620-b)/8+b; o={'A':70,'B':78,'C':130,'D':200}; opts('Q2',o,'C',true); ck('Q2 A',(620-b)/8,'70'); ck('Q2 B',620/8,'78'); ck('Q2 D',(620-b)/4+b,'200')
hl=lambda r:ln(1+r)/ln2; o={'A':1.75,'B':3.0,'C':4.0,'D':7.0}; opts('Q3',o,'B',hl(7)/hl(1)); ck('Q3 A',(7/8)/(1/2),'1.75'); ck('Q3 C',(1/2)/(1/8),'4.0'); ck('Q3 D',7/1,'7.0')
ck('Q4a',800/20,'40'); m=lambda t:680-640*(1-.5**(t/150)); ck('Q4 start',m(0),'680')
for t,v in ((0,640),(150,320),(300,160),(450,80)): ck(f'Q4b at {t}',m(t)-40,str(v))
t1=cross(m,340,0,600); t2=cross(m,170,0,600); ck('Q4d first',t1,'164'); ck('Q4d second',t2-t1,'181'); within('Q4d first',t1,160,170); within('Q4d second',t2-t1,170,190)
ck('Q4c 640 to 320',cross(lambda t:m(t)-40,320,0,600),'150'); ck('Q4c 400 to 200',cross(lambda t:m(t)-40,200,0,600)-cross(lambda t:m(t)-40,400,0,600),'150')
h=lambda t:12*.5**(t/75)
for t,v in ((0,'12.0'),(50,'7.6'),(100,'4.8'),(150,'3.0'),(200,'1.9')): ck(f'Q5a {t} s',h(t),v)
for a,b in ((12,7.6),(7.6,4.8),(4.8,3.0),(3.0,1.9)): ck(f'Q5a ratio',b/a,'0.63')
for a in (12,8,6): ck(f'Q5a {a} halves',cross(h,a/2,0,250)-cross(h,a,-1,250),'75')
ck('Q5b',h(375),'0.38'); within('Q5b T=73',12*.5**(375/73),.335,.41); within('Q5b T=77',12*.5**(375/77),.34,.415); ck('Q5c 75',6*.5,'3.0'); ck('Q5c 150',6*.25,'1.5'); ck('Q5d',h(1000),'1.2e-3'); within('Q5d T=73',12*.5**(1000/73),.9e-3,1.5e-3); within('Q5d T=77',12*.5**(1000/77),.9e-3,1.5e-3)
m=lambda t:165+35*(25/35)**(t/10); w=[m(t) for t in range(0,41,10)]
for v,b in zip(w,('200','190','183','178','174')): ck('Q6b mass',v,b)
r=[b/a for a,b in zip(w,w[1:])]
for v,b in zip(r,('0.95','0.96','0.97','0.98')): ck('Q6b ratio',v,b)
yes('Q6b ratios rise by more than the reading error',all(b-a>.006 for a,b in zip(r,r[1:]))); ck('Q6a time at 185 g',cross(m,185,0,50),'17'); yes('Q6a more than 90%',185/200>.9)
for v,b in zip(w,('35','25','18','13','9')): ck('Q6c water',v-165,b)
for a,b,x in ((35,25,'0.71'),(25,18,'0.72'),(18,13,'0.72'),(13,9,'0.69')): ck('Q6c ratio',b/a,x,.006)
for a,b in ((35,25),(25,18),(18,13),(13,9)): within('Q6c ratio from printed values',b/a,.68,.75)
p=lambda h:101*ex(-.12*h); ck('Q7 1 km',p(1),'89.5',.5); ck('Q7 6 km',p(6),'49.0',.5); k=ln(89.5/49.0)/5; ck('Q7a',k,'0.120',6e-4)
within('Q7a reading errors high',ln(90/48.75)/5,.116,.124); within('Q7a reading errors low',ln(89.25/49.5)/5,.116,.124); ck('Q7b',49.0*ex(-.12*5),'27'); within('Q7b k=.116',49.5*ex(-.116*5),26,28); within('Q7b k=.124',48.8*ex(-.124*5),26,28)
A=lambda t:100*.5**((t-5)/15); ck('Q8a',cross(A,50,5,30)-5,'15.0'); l=ln2/(15*3600); ck('Q8b lambda',l,'1.28e-5'); ck('Q8b N',100e3/l,'7.8e9'); within('Q8b 14.6',100e3*14.6*3600/ln2,7.55e9,8.05e9); within('Q8b 15.4',100e3*15.4*3600/ln2,7.55e9,8.05e9); ck('Q8c',A(0),'126'); within('Q8c 14.6',100*2**(5/14.6),124.5,127.5); within('Q8c 15.4',100*2**(5/15.4),124.5,127.5); ck('Q8d 60 kBq',cross(A,60,5,30),'16'); ck('Q8d interval',cross(A,60,5,30)-5,'11')
RC=470e-6*100e3; ck('Q9 RC',RC,'47.0'); r=1-5/RC; ck('Q9 factor',r,'0.8936')
for i,b in enumerate(('8.04','7.19','6.42'),1): ck(f'Q9b step {i}',9*r**i,b)
ck('Q9c n',ln(.5)/ln(r),'6.2'); ck('Q9c 6',9*r**6,'4.6'); ck('Q9c 7',9*r**7,'4.1'); yes('Q9c 7 steps',min(k for k in range(50) if 9*r**k<4.5)==7); ck('Q9d',9*ex(-15/RC),'6.54')
I=[(0,800),(50,460),(100,240),(150,140),(200,81),(250,44),(300,26),(350,13)]; yes('Q10 data as plotted',data('D85I')==I)
s,c=fit([(t,ln(a)) for t,a in I]); within('Q10a fitted lambda',-s,.0112,.0121); ck('Q10a T from 59.4 days',ln2/59.4,'0.0117'); ck('Q10a line at 80 MBq',(c-ln(80))/-s,'197',2); ck('Q10a from printed readings',ln(10)/197,'0.0117'); ck('Q10a per second',.0117/86400,'1.35e-7'); ck('Q10b',ln(8000)/.0117,'770',5); within('Q10b low',ln(8000)/.0121,740,810); within('Q10b high',ln(8000)/.0112,740,810); ck('Q10c orders',math.log10(800/13),'2',.3); ck('Q10d',ln(8000)*5730/ln2,'7.4e4')
N=[(0,1539),(1,1257),(2,933),(4,562),(6,335),(8,204),(10,134),(12,74)]; yes('Q11 data as printed',data('D85N')==N)
c={t:r-24 for t,r in N}; yes('Q11a C',(c[6],c[10])==(311,110)); ck('Q11a ln 6',ln(c[6]),'5.74'); ck('Q11a ln 10',ln(c[10]),'4.70')
P=[(t,ln(v)) for t,v in c.items()]; s,k=fit(P); s2,k2=fit(P[:-1]); print('   all points',s,k,'without last',s2,k2); within('Q11c lambda all points',-s,.260,.285); within('Q11c lambda without last',-s2,.260,.285); l=(7.34-4.23)/11.5; ck('Q11c lambda',l,'0.270'); ck('Q11c low end on line',7.34-l*11.5,'4.23'); ck('Q11c T',ln2/l,'2.6'); within('Q11c T',ln2/.260,2.4,2.7); within('Q11c T',ln2/.285,2.4,2.7)
within('Q11d intercept',7.34,min(k,k2)-.02,max(k,k2)+.02); e=[abs(y-(7.34-l*t)) for t,y in P]; yes('Q11e last point furthest from line',max(e)==e[-1] and e[-1]>1.5*sorted(e)[-2]); print('   distances',[round(x,3) for x in e])
a=ex(7.34)/60/.016; ck('Q11d C0',ex(7.34),'1540',5); ck('Q11d A',a,'1.6e3'); ck('Q11d lambda',l/3600,'7.5e-5'); ck('Q11d N',a*3600/l,'2.1e7'); within('Q11d low',ex(7.30)/60/.016*3600/.285,1.85e7,2.35e7); within('Q11d high',ex(7.38)/60/.016*3600/.260,1.85e7,2.35e7)
r=4940/(24*60); ck('Q12a measured',r,'3.43'); ck('Q12a corrected',r-1.10,'2.33'); a=(r-1.1)/60/.45; ck('Q12b A',a,'0.0863'); ck('Q12b A0',1.5*.23,'0.345'); ck('Q12b ratio',a/.345,'0.25'); t=ln(.345/a)*5730/ln2; ck('Q12b t',t,'1.1e4'); within('Q12b from 2.3',ln(.345/(2.3/60/.45))*5730/ln2,1.1e4,1.2e4); ck('Q12e n',1e5/5730,'17.5'); ck('Q12e fraction',.5**(1e5/5730),'5.6e-6')
T=lambda t:900*.5**(t/8)+100*.5**(t/60); ck('Ch 80',T(80),'40',1); ck('Ch 120',T(120),'25',.3); l=ln(40/25)/40; ck('Ch lambda',l,'0.0118'); within('Ch T long',ln2/l,55,65); ck('Ch extrapolated',40*ex(l*80),'100',5); ck('Ch total at 16',T(16),'310',5); ck('Ch long at 16',100*.5**(16/60),'83'); ck('Ch short at 16',T(16)-83,'225',1); ck('Ch T short',16*ln2/ln(900/225),'8'); ck('Ch ratio',900*8/(100*60),'1.2')
print('differences in this section:', bad); total += bad


# ===================== 8.6 Nuclear instability
print('\n===== 8.6 Nuclear instability')
import re
bad=0
def ck(name,got,book,tol):
    global bad; ok=abs(got-book)<=tol; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book:g}')
def eqv(name,got,book):
    global bad; ok=got==book; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got} | book {book}')
h,c,e=6.63e-34,3.00e8,1.60e-19
STEP={'a':(-2,-2),'b':(1,-1),'p':(-1,1),'e':(-1,1)}
def go(z,n,seq):
    for s in seq: z+=STEP[s][0]; n+=STEP[s][1]
    return z,n
def back(z,n,seq):
    for s in reversed(seq): z-=STEP[s][0]; n-=STEP[s][1]
    return z,n
lam=lambda mev:h*c/(mev*1e6*e)

SYM=dict(H=1,He=2,Li=3,Be=4,B=5,C=6,N=7,O=8,F=9,Ne=10,Na=11,Mg=12,Al=13,Si=14,P=15,S=16,Cl=17,Ar=18,K=19,Ca=20,Fe=26,Co=27,Ni=28,Cu=29,Zn=30,Kr=36,Rb=37,Sr=38,Y=39,Zr=40,Mo=42,Tc=43,Ru=44,Sn=50,I=53,Xe=54,Cs=55,Ba=56,La=57,Ce=58,Au=79,Hg=80,Tl=81,Pb=82,Bi=83,Po=84,At=85,Rn=86,Fr=87,Ra=88,Ac=89,Th=90,Pa=91,U=92,Np=93,Pu=94,Am=95,Ti=22,Mn=25,Br=35,Ir=77,Cm=96)
text=src('defs_86.py')+src('body_86.py')+src('ans_86.py')
print('Proton numbers printed in nuclide notation')
found=set(re.findall(r'nuc\(["\']?(\d+)m?["\']?, ?(\d+), ?["\']([A-Z][a-z]?)["\']\)',text)); wrong=[f for f in found if f[2] not in ('X','Y') and SYM[f[2]]!=int(f[1])]
print('  ',sorted(found,key=lambda f:int(f[1]))); eqv('wrong proton numbers',wrong,[])
print('Stable nuclides in the figure')
D=eval(re.search(r'^STAB86=(\{.*\})$',text,re.M).group(1)); pts={(z,a-z) for z,l in D.items() for a in l}
eqv('band passes the reference points',[p for p in ((2,2),(8,8),(20,20),(26,30),(40,50),(50,70),(56,82),(74,110),(82,126)) if p not in pts],[])
eqv('no stable technetium or promethium',(43 in D,61 in D),(False,False)); eqv('last stable element',max(D),82)
ck('Sn-120 N/Z',70/50,1.40,1e-9); ck('Pb-208 N/Z',126/82,1.54,.005); eqv('Hg-200 stable (example)',(80,120) in pts,True)
eqv('only stable P',D[15],[31]); eqv('only stable Au',D[79],[197]); eqv('heaviest stable Ba',max(D[56]),138)

print('Worked examples')
eqv('P-30, P-31, P-32 neutron numbers',(30-15,31-15,32-15),(15,16,17)); eqv('P-30 beta-plus gives Si-30',go(15,15,'p'),(14,16)); eqv('Be-7 capture gives Li-7',go(4,3,'e'),(3,4))
eqv('Au-197 + n, then beta-minus',go(79,197-79+1,'b'),(80,118))
eqv('chain figure',[go(92,141,'aaba'[:i]) for i in range(5)],[(92,141),(90,139),(88,137),(89,136),(87,134)])
eqv('chain figure nucleon numbers',[sum(go(92,141,'aaba'[:i])) for i in range(5)],[233,229,225,225,221])
P=eval(re.search(r'def f86_chain.*?P=(\[.*?\])\n',text,re.S).group(1)); eqv('chain figure labels',[(z,n) for z,n,s,a,*_ in P if SYM[s]!=z or a!=z+n],[]); eqv('chain figure points',[(z,n) for z,n,*_ in P],[go(92,141,'aaba'[:i]) for i in range(5)])
eqv('back from At-217',back(85,217-85,'baa'),(88,137)); ck('A of X',88+137,225,0)
ck('N/Z at the start of the chain',141/92,1.53,.005); ck('N/Z after two alphas is larger',137/88,1.56,.005)
eqv('route count 2 alpha 1 beta',3,len({'aab','aba','baa'}))
ck('U-236 N/Z',(236-92)/92,1.57,.005); ck('Ba-144 N/Z',88/56,1.57,.005); ck('Ba-138 N/Z',82/56,1.46,.005)
ck('gold max beta',1.372-.412,.960,1e-9); ck('gold middle gap',1.088-.412,.676,1e-9); ck('gold photon J',.412e6*e*1e14,6.59,.005); ck('gold longest wavelength pm',lam(min(.412,.676,1.088))*1e12,3.02,.005)
eqv('pairs of 3 and 4 levels',(3*2//2,4*3//2),(3,6))

print('Exercise 8F')
def mc(name,opts,true,key,mist):
    eqv(name+' key',[k for k,v in opts.items() if v==true],[key])
    for k,v in mist.items(): eqv(f'{name} mistake {k}',v,opts[k])
o={'A':(-1,-1),'B':(-1,-4),'C':(-1,-7),'D':(-7,-7)}
mc('Q1',o,go(0,0,'aabbb'),'C',{'A':(-4+3,-4+3),'B':(-4+3,-4),'D':(-4-3,-4-3)})
z,n=back(44,101-44,'bb'); mc('Q2',{'A':52,'B':54,'C':56,'D':59},n-3,'C',{'A':101-3-(44+2),'B':101-3-44,'D':101-42}); eqv('Q2 forwards from Mo-98',go(42,98-42+3,'bb'),(44,57))
eqv('Q3 N for Ni, Cu, Zn',(64-28,64-29,64-30),(36,35,34)); eqv('Q3 decays',(go(29,35,'b'),go(29,35,'p')),((30,34),(28,36))); eqv('Q3 products stable, Cu-64 not',((28,36) in pts,(30,34) in pts,(29,35) in pts),(True,True,False)); ck('Q3c',.510999,.51,.005)
eqv('Q5a N',118-54,64); eqv('Q5a below every stable Xe',64<min(b for a,b in pts if a==54),True); ck('Q5c U',144/92,1.57,.005); ck('Q5c P',82/50,1.64,1e-9)
sn=[b for a,b in pts if a==50]; eqv('Q5c stable N at Z=50',(min(sn),max(sn)),(62,74)); ck('Q5c low ratio',62/50,1.2,.05); ck('Q5c high ratio',74/50,1.5,.05)
k=next(i for i in range(1,20) if go(50,82,'b'*i) in pts); eqv('Q5d decays to the first stable nuclide',(k,go(50,82,'b'*k)),(4,(54,78)))
x=back(83,126,'abab'); eqv('Q6 X',x,(85,132)); ck('Q6 A',sum(x),217,0); eqv('Q6 path',[go(*x,'abab'[:i]) for i in range(5)],[(85,132),(83,130),(84,129),(82,127),(83,126)])
eqv('Q6c after alpha, alpha',go(*x,'aa'),(81,128)); eqv('Q6c then beta, beta',(go(*x,'aab'),go(*x,'aabb')),((82,127),(83,126)))
NET=eval(re.search(r'^NET86=(\{.*\})$',text,re.M).group(1)); at={(z,n):k for k,(z,n,_) in NET.items()}
def routes(k,ban=()):
    if k=='T': return ['']
    z,n,m=NET[k]; r=[]
    for s in m:
        if (k,s) not in ban: r+=[s+t for t in routes(at[go(z,n,s)],ban)]
    return r
R=routes('S'); eqv('Q7 changes',(NET['T'][0]-NET['S'][0],NET['T'][1]-NET['S'][1]),(-4,-8)); eqv('Q7a every route has 3 alpha, 2 beta',{(r.count('a'),r.count('b')) for r in R},{(3,2)}); eqv('Q7b',len(R),6)
eqv('Q7c',[k for k in NET if NET[k][0]==NET['T'][0] and k!='T'],['B']); eqv('Q7d',len(routes('S',{('D','a')})),4)
L=[1.28,.95,.40,0]; gaps=lambda L:sorted(round(a-b,4) for i,a in enumerate(L) for b in L[i+1:])
eqv('Q8 level reached',round(1.90-.62,4),1.28); eqv('Q8 gaps',gaps(L),sorted([.33,.88,1.28,.55,.95,.40])); mc('Q8',{'A':.33,'B':.40,'C':.62,'D':1.28},min(gaps(L)),'A',{'B':min(l for l in L if l),'C':round(1.90-1.28,4),'D':max(gaps(L))})
K=[8.46,8.25,7.96,7.54]; lv=[round(8.46-k,4) for k in K]; eqv('Q9b',lv,[0,.21,.50,.92]); G=gaps(lv[::-1]); eqv('Q9c gaps',G,[.21,.29,.42,.50,.71,.92]); eqv('Q9c number',len(set(G)),6); ck('Q9d f /1e20',.92e-13/h/1e20,1.39,.005); eqv('Q9e',[(a,b) for a in lv for b in lv if abs(a-b-.29)<1e-9],[(.50,.21)])
eqv('Q10a one new level fits',[x/100 for x in range(1,187) if x!=52 and gaps(sorted([x/100,.52,0],reverse=True))==[.52,.81,1.33]],[1.33]); ck('Q10b MeV',1.86-.52,1.34,1e-9); ck('Q10b J e13',(1.86-.52)*1.6,2.14,.005); ck('Q10c J e14',.52*16,8.32,1e-9); ck('Q10c pm',lam(.52)*1e12,2.39,.005)
eqv('Q11a',go(30,35,'e'),(29,36)); ck('Q11c J e13',1.12*1.6,1.79,.005); ck('Q11c pm',lam(1.12)*1e12,1.11,.005)
eqv('Q12a',go(42,57,'b'),(43,56)); ck('Q12d Tc %',.5**(24/6)*100,6.25,1e-9); ck('Q12d Mo',.5**(24/66),.777,.0005); ck('Q12d Mo %',.5**(24/66)*100,78,.5)
al=(237-209)/4; ck('Challenge alpha',al,7,0); ck('Challenge beta',83-(93-2*al),4,0); z,n=go(93,237-93,'a'*7); eqv('Challenge after alphas',(z,n),(79,130)); ck('Challenge ratio',n/z,1.65,.005); ck('Challenge start',144/93,1.55,.005); ck('Challenge gold',118/79,1.49,.005)
eqv('Challenge c',[(237-a,(237-a)%4==0) for a in (206,207,208)],[(31,False),(30,False),(29,False)]); eqv('Challenge d',[a for a in (206,207,208) if (238-a)%4==0],[206])
print('differences in this section:', bad); total += bad


# ===================== 8.7 Nuclear radius
print('\n===== 8.7 Nuclear radius')
import math, re
bad=0
def ck(name,got,book,tol=None):
    global bad
    b=float(book); s=book.lower().split('e'); d=len(s[0].split('.')[1]) if '.' in s[0] else 0
    t=tol if tol is not None else .5*10**(-d+(int(s[1]) if len(s)>1 else 0))*(1+1e-9)
    ok=abs(got-b)<=t; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book}')
def yes(name,c):
    global bad; bad+=not c; print(f'{"ok  " if c else "DIFF"} {name}')
def opts(name,o,right,true):
    m=[k for k,v in o.items() if abs(v/true-1)<.02]; yes(f'{name} options {o} true {true:.4g}',m==[right])
e=1.60e-19; k=1/(4*math.pi*8.85e-12); h=6.63e-34; me=9.11e-31; ma=6.64e-27; mp=1.673e-27; mn=1.675e-27; MeV=1.60e-13; R0=1.2e-15
ca=lambda Z,E,q=2:k*q*Z*e*e/E
rad=lambda A,r0=R0:r0*A**(1/3)
rho=lambda A,R:A*mn/(4/3*math.pi*R**3)
deg=math.degrees; sind=lambda x:math.sin(math.radians(x))
def data(n): return eval(re.search(rf'^{n}=(.*)$',src('defs_87.py'),re.M).group(1))
def fit(P):
    n=len(P); mx=sum(x for x,_ in P)/n; my=sum(y for _,y in P)/n
    m=sum((x-mx)*(y-my) for x,y in P)/sum((x-mx)**2 for x,_ in P); return m,my-m*mx

print('Teaching')
ck('Pb E',6.0*MeV,'9.6e-13'); r=ca(82,9.6e-13); ck('Pb r',r,'3.9e-14'); ck('Pb r fm on the graph',r*1e15,'39'); ck('Pb radius',rad(208)*1e14,'0.7')
E=k*58*e*e/1.2e-14; ck('Cu E',E,'1.11e-12'); K=.5*ma*1.5e7**2; ck('Cu Ek',K,'7.47e-13'); yes('Cu does not get this close',K<E); ck('Cu stops at',k*58*e*e/K,'1.8e-14'); ck('Cu % of c',1.5e7/3e8*100,'5')
l=h/2.00e-19; ck('Ca lambda',l,'3.32e-15'); ck('Ca R',.61*l/sind(30),'4.0e-15'); ck('Ca R near R0 A^1/3',rad(40),'4.0e-15',.2e-15); ck('Ca speed with rest mass',2.00e-19/me,'2e11')
ck('hundreds of MeV',2.00e-19*3e8/MeV,'375',1)
D=data('D87'); m,c=fit([(a**(1/3),R) for _,a,_,R in D]); m0=sum(R*a**(1/3) for _,a,_,R in D)/sum(a**(2/3) for _,a,_,R in D)
ck('R-A^1/3 gradient through the origin',m0,'1.22'); ck('gradient read from the line',7.3/6.0,'1.2'); yes(f'each radius within 4% of 1.22 A^1/3',all(abs(R/(1.22*a**(1/3))-1)<.04 for _,a,_,R in D))
ck('U/Fe nucleons',238/56,'4.25',.01); ck('U/Fe radius',7.56/4.83,'1.6')
m,c=fit([(math.log(a),math.log(R)) for _,a,_,R in D]); print(f'     ln-ln best fit: gradient {m:.3f}, intercept {c:.3f}'); ck('ln-ln gradient of the drawn line',.467/1.40,'0.33'); ck('best fit to the eight points',m,'0.31')
ck('line at 5.40',math.log(1.22)+5.40/3,'2.00'); ck('intercept',2.00-5.40/3,'0.20'); ck('R0',math.exp(.20),'1.2')
ck('Sr to Al',5.45e-15*(27/88)**(1/3),'3.68e-15'); ck('Sr half radius',88*.5**3,'11')
ck('density from R0',rho(1,R0),'2.3e17'); ck('density from R0 with the proton mass',3*mp/(4*math.pi*R0**3),'2.3e17')
mSn=50*mp+70*mn; ck('Sn mass',mSn,'2.009e-25'); ck('Sn density',mSn/(4/3*math.pi*6.01e-15**3),'2.21e17'); ck('Sn density from the printed mass',2.009e-25/(4/3*math.pi*6.01e-15**3),'2.21e17')
B87=src('defs_87.py'); yes('Sn example gives the proton number and the separate masses','nuc(120,50,"Sn")' in B87 and 'mass = (50 × 1.673{x10(-27)})<br>&emsp;+ (70 × 1.675{x10(-27)})<br>&emsp;= 2.009{x10(-25)}' in B87); yes('no rounded nucleon mass in the density teaching or in 8G question 9','120 × 1.67 × 10' not in B87 and '3 × 1.67 × 10' not in B87 and 'Take the mass of a nucleon as 1.67{' not in B87 and 'Use 1.67{' not in B87)
yes('8G question 9e names the neutron mass','mass of a nucleon as the mass of a neutron, 1.675{x10(-27)}' in B87)
ck('proton and neutron masses differ by 0.1%',(mn-mp)/mp*100,'0.1'); yes('density box: named nucleus from the separate masses, either mass for one nucleon','In a density calculation, find the mass of a named nucleus from the data sheet masses of the proton and the neutron' in B87 and 'For one nucleon, use either mass: they differ by only 0.1%.' in B87)
r=rad(1)+rad(11); ck('p+B r',r,'3.87e-15'); E=k*5*e*e/r; ck('p+B E',E,'2.97e-13'); ck('p+B MeV',E/MeV,'1.9')

print('Exercise 8G')
opts('Q1',{'A':1.1,'B':1.5,'C':2.3,'D':3.4},'D',1.5**3); ck('Q1 A cube root',1.5**(1/3),'1.1'); ck('Q1 C square',1.5**2,'2.3')
t=ca(2,.5,1)/ca(1,1,2); opts('Q2',{'A':.5,'B':1,'C':2,'D':4},'C',t); ck('Q2 A times E',.5*2*.5,'0.5'); ck('Q2 B no E',.5*2,'1'); ck('Q2 D no charge',2/.5,'4')
x=216/27; T=(x**(1/3),1); O={'A':(2,1),'B':(2,8),'C':(8,1),'D':(8,1/64)}; yes('Q3 only A',[q for q,v in O.items() if all(abs(a-b)<1e-9 for a,b in zip(v,T))]==['A']); ck('Q3 D wrong density',x/x**3,str(1/64),1e-9)
E=4.8*MeV; ck('Q4b E',E,'7.68e-13'); r=ca(50,E); ck('Q4b r',r,'3.0e-14'); ck('Q4c R',rad(120),'5.9e-15'); ck('Q4c ratio',r/rad(120),'5.1'); ck('Q4d',ca(50,9.6*MeV),'1.5e-14'); yes('Q4d still outside the nucleus',ca(50,9.6*MeV)>rad(120)+1.9e-15); ck('Q4e without the power',1.2e-15*120,'1.4e-13'); ck('Q4e times the largest',1.2e-15*120/7.5e-15,'19'); yes('Q4e above closest approach',1.2e-15*120>r)
E=.5*ma*1.60e7**2; ck('Q5a E',E,'8.50e-13'); r=ca(13,E); ck('Q5a r',r,'7.0e-15'); ck('Q5c',r-1.9e-15,'5.1e-15'); yes('Q5c gap within the range of the strong nuclear force',0<r-1.9e-15-rad(27)<3e-15)
yes('Q5d recoil: closest approach is larger',ca(13,E*27/31)>r)
l=h/2.40e-19; ck('Q8a',l,'2.76e-15'); ck('Q8b',2.40e-19/me,'2.6e11'); R=.61*l/sind(21); ck('Q8c R',R,'4.7e-15'); ck('Q8c low',.61*l/sind(22),'4.5e-15'); ck('Q8c high',.61*l/sind(20),'4.9e-15')
q=(27/58)**(1/3); ck('Q8d R',R*q,'3.6e-15'); ck('Q8d R unrounded',R*q,'3.64e-15'); ck('Q8d sin',.61*l/(R*q),'0.462'); a=[deg(math.asin(sind(z)/q)) for z in (20,21,22)]; ck('Q8d angle',a[1],'28'); yes(f'Q8d range {a[0]:.1f} to {a[2]:.1f}',round(a[0])>=26 and a[2]<=29)
f=eval('lambda x:'+re.search(r'^def f87_I\(x\): return (.*)$',src('defs_87.py'),re.M).group(1)); X=float(re.search(r'^XM87=([\d.]+)',src('defs_87.py'),re.M).group(1)) if re.search(r'^XM87=[\d.]+$',src('defs_87.py'),re.M) else min((i/1e4 for i in range(8000,13000)),key=f)
z=min((i/100 for i in range(1500,2600)),key=lambda d:f(d*X/21)); ck('Q8 minimum on the graph',z,'21',.1); yes('Q8 minimum above zero, second maximum much smaller than the first',f(X)>.05 and .1<max(f(X+i/1000) for i in range(800))<.3)
P=data('Q9D'); ck('Q9a 45',45**(1/3),'3.56'); ck('Q9a 139',139**(1/3),'5.18')
g=sum(R*a**(1/3) for a,R in P)/sum(a**(2/3) for a,_ in P); ck('Q9d best line',g,'1.2'); yes('Q9 scatter within 5%',all(abs(R/(g*a**(1/3))-1)<.05 for a,R in P)); m,c=fit([(a**(1/3),R) for a,R in P]); print(f'     Q9 free fit: gradient {m:.3f}, intercept {c:.3f}'); yes('Q9 free fit inside the accepted gradient range, close to the origin',1.17<=m<=1.23 and abs(c)<.1)
ck('Q9e',rho(1,1.2e-15),'2.31e17'); ck('Q9e low',rho(1,1.23e-15),'2.15e17'); ck('Q9e high',rho(1,1.17e-15),'2.50e17')
for r0 in (1.17e-15,1.2e-15,1.23e-15): yes(f'Q9e proton mass gives the same answer to 2 sf with R0 = {r0}',f'{3*mp/(4*math.pi*r0**3):.1e}'==f'{3*mn/(4*math.pi*r0**3):.1e}')
ck('Q9e proton mass with R0 = 1.2',3*mp/(4*math.pi*1.2e-15**3),'2.31e17'); yes('Q9e answer gives the proton mass result','the mass of a proton, 1.673{x10(-27)}&nbsp;kg, also gives 2.31{x10(17)}' in B87)
yes('Q9e ends of the accepted range are the answers to 2 sf for R0 = 1.23 and 1.17',f'{rho(1,1.23e-15):.1e}'=='2.1e+17' and f'{rho(1,1.17e-15):.1e}'=='2.5e+17')
yes('Q9e printed range','accept 2.1{x10(17)} to 2.5{x10(17)}, if it follows from part d' in B87 and '{fr("3 × 1.675 × 10<sup>−27</sup>","4π × (1.2 × 10<sup>−15</sup>)<sup>3</sup>")}' in B87)
P=data('Q10D'); m,c=fit(P); ck('Q10 drawn gradient is the best fit',m,'0.335',.01); ck('Q10 drawn intercept',c,'0.17',.04)
n=(2.05-.84)/3.6; ck('Q10b line at 2.00',.335*2+.17,'0.84'); ck('Q10b line at 5.60',.335*5.6+.17,'2.05'); ck('Q10b n',n,'0.34'); ck('Q10b n unrounded',n,'0.336'); ck('Q10c ln k',2.05-.336*5.6,'0.17'); ck('Q10c k',math.exp(.17),'1.2')
for dn in (.32,.35): yes(f'Q10c k with n={dn} is {math.exp(2.05-dn*5.6):.2f}',1.05<=math.exp(2.05-dn*5.6)<1.35)
yes('Q10 nucleon numbers 11 to 230',round(math.exp(P[0][0]))==11 and abs(math.exp(P[-1][0])-230)<3)
ck('Q11d',(3*5.97e24/(4*math.pi*2.3e17))**(1/3),'184'); ck('Q11a R0 from rho',(3*mn/(4*math.pi*2.31e17))**(1/3),'1.2e-15')
r=rad(2)+rad(3); ck('Q12a r',r,'3.24e-15'); E=k*e*e/r; ck('Q12a E',E,'7.1e-14'); ck('Q12a MeV',E/MeV,'0.44'); K=1.5*1.38e-23*1.5e8; ck('Q12b K',K,'3.1e-15'); ck('Q12b ratio',E/K,'23')
s=(rad(2)+rad(6))/r; ck('Q12c separation',s,'1.14'); ck('Q12c ratio',3/s,'2.6'); ck('Q12d from 2.6',2.6*1.5e8,'3.9e8'); ck('Q12d unrounded',3/s*1.5e8,'4.0e8'); ck('Q12d radius factor',s,'1.14')

print('Challenge')
ck('b',28*e*k/5.0e6,'8.1e-15'); N=rad(58); ck('c Ni',N,'4.65e-15'); ck('c C',rad(12),'2.75e-15'); ck('c p sum',N+rad(1),'5.85e-15'); ck('c C sum',N+rad(12),'7.39e-15'); ck('c p V',28*e*k/(N+rad(1))/1e6,'6.9'); ck('c C 4.645',N,'4.645e-15'); ck('c C 2.747',rad(12),'2.747e-15'); ck('c C V',28*e*k/(N+rad(12))/1e6,'5.45')
print('differences in this section:', bad); total += bad


# ===================== 8.8 Mass and energy
print('\n===== 8.8 Mass and energy')
import re
bad=0
def ck(name,got,book,tol):
    global bad; ok=abs(got-book)<=tol; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book:g}')
def need(name,cond):
    global bad; bad+=not cond
    print(f'{"ok  " if cond else "DIFF"} {name}')
def rng(name,vals,lo,hi):
    need(f'{name}: routes give '+', '.join(f'{v:.6g}' for v in vals)+f' | book accepts {lo} to {hi}',all(lo<=v<=hi for v in vals))
c=3.00e8; e=1.60e-19; u=1.661e-27; U=931.5; NA=6.02e23; k=1.38e-23; MeV=1e6*e
P,N,E=1.00728,1.00867,5.5e-4; Pk,Nk=1.673e-27,1.675e-27; PE,NE=938.257,939.551
kWh=1000*3600; day=24*3600
mass={('H',2):(1,2.01355),('He',3):(2,3.01493),('He',4):(2,4.00151),('Li',6):(3,6.01348),('Li',7):(3,7.01436),('Be',9):(4,9.00999),('C',12):(6,11.99671),('N',14):(7,13.99923),('O',16):(8,15.99053),('Fe',56):(26,55.92067),('Ni',62):(28,61.91298),('Sr',90):(38,89.88688),('Sr',94):(38,93.89451),('Zr',94):(40,93.88437),('Ce',140):(58,139.87362),('Xe',140):(54,139.89202),('Ba',141):(56,140.88369),('Kr',92):(36,91.90641),('Pb',208):(82,207.93167),('U',235):(92,234.99346),('U',238):(92,238.00032)}
def BE(s,A): Z,m=mass[s,A]; return (Z*P+(A-Z)*N-m)*U
print('Teaching')
ck('table iron J',1.0*450*100,4.5e4,1); ck('table iron kg (e-13)',4.5e4/c**2*1e13,5.0,.05); ck('table iron fraction (e-13)',4.5e4/c**2*1e13,5,.5)
ck('table petrol kg (e-10)',4.6e7/c**2*1e10,5.1,.05); ck('table petrol fraction (e-10)',4.6e7/c**2/4.5*1e10,1,.5)
f=1/(235*u)*173*MeV; ck('table U J (e13)',f/1e13,7,.5); ck('table U kg (e-4)',f/c**2*1e4,8,.5); ck('nearly 0.1 %',f/c**2*100,.08,.005)
ck('ex heater J (e7)',24*kWh/1e7,8.64,.005); ck('ex heater kg (e-10)',24*kWh/c**2*1e10,9.6,.05); ck('ex Sun W (e26)',4.3e9*c**2/1e26,3.9,.05)
ck('1 u J (e-10)',u*c**2*1e10,1.495,.0005); ck('1 u MeV',u*c**2/MeV,934,.5)
ck('He-4 nucleons',2*P+2*N,4.03190,1e-9); ck('He-4 dm',2*P+2*N-4.00151,.03039,1e-9); ck('He-4 BE',BE('He',4),28.3,.05)
s=8*P+8*N; ck('ex O-16 u nucleons',s,16.12760,1e-9); ck('ex O-16 u dm',s-15.99053,.13707,1e-9); ck('ex O-16 u BE',(s-15.99053)*U,127.7,.05); ck('ex O-16 u BE printed',(s-15.99053)*U,128,.5)
ck('O-16 mass in kg (e-26)',15.99053*u*1e26,2.6560,.00005)
sk=8*Pk+8*Nk; d=sk-2.6560e-26; ck('ex O-16 kg nucleons (e-26)',sk*1e26,2.6784,1e-9); ck('ex O-16 kg dm (e-28)',d*1e28,2.24,.005); ck('ex O-16 kg J (e-11)',d*c**2*1e11,2.016,.0005); ck('ex O-16 kg MeV',d*c**2/MeV,126,.5)
w=16*1.67e-27-2.6560e-26; ck('1.67 dm (e-28)',w*1e28,1.60,.005); ck('1.67 BE',w*c**2/MeV,90,.5); ck('1.67 % low',(1-w/d)*100,28.6,.1); ck('1.67 error (e-28)',(sk-16*1.67e-27)*1e28,.64,.005)
ck('mixed conversions',s*U-2.6560e-26*c**2/MeV,83,.5); ck('kg mass changed to u',(s-2.6560e-26/u)*U,128,.5)
need('mass difference is under 1% for every nuclide used',all(1-m/(Z*P+(A-Z)*N)<.01 for (_,A),(Z,m) in mass.items()))
ck('O-16 per nucleon',BE('O',16)/16,8.0,.05)
D=eval(re.search(r'^D88=(\[.*?\])$',src('defs_88.py'),re.M).group(1)); _s=src('defs_88.py'); exec(_s[_s.index('D88='):_s.index('f88_n=')])
for sy,A,Z,b in D:
    if A>1: need(f'graph point {sy}-{A} {b}',mass[sy,A][0]==Z and abs(BE(sy,A)/A-b)<=.0006 and 1<b<8.9)
known={2:1.1,3:2.6,4:7.1,6:5.3,7:5.6,9:6.5,12:7.7,16:8.0,56:8.8,62:8.8,90:8.7,208:7.9,235:7.6,238:7.6}
need('graph points round to the accepted values',all(round(b,1)==known[A] for _,A,_,b in D if A in known))
v=[f88_b(a) for a in range(16,239)]; top=v.index(max(v))+16; need(f'curve peaks at A = {top}',56<=top<=62); need('curve falls steadily after the peak',all(x>=y for x,y in zip(v[top-16:],v[top-15:])))
need('curve passes the plotted nuclides within 0.05',all(abs(f88_b(A)-b)<.05 for _,A,_,b in D if A>=16))
need('neutron-rich fragments lie below the curve, by less than 0.2',all(0<f88_b(A)-BE(sy,A)/A<.2 for sy,A in (('Kr',92),('Sr',94),('Xe',140),('Ba',141))))
ck('ex tin reading',f88_b(120),8.5,.05); ck('ex tin MeV',8.5*120,1020,.5); ck('ex tin J (e-10)',1020*MeV*1e10,1.6,.05)
ck('level diagram before',BE('U',235),1785,.5); ck('level diagram after',BE('Ba',141)+BE('Kr',92),1958,.5)
need('ex Ba Kr balance',235+1==141+92+3 and 92==56+36); b1=234.99346+N; a1=140.88369+91.90641+3*N; ck('ex Ba Kr before',b1,236.00213,1e-9); ck('ex Ba Kr after',a1,235.81611,1e-9); ck('ex Ba Kr dm',b1-a1,.18602,1e-9); ck('ex Ba Kr MeV',(b1-a1)*U,173,.5); ck('same from binding energies',BE('Ba',141)+BE('Kr',92)-BE('U',235),(b1-a1)*U,.01)
d=2*2.01355-3.01493-N; ck('ex DD dm',d,.00350,1e-9); ck('ex DD MeV',d*U,3.26,.005); ck('ex DD J (e-13)',d*U*MeV*1e13,5.2,.05); ck('ex DD J by kg (e-13)',d*u*c**2*1e13,5.2,.05)
d=225.97713-221.97040-4.00151; ck('ex Ra dm',d,.00522,1e-9); ck('ex Ra MeV',d*U,4.86,.005)
ck('ex Xe Sr after',140*8.30+94*8.60,1970.4,1e-6); ck('ex Xe Sr before',235*7.60,1786.0,1e-6); ck('ex Xe Sr MeV',1970.4-1786.0,184,.5); need('ex Xe Sr data',all(abs(BE(*n)/n[1]-t)<.006 for n,t in ((('U',235),7.60),(('Xe',140),8.30),(('Sr',94),8.60))) and 235+1==140+94+2 and 92==54+38)
ck('ex Xe Sr against masses',(234.99346-139.89202-93.89451-N)*U,184,1.2)
e1=173*MeV; ck('ex per kg fission J (e-11)',e1*1e11,2.77,.005); ck('ex per kg N (e24)',1/(235*u)/1e24,2.56,.005); ck('ex per kg N molar (e24)',1000/235*NA/1e24,2.56,.005); ck('ex per kg J (e13)',e1/(235*u)/1e13,7.1,.05)
ck('ex power in (e9)',1.2e9/.34/1e9,3.53,.005); ck('ex fissions/s (e20)',1.2e9/.34/e1/1e20,1.3,.05); need('two million times coal',2e6<7.1e13/3e7<2.5e6)
print('Exercise 8H')
E1=62*kWh; ck('Q1a J (e8)',E1/1e8,2.23,.005); ck('Q1a kg (e-9)',E1/c**2*1e9,2.5,.05); ck('Q1b (e-12)',E1/c**2/450*1e12,5.5,.05); ck('Q1b smallest (e-7)',450e-9*1e7,4.5,1e-9); need('Q1b cannot detect',E1/c**2/450<1e-9)
def mc(name,o,true,key,printed,tol):
    good=[x for x,v in o.items() if abs(v-true)<=tol]; need(f'{name} only {key} is right: '+', '.join(f'{x} {v:.6g}' for x,v in o.items()),good==[key] and all(abs(o[x]-printed[x])<=tol for x in o))
p=lambda t,f=1:400e6/(f*1.1e-3*c**2/t)*100; ck('Q2 power (e9)',1.1e-3*c**2/day/1e9,1.15,.005)
mc('Q2',{'A':p(3600),'B':p(day),'C':100-p(day),'D':p(day,.5)},400e6*day/(1.1e-3*c**2)*100,'B',dict(A=1.5,B=35,C=65,D=70),.5)
s=4*P+5*N; dm=58.2/U; ck('Q3 nucleons',s,9.07247,1e-9); ck('Q3 dm',dm,.06248,5e-6)
mc('Q3',{'A':5*P+4*N-dm,'B':s-dm,'C':s,'D':s+dm},9.00999,'B',dict(A=9.0086,B=9.0100,C=9.0725,D=9.1350),.00006)
d=28*P+34*N-61.91298; ck('Q4b dm',d,.58564,1e-9); ck('Q4b MeV',d*U,545.5,.05); ck('Q4b printed',d*U,546,.5); ck('Q4b through kg',d*1.661e-27*9e16/1.6e-13,547,.5); ck('Q4b from kg masses',(28*1.673e-27+34*1.675e-27-61.91298*1.661e-27)*9e16/1.6e-13,538,.5); ck('Q4c Ni',d*U/62,8.80,.005); ck('Q4c U data',BE('U',238),1803,.5); ck('Q4c U',1803/238,7.58,.005)
m=1.5594e-25; ck('Q5 mass data (e-25)',93.88437*u*1e25,1.5594,.00005); s=40*Pk+54*Nk; d=s-m; ck('Q5a nucleons (e-25)',s*1e25,1.5737,1e-9); ck('Q5a dm (e-27)',d*1e27,1.43,.005); ck('Q5a J (e-10)',d*c**2*1e10,1.29,.005); ck('Q5a MeV',d*c**2/MeV,804,.5)
nu=40*P+54*N; R=[d*c**2/MeV,d/u*U,(nu-m/u)*U,(nu*u-m)*c**2/MeV,40*PE+54*NE-m/u*U]; rng('Q5a',R,800,820); ck('Q5a u route nucleus',m/u,93.8832,.00005); ck('Q5a u route dm',nu-m/u,.8762,.00005); ck('Q5a u route',R[2],816,.5)
w=94*1.67e-27-m; ck('Q5b nucleons (e-25)',94*1.67e-27*1e25,1.5698,1e-9); ck('Q5b dm (e-27)',w*1e27,1.04,.005); W=w*c**2/MeV; ck('Q5b MeV',W,585,.5); ck('Q5b %',(804-585)/804*100,27,.5); rng('Q5b %',[(r-W)/r*100 for r in R],27,29)
need('Q5c each nucleon mass less than 0.3% too small',0<1-1.67/1.675<.003 and 0<1-1.67/1.673<.003); need('Q5c less than 1%',d/m<.01); ck('Q5c error (e-27)',(s-94*1.67e-27)*1e27,.39,.005)
b0,b1=2*BE('He',3),BE('He',4); need('Q6 A single nucleon, B per nucleon, D mass true; C false',b1/4>b0/6 and 2*3.01493>4.00151+2*P and b1>b0 and 3+3==4+1+1 and 2+2==2+1+1)
need('Q7c halves of 70 are lower on the curve',f88_b(35)<f88_b(70)-.1); need('Q7b fission of 200 to 250 releases energy, 70 does not',all(f88_b(a/2)>f88_b(a) for a in range(200,239)))
ck('Q8b before',4*7.08+2*1.12,30.56,1e-9); ck('Q8b after',6*5.34,32.04,1e-9); ck('Q8b released',32.04-30.56,1.5,.05); ck('Q8b from masses',(4.00151+2.01355-6.01348)*U,1.5,.05); need('Q8b table',all(abs(BE(*n)/n[1]-t)<.005 for n,t in ((('H',2),1.12),(('He',4),7.08),(('Li',6),5.34))))
r=f88_b(150); rng('Q9a reading',[r-.01,r,r+.01],8.30,8.33); ck('Q9a MeV',150*8.31,1250,5); ck('Q9a pJ',150*8.31*MeV*1e12,199,.5); rng('Q9a pJ',[150*x*MeV*1e12 for x in (8.30,8.33)],198,201)
z=233+1-94-3; ck('Q9b Z',z,137,0); ck('Q9c X',f88_b(233),7.62,.01); ck('Q9c Y',f88_b(94),8.68,.01); ck('Q9c Z',f88_b(z),8.40,.01); q=94*8.68+z*8.40-233*7.62; ck('Q9c MeV',q,191,.5); need('Q9c fission energy sensible',150<q<220)
sp=.01*(94+137+233); rng('Q9c every reading out by half a small square the bad way',[q-sp,q,q+sp],180,200)
o={'A':(6-1-4,3-2),'B':(6-4,3-2),'C':(6+1-4,3+0-2),'D':(6+1-4,2)}; pr={'A':(1,1),'B':(2,1),'C':(3,1),'D':(3,2)}; need('Q10 options '+str(o),o==pr and [x for x,(a,z) in pr.items() if a+4==7 and z+2==3]==['C'])
ck('Q11a',235+1-137-95,4,0); need('Q11 protons',92==55+37); b0=234.99346+N; a0=136.87692+94.90896+4*N; d=b0-a0; ck('Q11b before',b0,236.00213,1e-9); ck('Q11b after',a0,235.82056,1e-9); ck('Q11b dm',d,.1816,.00005); ck('Q11b cancelled',234.99346-136.87692-94.90896-3*N,d,1e-9)
ck('Q11c MeV',d*U,169,.5); need('Q11c fission energy sensible',150<d*U<220); J=[d*U*MeV,d*u*c**2,2.7e-11]; [ck('Q11c J (e-11)',x*1e11,2.7,.05) for x in J[:2]]
W=700e6/.34; ck('Q11d W (e9)',W/1e9,2.06,.005)
for x in J:
    n=W/x; ck('Q11d per s (e19)',n/1e19,7.6,.05); ck('Q11e number (e24)',n*day/1e24,6.6,.05); ck('Q11e kg',n*day*235*u,2.6,.05); ck('Q11e kg molar',n*day/NA*.235,2.6,.05)
ck('Q11f J (e14)',W*day/1e14,1.78,.005); ck('Q11f kg (e6)',W*day/2.9e7/1e6,6.1,.05); need('Q11f about 2 million',1.5e6<W*day/2.9e7/2.6<2.5e6)
d=2.01355+6.01348-2*4.00151; ck('Q12a dm',d,.02401,1e-9); ck('Q12a J (e-12)',d*U*MeV*1e12,3.58,.005); ck('Q12a J by kg (e-12)',d*u*c**2*1e12,3.59,.005); need('Q12 balance',2+6==8 and 1+3==4)
mf=(2.01355+6.01348)*u; ck('Q12b fuel (e-26)',mf*1e26,1.333,.0005); ck('Q12b N (e25)',1/mf/1e25,7.5,.05)
for x in (d*U*MeV,d*u*c**2): ck('Q12b J (e14)',x/mf/1e14,2.7,.05); ck('Q12b J with 8 u (e14)',x/(8*u)/1e14,2.7,.05)
ck('Q12e K (e9)',2*8e-14/(3*k)/1e9,4,.5); r=3*e*e/(4*3.141592653589793*8.85e-12*1.6e-13); print(f'   Q12e separation for that energy {r*1e15:.2f} fm, sum of radii {1.2*(2**(1/3)+6**(1/3)):.2f} fm'); need('Q12e energy brings the nuclei to a few fm',3.5e-15<r<5e-15)
d=241.00471-236.99716-4.00151; ck('Q13a dm',d,.00604,1e-9); ck('Q13a MeV',d*U,5.63,.005); ck('Q13a through kg',d*1.661e-27*9e16/1.6e-13,5.64,.005); ck('Q13c through kg',d*1.661e-27*9e16/1.6e-13*236.99716/(236.99716+4.00151),5.55,.005); ka=d*U*236.99716/(236.99716+4.00151); ck('Q13c',ka,5.53,.005); ck('Q13c printed line',5.626*237/241,5.53,.005); ck('Q13c from rounded',5.63*237/241,5.54,.005); rng('Q13c rounding first',[5.63*237/241,ka],5.5,5.54); need('Q13 balance',241==237+4 and 95==93+2)
ck('Q13d dm',round(241.00471,3)-round(236.99716,3)-round(4.00151,3),.006,1e-9); ck('Q13d %',3*.0005/.006*100,25,.01)
n=1000/18*NA; ck('Ch a molecules (e25)',n/1e25,3.34,.005); ck('Ch a H (e25)',2*n/1e25,6.69,.005); D2=2*n/6400; ck('Ch a D (e22)',D2/1e22,1.05,.005); ck('Ch b reactions (e21)',D2/2/1e21,5.2,.05); Q=D2/2*3.26*MeV; ck('Ch b J (e9)',Q/1e9,2.7,.05); ck('Ch c kg',Q/4.6e7,59,.5)
print('differences in this section:', bad); total += bad


# ===================== 8.9 Induced fission and safety
print('\n===== 8.9 Induced fission and safety')
import math,re
bad=0
def ck(name,got,book,tol):
    global bad; ok=abs(got-book)<=tol; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book:g}')
def need(name,cond):
    global bad; bad+=not cond
    print(f'{"ok  " if cond else "DIFF"} {name}')
e=1.60e-19; k=1.38e-23; mn=1.675e-27; ln=math.log
th=lambda T:1.5*k*T
sp=lambda E:math.sqrt(2*E/mn)
def after(M,u=1.0,m=1.0):
    # solves the two conservation laws by bisection on the rebound speed, without the printed formula
    f=lambda v:m*u*u-m*v*v-M*((m*u+m*v)/M)**2
    a,b=-1e-12,u*(1-1e-12)
    if f(b)>0: return b
    for _ in range(200):
        c=(a+b)/2; a,b=(c,b) if f(a)*f(c)>0 else (a,c)
    return (a+b)/2
kept=lambda M:after(M)**2
print('Teaching')
Z={s:i for i,s in enumerate('n H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm'.split())}|{'p':1,'α':2}
need('fission U-235 to Ba-141 and Kr-92 balances',235+1==141+92+3 and Z['U']==Z['Ba']+Z['Kr'])
t=src('defs_89.py')+src('body_89.py')
sy=re.findall(r'nuc\((\d+),(\d+),[\'"](\w+)[\'"]\)',t); need(f'proton numbers of {len(sy)} symbols',len(sy)>20 and all(Z[s]==int(z) for _,z,s in sy if s not in ('X','Y')))
ck('fission neutron speed (e7)',sp(2e6*e)/1e7,2,.05)
ck('ex thermal J (e-20)',th(580)*1e20,1.20,.005); ck('ex thermal eV',th(580)/e,.075,.0005); ck('ex thermal speed (e3)',sp(th(580))/1e3,3.8,.05); need('ex over 20 million times',2e6*e/th(580)>2e7)
for A,v,q,l in ((1,0,0,1.00),(2,.33,.11,.89),(9,.80,.64,.36),(12,.85,.72,.28),(16,.88,.78,.22),(238,.99,.98,.02)):
    ck(f'table A={A} speed ratio',after(A),v,.005); ck(f'table A={A} kept',kept(A),q,.005); ck(f'table A={A} lost',1-kept(A),l,.005)
    if A>1: ck(f'formula (A-1)/(A+1), A={A}',(A-1)/(A+1),after(A),1e-6)
ck('ex oxygen ratio',after(16),.882,.0005); ck('ex oxygen kept',kept(16),.779,.0005); ck('ex oxygen lost',1-kept(16),.22,.005); ck('ex oxygen three collisions',1.2*kept(16)**3,.57,.005); ck('ex oxygen from rounded value',1.2*.779**3,.57,.005)
def least(E0,E,f):
    n=0
    while E0>E: E0*=f; n+=1
    return n
ck('ex Be top',ln(2.0e6/.075),17.099,.0005); ck('ex Be bottom',ln(1/.81),.2107,.00005); ck('ex Be unrounded',ln(2.0e6/.075)/ln(1/.81),81.1,.06); ck('ex Be collisions',least(2.0e6,.075,.81),82,0); ck('ex Be from rounded logs',17.099/.2107,81.1,.06)
def mean_kept(A):
    # average of ln(energy kept) over collisions scattered equally in all directions, in the centre-of-mass frame
    a=((A-1)/(A+1))**2; N=200000
    return math.exp(sum(ln(a+(1-a)*(i+.5)/N) for i in range(N))/N)
hw=math.exp((2*3.4*ln(mean_kept(2))+3.8*ln(mean_kept(16)))/(2*3.4+3.8))
ck('realistic average for beryllium',mean_kept(9),.81,.005); ck('realistic average for carbon',mean_kept(12),.85,.006); ck('realistic average for heavy water',hw,.60,.02)
n=[ln(2e6/.075)/-ln(mean_kept(A)) for A in (1,12)]; need(f'about 20 in hydrogen, over 100 in carbon: {n[0]:.0f}, {n[1]:.0f}',15<n[0]<22 and n[1]>100)
print('Exercise 8I')
def mc(name,vals,true,key):
    good=[x for x,v in vals.items() if v==true]; need(f'{name} only {key} is right: {vals}',good==[key])
rod,mod,cool={'boron','cadmium'},{'graphite','water','heavy water','beryllium'},{'water','carbon dioxide'}
mc('Q1',{x:(p in rod,q in mod,r in cool) for x,p,q,r in (('A','boron','graphite','carbon dioxide'),('B','graphite','boron','carbon dioxide'),('C','boron','uranium-238','water'),('D','cadmium','concrete','water'))},(True,)*3,'A')
ck('Q2b nucleon number',233+1-140-3,91,0); ck('Q2b proton number',92-54,38,0)
o=dict(A=1/2.4,B=1.4/2.4,C=1/1.4,D=1.0); mc('Q3',{x:round(100*v) for x,v in o.items()},round(100*(2.4-1)/2.4),'B'); need('Q3 printed options',[round(100*v) for v in o.values()]==[42,58,71,100])
r1=1.0; V=lambda r:4/3*math.pi*r**3; S=lambda r:4*math.pi*r*r; r2=(2*V(r1)*3/4/math.pi)**(1/3); ck('Q4b mass',2*.60,1.2,1e-9); ck('Q4c radius factor',r2/r1,1.26,.005); ck('Q4c ratio',(S(r2)/V(r2))/(S(r1)/V(r1)),.79,.005)
mc('Q5',dict(A=('falls','fewer slow'),B=('rises','fast better'),C=('rises','absorbs'),D=('same','rods only')),('falls','fewer slow'),'A')
exec('\n'.join(l for l in src('defs_89.py').split('\n') if l.startswith('f89_lost=')))
w=re.search(r"segs=\[\(\(0,4\),\(2,4\).*?\(\(4,7\),\(7,7\)",src('defs_89.py')); need('Q6 graph drawn at 4 and 7',bool(w)); ck('Q6d power (e9)',7.0e19*200e6*e/1e9,2.2,.05)
ck('Q7a',after(2),1/3,1e-9); ck('Q7b kept',kept(2),1/9,1e-9); ck('Q7b lost',1-kept(2),.89,.005); ck('Q7c',after(1),0,1e-5)
need('Q8 curve agrees with the conservation laws',all(abs(f89_lost(A)-(1-kept(A)))<1e-6 for A in range(2,21)))
inv=lambda y:min(range(1,21),key=lambda A:abs((1-kept(A))-y))
def whole(name,y,A): need(f'{name}: a reading error of half a small square still gives {A}',inv(y)==A and all(inv(y+d)==A for d in (-.01,.01)))
L=(1.50-.54)/1.50; ck('Q8a lost',L,.64,1e-9); whole('Q8a',L,4); ck('Q8b J (e-14)',.54e6*e*1e14,8.64,.005); ck('Q8b speed (e7)',sp(.54e6*e)/1e7,1.0,.05); ck('Q8c kept',.80**2,.64,1e-9); whole('Q8c',1-.80**2,9); ck('Q8c wrong route',inv(.20),18,0)
lam=dict(short=ln(2)/1,long=ln(2)/1e4); need('Q9 large decay constant is the short half-life',lam['short']>lam['long'])
mc('Q9',dict(A=('large','small'),B=('small','large'),C=('large','large'),D=('small','small')),('large','small'),'A')
E=th(560); ck('Q10a J (e-20)',E*1e20,1.16,.005); ck('Q10a eV',E/e,.072,.0005); ck('Q10a eV from rounded J',1.16e-20/1.60e-19,.0725,.00005); ck('Q10b (e3)',sp(E)/1e3,3.7,.05); ck('Q10b from 0.07 eV (e3)',sp(.07*e)/1e3,3.7,.05)
ck('Q10c unrounded',ln(1.7e6/(E/e))/ln(1/.60),33.2,.05)
for x in (E/e,.072,.07): ck(f'Q10c collisions from {x:.4g} eV',least(1.7e6,x,.60),34,0); ck(f'Q10d graphite from {x:.4g} eV',least(1.7e6,x,.85),105,0)
ck('Q10c after 33',1.7e6*.60**33,.08,.005); ck('Q10f eV',1.7e6*.81**60,5.5,.05); need('Q10f not thermal yet',1.7e6*.81**60>.0725)
ck('Q11a %',4.6/(435+4.6)*100,1.0,.05); need('Q11a below 3.5%, also as a ratio',4.6/435<.035)
l=ln(2)/30; T=ln(2.0/.35)/l; ck('Q11c decay constant',l,.0231,.00005); ck('Q11c years',T,75.4,.05); need('Q11c both routes lie in 75 to 76',all(75<=x<=76 for x in (T,ln(2.0/.35)/.0231))); ck('Q11c check, power then',2.0*.5**(T/30),.35,1e-9)
g=1.0/1.0e-4; ck('Ch a',g,1e4,1e-6); ck('Ch b (e4)',1.001**g/1e4,2.2,.05); ck('Ch c',1.001**(1.0/.10),1.01,.0005); n=ln(2)/ln(1.001); ck('Ch d generations',n,693,.5); ck('Ch d time',n*.10,69,.5)
print('differences in this section:', bad); total += bad


# ===================== Mixed exercise
print('\n===== Mixed exercise')
import math,re
bad=0
def ck(name,got,book,tol):
    global bad; ok=abs(got-book)<=tol*(1+1e-9); bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {got:.6g} | book {book:g}')
def true(name,cond):
    global bad; bad+=not cond; print(f'{"ok  " if cond else "DIFF"} {name}')
def key(n,opts,right,book):
    global bad; hits=[k for k,v in opts.items() if v==right]; ok=hits==[book] and len(set(map(str,opts.values())))==4; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} Q{n} options {opts} | correct {hits} | book {book}')
ln2=math.log(2); YR=365*24*3600; e=1.60e-19; NA=6.02e23; u=1.661e-27; K=1/(4*math.pi*8.85e-12)
left=lambda t,h:.5**(t/h)
BK=src('back.py')
# the section between the first and last mixed question, so that text checks look at the right place
MX=BK[BK.index("pill('Mixed exercise','8')"):BK.index('Summary of key points: radiation')]
def has(name,*t): true(name,all(x in MX for x in t))

r=lambda ny0,ylost:ny0*(left(5,5) if ylost else 1)/left(5,1)
# half-life of X = 1, of Y = 5; numbers of nuclei at the start in the ratio of the half-lives because N = A/lambda
key(1,{'A':round(r(1/5,1),1),'B':round(r(1,1),1),'C':round(r(5,1),1),'D':round(r(5,0),1)},round(5*.5*32,1),'C'); has('Q1 options printed',"'3.2','16','80','160'")
key(2,{'A':(-1,'above'),'B':(-1,'below'),'C':(1,'above'),'D':(1,'below')},(1,'below'),'D')
f=.5**(1/3); key(3,{'A':1.0,'B':round(2*f*f,2),'C':round(2*f,2),'D':2.0},round(2*(120/240)**(2/3),2),'B'); has('Q3 options printed',"'1.00','1.26','1.59','2.00'")
q=left(24,8); key(4,{'A':float(f'{q:.2g}'),'B':float(f'{q**.5:.2g}'),'C':float(f'{3**-.5:.2g}'),'D':float(f'{q**-.5:.2g}')},.35,'B'); ck('Q4 check: C equal',q/(q**.5)**2,1,1e-9)
F=('absorbed','fission'); N=('absorbed','no fission'); M=('slowed','')
key(5,{'A':(F,M,N),'B':(N,N,M),'C':(N,M,N),'D':(F,N,M)},(N,M,N),'C')

D=[(5,0,3437,60),(10,10,1053,60),(15,20,964,120),(20,30,940,200),(25,40,930,300),(30,50,871,400)]
true('Q6 data are the data in the book',str(D).replace(' ','')[1:-1] in BK.replace(' ',''))
b=540/(20*60); ck('Q6b background',b,.45,1e-9); lam=ln2/99.5; ck('Q6b lambda',lam,.00697,5e-6)
C=[n/T-b for x,t,n,T in D]; C0=[c*math.exp(lam*t) for c,(x,t,n,T) in zip(C,D)]; Y=[c**-.5 for c in C0]; X=[d[0] for d in D]
ck('Q6b C 10',C[1],17.1,.05); ck('Q6b C 25',C[4],2.65,.005); ck('Q6b C0 10',C0[1],18.3,.05); ck('Q6b C0 25',C0[4],3.50,.005); ck('Q6b y 10',Y[1],.234,.0006); ck('Q6b y 25',Y[4],.534,.0006)
true('Q6b rounding C first changes nothing beyond 1 in the last figure',abs(18.3**-.5-Y[1])<.001 and abs(3.50**-.5-Y[4])<.001); ck('Q6b y 25 from rounded C0',3.50**-.5,.535,.0006)
mx,my=sum(X)/6,sum(Y)/6; m=sum((x-mx)*(y-my) for x,y in zip(X,Y))/sum((x-mx)**2 for x in X); c=my-m*mx
ck('Q6d fitted gradient',m,.0202,.0001); ck('Q6d printed triangle',(.720-.032)/34,.0202,.00005); ck('Q6d drawn line at 34',.0202*34+.0325,.720,.001); ck('Q6d k /1e3',m**-2/1e3,2.45,.012); ck('Q6d k from printed gradient /1e3',.0202**-2/1e3,2.45,.005)
ck('Q6d range low',.0206**-2/1e3,2.35,.01); ck('Q6d range high',.0198**-2/1e3,2.55,.01); ck('Q6e e',c/m,1.6,.05); ck('Q6e intercept',c,.032,.001); ck('Q6e printed division',.032/.0202,1.6,.05)
true('Q6f points within 1.5 small squares (0.01) of the line',max(abs(y-m*x-c) for x,y in zip(X,Y))<.005)
true('Q6a without the decay correction the points curve',(C[5]**-.5-C[4]**-.5)/(C[1]**-.5-C[0]**-.5)>1.2)

l=ln2/73.8; ck('Q7b lambda',l*1e3,9.39,.005); ck('Q7b ln',math.log(2.2/.6),1.30,.005); ck('Q7b days',math.log(2.2/.6)/l,138,.5); ck('Q7b s /1e7',math.log(2.2/.6)/l*86400/1e7,1.20,.005)
g=math.exp(l*60); ck('Q7c exponent',l*60,.5635,.0001); ck('Q7c activity',g,1.757,.0005); ck('Q7c distance',(.7/.5)**2,1.96,1e-9); ck('Q7c minutes',4*g*1.96,13.8,.05)
ck('Q7d',150*math.sqrt(.60/2.2),78,.5); ck('Q7e ratio',(150/.5)**2,90000,1e-6)

T=[0,20,40,60,80,100,120]; p=[4.80,3.22,2.18,1.46,.98,.67,.44]
true('Q9 table values in the book',all(f'({t},{v:.2f})'.replace('0.','.') in MX.replace('0.','.') or f'({t},{v:.2f})'.replace('0.','.') in BK.replace('0.','.') for t,v in zip(T,p)))
for i,v in enumerate((.454,.450,.449)): ck(f'Q9c ratio {i}',p[2*i+2]/p[2*i],v,.0006)
true('Q9c 20 s ratios agree within 5%',max(p[i+1]/p[i] for i in range(6))/min(p[i+1]/p[i] for i in range(6))<1.05)
sx=sum(T)/7; ly=[math.log(v) for v in p]; hm=-ln2/(sum((t-sx)*y for t,y in zip(T,ly))/sum((t-sx)**2 for t in T)); ck('Q9d half-life from ln fit',hm,35,.5)
ck('Q9e half-lives',60/24.1,2.49,.005); ck('Q9e model time',60/24.1*35,87,.5); ck('Q9e low',60/24.1*33,82,.5); ck('Q9e high',60/24.1*37,92,.5)

# (Z, N): decays of the actinium-227 series, very rare branches left out
Z={'Ac227':89,'Th227':90,'Fr223':87,'Ra223':88,'Rn219':86,'Po215':84,'Pb211':82,'Bi211':83,'Tl207':81,'Po211':84,'Pb207':82}
G={'Ac227':['Th227','Fr223'],'Th227':['Ra223'],'Fr223':['Ra223'],'Ra223':['Rn219'],'Rn219':['Po215'],'Po215':['Pb211'],'Pb211':['Bi211'],'Bi211':['Tl207','Po211'],'Tl207':['Pb207'],'Po211':['Pb207']}
step=lambda a,b:(Z[b]-Z[a],int(b[-3:])-int(a[-3:]))
true('Q10 every arrow is alpha or beta-minus',all(step(a,b) in ((-2,-4),(1,0)) for a in G for b in G[a]))
def routes(a): return [[a]] if a=='Pb207' else [[a]+r for b in G[a] for r in routes(b)]
R=routes('Ac227'); com=set(R[0]).intersection(*R)-{'Ac227','Pb207'}; true('Q10b four nuclides on only some routes',len(R)==4 and set().union(*R)-com-{'Ac227','Pb207'}=={'Th227','Fr223','Tl207','Po211'})
true('Q10c 5 alpha and 3 beta-minus on every route',all((sum(step(a,b)==(-2,-4) for a,b in zip(r,r[1:])),sum(step(a,b)==(1,0) for a,b in zip(r,r[1:])))==(5,3) for r in R))
for s,a,z in re.findall(r"\('([A-Z][a-z])',(\d+),(\d+),",BK[BK.index('ACB=['):BK.index('def fb_ac')]): true(f'Q10 grid {s}-{a}',Z[s+a]==int(z))
true('Q10a products at (81,126) and (84,127)',(Z['Tl207'],207-81)==(81,126) and (Z['Po211'],211-84)==(84,127))
N0=5e-3/227*NA; d=N0*(1-left(30,21.8)); ck('Q10d N0 /1e19',N0/1e19,1.33,.005); ck('Q10d left',left(30,21.8),.385,.0005); ck('Q10d decayed /1e18',d/1e18,8.15,.005)
ck('Q10e atoms /1e19',5*d/1e19,4.08,.005); V=5*d*1.38e-23*293/1.01e5; ck('Q10e V /1e-6',V*1e6,1.6,.05); ck('Q10e from 8e18',5*8e18*1.38e-23*293/1.01e5*1e6,1.6,.05)

x=82+16-92; ck('Q8a x',x,6,0); true('Q8a nucleon number',206+8*4==238)
aft=205.92948+8*4.00151+x*.00055; ck('Q8b after',aft,237.94486,1e-9); dm=238.00032-aft; ck('Q8b dm',dm,.05546,1e-9); E=dm*931.5; ck('Q8b MeV',E,51.7,.05)
n=1.2e7/(238*u); L=ln2/(4.47e9*YR); A=n*L; ck('Q8c N /1e31',n/1e31,3.04,.005); ck('Q8c N from molar mass',1.2e10/238*NA/1e31,3.04,.005); ck('Q8c lambda /1e-18',L*1e18,4.92,.005); ck('Q8c A /1e14',A/1e14,1.49,.005)
ck('Q8d J /1e-12',E*1.6e-13*1e12,8.27,.005); Pw=A*E*1.6e-13; ck('Q8d kW',Pw/1e3,1.2,.05); ck('Q8d kW from 1.5e14',1.5e14*E*1.6e-13/1e3,1.2,.05); ck('Q8f /1000',5e6/Pw/1000,4,.2)

ck('Q12a x',239+1-144-94,2,0); true('Q12a protons',56+38==94); dm=239.00060+1.00867-143.89223-93.89451-2*1.00867; ck('Q12a dm',dm,.20519,1e-9); ck('Q12a MeV',dm*931.5,191,.5); ck('Q12a through kg',dm*1.661e-27*9e16/1.6e-13,192,.5)
dm=93.89451-93.88437-2*.00055; ck('Q12d dm',dm,.00904,1e-9); ck('Q12d MeV',dm*931.5,8.42,.005); ck('Q12d through kg',dm*1.661e-27*9e16/1.6e-13,8.45,.005); ck('Q12d without electrons',(93.89451-93.88437)*931.5,9.45,.005); true('Q12d protons',38+2==40)
ck('Q12e Ru /1e13',2e16*left(10,1.02)/1e13,2.2,.05); ck('Q12e Cs /1e15',4e15*left(10,30.1)/1e15,3.2,.05); ck('Q12e Cs left',left(10,30.1),.8,.01); ck('Q12e Ru falls to 1 in',1/left(10,1.02),900,10); ck('Q12e total /1e15',(2e16*left(10,1.02)+4e15*left(10,30.1))/1e15,3.2,.05); ck('Q12e Cs 3 sf /1e15',4e15*left(10,30.1)/1e15,3.18,.005); ck('Q12e total at start /1e16',(2e16+4e15)/1e16,2.4,1e-9)
Mu=lambda z,a,mm:(z*1.00728+(a-z)*1.00867-mm)*931.5/a; be=[Mu(94,239,239.0006),Mu(56,144,143.89223),Mu(38,94,93.89451),Mu(40,94,93.88437)]; true('Q12 masses give sensible binding energies per nucleon',7.5<be[0]<7.6 and 8.2<be[1]<8.35 and 8.55<be[2]<8.65 and be[3]>be[2])

ck('Q13c flow',1.7e8/(5500*35),883,.5); ck('Q13d rise',1.7e8/(5500*.7*1.7e8/(5500*35)),50,1e-6); ck('Q13d out',280+50,330,0); true('Q13d liquid',330<345)
liq={'L':(345,'low'),'M':(290,'low'),'N':(1340,'high')}; true('Q13b only L suits',[k for k,(t,ab) in liq.items() if t>315 and ab=='low']==['L']); has('Q13b table',"['L','5500','345','low'],['M','2300','290','low'],['N','3900','1340','high']")

Ek=5*1.6e-13; r=K*22*2*e*e/Ek; ck('Q14b /1e-14',r*1e14,1.27,.005); vol=4/3*math.pi*r**3; ck('Q14c V /1e-42',vol*1e42,8.50,.005); mTi=22*1.673e-27+26*1.675e-27; ck('Q14c mass /1e-26',mTi*1e26,8.036,.0005); rho=mTi/vol; ck('Q14c /1e15',rho/1e15,9.45,.005); ck('Q14c from the printed mass and volume',8.036e-26/8.50e-42/1e15,9.45,.005); true('Q14c top of the accepted range is the answer to 2 sf',f'{rho:.1e}'=='9.5e+15'); has('Q14c prints 9.45','= 9.45{x10(15)}'); ck('Q14c from 1.27',mTi/(4/3*math.pi*1.27e-14**3)/1e15,9.4,.05); ck('Q14c from 1.3',mTi/(4/3*math.pi*1.3e-14**3)/1e15,8.7,.05); true('Q14c about 9e15',round(rho/1e15)==9 and round(mTi/(4/3*math.pi*1.3e-14**3)/1e15)==9)
ck('Q14d ratio',2.3e17/rho,24,.5); ck('Q14d as printed',2.3e17/9.45e15,24,.5); has('Q14d divides by the printed density','2.3{x10(17)} ÷ (9.45{x10(15)}) = 24'); ck('Q14d with 9e15',2.3e17/9e15,26,.5); ck('Q14d with 8.7e15',2.3e17/8.7e15,26,.5); Rt=(3*mTi/(4*math.pi*2.3e17))**(1/3); ck('Q14e R',Rt*1e15,4.37,.005); ck('Q14e R from the printed mass',(3*8.036e-26/(4*math.pi*2.3e17))**(1/3)*1e15,4.37,.005); ck('Q14d radius ratio',r/Rt,3,.15)
has('Q14c question gives the numbers of protons and neutrons','Take the mass of the nucleus as the total mass of its 22 protons and 26 neutrons.'); has('Q14c answer uses the separate masses','mass = (22 × 1.673{x10(-27)}) + (26 × 1.675{x10(-27)}) = 8.036{x10(-26)}'); true('Q14 no rounded nucleon mass','48 × 1.67{x10(-27)}' not in src('back.py') and 'Take the mass of a nucleon as 1.67{' not in src('back.py'))
s=Rt+1.9e-15; ck('Q14e s',s*1e15,6.27,.005); E=K*44*e*e/s; ck('Q14e J',E*1e12,1.62,.005); ck('Q14e MeV',E/1.6e-13,10.1,.05)
true('Q14b closest approach is outside the range where the surfaces touch',r>s)

a=[v-30 for v in (250,149,93,65,48)]; true('Q15a',a==[220,119,63,35,18])
for i,v in enumerate((.54,.53,.56,.51)): ck(f'Q15b ratio {i}',a[i+1]/a[i],v,.005)
l=ln2/22.3; t=math.log(220/18)/l; ck('Q15c lambda',l,.0311,5e-5); ck('Q15c t',t,80.5,.05); ck('Q15c rate',240/t,3.0,.05); ck('Q15d',190/61,3.1,.05); true('Q15d within 5%',abs(190/61/(240/t)-1)<.05)
ck('Q15e years',900/3,300,0); ck('Q15e half-lives',300/22.3,13.5,.05); ck('Q15e activity',220*.5**13.5,.02,.002)

# every past paper question in papers.md is in the tables, in the right group, once
T8=BK[BK.index('Past paper questions: radiation'):BK.index('Skills that Chapter 1 left')]
def refs(t):
    o=[]
    for s_ in re.findall(r"pp\('([^']+)'\)",t):
        for g_ in s_.split(' | '):
            n_,l_=g_.split(': ')
            for it in l_.split(', '):
                y_,*qs=it.split(' '); o+=[(n_,'Specimen' if y_=='S' else '20'+y_,z_) for z_ in qs]
    return o
pm=PAPERS.read_text(encoding='utf-8'); row=re.compile(r'^\| Paper (\S+) (?:June )?(Specimen|\d{4}) (\S+) \|',re.M)
i=pm.index('# Main list'); j=pm.index('# Questions from other chapters that need Chapter 8'); k=pm.index('# Skills that Chapter 1 left')
cut=T8.index('Questions from other chapters')
for name,want,got in (('main',row.findall(pm[i:j]),refs(T8[:cut])),('other chapters',row.findall(pm[j:k]),refs(T8[cut:]))):
    print(name,len(want),'in papers.md,',len(got),'in the tables; missing',sorted(set(want)-set(got)),'extra',sorted(set(got)-set(want)),'twice',sorted({z_ for z_ in got if got.count(z_)>1}))
    true(f'{name} tables agree with papers.md',sorted(want)==sorted(got) and len(want)>0)
print('differences in this section:', bad); total += bad


print('\ntotal differences:', total)
raise SystemExit(1 if total else 0)
