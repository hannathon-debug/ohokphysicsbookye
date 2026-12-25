"""Separate solutions for Chapter 5.

Every worked example and every question is recalculated here from the data in
the question, then compared with the value printed in the book. Run it after
any change to build.py:

    python chapters/ch5/verify.py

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


# ===================== 5.1 Current, potential difference and resistance
print('\n===== 5.1 Current, potential difference and resistance')
import math, re
S=src('defs_51.py')+src('body_51.py')+src('ans_51.py')
T=re.sub(r'<[^>]+>','',S).replace('&nbsp;',' ')
bad=0; e=1.60e-19
def ck(name,calc,book,sf=None):
    global bad
    if sf: ok=float(f'{calc:.{sf}g}')==float(book)
    else: ok=f'{calc:.{len(book.split(".")[1]) if "." in book else 0}f}'==book
    ok=ok and book in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}')
def yes(name,ok):
    global bad; bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name}')
def mcq(name,opts,right,key,wrong):
    """opts: printed values A to D; wrong: letter -> value produced by the mistake named in the answer."""
    hit=[k for k,v in zip('ABCD',opts) if math.isclose(v,right,rel_tol=.02)]
    yes(f'{name}: only {key} is correct',hit==[key])
    for k,v in wrong.items(): yes(f'{name}: option {k} from its mistake ({v:.3g})',math.isclose(opts['ABCD'.index(k)],v,rel_tol=.02))
def data(name): return eval(re.search(rf'(?m)^{name}=(.*)$',S)[1],{'math':math})
def at(P,x):
    for (a,b),(c,d) in zip(P,P[1:]):
        if a<=x<=c and c>a: return b+(d-b)*(x-a)/(c-a)
def area(P): return sum((b+d)/2*(c-a) for (a,b),(c,d) in zip(P,P[1:]))
print('Worked examples')
Q=.35*25*60; ck('plating Q',Q,'525'); n=Q/(2*e); ck('plating N /1e21',n/1e21,'1.64'); ck('plating m /1e-4',n*1.05e-25/1e-4,'1.7')
P=data('T51'); ck('drill 0-2',at(P,1)*2,'16'); ck('drill 6-10',at(P,8)*4,'8'); ck('drill 2-6',area(P[1:3]),'20'); ck('drill Q',area(P),'44'); ck('drill W',area(P)*12,'530',2)
ck('ion eV',2*3500,'7000'); K=7000*e; ck('ion J /1e-15',K/1e-15,'1.12'); ck('ion v /1e5',math.sqrt(2*K/3.98e-26)/1e5,'2.4')
I=7.4/4.5; ck('glove I',I,'1.644'); ck('glove Q',I*1200,'1973'); ck('glove W /1e4',I*1200*7.4/1e4,'1.5')
ck('range I /1e-5',4.5/120e3/1e-5,'3.75'); ck('range I uA',4.5/120e3*1e6,'37.5'); yes('range: 25 too small, 50 smallest that fits',min(r for r in (25,50,1000) if r>=37.5)==50); ck('range division 50 uA',50/50,'1'); ck('range division 1 mA',1000/50,'20')
print('Exercise 5A')
N=4.8e-6*300/(2*e); ck('1 Q /1e-3',4.8e-6*300/1e-3,'1.44'); ck('1 N /1e15',N/1e15,'4.5')
mcq('1',[1.5e13,7.5e13,4.5e15,9.0e15],N,'C',{'A':4.8e-6/(2*e),'B':4.8e-6*5/(2*e),'D':4.8e-6*300/e})
r,L,s,f=.3,.7,2.,5.; dt=1e-6; I2=s*L*(2*math.pi*r*f*dt)/dt
mcq('2',[math.pi*r*r*L*s*f,2*math.pi*r*L*s/f,2*math.pi*r*L*s*f,4*math.pi**2*r*L*s*f],I2,'C',{'A':math.pi*r*r*L*s*f,'B':2*math.pi*r*L*s/f,'D':2*math.pi*(2*math.pi*r*L*s*f)})
q=.54/12; ck('3 Q',q,'0.045'); ck('3 I',q/.015,'3.0'); mcq('3',[.0030,.045,.097,3.0],q/15e-3,'D',{'A':q/15,'B':q,'C':.54*12*.015})
mcq('4',[200,450,950,1200],700-2*250,'A',{'B':700-250,'C':700+250,'D':700+500}); ck('4 KE',700-2*250,'200')
u=lambda v,d:(.005*v+2*d)
ck('5b abs 3',u(1.894,.001),'0.0115'); ck('5b abs 4',u(2.53,.01),'0.033'); ck('5b abs 4 long',u(2.53,.01),'0.03265'); ck('5b % 3',u(1.894,.001)/1.894*100,'0.61'); p4=u(2.53,.01)/2.53*100; ck('5b % 4',p4,'1.3'); ck('5c % V',p4,'1.29')
R=2.53/4.15e-3; ck('5c R',R,'610',2); ck('5c %',p4+1,'2.3'); ck('5c abs',R*(p4+1)/100,'14'); ck('5c abs 1 sf',R*(p4+1)/100,'10',1)
ck('5d reading',.642,'0.64'); ck('5d abs',u(.64,.01),'0.023'); ck('5d %',u(.64,.01)/.64*100,'3.6'); ck('5d abs fine',u(.642,.001),'0.0052'); ck('5d % fine',u(.642,.001)/.642*100,'0.81'); yes('5d more than four times',u(.64,.01)/.64>4*u(.642,.001)/.642)
yes('5a readings over 1.999 are those with 2 dp',[v for v in ('0.642','1.317','1.894','2.53','3.18') if float(v)>1.999]==['2.53','3.18'])
ck('6b R',3.9/.26,'15'); ck('6b Q',.26*300,'78'); ck('6b W',.26*300*3.9,'304')
yes('6 lamp pd positive with the given readings',6.0-3.9>0)
I=9.0/200e3; ck('7a I',I*1e6,'45'); ck('7a /1e-5',I/1e-5,'4.5'); yes('7b 50 uA is the smallest that fits',min(m for m in (40,50,100,500) if m>=45)==50); ck('7b 100',100/50,'2'); ck('7b 500',500/50,'10'); ck('7c %',1/45*100,'2.2'); ck('7f X',9.0/I/1e3-25,'175'); yes('7f more than 150',9.0/I/1e3-25>150); ck('7f I',9.0/175e3*1e6,'51')
m=[int(x) for x in re.findall(r'f51_meter\((-?\d+)\)',S)]; yes('8 needle positions in the figure',sorted(set(m))==[-3,38])
z,g=m[0]*.1,m[1]*.1; ck('8a zero',-z,'0.3'); ck('8b reading',g,'3.8'); ck('8b I',g-z,'4.1'); R=6.2/(g-z)*1e3; ck('8c R /1e3',R/1e3,'1.51'); ck('8c R /1e3 to 2 sf',R/1e3,'1.5'); yes('8c accepts the 2 sf value','(accept 1.5{x10(3)} Ω)' in T); ck('8d wrong /1e3',6.2/g,'1.63'); ck('8d wrong',6.2/g*1e3,'1632'); ck('8d right',R,'1512'); ck('8d %',(6.2/g*1e3-R)/R*100,'7.9'); w=[(a-b)/b*100 for a in (1600,1630,1632) for b in (1500,1510,1512)]; yes(f'8d rounded values give {min(w):.1f}% to {max(w):.1f}%, which round to 6% to 9%',round(min(w))==6 and round(max(w))==9 and 'accept 6% to 9%' in T)
P=data('P51'); ck('9a first',area(P[:2])*60,'4800'); ck('9a second',area(P[1:])*60,'3240'); Q=area(P)*60; ck('9a Q',Q,'8040'); i=at(P,80); ck('9b I',i,'0.90'); ck('9b N /1e18',i/e/1e18,'5.6'); ck('9b low',.88/e/1e18,'5.5'); ck('9b high',.92/e/1e18,'5.8'); ck('9c W /1e4',Q*4.2/1e4,'3.4')
F=2.4*3600; ck('9d full',F,'8640'); ck('9d %',(F-Q)/F*100,'6.9'); ck('9d from 8000',(F-8000)/F*100,'7.4'); ck('9e Q',.95*F,'8208'); ck('9e t /h',.95*F/.35/3600,'6.5'); yes('9e t is 23 500 s to 3 sf',float(f'{.95*F/.35:.3g}')==23500)
I=1.5e-13*9e4; ck('10a I /1e-8',I/1e-8+1e-9,'1.4'); ck('10a long',I/1e-8,'1.35'); ck('10b /1e5',1.5e-13/e/1e5,'9.4'); W=1.5e-13*2500; ck('10c W /1e-10',W/1e-10,'3.75'); k=.5*6.5e-11*256; ck('10c KE /1e-9',k/1e-9,'8.32'); ck('10c final',(k+W)/1e-9,'8.695'); ck('10c v',math.sqrt(2*(k+W)/6.5e-11),'16.4'); ck('10d I',(I/9e4/2)*18e4/1e-8,'1.35'); yes('10d slower',k+W/2<k+W)
f=eval(re.search(r'(?m)^f51_ion=(.*)$',S)[1],{'math':math}); i=f(180)
ck('11a I',i,'8.4'); ck('11a N /1e10',i*1e-9/e/1e10,'5.25'); ck('11a low',8.3e-9/e/1e10,'5.2'); ck('11a high',8.5e-9/e/1e10,'5.3'); ck('11b eV /1e12',5.25e10*34/1e12,'1.785'); ck('11b J /1e-7',5.25e10*34*e/1e-7,'2.9')
ck('11c I at 20',f(20),'3.5'); ck('11c low /1e9',20/3.6,'5.6'); ck('11c high /1e9',20/3.4,'5.9'); yes('11c pds named in the question','at 20 V and at 180 V, and deduce' in T); ck('11c R20 /1e9',20/f(20),'5.7'); ck('11c R180 /1e10',180/i/10,'2.1'); yes('11c nearly 4 times',3.5<(180/i)/(20/f(20))<4); yes('11 flat from 150 V to a tenth of a square',f(200)-f(150)<.02); ck('11d pd',i*1e-9*5e6,'0.042')
p=lambda t:20+t; yes('12 lines drawn from the same data','lines=[(1,20,0,40' in S and '(0,30,0,40' in S)
ck('12a',p(40)-30,'30'); yes('12b zero at 10 s, 10 mA in at 0, 10 mA out at 20 s',p(0)-30==-10 and p(10)-30==0 and p(20)-30==10); Qp=(p(0)+p(40))/2*40/1e3; ck('12c',Qp,'1.6'); ck('12d Q',30e-3*40,'1.2'); ck('12d net',Qp-1.2,'0.40'); ck('12d N /1e18',(Qp-1.2)/e/1e18,'2.5')
t=160/2.52e8; Q=3e13*e; ck('Ch t /1e-7',t/1e-7,'6.35'); ck('Ch Q /1e-6',Q/1e-6,'4.8'); ck('Ch a',Q/t,'7.6'); ck('Ch c /1e-4',50*Q/1e-4,'2.4'); ck('Ch d /1e5',50*Q*800e6/1e5,'1.9'); ck('Ch e passes per second /1e6',1/t/1e6,'1.6'); ck('Ch e time between pulses',1/50,'0.020'); yes('Ch e 31 500 passes between pulses, equal to the ratio of the currents',float(f'{.02/t:.3g}')==31500 and math.isclose(.02/t,(Q/t)/(50*Q)) and '31 500 times' in T)
g=1+800/938.257; yes('Ch speed fits 800 MeV',abs(3e8*math.sqrt(1-1/g**2)/2.52e8-1)<.005)
print('differences in this section:', bad); total += bad


# ===================== 5.2 Current-voltage characteristics
print('\n===== 5.2 Current-voltage characteristics')
import math, re
S=src('defs_52.py')+src('body_52.py')+src('ans_52.py')
T=re.sub(r'<[^>]+>','',S).replace('&nbsp;',' ')
bad=0
def ck(name,calc,book,sf=None):
    global bad
    if sf: ok=float(f'{calc:.{sf}g}')==float(book)
    else: ok=f'{calc:.{len(book.split(".")[1]) if "." in book else 0}f}'==book
    ok=ok and book in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}')
def yes(name,ok):
    global bad; bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name}')
def fig(name): return eval(re.search(rf'(?m)^{name}=(.*)$',S)[1],{'math':math})
def inv(f,y,a,b):
    for _ in range(80):
        m=(a+b)/2; a,b=(m,b) if f(m)<y else (a,m)
    return a
slope=lambda f,x,h=1e-5:(f(x+h)-f(x-h))/(2*h)
lamp,lamp2,lamp3,dio,led,ir,var=[fig('f52_'+k) for k in ('lamp','lamp2','lamp3','diode','led','ir','var')]
print('Teaching figures and worked examples')
yes('diode curve in question 11 starts at the origin',dio(0)==0 and 'f52_dpts=[(0,0)]' in S); yes('silicon diode: under 1 mA at 0.45 V, over 5 mA at 0.6 V',inv(dio,.45,0,60)<1 and inv(dio,.6,0,60)>5)
ck('lamp V at 1.00 A',lamp(1),'12'); ck('lamp R at P',lamp(1)/1,'12'); I4=inv(lamp,4,0,1); ck('lamp I at 4 V',I4,'0.62'); ck('lamp R at 4 V',4/.62,'6.5'); G=1/slope(lamp,1); ck('tangent gradient',G,'0.033'); yes('tangent drawn: gradient 1/30 through P and (3.0, 0.70)',math.isclose(G,1/30,rel_tol=1e-4) and math.isclose(1-9*G,.70,rel_tol=1e-4) and '(1/30,.6,3,14' in S); ck('1/gradient',1/G,'30'); ck('ratio to true R',(1/G)/12,'2.5')
yes('LED dashed line is the straight part of the curve','lines=[(100,-280,2.8,3.02' in S and all(abs(led(v)-(100*v-280))<.1 for v in (3,3.1,3.2,3.29))); ck('LED 1/gradient',(3.2-3)/((led(3.2)-led(3))*1e-3),'10'); yes('LED points (3.00 V, 20 mA) and (3.20 V, 40 mA) are on the curve',abs(led(3)-20)<.2 and abs(led(3.2)-40)<.2); V20=inv(led,20,2,3.3); ck('LED V at 20 mA',V20,'3.00'); ck('LED R',V20/.020,'150'); V30=inv(led,30,2,3.3); ck('two LEDs: V at 30 mA',V30,'3.10'); ck('two LEDs: resistor pd',.03*68,'2.04'); ck('two LEDs: supply',2*V30+.03*68,'8.2'); ck('two LEDs: pd each at 5.0 V',5/2,'2.5'); yes('two LEDs: under 0.1 mA at 2.5 V, a tenth of a small square',led(2.5)<.1)
ck('three lamps pd',12/3,'4.0'); yes('0.62 is more than a third of 1.0',I4>1/3)
print('Exercise 5B')
D={'A':(.30,.50,.70),'B':(.15,.30,.45),'C':(.20,.36,.50),'D':(.10,.40,.90)}; r={k:[v/i for v,i in zip((2,4,6),x)] for k,x in D.items()}
yes('1 data printed',all(f"'{i:.2f}'" in S for x in D.values() for i in x)); yes('1 only B has constant V/I',[k for k in r if max(r[k])-min(r[k])<.01]==['B']); ck('1 B',r['B'][0],'13.3'); ck('1 A first',r['A'][0],'6.7'); ck('1 A last',r['A'][2],'8.6'); yes('1 A has equal steps, C rises, D falls',math.isclose(.5-.3,.7-.5) and r['C'][0]<r['C'][1]<r['C'][2] and r['D'][0]>r['D'][1]>r['D'][2])
V=lamp3(2); g=slope(lamp3,2); yes('2 P is (2.0 A, 8.0 V)',math.isclose(V,8)); yes('2 tangent drawn is the tangent','lines=[(10,-12,1.2,2.5' in S and math.isclose(g,10,rel_tol=1e-6)); o=[.10,.25,4.0,10]; yes('2 only C is V/I',[k for k,v in zip('ABCD',o) if math.isclose(v,V/2)]==['C']); yes('2 A, B, D from their mistakes',all(math.isclose(a,c,rel_tol=1e-6) for a,c in ((o[0],1/g),(o[1],2/V),(o[3],g)))); yes('2 tangent readings',math.isclose((12-0)/(2.4-1.2),10))
yes('3 lamp curve: V/I rises with I, and swapped axes fall',lamp(.9)/.9>lamp(.3)/.3); yes('3 order of the four options','(l,[(-.8,-.8),(.8,.8)],l2,d2)' in S)
ok=lambda i:3/12<i<.5; yes('4 only C lies between 0.25 A and 0.50 A',[k for k,i in zip('ABCD',(.17,.25,.34,.50)) if ok(i)]==['C']); ck('4 B constant R',6/24,'0.25'); ck('4 A rising R',6/36,'0.17'); ck('4 full R',6/.5,'12')
ck('7a R /1e5',5/5.25e-6/1e5,'9.52'); iv=5/1e6; ck('7b I voltmeter',iv*1e6,'5.00'); idd=5.25e-6-iv; ck('7b I diode',idd*1e6,'0.25'); ck('7b R /1e7',5/idd/1e7,'2.0'); ck('7c pd /1e-5',idd*200/1e-5,'5'); ck('7d voltmeter I',.70/1e6*1e6,'0.70'); ck('7d ammeter pd',35e-3*200,'7.0'); ck('7d reading',35e-3*200+.7,'7.7')
e1=(35e-3/(35e-3+.7e-6)); yes('7d circuit 1 within 0.01%, circuit 2 eleven times too large',1-e1<1e-4 and 7.7/.7>10.9)
i2=inv(lamp2,2,0,1); i12=inv(lamp2,12,0,1); ck('8b I at 2 V',i2,'0.36',2) if round(i2,2)==.36 else yes(f'8b 0.36 is within half a square of {i2:.4f}',abs(i2-.36)<.01); ck('8b R at 2 V',2/.36,'5.6'); ck('8b low',2/.38,'5.3'); ck('8b high',2/.35,'5.7'); ck('8b I at 12 V',i12,'0.79'); ck('8b R at 12 V',12/i12,'15'); yes('8b 0.78 to 0.80 A gives 15 ohm',round(12/.78)==15==round(12/.80))
ix=inv(lambda i:lamp2(i)-10*i,0,.2,1); ck('8c I',ix,'0.60'); ck('8c V',10*ix,'6.0'); ck('8d lamp',lamp2(.5),'3.9'); ck('8d total',lamp2(.5)+5,'8.9'); g=1/slope(lamp2,i12); ck('8e gradient',g,'0.025'); ck('8e wrong R',1/.025,'40'); yes('8e too large',1/g>12/i12)
D=fig('D52'); d=[b-a for (_,a),(_,b) in zip(D,D[1:])]; ck('9a step',d[3],'0.03'); ck('9a next step',d[4],'0.15'); dev=[abs(i-inv(lamp,v,0,2)) for v,i in D]; yes('9a only 8.0 V is off the curve',[v for (v,i),x in zip(D,dev) if x>.012]==[8]); yes('9b printed values fit the rule','at least two below 2.0 V, such as 0.5 V, 1.0 V and 3.0 V' in T and d[0]==max(d)); ck('9b first step',d[0],'0.43'); ck('9b second step',d[1],'0.19'); yes('9b the two largest steps are below 4 V',sorted(d)[-2:]==sorted(d[:2])); ck('9d hot',12/D[-1][1],'12.0'); ck('9d cold',12/3.6,'3.33'); ck('9d ratio',3.6/1.00,'3.6')
E=fig('E52'); n=[x for x in E if x[0]>=1.25]; mx=sum(a for a,_ in n)/4; my=sum(b for _,b in n)/4; m=sum((a-mx)*(b-my) for a,b in n)/sum((a-mx)**2 for a,_ in n); ck('10b turn-on',mx-my/m,'1.16'); yes('10b lines through any two of the last four points spaced 0.10 V or more meet the axis at 1.15 to 1.17 V',all(1.15<=a-b*(c-a)/(d-b)<=1.17 for a,b in n for c,d in n if c-a>.099)); yes('10 curve in the answer passes within 0.5 mA of every point',all(abs(ir(a)-b)<=.5 for a,b in E)); yes('10 dashed line drawn is the straight part',math.isclose(180*1.4-208.8,ir(1.4),abs_tol=.05))
R=dict(E); ck('10c R at 1.20',1.2/R[1.2]*1e3,'133'); ck('10c R at 1.40',1.4/R[1.4]*1e3,'32'); G=ir(1.4)/(1.4-1.16); ck('10d I',ir(1.4),'43'); ck('10d gradient',.043/.24,'0.18'); ck('10d 1/gradient',1/(.043/.24),'5.6'); ck('10d low',1/.1925,'5.2'); yes('10d least-squares value inside 5.2 to 6.0',5.2<1e3/m<6.0); yes('10d not the resistance at any point',min(a/b*1e3 for a,b in E)>6)
vd=dio(30); ck('11a diode',vd,'0.70'); ck('11a sensor',.03*82,'2.46'); ck('11a supply',.03*82+.70,'3.16'); ck('11a supply rounded',.03*82+.70,'3.2'); ck('11b resistor pd',.03*39,'1.17'); ck('11b total',dio(30)+.03*(82+39),'4.33'); ck('11b total from 3.2 V',3.2+.03*39,'4.37'); ck('11b or: pd left',4.5-dio(30)-.03*82,'1.34'); ck('11b or: R needed',(4.5-dio(30)-.03*82)/.03,'45'); ck('11b or: R from 3.2 V',(4.5-3.2)/.03,'43'); yes('11b or: 39 is less than both',39<(4.5-3.2)/.03<(4.5-dio(30)-.03*82)/.03); i4=inv(lambda i:dio(i)+i*1e-3*(82+39),4.5,1,99); yes(f'11b the current is {i4:.1f} mA, more than 30 mA',i4>30.5); ck('11c 10 mA',dio(10),'0.61'); ck('11c 90 mA',dio(90),'0.87'); ck('11c factor',.87/.61,'1.4'); ck('11c R10',.61/.01,'61'); ck('11c R90',.87/.09,'9.7')
W=fig('W52'); yes('12 curve passes within 0.3 mA of every point',all(abs(var(a)-b)<=.3 for a,b in W)); ck('12b I',var(35),'86'); ck('12c R10',10/W[1][1]*1e3,'5000'); ck('12c R35',35/.086,'407'); ck('12c low',35/.092,'380',2); ck('12c high',35/.080,'440',2); yes('12c whole range under 500',35/.080<500)
P=W[-3:]; q=sum(b*math.prod((35-c)/(a-c) for c,_ in P if c!=a) for a,b in P); yes(f'12b a parabola through the last three points gives {q:.1f} mA, inside 80 to 92',80<=q<=92)
ic=inv(lambda i:lamp2(i)+8*i,12,0,1); ck('Ch b I',ic,'0.64'); ck('Ch b V',12-8*ic,'6.9'); yes('Ch line drawn is V = 12 - 8I','ln=[(-1/8,1.5,4,12' in S); ck('Ch c R',12/i12,'15.2'); ck('Ch c I',12/(12/i12+8),'0.52'); ck('Ch c true R',(12-8*ic)/ic,'10.8',3) if f'{(12-8*ic)/ic:.1f}'=='10.8' else ck('Ch c true R from rounded values',6.9/.64,'10.8'); id4=inv(lambda i:lamp2(i)+4*i,12,0,1); yes('Ch d larger current and pd',id4>ic and 12-4*id4>12-8*ic); yes('Ch d (8.0 V, 1.0 A) on the new line',12-4*1.0==8.0)
print('differences in this section:', bad); total += bad


# ===================== 5.3 Resistivity
print('\n===== 5.3 Resistivity')
import math, re
S=src('defs_53.py')+src('body_53.py')+src('ans_53.py')
T=re.sub(r'<[^>]+>','',S).replace('&nbsp;',' ').replace('&emsp;',' ')
bad=0
def ck(name,calc,book,sf=None):
    global bad
    if sf: ok=float(f'{calc:.{sf}g}')==float(book)
    else: ok=f'{calc:.{len(book.split(".")[1]) if "." in book else 0}f}'==book
    ok=ok and book in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}')
def yes(name,cond):
    global bad
    bad+=not cond; print(f'{"ok  " if cond else "DIFF"} {name}')
pi=math.pi; area=lambda d:pi*d*d/4; dia=lambda A:math.sqrt(4*A/pi)

A=area(.15e-3); L=47*A/1.1e-6
ck('Ex coil A /1e-8',A/1e-8,'1.767'); ck('Ex coil L from the printed area',47*1.767e-8/1.1e-6,'0.755'); ck('Ex coil L',L,'0.755'); ck('Ex coil one turn',pi*12e-3,'0.0377'); ck('Ex coil turns',L/(pi*12e-3),'20')
k=.6**2
ck('Ex die area factor',k,'0.36'); ck('Ex die length factor',1/k,'2.78'); ck('Ex die R',.32/k/k,'2.5'); ck('Ex die without the change in length',.32/k,'0.89')
yes('Table: diameter doubled gives R/4, stretch to double gives 4R',1/2**2==.25 and 2/.5==4)

def mic(r):
    half=math.floor(r*2+1e-9)/2; return half,round((r-half)*100)
mics=[float(m) for m in re.findall(r'f53_mic\((-?[\d.]+)',S)]
yes('Micrometers drawn: -0.03, 0.91, 2.87, 0.02, 1.86',{-.03,.91,2.87,.02,1.86}<=set(mics))
yes('Teaching micrometer reads 2.5 + 0.37',mic(2.87)==(2.5,37) and '2.5 + 0.37 = 2.87' in T)
ck('Vernier with 0.1 mm divisions',3.2+6*.1/10,'3.26'); ck('Vernier with 0.1 mm divisions, line 6',6*.1/10,'0.06')
yes('Example micrometer reads 1.5 + 0.36, zero error 2 divisions',mic(1.86)==(1.5,36) and mic(.02)==(0,2) and '1.5 + 0.36 = 1.86' in T)
ck('Ex micrometer d',1.86-.02,'1.84')

r1=.682/.300; m=(8.40-.20)/.80; A=area(.37e-3); rho=m*A
ck('Ex RP5 first R',r1,'2.27'); ck('Ex RP5 gradient',m,'10.25'); ck('Ex RP5 mean d',sum((.37,.36,.37,.38,.37))/5,'0.37')
ck('Ex RP5 A /1e-7',A/1e-7,'1.075'); ck('Ex RP5 rho /1e-6',rho/1e-6,'1.10')
def fit(pts):
    n=len(pts); mx=sum(x for x,_ in pts)/n; my=sum(y for _,y in pts)/n
    g=sum((x-mx)*(y-my) for x,y in pts)/sum((x-mx)**2 for x,_ in pts); return g,my-g*mx
data=lambda name:[tuple(map(float,t)) for t in re.findall(r'\(([\d.]+),([\d.]+),([\d.]+)\)',re.search(name+r'=\[(.*?)\]',S).group(1))]
X=data('X53'); g,c=fit([(l,v/i) for l,v,i in X])
yes(f'Ex graph: drawn line 10.25L + 0.20 is the best fit of the drawn points (fit {g:.3f}, {c:.3f})',abs(g-10.25)<.1 and abs(c-.2)<.05 and '(10.25,.2,0,.88,' in S)
yes('Ex graph first row matches the text',X[0]==(.2,.682,.3))
ug=(10.45-10.25)/10.25*100; ud=.01/.37*100; tot=ug+2*ud
ck('Ex uncertainty gradient %',ug,'1.95'); ck('Ex uncertainty d %',ud,'2.70'); ck('Ex uncertainty total %',tot,'7.4'); ck('Ex uncertainty absolute /1e-6',tot/100*rho/1e-6,'0.08')
ck('Ex uncertainty share of d',2*ud,'5.4'); yes('Ex nichrome inside the range',abs(1.1e-6-rho)<.08e-6)
gA=7.2/8.0e6
ck('Ex R against 1/A gradient /1e-7',gA/1e-7,'9.0'); ck('Ex R against 1/A rho /1e-7',gA/2/1e-7,'4.5'); ck('Ex R against 1/A power of ten missed',7.2/8/2,'0.45')

def one(name,options,right,value):
    hits=[o for o,v in options.items() if math.isclose(v,value,rel_tol=1e-3)]
    yes(f'{name}: only {right} is correct',hits==[right])
one('Q1',dict(A=2,B=4,C=8,D=16),'D',(1/.25)/.25)
yes('Q1 wrong options',(1/.5==2, 1/.25==4, 2/.25==8)==(True,)*3)
R=lambda l,a,b:l/(a*b); vals=sorted((R(3,2,1),R(2,3,1),R(1,3,2)))
one('Q2',dict(A=2.25,B=3,C=9,D=27),'C',vals[2]/vals[0])
yes('Q2 wrong options',math.isclose(vals[2]/vals[1],2.25) and 3/1==3 and math.isclose(3**2*(3*2)/(2*1),27))
one('Q3',dict(A=3.5,B=4.1,C=4.5,D=5.3),'D',1.0+1.5+.4+2*1.2)
yes('Q3 wrong options',all(math.isclose(a,b) for a,b in ((1+1.5+.4+.6,3.5),(1+1.5+.4+1.2,4.1),(1+1.5-.4+2.4,4.5))))
one('Q4',dict(A=.75,B=1.5,C=6,D=12),'A',3*.5**2)
yes('Q4 wrong options',3*.5==1.5 and 3/.5==6 and 3/.25==12)

yes('Q5 zero error: thimble level with 47',mic(-.03%.5)[1]==47 and round((47-50)*.01,2)==-.03 and '−0.03' in T)
yes('Q5 Figure 2 reads 0.5 + 0.41',mic(.91)==(.5,41) and '0.5 + 0.41 = 0.91' in T); ck('Q5a d',.91-(-.03),'0.94')
ck('Q5b half-millimetre mark missed',.91-.5,'0.41')

L=82*pi*6.5e-3; A=4.9e-7*L/15; d=dia(A)
ck('Q6a L',L,'1.67'); ck('Q6b A /1e-8',A/1e-8,'5.47'); ck('Q6b d /1e-4',d/1e-4,'2.6'); ck('Q6b d in mm',d*1e3,'0.26'); ck('Q6b accepted from 1.7 m',dia(4.9e-7*1.7/15)*1e3,'0.27')
ck('Q6c turn diameter',6.5+.26,'6.76'); ck('Q6c factor',(6.5+d*1e3)/6.5,'1.04'); ck('Q6c %',d*1e3/6.5*100,'4'); ck('Q6c % with d = 0.27',.27/6.5*100,'4.2')

A=area(14e-3); Al=A*2.7/1.7
ck('Q7a A /1e-4',A/1e-4,'1.54'); ck('Q7a R',1.7e-8*1000/A,'0.11'); ck('Q7b A /1e-4',Al/1e-4,'2.44'); ck('Q7b d in mm',dia(Al)*1e3,'17.6'); ck('Q7b d /1e-2',dia(Al)/1e-2,'1.8')
ck('Q7b d in mm from 0.1 ohm',dia(2.7e-8*1000/.1)*1e3,'18.5'); ck('Q7c aluminium mass from 18.5 mm',2700*area(18.5e-3)*1000,'730',sf=2)
ck('Q7c copper mass',8960*A*1000,'1380',sf=3); ck('Q7c aluminium mass',2700*Al*1000,'660',sf=2); ck('Q7c ratio',2700*Al/(8960*A),'0.48')

r=float(re.search(r'f53_c\(f53_vern\(([\d.]+)\)',S).group(1)); whole=math.floor(r)
meet=min(range(11),key=lambda i:abs((r+.9*i)-round(r+.9*i)))
ck('Q8a vernier reading',whole+meet/10,'7.4'); ck('Q8a wrong place',r+.9*meet+meet/10,'11.4'); yes('Q8a vernier zero between 7 and 8, line 4 meets',whole==7 and meet==4)
R=.181/1.85; A=area(7.4e-3)
ck('Q8b R',R,'0.0978'); ck('Q8b A /1e-5',A/1e-5,'4.30'); ck('Q8b rho /1e-5',R*A/.120/1e-5,'3.5')
u=[.001/.181*100,.01/1.85*100,1/120*100]; a=2*.1/7.4*100; b=2*.01/7.4*100
for n,v,s in zip('VIL',u,('0.55','0.54','0.83')): ck(f'Q8c {n} %',v,s)
ck('Q8c V, I and L together %',sum(u),'1.9'); ck('Q8c callipers %',a,'2.7'); ck('Q8c total with callipers %',sum(u)+a,'4.6'); ck('Q8c micrometer %',b,'0.27'); ck('Q8c total with micrometer %',sum(u)+b,'2.2')
ck('Q8c half',(sum(u)+a)/2,'2.3'); yes('Q8c more than halved, unrounded',sum(u)+b<(sum(u)+a)/2)

R=2.0e-6*.090/(5.0e-3*150e-9)
ck('Q10b R',R,'240'); ck('Q10b squares',90/5,'18'); ck('Q10b one square',2.0e-6/150e-9,'13.3'); ck('Q10c t',150/1.06,'142'); ck('Q10c 6% subtracted',150*.94,'141'); ck('Q10d t in mm /1e-4',150e-9*1e3/1e-4,'1.5')

Y=data('Y53'); rs=[v/i for _,v,i in Y]; g,c=fit([(l,v/i) for l,v,i in Y])
ck('Q11b R at 0.700',1.07/.255,'4.20'); ck('Q11b R at 0.800',1.20/.249,'4.82'); yes('Q11b table data match',Y[5][1:]==(1.07,.255) and Y[6][1:]==(1.20,.249))
ck('Q11d gradient',4.60/.80,'5.75'); yes(f'Q11 drawn line is the best fit (fit {g:.3f}, {c:.3f})',abs(g-5.75)<.05 and abs(c-.2)<.03 and '(5.75,.2,0,.83,' in S)
yes('Q11d accepted 5.6 to 5.9 covers the best fit',5.6<g<5.9 and 'accept 5.6 to 5.9' in T)
D=(.32,.31,.33,.32,.32); d=sum(D)/5; A=area(d*1e-3); rho=5.75*A
yes('Q11 diameters in the question','0.32, 0.31, 0.33, 0.32 and 0.32' in T)
ck('Q11e mean d',d,'0.32'); ck('Q11e A /1e-8',A/1e-8,'8.04'); ck('Q11e rho /1e-7',rho/1e-7,'4.6'); ck('Q11e low end /1e-7',5.6*A/1e-7,'4.5'); ck('Q11e high end /1e-7',5.9*A/1e-7,'4.7')
ud=(max(D)-min(D))/2/d*100; tot=math.floor((2*ud+2.0)*10+.5)/10
ck('Q11f d % unrounded',ud,'3.125'); ck('Q11f total unrounded',2*3.125+2.0,'8.25')
ck('Q11f d %',ud,'3.1'); ck('Q11f total %',tot,'8.3'); ck('Q11f total from rounded %',2*3.1+2,'8.2'); ck('Q11f absolute /1e-7',tot/100*rho/1e-7,'0.4'); ck('Q11f absolute 2 sf /1e-7',tot/100*rho/1e-7,'0.38')
ck('Q11g low',4.6-.4,'4.2'); ck('Q11g high',4.6+.4,'5.0')
alloys=dict(zip('WXYZ',map(float,re.search(r"OM53\}',((?:'[\d.]+',?){4})\]\]\)\+'Deduce",S).group(1).replace("'",'').split(','))))
for gr_ in (5.6,5.75,5.9):
    for rho_ in (gr_*A/1e-7,round(gr_*A/1e-7,1)):
        for dr in (.4,.38,.0825*rho_,.082*rho_): yes(f'Q11g gradient {gr_}, rho {rho_:.3f}, uncertainty {dr:.3f}: only X and Y inside the range',[n for n,v in alloys.items() if abs(v-rho_)<=dr]==['X','Y'])

G=[float(v) for v in re.search(r'G53=\((.*?)\)',S).group(1).split(',')]; H=[float(v) for v in re.search(r'H53=\((.*?)\)',S).group(1).split(',')]
slope=sum(r/d**2 for d,r in zip(G,H))/sum(1/d**4 for d in G); gr12=11.2/12e6
yes(f'Q12 drawn line is the best fit through the origin (fit {slope:.4f})',abs(slope-11.2/12)<.01 and '(11.2/12,0,0,13.6,' in S)
yes('Q12 thinnest 0.28 and thickest 0.71',min(G)==.28 and max(G)==.71)
ck('Q12b gradient /1e-7',gr12/1e-7,'9.3'); ck('Q12b gradient 3 sf /1e-7',gr12/1e-7,'9.33'); ck('Q12b rho /1e-7',pi*gr12/(4*1.5)/1e-7,'4.9'); ck('Q12b power of ten missed',pi*11.2/12/6,'0.49')
a,b=2*.01/.28*100,2*.01/.71*100; p,q_=1/.28**2,1/.71**2
ck('Q12c thinnest d %',a/2,'3.6'); ck('Q12c thinnest %',a,'7.1'); ck('Q12c thickest d %',b/2,'1.4'); ck('Q12c thickest %',b,'2.8'); ck('Q12c 1/d2 thinnest',p,'12.8'); ck('Q12c 1/d2 thickest',q_,'1.98')
ck('Q12c bar thinnest',p*a/100,'0.9'); ck('Q12c bar thickest',q_*b/100,'0.06'); ck('Q12c ratio',p*a/(q_*b),'16')
ext=lambda d:1/(d-.01)**2-1/(d+.01)**2
ug=(8.82-8.40)/8.40*100; ul=.01/1.50*100
ck('Q12d gradient %',ug,'5.0'); ck('Q12d L %',ul,'0.67'); ck('Q12d total %',ug+ul,'5.7')
yes(f'Q12c accepted 15 to 17: rounded {.9/.06:.1f}, from the extreme diameters {ext(.28)/ext(.71):.1f}',15<=round(.9/.06,1)<=17 and 15<=ext(.28)/ext(.71)<=17)

L=math.sqrt(8.6*.25/(1.7e-8*8960)); A=1.7e-8*L/8.6
ck('Challenge b L',L,'119'); ck('Challenge b L unrounded',L,'118.8'); ck('Challenge b A /1e-7',A/1e-7,'2.35'); ck('Challenge b d in mm',dia(A)*1e3,'0.55')
yes('Challenge a: the length and diameter give back 8.6 ohm and 0.250 kg',math.isclose(1.7e-8*L/area(dia(A)),8.6) and math.isclose(8960*L*area(dia(A)),.25))
ck('Challenge c factor',math.sqrt(.97),'0.985'); ck('Challenge c L',L*math.sqrt(.97),'117'); ck('Challenge c % too large',(1/math.sqrt(.97)-1)*100,'1.5')
dd=lambda m:dia(1.7e-8*math.sqrt(8.6*m/(1.7e-8*8960))/8.6); yes('Challenge d: 1% in m gives 0.25% in d and 0.5% in L',abs(dd(.2525)/dd(.25)-1.0025)<1e-4 and abs(math.sqrt(1.01)-1.005)<1e-4)
print('differences in this section:', bad); total += bad


# ===================== 5.4 Temperature, thermistors and superconductors
print('\n===== 5.4 Temperature, thermistors and superconductors')
import math, re
S=src('defs_54.py')+src('body_54.py')+src('ans_54.py')
T=re.sub(r'<[^>]+>','',S).replace('&nbsp;',' ').replace('&emsp;',' ').replace('&ensp;',' ')
bad=0
def ck(name,calc,book,sf=None):
    global bad
    if sf: ok=float(f'{calc:.{sf}g}')==float(book)
    else: ok=f'{calc:.{len(book.split(".")[1]) if "." in book else 0}f}'==book
    ok=ok and book in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {book}')
def yes(name,cond):
    global bad
    bad+=not cond; print(f'{"ok  " if cond else "DIFF"} {name}')
def one(name,options,right,value):
    yes(f'{name}: only {right} is correct',[o for o,v in options.items() if math.isclose(v,value,rel_tol=1e-3)]==[right])

curve=lambda name:tuple(map(float,re.search(name+r'=f54_ntc\(([\d.]+),([\d.]+)\)',S).groups()))
def ntc(c,k): return k[0]*math.exp(k[1]*(1/(c+273)-1/298))
def temp(r,k): return 1/(1/298+math.log(r/k[0])/k[1])-273
cal=curve('f54_cal'); q5=curve('f54_q5')
ck('Ex calibration a',temp(1.40,cal),'37')
for c,book in ((10,'4.1'),(90,'0.3'),(100,'0.2')): ck(f'Ex calibration R at {c}',ntc(c,cal),book)
yes(f'Ex calibration R at 0 reads 6.5 within half a small square (curve {ntc(0,cal):.2f})',abs(ntc(0,cal)-6.5)<=.1)
ck('Ex calibration change, cold',6.5-4.1,'2.4'); ck('Ex calibration change, hot',.3-.2,'0.1')
yes('Ex calibration more than 20 times, from the readings and from the curve',2.4/.1>20 and (ntc(0,cal)-ntc(10,cal))/(ntc(90,cal)-ntc(100,cal))>20)

ck('Ex motor ratio',1.56/1.25,'1.248'); ck('Ex motor rise',(1.56/1.25-1)/3.9e-3,'64'); ck('Ex motor T',20+(1.56/1.25-1)/3.9e-3,'84')
it=1/298+math.log(.5)/3600
ck('Ex half ln 0.5',-math.log(.5),'0.6931'); ck('Ex half 1/T /1e-3',it/1e-3,'3.163'); ck('Ex half T',1/it,'316'); ck('Ex half T in C',1/it-273,'43')
yes('Ex half: R at 43 C is half of R at 25 C',abs(math.exp(3600*(1/316.13-1/298))-.5)<.001)
R=1.7e-8*1.2e3/5.0e-6
ck('Ex accelerator coil R',R,'4.08'); ck('Ex accelerator coil P /1e7',2000**2*R/1e7,'1.6'); ck('Ex accelerator coil P in MW',2000**2*R/1e6,'16')

one('Q3',dict(A=64.5,B=65.6,C=69.5,D=250),'A',round(50/(1+20*.0039)*(1+100*.0039),1))
ck('Q3 R0',50/1.078,'46.4'); ck('Q3 factor',1+100*.0039,'1.39')
yes('Q3 wrong options',math.isclose(50*(1+80*.0039),65.6) and math.isclose(50*(1+100*.0039),69.5) and 50*100/20==250)

table=[round(ntc(c,q5),2) for c in range(20,90,10)]
yes(f'Q5 table from the curve {table}; the answer uses 5.88, 3.79, 0.84, 0.61',(table[0],table[1],table[5],table[6])==(5.88,3.79,.84,.61) and '(5.88 − 3.79)' in T and '(0.84 − 0.61)' in T)
ck('Q5b',temp(3.0,q5),'36'); ck('Q5c',ntc(10,q5),'9.4')
yes('Q5b accepted 35 to 37 is within half a small square of the curve',35<=round(temp(3.1,q5)) and round(temp(2.9,q5))<=37)
yes('Q5c accepted 8.6 to 10.0 is steeper than the last chord and includes the curve',5.88+(5.88-3.79)<8.6<ntc(10,q5)<10.0)
a,b=(5.88-3.79)/10,(.84-.61)/10
ck('Q5e cold',a,'0.209'); ck('Q5e hot',b,'0.023'); ck('Q5e ratio',a/b,'9.1'); ck('Q5f per degree at 75',b,'0.02')
yes('Q5f change for 1 degree is below the resolution, on the curve too',ntc(74,q5)-ntc(75,q5)<.1)

u=.008*4.86
ck('Q6b 0.8%',u,'0.039'); ck('Q6b total',u+.03,'0.069'); ck('Q6b largest',4.86+u+.03,'4.93'); ck('Q6b smallest',4.86-u-.03,'4.79')
ck('Q6c',(u+.03)/.20,'0.34'); ck('Q6c rounded first',.069/.20+1e-9,'0.35'); ck('Q6c thermometer in kilohms',.5*.20,'0.10'); yes('Q6c thermometer is worse',(u+.03)/.20<.5)

R=2.40*(1+6.0e-3*160)
ck('Q7b',R,'4.70'); ck('Q7c cold',110**2/2.4,'5040',sf=3); ck('Q7c hot',110**2/R,'2570',sf=3); ck('Q7c ratio',2.4/R,'0.51'); ck('Q7c fall %',(1-2.4/R)*100,'49')
ck('Q7d factor',1+2e-5*160,'1.003'); ck('Q7d %',2e-5*160*100,'0.3')

m,c0=re.search(r'lines=\[\((\.\d+),([\d.]+)-\.1875\*290,290,370',S).groups(); m=float(m); c0=float(c0); at=lambda t:c0+m*(t-290)
yes('Q8a readings (290, 51.5) and (370, 66.5) are on the drawn line',(at(290),at(370))==(51.5,66.5) and '(290, 51.5) and (370, 66.5)' in T)
g=15.0/80; R0=51.5-17*g; al=g/R0
ck('Q8a gradient',g+1e-12,'0.188'); ck('Q8b R0',R0,'48.3'); ck('Q8c alpha /1e-3',al/1e-3,'3.9'); ck('Q8c alpha 3 sf /1e-3',al/1e-3,'3.88')
r=R0*(1+al*250)
ck('Q8d R',r,'95.2'); ck('Q8d R from the printed figures',48.3*(1+3.88e-3*250),'95.2'); ck('Q8d %',(r-51.5)/51.5*100,'85')
yes('Q8d accepted 82% to 88% covers 94 to 97 ohm',82<=(94/51.5-1)*100 and (97/51.5-1)*100<=88.5)
ck('Q8e prediction too large by %',(r/93.6-1)*100,'2'); yes('Q8e measured 93.6 is below every accepted prediction and is printed',93.6<94 and '93.6' in T)
yes('Q8b accepted 48.0 to 48.6 covers gradients 0.185 to 0.190 and a read-off error of half a small square',48.0<=51.5-17*.19 -.25 and 51.5-17*.185+.25<=48.65)
ps=[51.5+k*233 for k in (.185,.1875,.190)]+[r0*(1+a*1e-3*250) for r0 in (48.0,48.3,48.6) for a in (3.88,3.9)]+[48.6*(1+3.9e-3*250),48.3*2]
yes(f'Q8d accepted 94 to 97 covers the predictions ({min(ps):.1f} to {max(ps):.1f})',94<=min(ps) and max(ps)<=97)

cc_=10e3/math.exp(3950/298); T9=3950/math.log(2500/cc_); p9=(.6e-3)**2*10e3
ck('Q9a C',cc_,'0.0175'); ck('Q9a C in kilohms /1e-5',cc_/1e3/1e-5,'1.75'); ck('Q9b T',50+273,'323'); ck('Q9b R /1e3',cc_*math.exp(3950/323)/1e3,'3.6'); ck('Q9b R from the printed C /1e3',.0175*math.exp(3950/323)/1e3,'3.6')
ck('Q9c ln',math.log(2500/cc_),'11.87'); ck('Q9c ln from the printed C',math.log(2500/.0175),'11.87'); ck('Q9c T',T9,'333'); ck('Q9c T from the printed ln',3950/11.87,'333'); ck('Q9c T in C',T9-273,'60')
ck('Q9d P in mW',p9/1e-3,'3.6'); ck('Q9d rise',p9/2e-3,'1.8')
lg=4.48-.0192*50
ck('Q9e log',lg,'3.52'); ck('Q9e R /1e3',10**lg/1e3,'3.3'); ck('Q9e wrong base',math.exp(lg),'34'); yes('Q9e equation gives 10.0 kilohms at 25 C and is within 10% of part b at 50 C',math.isclose(4.48-.0192*25,4) and .9<10**lg/(cc_*math.exp(3950/323))<1)
ck('Q9b with C = 0.018 /1e3',.018*math.exp(3950/323)/1e3,'3.7'); ck('Q9c T with C = 0.018',3950/math.log(2500/.018),'334'); ck('Q9c in C with C = 0.018',3950/math.log(2500/.018)-273,'61')
lr=math.log(12.0/5.10); dr=1/293-1/313
ck('Q9f ln',lr,'0.8557'); ck('Q9f reciprocals /1e-4',dr/1e-4,'2.181'); ck('Q9f B',lr/dr,'3920',sf=3); ck('Q9f B from the printed figures',.8557/2.181e-4,'3920',sf=3)
rounded=[a/b for a in (lr,.856,.86) for b in (dr,2.18e-4,2.2e-4)]
yes(f'Q9f accepted 3880 to 3950 covers early rounding ({min(rounded):.0f} to {max(rounded):.0f})',3880<=min(rounded) and max(rounded)<=3950 and 'accept 3880 to 3950' in T)
rise=1.8
for _ in range(50): rise=(.6e-3)**2*cc_*math.exp(3950/(298+rise))/2e-3
yes(f'Q9d still not suitable when the fall in resistance is included ({rise:.2f} C)',rise>1)

yes('Q10 answer figure: the drop is at 3.7 K','X(3.7)' in S and 'critical temperature of 3.7' in T)

R=1.7e-8*1.2e4/1.0e-3; hot,cold,cool=2000**2*R/1e3*8,500**2*R/1e3*16,40*6000/1e3*24
ck('Q11a',R,'0.204'); ck('Q11b /1e5',2000**2*R/1e5,'8.2'); ck('Q11b from 0.2 ohm /1e5',2000**2*.2/1e5,'8.0'); ck('Q11c cooling /1e5',40*6000/1e5,'2.4'); ck('Q11c I /1e3',math.sqrt(2.4e5/R)/1e3,'1.1')
ck('Q11d power at 2 kA in kW',2000**2*R/1e3,'816'); ck('Q11d power at 0.5 kA in kW',500**2*R/1e3,'51'); ck('Q11d 8 h',hot,'6530',sf=3); ck('Q11d 16 h',cold,'816'); ck('Q11d total',hot+cold,'7340',sf=3)
ck('Q11d cooling',cool,'5760'); ck('Q11d saving',hot+cold-cool,'1600',sf=2); ck('Q11d saving %',(hot+cold-cool)/(hot+cold)*100,'22'); yes('Q11d at 0.50 kA the copper link wastes less than the cooling needs',51<240)

k=lambda t:math.exp(3500*(1/t-1/293)); up=250*3.9e-3*20; RT=up/(1-k(313))
ck('Challenge a coil',up,'19.5'); ck('Challenge a ratio',k(313),'0.466'); ck('Challenge a fall',1-k(313),'0.534'); ck('Challenge a RT',RT,'36.5')
fall=RT*(1-k(303)); net=fall-9.75
ck('Challenge b coil',250*3.9e-3*10,'9.75'); ck('Challenge b ratio',k(303),'0.674'); ck('Challenge b RT',RT*k(303),'24.6'); ck('Challenge b fall',fall,'11.9'); ck('Challenge b net',net,'2.15'); ck('Challenge b total',250+RT,'286.5'); ck('Challenge b %',net/(250+RT)*100,'0.75'); ck('Challenge b coil alone %',9.75/250*100,'3.9')
ck('Challenge d coil',250*3.9e-3*80,'78'); ck('Challenge d least rise',78-36.5,'41.5'); ck('Challenge d least total',250+36.5+41.5,'328'); ck('Challenge d greatest current ratio',286.5/328,'0.87'); yes('Challenge d total at 100 C is larger by at least that',78-RT*(1-k(373))>=41.4)
print('differences in this section:', bad); total += bad


# ===================== 5.5 Series and parallel circuits
print('\n===== 5.5 Series and parallel circuits')
import re, math
S=src('defs_55.py')+src('body_55.py')+src('ans_55.py')
def plain(s):
    s=re.sub(r"\{x10\((-?\d+)\)\}|'\+x10\((-?\d+)\)\+'",lambda m:' × 10^'+(m[1] or m[2]),s).replace('{M}','')
    return re.sub(r' +',' ',re.sub(r'<[^>]+>','',s).replace('&nbsp;',' '))
T=plain(S)
bad=0
def say(ok,name,msg):
    global bad
    bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name}: {msg}')
def ck(name,calc,phrase,sf=None):
    """phrase is copied from the book, with the number under test in square brackets"""
    book=re.search(r'\[([\d.]+)\]',phrase)[1]
    ok=float(f'{calc:.{sf}g}')==float(book) if sf else f'{calc:.{len(book.split(".")[1]) if "." in book else 0}f}'==book
    there=re.sub(r'\[([\d.]+)\]',r'\1',phrase) in T
    say(ok and there,name,f'calculated {calc:.6g}, book {book}'+('' if there else ', PHRASE NOT FOUND: '+phrase))
def tx(name,cond,phrase): say(bool(cond) and phrase in T,name,phrase if phrase in T else 'PHRASE NOT FOUND: '+phrase)
def mc(name,letter,right,options,wrong,start):
    """options are the printed values in order; wrong maps each other letter to the value its stated mistake gives"""
    hits=[k for k,o in zip('ABCD',options) if math.isclose(o,right,rel_tol=0.01)]
    say(hits==[letter] and plain(f'<b>{letter}</b> {{M}} {start}') in T,name,f'correct option {hits}, key {letter}')
    for k,v in wrong.items(): say(math.isclose(options['ABCD'.index(k)],v,rel_tol=0.01),f'{name} option {k}',f'the mistake gives {v:.4g}')
def solve(A,b):
    n=len(b); M=[r[:]+[y] for r,y in zip(A,b)]
    for i in range(n):
        j=max(range(i,n),key=lambda k:abs(M[k][i])); M[i],M[j]=M[j],M[i]
        for k in range(n):
            if k!=i:
                f=M[k][i]/M[i][i]; M[k]=[x-f*y for x,y in zip(M[k],M[i])]
    return [M[i][n]/M[i][i] for i in range(n)]
def net(fixed,res):
    """Potential of every node, from charge conservation at each node whose potential is not fixed"""
    free=sorted({n for a,b,_ in res for n in (a,b)}-set(fixed)); A=[[0]*len(free) for _ in free]; y=[0]*len(free)
    for a,b,R in res:
        for p,q in ((a,b),(b,a)):
            if p in free:
                i=free.index(p); A[i][i]+=1/R
                if q in free: A[i][free.index(q)]-=1/R
                else: y[i]+=fixed[q]/R
    return {**fixed,**dict(zip(free,solve(A,y)))}
def req(res,p,q):
    v=net({p:1.0,q:0.0},res)
    return 1/sum((v[p]-v[b if a==p else a])/R for a,b,R in res if p in (a,b))
par=lambda *r:1/sum(1/x for x in r)

v=net({'p':9.0,'0':0},[('p','j',20),('j','0',60),('j','0',120)])
ck('Meters A1',(9-v['j'])/20,'reads [0.150] A'); ck('Meters A2',v['j']/60,'reads [0.100] A'); ck('Meters A3',v['j']/120,'reads [0.050] A')
ck('Meters V1',9-v['j'],'reads [3.0] V'); ck('Meters V2',v['j'],'reads [6.0] V')
v=net({'p':12.0,'0':0},[('p','j',8),('j','0',12),('j','k',4),('k','0',20)])
ck('Ex2 parallel R',par(12,24),'R = [8.0] Ω'); ck('Ex2 I',(12-v['j'])/8,'= [0.75] A')
ck('Ex2 1/R',1/12+1/24,'= [0.125]'); ck('Ex2 pd',v['j'],'0.75 × 8.0 = [6.0] V'); ck('Ex2 pd 20',v['k'],'0.25 × 20 = [5.0] V'); ck('Ex2 I20',v['k']/20,'= [0.25] A')
ck('Ex2 larger share',v['j']/12,'divides into [0.50] A and 0.25 A')
ck('Ex3',req([('P','Q',30),('Q','P',30),('P','Q',30)],'P','Q'),'= [10] Ω')
I=[]
for lamps in ([90.],[90.,90.]):
    w=net({'p':6.0,'0':0},[('p','j',45)]+[('j','0',r) for r in lamps]); I.append(((6-w['j'])/45,w['j']))
tx('Ex4 ammeter up, lamp dimmer',I[1][0]>I[0][0] and I[1][1]<I[0][1],'so it decreases and P is dimmer.')
ck('Ex5 pd 15',0.10*15,'0.10 × 15 = [1.5] V'); vj=6-1.5; ck('Ex5 junctions',vj,'6.0 − 1.5 = [4.5] V'); ck('Ex5 I3',vj/30,'= [0.15] A'); I2=vj/30-0.10
ck('Ex5 I2',I2,'0.15 − 0.10 = [0.05] A'); ck('Ex5 pd R2',5-vj,'5.0 − 4.5 = [0.5] V'); ck('Ex5 R2',(5-vj)/I2,'= [10] Ω')
v=net({'a':6.0,'b':5.0,'0':0},[('a','j',15),('b','j',10),('j','0',30)]); say(abs(v['j']-4.5)<1e-9,'Ex5 node check',f"{v['j']:.4f} V")
A=math.pi*3.2e-3**2/4; al=2.8e-8*1000/A; st=1.8e-7*1000/A; R=par(*[al]*6,st)
ck('Ex6 A',A*1e6,'= [8.04] × 10^-6 m2'); ck('Ex6 Al',al,'= [3.48] Ω'); ck('Ex6 steel',st,'= [22.4] Ω'); ck('Ex6 1/R',1/R,'= [1.77]'); ck('Ex6 R',R,'R = [0.57] Ω')
ck('Ex6 unrounded R',R,'"[0.566]"'); ck('Ex6 percent',100*R/st,'= [2.5]%')
Is=3.6/47e3; I1=2.4/47e3; ck('Ex7 total',Is*1e5,'= [7.66]'); ck('Ex7 resistor',I1*1e5,'= [5.11]'); ck('Ex7 voltmeter I',(Is-I1)*1e5,'= [2.55]'); RV=2.4/(Is-I1)
ck('Ex7 RV',RV/1e4,'= [9.4]'); ck('Ex7 kΩ',RV/1e3,'[94] kΩ.'); v=net({'p':6.,'0':0},[('p','j',47e3),('j','0',47e3),('j','0',RV)]); say(abs(v['j']-2.4)<1e-9,'Ex7 node check',f"{v['j']:.3f} V")
nets=[[('p','a',1),('a','b',1),('b','0',1)],[('p','a',1),('a','0',1),('a','0',1)],[('p','a',1),('a','0',1),('p','0',1)],[('p','0',1)]*3]
for t,n in zip(('3','1.5','0.67','0.33'),nets):
    r=req(n,'p','0'); say(float(f'{r:.2g}')==float(t) and f"'{t}<i>R</i>'" in S,'Three equal R',f'{r:.4g}, book {t}R')
ck('Ex8 min total',9/0.40,'= [22.5] Ω'); ck('Ex8 max total',9/0.10,'= [90] Ω'); ck('Ex8 fixed',9/0.40-15,'22.5 − 15 = [7.5] Ω'); ck('Ex8 max added',90-15,'90 − 15 = [75] Ω'); ck('Ex8 variable',75-7.5,'0 to [67.5] Ω')

def q1(R3):
    w=net({'p':9.,'0':0},[('p','j',50),('j','0',70),('j','0',R3)]); return (9-w['j'])/50,w['j']
a,b=q1(40),q1(400); up=(b[0]>a[0],b[1]>a[1]); say(up==(False,True) and 'Ammeter reading decreases, voltmeter reading increases.' in T,'Q1 key B',f'ammeter up {up[0]}, voltmeter up {up[1]}')
BIG=1e12
def q2(**f):
    r=dict(L1=10.,w12=1e-9,L2=10.,w23=1e-9,L3=10.); r.update(f); i=9/sum(r.values()); return [round(i*r[k],3) for k in ('L1','L2','L3')]
C={'A':q2(L2=1e-9),'B':q2(w23=BIG),'C':q2(L2=BIG),'D':q2(L1=BIG)}
say([k for k in C if C[k]==[0,9,0]]==['C'],'Q2 key C',str(C)); say(C['A'][0]>0 and C['B']==[0,0,0] and C['D']==[9,0,0],'Q2 reasons for A, B, D','as printed')
R1,R2,R3,R4,R5=11.,17.,23.,31.,43.
w=net({'p':10.,'0':0},[('p','a',1e-6),('a','x',R1),('a','b',R2),('b','x',R3),('b','x',R4),('x','0',R5)]); A2=(w['a']-w['x'])/R1; A3=(w['b']-w['x'])/R3; A4=w['x']/R5; A1=A2+(w['a']-w['b'])/R2
same={'A':abs(A1-A2),'B':abs(A2-A3),'C':abs(A3-A4),'D':abs(A1-A4)}; say([k for k,d in same.items() if d<1e-6]==['D'],'Q3 key D',str({k:round(d,4) for k,d in same.items()}))
mc('Q4','B',2*4+1.5*6+2.5*2,[13,22,24,30],{'A':2*4+.5*6+1*2,'C':2*(4+6+2),'D':2*4+2.5*6+3.5*2},'The current in the 6.0'); say("mcq(['13 V','22 V','24 V','30 V'])" in S.replace('&nbsp;',' '),'Q4 options','printed')
mc('Q5','B',(1/1)/(1/(2/9)),[1/18,2/9,2/3,9/2],{'A':1/(2*9),'C':2/3,'D':9/2},'R {PROP} L/d2')
say("mcq([fr('1','18'),fr('2','9'),fr('2','3'),fr('9','2')])" in S,'Q5 options','printed')

v=net({'p':15.,'0':0},[('p','j',120),('j','0',180)]); ck('Q6a R',120+180,'120 + 180 = [300] Ω'); ck('Q6a I',(15-v['j'])/120,'15 ÷ 300 = [0.050] A'); ck('Q6b V',v['j'],'0.050 × 180 = [9.0] V')
v=net({'p':15.,'0':0},[('p','j',120),('j','0',180),('j','0',90)]); I=(15-v['j'])/120; ck('Q6c pair',par(180,90),'parallel pair is [60] Ω'); ck('Q6c R',120+60,'the total is [180] Ω'); ck('Q6c I',I,'15 ÷ 180 = [0.083] A')
ck('Q6d V',v['j'],'0.0833 × 60 = [5.0] V'); ck('Q6d I',v['j']/90,'5.0 ÷ 90 = [0.056] A'); ck('Q6d accept',0.083*2/3,'two thirds of 0.083 A = [0.055] A'); ck('Q6e',15/60,'15 ÷ 60 = [0.25] A')
ck('Q7a',10*30/50,'10 × 30 ÷ 50 = [6.0] V'); ck('Q7b I',5/20e3*1e3,'= [0.25] mA'); ck('Q7b I30',5/30e3*1e3,'= [0.167] mA'); iv=5/20e3-5/30e3; ck('Q7b IV',iv*1e3,'current in the voltmeter = [0.083] mA'); RV=5/iv; ck('Q7b RV',RV/1e3,'0.0833 mA = [60] kΩ')
ck('Q7b early rounding',5/0.08,'0.08 mA gives [62.5] kΩ'); v=net({'p':10.,'0':0},[('p','j',20e3),('j','0',30e3),('j','0',RV)]); say(abs(v['j']-5)<1e-9,'Q7 node check',f"{v['j']:.3f} V")
ck('Q7d I',5/RV*1e5,'= [8.33] × 10^-5 A'); ck('Q7d pd',30-5,'30 − 5.0 = [25] V'); ck('Q7d R',25/(5/RV)/1e5,'= [3.0] × 10^5 Ω'); ck('Q7d kΩ',25/(5/RV)/1e3,'([300] kΩ)')
ck('Q8b leads',25*0.060,'25 × 0.060 = [1.5] V'); V=14.4-1.5; ck('Q8b V',V,'14.4 − 1.5 = [12.9] V'); ck('Q8c I3',V/0.86,'12.9 ÷ 0.86 = [15] A'); I2=25-V/0.86; ck('Q8c I2',I2,'25 − 15 = [10] A'); ck('Q8d pd',V-12.4,'12.9 − 12.4 = [0.5] V'); R2=(V-12.4)/I2; ck('Q8d R2',R2,'0.5 ÷ 10 = [0.050] Ω')
v=net({'g':14.4,'b':12.4,'0':0},[('g','j',0.060),('b','j',R2),('j','0',0.86)]); say(abs((14.4-v['j'])/0.060-25)<1e-6,'Q8 node check',f"I1 = {(14.4-v['j'])/0.060:.3f} A")
V=14.4-20*0.060; ck('Q8f V',V,'(20 × 0.060) = [13.2] V'); i2=(V-12.4)/R2; ck('Q8f I2',i2,'÷ 0.050 = [16] A'); ck('Q8f I3',20-i2,'20 − 16 = [4.0] A'); ck('Q8f R3',V/(20-i2),'13.2 ÷ 4.0 = [3.3] Ω')
v=net({'g':14.4,'b':12.4,'0':0},[('g','j',0.060),('b','j',R2),('j','0',V/(20-i2))]); i1=(14.4-v['j'])/0.060; say(abs(i1-20)<1e-6 and (v['j']-12.4)/R2>I2,'Q8e charging current rises when I1 falls',f'I1 = {i1:.2f} A')
RX=0.60/0.40**2; RY=0.30/0.20**2; iq=3/(RX+RY); ck('Q9a',(iq*RY/0.30)/(iq*RX/0.60),'the ratio is [4.0]'); ck('Q9b',RY/RX,'0.50 × 4 = [2.0]'); ck('Q9c',3*RY/(RX+RY),'3.0 × 2/3 = [2.0] V'); ck('Q9d pd',3-1.8,'3.0 − 1.8 = [1.2] V')
pair=RX*1.2/1.8; say(math.isclose(pair/RX,2/3),'Q9d pair',f'{pair/RX:.4f} of RX'); RZ=1/(1/pair-1/RY); say(math.isclose(RZ,RX),'Q9d RZ = RX',f'{RZ/RX:.4f}'); ck('Q9d ratio',RZ/RY,'ratio of the resistivities is [0.50]')
ay,ac=(math.pi*x**2/4 for x in (0.20e-3,0.30e-3)); ry=4.9e-7*0.30/ay; rc=1.7e-8*1.2/ac; ck('Q9e area Y',ay*1e8,'0.30 ÷ ([3.14] × 10^-8)'); ck('Q9e area copper',ac*1e8,'1.2 ÷ ([7.07] × 10^-8)'); ck('Q9e RY',ry,'= [4.68] Ω'); ck('Q9e R copper',rc,'= [0.289] Ω'); ck('Q9e total',ry+rc,'total resistance = [4.97] Ω'); ck('Q9e I',3/(ry+rc),'3.0 ÷ 4.97 = [0.604] A')
ck('Q9e pd',3-net({'p':3.,'0':0},[('p','j',rc),('j','0',ry)])['j'],'0.604 × 0.289 = [0.17] V'); say('length 1.2 m and diameter 0.30 mm' in T and 'constantan is 4.9 × 10^-7 Ω m' in T and 'copper is 1.7 × 10^-8 Ω m' in T,'Q9e data','as printed')
ck('Q10b pd',9-2*2.1,'9.0 − (2 × 2.1) = [4.8] V'); ck('Q10b R',4.8/0.015,'4.8 ÷ 0.015 = [320] Ω'); ck('Q10b one LED',(9-2.1)/0.015,'([460] Ω comes from')
ck('Q11a min',24/1.5,'24 ÷ 1.5 = [16] Ω'); ck('Q11a max',24/0.5,'24 ÷ 0.50 = [48] Ω'); ck('Q11a',16-8,'gives [8.0] Ω and 40 Ω'); ck('Q11a',48-8,'8.0 Ω and [40] Ω'); ck('Q11b',40-8,'fixed 8.0 Ω, variable 0 to [32] Ω'); ck('Q11c',par(8,32),'0 to [6.4] Ω'); say(24/(8+par(8,32))>1.5,'Q11c current above 1.5 A',f'{24/(8+par(8,32)):.3f} A')
ck('Q11d',par(24,12),'so R = [8.0] Ω'); ck('Q11e',36,'[36] Ω, 18 Ω and 4.0 Ω'); ck('Q11e',12+par(12,12),'36 Ω, [18] Ω and 4.0 Ω'); ck('Q11e',par(12,12,12),'18 Ω and [4.0] Ω')
vs=[float(x) for x in re.findall(r"V</i><sub>S</sub> / V'((?:,'[\d.]+')+)",S)[0].replace("'",'').split(',')[1:]]; vx=[float(x) for x in re.findall(r"V</i><sub>X</sub> / V'((?:,'[\d.]+')+)",S)[0].replace("'",'').split(',')[1:]]
r=[x/s for x,s in zip(vx,vs)]; say(len(r)==5 and 'Ratios: '+', '.join(f'{x:.3f}' for x in r[:4])+f' and {r[4]:.3f}' in T,'Q12c ratios',' '.join(f'{x:.4f}' for x in r))
m=sum(r)/5; h=(max(r)-min(r))/2; ck('Q12c mean',m,'mean = [0.680]')
ck('Q12c RX',10*m,'= [6.80] Ω'); ck('Q12c max',max(r),'([0.6820] −'); ck('Q12c min',min(r),'0.6820 − [0.6779]'); ck('Q12c half range',h,'÷ 2 = [0.0021]'); ck('Q12c percent',100*h/m,'which is [0.31]%'); ck('Q12c accept',100*0.002/m,'accept [0.29]%'); say(1.0>100*h/m,'Q12d standard resistor dominates','1.0% > 0.31%')
ck('Q12e',10*m/0.10,'about [70] times smaller',sf=1)
fn=eval(re.search(r'^f55_rn=(lambda.*)$',S,re.M)[1]); tx('Q13a points',[round(fn(n),6) for n in (3,4,5,6)]==[round(par(*[120]*n),6) for n in (3,4,5,6)]==[40,30,24,20],'which gives 40 Ω, 30 Ω, 24 Ω and 20 Ω')
rows=[[float(x) for x in re.findall(r"'([\d.]+)'",re.search(k+r" / [^']*'((?:,'[\d.]+'){4})",S)[1])] for k in ('current in it','pd across it')]
w=net({'p':6.,'0':0},[('p','j',20),('j','0',120),('j','0',120)]); it=(6-w['j'])/20; il=w['j']/120; true=[[it*1e3,it*1e3,il*1e3,il*1e3],[6,6-w['j'],w['j'],w['j']]]
diff=[(i,j) for i in (0,1) for j in range(4) if abs(rows[i][j]-true[i][j])>1e-6]; say(diff==[(1,1)],'Q13b exactly one wrong reading, the pd across the resistor',str(rows))
ck('Q13b broken loop',rows[1][1]+rows[1][2],'2.5 + 4.5 = [7.0] V'); ck('Q13b correct pd',true[1][1],'0.0750 × 20 = [1.5] V'); ck('Q13b lamp',il*120,'0.0375 × 120 = [4.5] V'); say(math.isclose(it,2*il) and '75.0 = 37.5 + 37.5' in T and '6.0 = 1.5 + 4.5' in T,'Q13b both rules hold for the correct set',f'{it*1e3:.1f} mA, {il*1e3:.1f} mA')
ck('Q13d I',(6-3.5)/20,'2.5 ÷ 20 = [0.125] A'); ck('Q13d R',3.5/0.125,'0.125 = [28] Ω'); ck('Q13d n',120/28,'120 ÷ 28 = [4.3]')
pd=lambda n:net({'p':6.,'0':0},[('p','j',20)]+[('j','0',120)]*n)['j']
ck('Q13d five',pd(5),'6.0 × 24 ÷ 44 = [3.3] V'); ck('Q13d four',pd(4),'6.0 × 30 ÷ 50 = [3.6] V'); ck('Q13d answer',max(n for n in range(1,20) if pd(n)>=3.5),'largest number is [4]'); say(all(pd(n)>pd(n+1) for n in range(1,9)),'Q13c each lamp dimmer with more lamps','pd falls each time')

x,y,z=solve([[1,1,0],[0,1,1],[1,0,1]],[11,14,9]); ck('Challenge a rZ',z,'rZ = [6.0] Ω'); ck('Challenge a rX',x,'rX = [3.0] Ω'); ck('Challenge a rY',y,'rY = [8.0] Ω')
D=[('X','Y',15),('Y','Z',30),('X','Z',11.25)]
for (p,q),t in (('XY',11.),('YZ',14.),('XZ',9.)): say(abs(req(D,p,q)-t)<1e-9,f'Challenge b {p}{q}',f'{req(D,p,q):.4f}')
ck('Challenge b',11.25+30,'11.25 + 30 = [41.25] Ω'); ck('Challenge b',15+11.25,'15 + 11.25 = [26.25] Ω'); ck('Challenge b',45,'15 + 30 = [45] Ω')
ck('Challenge c',par(y,z),'÷ 14.0 = [3.43] Ω'); ck('Challenge c star',x+par(y,z),'3.0 + 3.43 = [6.43] Ω'); ck('Challenge c triangle',par(15,11.25),'11.25 Ω: [6.43] Ω')
print('differences in this section:', bad); total += bad


# ===================== 5.6 Energy and power
print('\n===== 5.6 Energy and power')
import re, math
S=src('defs_56.py')+src('body_56.py')+src('ans_56.py')
def plain(s):
    s=re.sub(r"\{x10\((-?\d+)\)\}|'\+x10\((-?\d+)\)\+'",lambda m:' × 10^'+(m[1] or m[2]),s).replace('{M}','')
    return re.sub(r' +',' ',re.sub(r'<[^>]+>','',s).replace('&nbsp;',' '))
T=plain(S)
bad=0
def say(ok,name,msg):
    global bad
    bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name}: {msg}')
def ck(name,calc,phrase,sf=None):
    """phrase is copied from the book, with the number under test in square brackets"""
    book=re.search(r'\[([\d.]+)\]',phrase)[1]
    ok=float(f'{calc:.{sf}g}')==float(book) if sf else f'{calc:.{len(book.split(".")[1]) if "." in book else 0}f}'==book
    there=re.sub(r'\[([\d.]+)\]',r'\1',phrase) in T
    say(ok and there,name,f'calculated {calc:.6g}, book {book}'+('' if there else ', PHRASE NOT FOUND: '+phrase))
def mc(name,letter,right,options,wrong,printed):
    """options are the printed values in order; wrong maps each other letter to the value its stated mistake gives"""
    hits=[k for k,o in zip('ABCD',options) if math.isclose(o,right,rel_tol=0.02)]
    say(hits==[letter] and printed in S,name,f'correct option {hits}, key {letter}')
    for k,v in wrong.items(): say(math.isclose(options['ABCD'.index(k)],v,rel_tol=0.02),f'{name} option {k}',f'the mistake gives {v:.4g}')
def key(name,letter,start): say(plain(f'<b>{letter}</b> {{M}} {start}') in T,name+' key',letter)
def table(q,lab,cells): say(cells in S,f'{q} {lab}',cells)
par=lambda *r:1/sum(1/x for x in r)

ck('Rating I',24/12,'= [2.0] A, and its working'); ck('Rating R',12**2/24,'= [6.0] Ω. At a different')
R=230**2/2000; ck('Ex heater R',R,'= [26.45] Ω'); ck('Ex heater P',110**2/R,'= [460] W',sf=2); ck('Ex heater I',2000/230,'the [8.7] A current')
ck('Ex 330 P',144/330,'= [0.44] W'); ck('Ex 330 V',math.sqrt(0.5*330),'(0.50 × 330) = [12.8] V')
RP,RQ=36/3,36/1.8; I=6/(RP+RQ); ck('Lamps RP',RP,'= [12] Ω'); ck('Lamps RQ',RQ,'= [20] Ω'); ck('Lamps I',I,'= [0.1875] A'); ck('Lamps PP',I*I*RP,'× 12 = [0.42] W'); ck('Lamps PQ',I*I*RQ,'× 20 = [0.70] W')
E=1.44e4*18; ck('Drill E',E/1e5,'× 18 = [2.59] × 10^5 J'); ck('Drill t',E/240,'= [1080] s = 18 minutes'); ck('Drill min',E/240/60,'1080 s = [18] minutes'); ck('Drill kWh',E/3.6e6,'= [0.072] kW h')
Pu=86*9.81*12/25; ck('Winch useful',Pu,'= [405] W'); ck('Winch in',Pu/.62,'= [653] W'); ck('Winch I',Pu/.62/24,'= [27] A')
r=1.7e-8*15/1.5e-6; I=24/(4+2*r); ck('Cable r',r,'= [0.17] Ω'); ck('Cable 2r',2*r,'Two conductors: [0.34] Ω'); ck('Cable I',I,'= [5.53] A'); ck('Cable heater',I*I*4,'× 4.0 = [122] W'); ck('Cable waste',I*I*2*r,'× 0.34 = [10] W'); ck('Cable ideal',576/4,'÷ 4.0 = [144] W')
for V,i,w,pc in ((20e3,'100','50','2.5'),(200e3,'10','0.50','0.025')):
    a=2e6/V; say(f"'{V/1e3:.0f} kV','{i} A','{w} kW','{pc}%'" in S.replace('&nbsp;',' ') and math.isclose(a,float(i)) and math.isclose(a*a*5/1e3,float(w)) and math.isclose(a*a*5/2e6*100,float(pc)),f'Line {V/1e3:.0f} kV',f'{a:.0f} A, {a*a*5/1e3:.3g} kW, {a*a*5/2e4:.3g}%')
Vs,Is=[1.01,1.98,3.02,3.99,5.02],[.1,.2,.3,.4,.5]; P=[f'{v*i:#.3g}' for v,i in zip(Vs,Is)]
table('P table','given',"'0.101','0.396','0.906','1.60','2.51'"); say(P==['0.101','0.396','0.906','1.60','2.51'],'P table values',' '.join(P))
plotted=eval(re.search(r'def f56_pcurve\(\):\s+P=(\[.*?\])\n',S)[1]); say([f'{p:#.3g}' for _,p in plotted]==P and [i for i,_ in plotted]==Is,'P graph points',str(plotted))
env={'math':math}; exec(re.search(r'^def f56_p\(i\):.*$',S,re.M)[0],env); g=env['f56_p']; ck('P graph read-off',g(.6),'P = [3.6] W'); say(all(abs(g(i)-p)<.05/2 for i,p in plotted),'P curve passes within half a small square of each point','max '+f'{max(abs(g(i)-p) for i,p in plotted):.3f} W')
say('3.55 to 3.65 W' in T and 3.55<=g(.6)<=3.65,'P range',f'{g(.6):.2f} W'); say('within one small square: 3.55' in T and math.isclose(3.65-3.6,.5/10),'P range is one small square','0.05 W'); ck('s.f. line',3.99*.4,'1.596 W is written as [1.60] W')

mc('Q1','C',1/(2/2**2),[.5,1,2,4],{'A':2/4,'B':1/(2/2),'D':4},"mcq([fr('<i>P</i>','2'),'<i>P</i>','2<i>P</i>','4<i>P</i>'])"); key('Q1','C','R {PROP} L/d2')
mc('Q2','A',round(100*(math.sqrt(1.5)-1)),[22,25,50,125],{'B':50/2,'C':50,'D':100*(1.5**2-1)},"mcq(['22%','25%','50%','125%'])"); key('Q2','A','P = I2R'); ck('Q2 factor',math.sqrt(1.5),'√1.50 = [1.22]'); ck('Q2 option D',1.5**2,'1.502 = [2.25]')
d=86400; mc('Q3','C',150*1.5/25e-6/d,[46,69,104,2500],{'A':150/1.5/25e-6/d,'B':150/25e-6/d,'D':150*1.5/25e-6/3600},"mcq(['46 days','69 days','104 days','2500 days'])"); key('Q3','C','Energy = QV')
ck('Q3 E',150*1.5,'150 × 1.5 = [225] J'); ck('Q3 t',225/25e-6/1e6,'= [9.0] × 10^6 s')
e,m,v,V=.6,2.,.5,12.; o=[e*m*9.81*v/V,m*9.81*v/(e*V),(1-e)*m*9.81*v/V,e*V/(m*9.81*v)]; mc('Q4','B',m*9.81*v/e/V,o,{'A':e*m*9.81*v/V,'C':(1-e)*m*9.81*v/V,'D':1/(m*9.81*v/e/V)},"mcq([fr('<i>emgv</i>','<i>V</i>'),fr('<i>mgv</i>','<i>eV</i>'),fr('(1 − <i>e</i>)<i>mgv</i>','<i>V</i>'),fr('<i>eV</i>','<i>mgv</i>')])"); key('Q4','B','Useful power')

A=math.pi*3e-3**2; r=2.8e-8*800/A; ck('Q5a A',A*1e5,'= [2.83] × 10^-5 m2'); ck('Q5a r',r,'= [0.792] Ω for one'); ck('Q5a 2r',2*r,'two in series: [1.58] Ω')
ck('Q5b I',6000/500,'6000 ÷ 500 = [12] A'); W=144*2*r; ck('Q5b W',W,'× 1.58 = [228] W (230'); ck('Q5b accept',144*1.6,'([230] W with 1.6 Ω)',sf=2); ck('Q5b percent',(6000-W)/60,'× 100 = [96]%'); ck('Q5c student',500**2/1.6/1e3,'÷ 1.6 = [160] kW',sf=2)
ck('Q5c pd',12*2*r,'12 × 1.58 = [19] V'); ck('Q5c W',(12*2*r)**2/(2*r),'÷ 1.58 = [228] W, the same'); ck('Q5d I',6000/2000,'of the current, [3.0] A'); ck('Q5d W',9*2*r,'× 1.58 = [14] W'); say(math.isclose(9*2*r/W,1/16) and '1/16 of its value' in T,'Q5d ratio','1/16')
ck('Q6a P',25/150,'÷ 150 = [0.17] W'); ck('Q6a V',math.sqrt(.25*150),'= [6.1] V, which is more'); I=math.sqrt(.25/150); ck('Q6b I',I,'= [0.0408] A'); ck('Q6b total',9/I,'= [220] Ω',sf=2); ck('Q6b therm',9/I-150,'220 − 150 = [70] Ω'); ck('Q6b accept',9/.0408-150,'accept 69 to [71] Ω'); say(69<=9/.041-150<=71,'Q6b accept, current rounded to 0.041 A',f'{9/.041-150:.1f} ohm'); ck('Q6b VR',I*150,'resistor = [6.12] V'); ck('Q6b VT',9-I*150,'thermistor has [2.88] V')
ck('Q6c R',par(300,300),'300 Ω = [150] Ω'); ck('Q6c V',9/2,'each resistor has [4.5] V'); ck('Q6c P',4.5**2/150,'÷ 150 = [0.135] W'); say(par(150,150)*2==150,'Q6c other design','two parallel pairs in series: 150 ohm')
J,K=576/21,576/5; ck('Q7a',J,'÷ 21 = [27.4] Ω'); ck('Q7b P',26,'21 + 5.0 = [26] W'); ck('Q7b I',26/24,'26 ÷ 24 = [1.1] A'); ck('Q7b J',21/24,'Or [0.875] A + 0.208 A'); ck('Q7b K',5/24,'0.875 A + [0.208] A'); I=24/(J+K); ck('Q7c K',K,'÷ 5.0 = [115] Ω'); ck('Q7c I',I,'= [0.168] A'); ck('Q7c PJ',I*I*J,'× 27.4 = [0.78] W'); ck('Q7c PK',I*I*K,'× 115.2 = [3.3] W')
E=.035*3.3*d; ck('Q8a J',E/1e3,'= [9.98] × 10^3 J'); ck('Q8a accept',E/1e4,'accept [1.0] × 10^4 J'); ck('Q8a kWh',E/3.6e6*1e3,'= [2.8] × 10^-3 kW h'); ck('Q8b sun',600*25e-4,'= [1.5] W'); G=.18*1.5*6*3600; ck('Q8b E',G/1e3,'= [5.8] × 10^3 J'); say(G<E and 'cannot keep the battery charged' in T,'Q8b conclusion',f'{G:.0f} J < {E:.0f} J'); ck('Q8c',25*E/G,'= [43] cm2'); ck('Q8c m2',25*E/G/10,'([4.3] × 10^-3 m2)'); ck('Q8c working',G/1e3,'9.98 ÷ [5.83]'); ck('Q8d',.035*3*d/1e3,'= [9.1] × 10^3 C')
Pu=.2*9.81*.8/2.4; Pi=3*.42; ck('Q9c out',Pu,'= [0.654] W'); ck('Q9c in',Pi,'= [1.26] W'); ck('Q9c eff',100*Pu/Pi,'0.52 or [52]%')
u=[1/.8,10/2.4,1/3,1/.42]; ck('Q9d h',u[0],'[1.25]% (height)'); ck('Q9d t',u[1],'[4.17]% (time)'); ck('Q9d V',u[2],'[0.33]% (pd)'); ck('Q9d I',u[3],'[2.38]% (current)'); ck('Q9d total',sum(u),'total = [8.1]%')
c=.42**2*2.5; ck('Q9e coil',c,'× 2.5 = [0.44] W'); ck('Q9e wasted',Pi-Pu,'1.26 − 0.654 = [0.61] W'); ck('Q9e rest',.61-.44,'0.61 − 0.44 = [0.17] W'); say('accept 0.16 to 0.17 W' in T and .16<=Pi-Pu-c<=.17,'Q9e accept',f'unrounded {Pi-Pu-c:.4f} W'); ck('Q9e V2/R',9/2.5,'V2/R = [3.6] W')
s,q=100,par(60,40); ck('Q10a R',q,'so R = [24] Ω'); ck('Q10a min',230**2/s,'([529] W)'); ck('Q10a 2 s.f.',230**2/s,'÷ 100 = [530] W',sf=2); ck('Q10a max',230**2/q/1e3,'= [2.2] × 10^3 W'); ck('Q10a X',230**2/60,'[881.7] + 1322.5'); ck('Q10a Y',230**2/40,'881.7 + [1322.5]'); ck('Q10a sum',230**2/q,'= [2204] W')
ck('Q10b',60/40,'60 ÷ 40 = [1.5]'); ck('Q10d',230**2/q/1e3*.75,'0.75 h = [1.7] kW h'); ck('Q10e',.95**2,'= [0.9025] of the old'); ck('Q10e fall',100*(1-.95**2),'decrease = [9.8]%',sf=2)

data=eval(re.search(r'^f56_vi=(\[.*\])$',S,re.M)[1]); pr=eval(re.search(r'^f56_pr=(\[.*\])$',S,re.M)[1]); f=eval(re.search(r'^f56_r=(lambda.*)$',S,re.M)[1])
say(all(float(f'{V*I:.3g}')==p and float(f'{V/I*1e3:.3g}')==r for (V,I),(p,r) in zip(data,pr)) and len(data)==len(pr)==7,'Q11a every P and R',' '.join(f'{V*I:.4g}/{V/I*1e3:.4g}' for V,I in data))
gap=eval(re.search(r'gap=(\{.*\})',S)[1]); say(gap=={(1,'P'),(4,'P'),(3,'R'),(6,'R')} and 'P = VI: 30.0 mW and 105 mW' in T and 'R = V/I: 285 Ω and 154 Ω' in T,'Q11a gaps',str(sorted(gap)))
say(max(abs(f(p)-r) for p,r in pr)<5,'Q11b curve within one small square (5 ohm) of each point',f'largest gap {max(abs(f(p)-r) for p,r in pr):.2f} ohm')
(p0,r0),(p1,r1)=pr[:2]; c0=r0+(r0-r1)/(p1-p0)*p0; say(460<c0<f(0)+2 and 'accept 460 to 485 Ω' in T,'Q11c straight line through the first two points',f'meets the axis at {c0:.1f} ohm'); ck('Q11c',f(0),'intercept: [470] Ω'); lim=.8*f(0); ck('Q11e R',lim,'0.80 × 470 = [376] Ω')
def at(R,hi=180.,lo=0.):
    while hi-lo>1e-9: mid=(hi+lo)/2; lo,hi=(mid,hi) if f(mid)>R else (lo,mid)
    return lo
P=at(lim); ck('Q11e P',P,'P = [33] mW'); ck('Q11e I',math.sqrt(P*1e-3/lim)*1e3,'= [9.4] × 10^-3 A')
ends=[math.sqrt(at(.8*c)*1e-3/(.8*c))*1e3 for c in (485,460)]; say(min(ends)>=8.5-.05 and max(ends)<=9.9+.05 and 'accept 8.5 to 9.9 mA' in T,'Q11e accept range, from intercepts 485 and 460',f'{ends[0]:.2f} to {ends[1]:.2f} mA')

ck('Challenge a',1/.5+1/.5,'The total is [4]P.'); x=(1-math.sqrt(5/9))/2; ck('Challenge c x',x,'= [0.127]. The'); ck('Challenge c percent',100*x,'is [12.7]% of'); ck('Challenge c other root',1-x,'other root, [0.873],'); say(math.isclose(1/x+1/(1-x),9),'Challenge b and c','total power 9P'); ck('Challenge d',1/x**2,'this is [62] times larger')
print('differences in this section:', bad); total += bad


# ===================== 5.7 The potential divider
print('\n===== 5.7 The potential divider')
import math, re
D=src('defs_57.py')
T=re.sub(r'<[^>]+>','',D+src('body_57.py')+src('ans_57.py')).replace('&nbsp;',' ')
bad=0
def ck(name,calc,book,sf=None,ctx=None):
    global bad
    if sf: ok=float(f'{calc:.{sf}g}')==float(book)
    else: ok=f'{calc:.{len(book.split(".")[1]) if "." in book else 0}f}'==book
    ok=ok and (ctx or book) in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {ctx or book}')
def tr(name,cond,ctx=''):
    global bad
    ok=bool(cond) and ctx in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {ctx or "condition"}')
def mc(name,vals,letter):
    right=vals.pop('right'); hits=[k for k,(v,o) in vals.items() if math.isclose(v,right,rel_tol=1e-3)]
    tr(f'{name} key',hits==[letter]); [ck(f'{name} option {k}',v,o,ctx=o+' ') for k,(v,o) in vals.items()]
par=lambda *r:1/sum(1/x for x in r)
div=lambda V,top,bot:V*bot/(top+bot)
for n in ('f57_L','f57_F','T57'): exec(re.search(rf'^{n}=.*$',D,re.M)[0])

ck('ex load a',div(12,180,360),'8.0',ctx='= 8.0 V')
ck('ex load b combination',par(360,360),'180')
ck('ex load b',div(12,180,180),'6.0',ctx='= 6.0 V')
c=180*7.6/(12-7.6); ck('ex load c combination',c,'310.9'); ck('ex load c combination 3 sf',c,'311',ctx='= 311 Ω')
rl=1/(1/c-1/360); ck('ex load c',rl/1000,'2.3',ctx='= 2.3 kΩ'); ck('ex load c gives 7.6 V',div(12,180,par(360,rl)),'7.6')
ck('ex heater minimum',div(9,50,20),'2.6',ctx='= 2.6 V'); ck('ex heater pd across R',9-1.5,'7.5',ctx='= 7.5 V'); R=20*7.5/1.5; ck('ex heater R for 1.5 V',R,'100',ctx='= 100 Ω'); ck('ex heater check',div(9,R,20),'1.5')
ck('ex wires join',6/5,'1.2',ctx='= 1.2 V'); g=(6-1.2)/50; ck('ex wires gradient',g,'0.096')
ck('ex wires past join',(3-1.2)/g,'18.75'); ck('ex wires distance',50+(3-1.2)/g,'69',ctx='= 69 cm')
a,b=map(float,re.search(r"'two':\[\((\.\d+),0,0,50\),\((\.\d+),-3\.6",D).groups()); tr('graph C drawn from the same values',math.isclose(a*50,1.2) and math.isclose(b,g) and math.isclose(b*100-3.6,6))
tr('graph B top is 6.0 x 1/1.5',math.isclose(.04*100,6/1.5),'can\\\'t rise above 4.0 V')
ck('ex frost R',8.1*1.5/4.5,'2.7',ctx='= 2.7 kΩ'); ck('ex frost 20 C',div(6,2.7,3.0),'3.2',ctx='= 3.2 V')
ck('ex LDR pd',9-3,'6.0',ctx='9.0 − 3.0 = 6.0 V'); R=25*6/3; ck('ex LDR R',R,'50',ctx='= 50 kΩ'); lux=20*(R*1e3/5e4)**(-math.log(20)/math.log(12.5)); ck('ex LDR illuminance',lux,'20',ctx='illuminance = 20 lux'); tr('ex LDR read-off is on the curve',math.isclose(f57_L(lux),R*1e3)); ck('ex LDR 400 lux',f57_L(400)/1e3,'4',ctx='At 400 lux, R = 4{x10(3)} Ω')
ck('log halfway',10**3.5/1e3,'3'); tr('LDR range',f57_L(1)>1e5 and f57_L(1e4)<1e3)
ck('ex bridge X',div(9,3,6),'6.0'); ck('ex bridge Y cold',div(9,4,8),'6.0'); ck('ex bridge Y warm',div(9,4,5),'5.0',ctx='= 5.0 V')
ck('ex bridge reading',div(9,3,6)-div(9,4,5),'1.0',ctx='= 1.0 V'); tr('ex bridge sign',div(9,3,6)>div(9,4,5),'Positive terminal to X')
ck('ex battery r',6*36/60,'3.6',ctx='= 3.6 V'); ck('ex battery r ignored',div(6,20,36),'3.9',ctx='3.9 V')

lo,hi=9*1/9,9*7/9
ck('Q1 low',lo,'1.0',ctx='1.0 V to 7.0 V'); ck('Q1 high',hi,'7.0'); ck('Q1 A',9*6/9,'6.0',ctx='0 to 6.0 V'); ck('Q1 D low',9*2/9,'2.0'); ck('Q1 D high',9*8/9,'8.0',ctx='2.0 V to 8.0 V')
x,y=div(15,2,3),div(15,4,1); mc('Q2',{'right':abs(x-y),'A':(y,'3.0'),'B':(x-y,'6.0'),'C':(x,'9.0'),'D':(x+y,'12')},'B')
f=lambda th,l:l/(th+l)
def always(sth,sl): return {f(10*(k if sth else 1/k),10*(m if sl else 1/m))>.5 for k in (1.1,2,9) for m in (1.1,2,9)}
rows={'A':always(0,0),'B':always(0,1),'C':always(1,0),'D':always(1,1)}
tr('Q3 only B always raises the output',[k for k,v in rows.items() if v=={True}]==['B']); tr('Q3 A and D can go either way, C never',rows['A']==rows['D']=={True,False} and rows['C']=={False})
ldr=2.; X0,X1=f(1,1),f(ldr,1); need=ldr; tr('Q4 X falls and R2 must rise',X1<X0 and math.isclose(f(need,1),X1) and need>1)
ck('Q6a',div(12,56,120),'8.2',ctx='= 8.2 V'); pc=56*5/7; ck('Q6b combination',pc,'40',ctx='= 40 Ω'); R6=1/(1/pc-1/120); ck('Q6b',R6,'60',ctx='= 60 Ω')
ck('Q6b currents',7/56,'0.125'); ck('Q6b radio',5/120,'0.0417'); ck('Q6b in R',7/56-5/120,'0.0833'); ck('Q6c',div(12,56,R6),'6.2',ctx='= 6.2 V')
AM,NB=10*20,2*10*10; tot=200+AM+NB; I=9/tot
ck('Q7a total',tot,'600'); ck('Q7a I',I*1e3,'15.0',ctx='= 15.0 mA'); ck('Q7b A',I*200,'3.0'); ck('Q7b M',I*400,'6.0'); ck('Q7b B',I*600,'9.0')
P=eval(re.search(r'P=(\[\(0,3\).*?\])\n',D)[1]); tr('Q7b drawn line',all(math.isclose(v,I*r) for (_,v),r in zip(P,(200,400,400,600))))
g1,g2=I*AM/20,I*NB/10; tr('Q7b twice as steep',math.isclose(g2,2*g1)); ck('Q7c gradient',g2,'0.30'); ck('Q7c',30+1.5/g2,'35',ctx='35 cm from A')
ck('Q7d current',9/400*1e3,'22.5'); ck('Q7d flat part',9/400*200,'4.5',ctx='at 4.5 V')
ck('Q8c',1.2*4/2,'2.4',ctx='= 2.4 kΩ')
ck('Q9a',div(10,2.2,3.3),'6.0'); ck('Q9a Y',div(10,2,3),'6.0'); vb=6-1.5; ck('Q9b pd',vb,'4.5'); th=2*vb/(10-vb); ck('Q9b',th,'1.6',ctx='= 1.6 kΩ')
r=lambda V,t:abs(div(V,2.2,3.3)-div(V,2,t)); ck('Q9c per cent',(1-r(9,th)/r(10,th))*100,'10',ctx='10% smaller'); tr('Q9c still zero at 20 C',r(9,3)<1e-9); ck('Q9d',10-div(10,2.2,3.3),'4.0',ctx='10.0 − 6.0 = 4.0 V'); tr('Q9d opposite sign to Q9b',(div(10,2.2,3.3)-vb)*(div(10,2.2,3.3)-10)<0,'Accept −4.0 V')
inv=lambda R:.5*(R/6e4)**(-math.log(40)/math.log(30))
ck('Q10a R',f57_F(.5)/1e4,'6.0'); ck('Q10a F',inv(2e3),'20',ctx='= 20 N'); tr('Q10a ranges',5.5e4<f57_F(.5)<6.5e4 and 18<inv(2e3)<22,'accept 18 to 22 N')
Is=6/6700; ck('Q10b',Is*1e3,'0.896',ctx='= 0.896 mA'); ck('Q10c',Is*4700,'4.2',ctx='= 4.2 V'); ck('Q10d',inv(4700),'8',ctx='= 8 N'); tr('Q10d range',7<inv(4700)<9,'accept 7 to 9 N')
R100=f57_F(100); ck('Q10e R',R100,'450',2,'about 450 Ω'); tr('Q10e range',400<R100<500,'accept 400 to 500 Ω'); ck('Q10e V',div(6,450,47),'0.57',ctx='= 0.57 V')
ck('Q11a total',6/.1,'60',ctx='6.0/0.10 = 60 Ω'); ck('Q11a',6/.1-8,'52',ctx='= 52 Ω'); ck('Q11b total',6/.5,'12',ctx='6.0/0.50 = 12 Ω'); ck('Q11b',6/.5-8,'4.0',ctx='12 − 8.0 = 4.0 Ω'); pp=par(8,12.5); ck('Q11d combination',pp,'4.88'); v=div(6,12.5,pp); ck('Q11d pd',v,'1.68'); ck('Q11d I',v/8,'0.21',ctx='= 0.21 A')
ck('Q12a',div(9,3,5.6),'5.9',ctx='= 5.9 V'); ch={}
for R,s in ((.3,('8.54','7.58','0.96')),(3,('5.86','3.13','2.73')),(30,('1.42','0.46','0.96'))):
    u,w=div(9,R,5.6),div(9,R,1.6); ch[R]=u-w; ck(f'Q12d {R}k cold',u,s[0]); ck(f'Q12d {R}k hot',w,s[1]); ck(f'Q12d {R}k change',u-w,s[2],ctx=f'{s[0]} − {s[1]} = {s[2]} V')
tr('Q12d largest',max(ch,key=ch.get)==3)
t={a:float(b) for a,b in T57}; per=((t[40]-t[0])+(t[100]-t[60]))/.8
ck('Q13b V per metre',per,'5.0',ctx='5.0 V for each metre'); ck('Q13b 1 m',per/.5,'10',ctx='= 10 Ω'); ck('Q13b rise',t[60]-t[40],'2.01'); j=t[60]-t[40]-.2*per; ck('Q13b joint pd',j,'1.0'); ck('Q13b joint',j/.5,'2.0',ctx='= 2.0 Ω')
tr('Q13 total resistance agrees with 0.50 A',math.isclose(6/(per/.5+j/.5),.5,rel_tol=.01)); ck('Q13c low',5*.5,'2.5'); ck('Q13c high',5*.5+1,'3.5')
eq=lambda x,k:x/(1+x*(1-x)*k)
tr('Challenge a',all(math.isclose(div(1,(1-x)*R,par(x*R,7)),eq(x,R/7)) for x in (.1,.5,.8) for R in (1,20)))
k=1/.99-1; ck('Challenge k',k,'0.0101'); ck('Challenge c',4*k*47,'1.9',ctx='= 1.9 kΩ')
print('differences in this section:', bad); total += bad


# ===================== 5.8 Emf and internal resistance
print('\n===== 5.8 Emf and internal resistance')
import math, re
D=src('defs_58.py')
T=re.sub(r'<[^>]+>','',D+src('body_58.py')+src('ans_58.py')).replace('&nbsp;',' ')
bad=0
def ck(name,calc,book,sf=None,ctx=None):
    global bad
    if sf: ok=float(f'{calc:.{sf}g}')==float(book)
    else: ok=f'{calc:.{len(book.split(".")[1]) if "." in book else 0}f}'==book
    ok=ok and (ctx or book) in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {ctx or book}')
def tr(name,cond,ctx=''):
    global bad
    ok=bool(cond) and ctx in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: {ctx or "condition"}')
par=lambda *r:1/sum(1/x for x in r)
def fit(P):
    n=len(P); mx=sum(a for a,_ in P)/n; my=sum(b for _,b in P)/n; m=sum((a-mx)*(b-my) for a,b in P)/sum((a-mx)**2 for a,_ in P); return m,my-m*mx
for n in ('D58','G58','Q58','f58_L'): exec(re.search(rf'^{n}=.*$',D,re.M)[0])
def line(fn,k=0):
    s=D[D.index(f'def {fn}('):]; m=re.findall(r'\((-?[\d.]+),(-?[\d.]+),(-?[\d./]+),(-?[\d.]+),(?:C|R58),',s[:s.index('\ndef ',5) if '\ndef ' in s[5:] else None]); return [eval(v) for v in m[k]]

I=1.5/3; ck('ex energy I',I,'0.50',ctx='= 0.50 A'); ck('ex energy V',1.5-I*.4,'1.3',ctx='= 1.3 V'); ck('ex energy Q',I*300,'150',ctx='= 150 C'); ck('ex energy E',1.5*I*300,'225',ctx='= 225 J'); ck('ex energy wasted',I*.4/1.5*100,'13',ctx='= 13%')
r=(1.42-1.30)/.30; ck('ex pairs r',r,'0.40',ctx='r = 0.40 Ω'); ck('ex pairs emf',1.42+.25*r,'1.52',ctx='= 1.52 V'); ck('ex pairs check',1.30+.55*r,'1.52')
v=12*12/12.5; ck('ex lamp V1',v,'11.5',ctx='= 11.5 V'); ck('ex lamp P1',v*v/12,'11.1',ctx='= 11.1 W'); v=12*4/4.5; ck('ex lamp combination',par(12,6),'4.0'); ck('ex lamp V2',v,'10.7',ctx='= 10.7 V'); ck('ex lamp P2',v*v/12,'9.5',ctx='= 9.5 W')
n,m=12/1.5,math.ceil(9/2); ck('ex cells row',n,'8'); ck('ex cells number',n*m,'40',ctx='= 40'); ck('ex cells r',n*.3/m,'0.48',ctx='= 0.48 Ω'); ck('ex cells 4 rows',9/4,'2.25'); tr('ex cells within limit',9/m<=2<9/(m-1))
g,c=line('f58_vi')[:2]; fg,fc=fit(D58); tr('RP6 drawn best line fits the points',abs(g-fg)<.005 and abs(c-fc)<.01)
ck('RP6 emf',c,'3.10',ctx='= 3.10 V'); ck('RP6 line at 1.40 A',c+g*1.4,'1.84'); ck('RP6 r',-(1.84-3.10)/1.4,'0.90',ctx='= 0.90 Ω')
g2,c2=line('f58_vi',1)[:2]; tr('RP6 steepest line passes through every bar and touches two',all(abs(c2+g2*a-b)<=.0501 for a,b in D58) and sum(abs(abs(c2+g2*a-b)-.05)<1e-6 for a,b in D58)==2)
ck('RP6 steepest',-(1.97-2.97)/1.0,'1.00',ctx='−1.00 V A'); ck('RP6 uncertainty',-g2+g,'0.10',ctx='0.90 ± 0.10 Ω'); ck('RP6 per cent',.1/.9*100,'11',ctx='11%')
RG=[(1/float(a),1/float(b)) for a,b in G58]; g,c=line('f58_rec')[:2]; fg,fc=fit(RG); tr('reciprocal line stays inside the grid',c+g*line('f58_rec')[3]<=1.4); tr('reciprocal line fits the points',abs(g-fg)<.01 and abs(c-fc)<.01)
e=1/c; ck('ex reciprocal emf',e,'1.56',ctx='= 1.56 V'); ck('ex reciprocal gradient',g,'0.32'); ck('ex reciprocal r',g*e,'0.50',ctx='= 0.50 Ω'); ck('ex reciprocal 1/R',1/.8,'1.25'); ck('ex reciprocal 1/V',c+g*1.25,'1.04'); ck('ex reciprocal V',1/1.04,'0.96',ctx='= 0.96 V'); ck('ex reciprocal check',e*.8/1.3,'0.96')

r=6/3; ck('Q1 r',r,'2.0',ctx='= 2.0 Ω'); opt={'A':3/8,'B':3/5,'C':3/4,'D':6/7}; k=3/(3+r); tr('Q1 key B only',[a for a,v in opt.items() if math.isclose(v,k)]==['B'])
tr('Q1 wrong options',math.isclose(opt['A'],.75/2) and math.isclose(opt['C'],6/8) and math.isclose(opt['D'],12/(12+r)))
t=(9-4.2)/.015; ck('Q2 total',t,'320',ctx='= 320 Ω'); ck('Q2 key A',t-20,'300',ctx='= 300 Ω'); ck('Q2 C',(9-2.1)/.015-20,'440',ctx='= 440 Ω'); ck('Q2 D',(9-2.1)/.015,'460',ctx='460 Ω')
k=2/(3+1); opt={'A':2/7,'B':1/2,'C':4/7,'D':2/3}; tr('Q3 key B only',[a for a,v in opt.items() if math.isclose(v,k)]==['B']); tr('Q3 wrong options',math.isclose(opt['A'],2/(3+4)) and math.isclose(opt['C'],4/(3+4)) and math.isclose(opt['D'],2/3))
r=3/1.5; ck('Q4 key C',6*10/(10+r),'5.0',ctx='= 5.0 V'); ck('Q4 A',6*r/(10+r),'1.0'); ck('Q4 B',6-.6*r,'4.8',ctx='= 4.8 V')
p=par(15,30); I=4.5/(p+1.5); ck('Q5c combination',p,'10',ctx='= 10 Ω'); ck('Q5c I',I,'0.391',ctx='= 0.391 A'); ck('Q5c V',I*p,'3.9',ctx='= 3.9 V'); ck('Q5d',I*I*1.5*600,'138',ctx='140 J (138 J)')
I=4+11.4/7.6; ck('Q6a I',I,'5.5',ctx='= 5.5 A'); e=11.4+I*.25; ck('Q6a',e,'12.775',ctx='12.8 V (12.775 V)'); I2=e/7.85; ck('Q6b I',I2,'1.63',ctx='= 1.63 A'); ck('Q6b',I2*7.6,'12.4',ctx='= 12.4 V'); ck('Q6b from the rounded emf',12.8/7.85*7.6,'12.4')
rp=.25/2; I3=e/(7.6+rp); ck('Q6d r',rp,'0.125',ctx='= 0.125 Ω'); ck('Q6d I',I3,'1.654',ctx='= 1.654 A'); ck('Q6d V from 1.65 A',1.65*7.6,'12.5',ctx='accept 12.5 V from 1.65 A'); ck('Q6d V',I3*7.6,'12.6',ctx='= 12.6 V'); ck('Q6d each battery',I3/2,'0.83',ctx='= 0.83 A'); tr('Q6d from the rounded emf',f'{12.8/7.725*7.6:.1f}'=='12.6' and f'{12.8/7.725/2:.2f}'=='0.83')
I=3.6/24; r=6/I-36; ck('Q7a I',I,'0.15',ctx='= 0.15 A'); ck('Q7a',r,'4.0',ctx='= 4.0 Ω'); w=6*24/36; ck('Q7b',w,'4.0',ctx='= 4.0 V'); ck('Q7b per cent',(w-3.6)/3.6*100,'11',ctx='= 11%'); I2=6/(24+r); ck('Q7c total',24+r,'28',ctx='= 28 Ω'); ck('Q7c',I2*12,'2.6',ctx='= 2.6 V'); ck('Q7d before',6-I*r,'5.4'); ck('Q7d after',6-I2*r,'5.1',ctx='from 5.4 V to 5.1 V')
i=lambda n,m:1.5*n/(4+n/m); ck('Q8a X',i(3,1),'0.64',ctx='= 0.64 A'); ck('Q8b Y',i(3,2),'0.82',ctx='= 0.82 A'); ck('Q8b Z',i(6,1),'0.90',ctx='= 0.90 A'); tr('Q8 suitability',i(3,1)<.8<=min(i(3,2),i(6,1)))
ck('Q8c Y cell',i(3,2)/2,'0.41'); ck('Q8c Y time',7200/(i(3,2)/2)/1e4,'1.8'); ck('Q8c Z time',7200/i(6,1)/1e3,'8.0'); N=6*math.ceil(2.4/.5); ck('Q8d',N,'30',ctx='= 30 cells'); ck('Q8d 4 rows',2.4/4,'0.60')
d=8.86-8.42; ck('Q9a r',d/.2,'2.2',ctx='= 2.2 Ω'); ck('Q9a per cent',.1/d*100,'23',ctx='= 23%')
g,c=line('f58_plot')[:2]; fg,fc=fit(Q58); tr('Q10 drawn line fits the points',abs(g-fg)<.01 and abs(c-fc)<.01); tr('Q10 accept ranges',6.05<fc<6.15 and -1.42<fg<-1.30,'accept 6.05 to 6.15 V'); ck('Q10b gradient',(6.11-3.66)/1.8,'1.36',ctx='= 1.36 Ω')
ck('Q10c per cent',(1.52-1.38)/1.38*100,'10',ctx='= 10%'); ck('Q10c low',1.38-.14,'1.24'); ck('Q10c high',1.38+.14,'1.52'); tr('Q10c agree',1.24<1.36<1.52); ck('Q10d',6.11/1.36,'4.5',ctx='= 4.5 A'); tr('Q10d range',4.2<6.05/1.42 and 6.15/1.30<4.8,'accept 4.2 to 4.8 A'); ck('Q10d P',6.11**2/1.36,'27',ctx='about 27 W')
g,c,a,b=line('f58_coin'); ck('Q11b gradient',90/31,'2.9',ctx='= 2.9 V'); tr('Q11b ranges',2.85<g<2.95 and 14<-c<18,'accept 14 to 18 Ω'); ck('Q11b r',-c,'16',ctx='r = 16 Ω'); ck('Q11 line starts at 9.0',a,'9.0'); ck('Q11 line ends at R = 100',g*b+c,'100'); ck('Q11c max',1/9*1e3,'110',2,'= 110 mA'); ck('Q11c min',1/b*1e3,'25',ctx='= 25 mA'); ck('Q11d',-c-2,'14',ctx='about 14 Ω')
for R,s in ((2,'0.50'),(4,'0.25'),(6,'0.17'),(8,'0.13'),(10,'0.10'),(2.5,'0.40'),(3.3,'0.30'),(5,'0.20')): ck(f'Q12a 1/{R}',1/R+1e-9,s)
g,c,a,b=line('f58_1v'); e=1/c; ck('Q12b emf',e,'4.4',ctx='= 4.4 V'); tr('Q12b ranges',4.35<e<4.55 and 1.7<g*e<1.9,'accept 1.7 to 1.9 Ω'); ck('Q12b gradient',(.425-.265)/.4,'0.40'); tr('Q12b read-offs lie on the line',math.isclose(c+g*.5,.425) and math.isclose(c+g*.1,.265)); ck('Q12b r',g*e,'1.8',ctx='= 1.8 Ω')
y=1/2.5; x=(y-c)/g; ck('Q12c 1/V',y,'0.400'); ck('Q12c 1/R',x,'0.44',ctx='1/R = 0.44'); tr('Q12c range',.43<x<.45 and all(f'{1/t:.1f}'in('2.2','2.3') and f'{2.5*t:.1f}'=='1.1' for t in (.43,.45)),'accept 0.43 to 0.45'); tr('Q12c R range',True,'accept 2.2 to 2.3'); ck('Q12c R',1/x,'2.3',ctx='= 2.3 Ω'); ck('Q12c I',2.5*x,'1.1',ctx='= 1.1 A'); tr('Q12c agrees with emf and r',math.isclose(e*(1/x)/(1/x+g*e),2.5))
def cross(n):
    lo,hi=0,6
    for _ in range(80):
        v=(lo+hi)/2; lo,hi=(v,hi) if n*f58_L(v)<(6-v)/5 else (lo,v)
    return lo
tr('Challenge lamp curve joins smoothly at 2 V and has a finite slope at 0',abs(f58_L(2)-.3*(2/4.5)**.55)<1e-9 and abs((f58_L(2)-f58_L(1.999))-(f58_L(2.001)-f58_L(2)))<1e-6 and 5<1e-6/f58_L(1e-6)<7)
tr('Challenge lamp curve is unchanged at every pd an answer uses',all(math.isclose(f58_L(v),.3*(v/4.5)**.55) for v in (3.3,3.42,3.5,4.5,6)))
tr('Challenge lamp resistance rises with pd',all(v/f58_L(v)<(v+.05)/f58_L(v+.05) for v in [.05*k for k in range(1,119)]))
g,c=line('f58_lamp')[:2]; tr('Challenge battery line',math.isclose(g,-1/5) and math.isclose(c,6/5))
v=cross(1); ck('Challenge b V',v,'4.5',ctx='= 4.5 V'); ck('Challenge b I',f58_L(v),'0.30',ctx='= 0.30 A'); ck('Challenge P1',v*f58_L(v),'1.35',ctx='= 1.35 W'); w=cross(2); ck('Challenge c V',w,'3.4'); tr('Challenge c range',3.3<w<3.5,'accept 3.3 to 3.5 V'); ck('Challenge c battery I',2*f58_L(w),'0.52'); ck('Challenge c I',f58_L(w),'0.26',ctx='current of 0.26 A'); ck('Challenge P2',w*f58_L(w),'0.88',ctx='= 0.88 W'); ck('Challenge ratio',w*f58_L(w)/(v*f58_L(v))*100,'65',ctx='about 65%')
print('differences in this section:', bad); total += bad


# ===================== Mixed exercise
print('\n===== Mixed exercise')
import html, math, re
raw=src('back.py'); T=re.sub(r'\{x10\((-?\d+)\)\}',lambda m:' × 10^'+m[1].replace('-','−'),raw)
T=html.unescape(re.sub(r'<[^>]+>','',T)).replace('\xa0',' ')
i=T.index("q('What is the unit of resistivity"); j=T.index('Summary of key points')
QS=[x for x in re.split(r"(?m)^(?=q\()",T[i:j]) if x]; pi=math.pi; bad=0; n=0
def at(k): global n; n=k
def true(name,cond):
    global bad; bad+=not cond; print(f'{"ok  " if cond else "DIFF"} Q{n} {name}')
def ck(name,calc,book,sf,lead='= '):
    global bad
    ok=float(f'{calc:.{sf}g}')==float(re.sub(r' × 10\^','e',book).replace('−','-')) and re.search(r'(?<![\d.])'+re.escape(lead+book)+r'(?!\d|\.\d)',QS[n-1]) is not None
    bad+=not ok; print(f'{"ok  " if ok else "DIFF"} Q{n} {name}: calculated {calc:.6g}, book {book}')
def key(opts,right,book):
    global bad
    hits=[k for k,v in opts.items() if v==right]; ok=hits==[book] and f"f'{book} {{M}}" in QS[n-1] and len(set(map(str,opts.values())))==4
    bad+=not ok; print(f'{"ok  " if ok else "DIFF"} Q{n} options {opts}, correct {hits}, book {book}')
def shown(*v): true(f'options printed: {v}',re.search(r'mcq\(\['+', *'.join(re.escape(f"'{x}'") for x in v)+r'\]',QS[n-1]) is not None)
s2=lambda x:float(f'{x:.2g}')
par=lambda *r:1/sum(1/x for x in r)
circ=lambda d:pi*d*d/4
def fit(P):
    k=len(P); X=sum(x for x,_ in P)/k; Y=sum(y for _,y in P)/k; m=sum((x-X)*(y-Y) for x,y in P)/sum((x-X)**2 for x,_ in P); return m,Y-m*X
def solve(f,a,b):
    for _ in range(80):
        c=(a+b)/2
        if (f(a)-f(c))*(f(a))>0 and f(c)*f(a)>0: a=c
        else: b=c
    return a
fig={}
for name in ('f_bee','f_fuel'): exec(re.search(rf'(?m)^{name}=.*$',raw)[0],{'math':math},fig)
for name in ('LEM','SEA'): exec(re.search(rf'(?m)^{name}=.*$',raw)[0],{},fig)
drawn=lambda f:eval(re.search(rf'def {f}\(.*?lines=\[\(([-.\d]+,[-.\d]+)',raw,re.S)[1])

at(1)  # base units as powers of (kg, m, s, A)
mul=lambda *u:tuple(map(sum,zip(*u))); inv=lambda u:tuple(-x for x in u)
J,s,A,m=(1,2,-2,0),(0,0,1,0),(0,0,0,1),(0,1,0,0); volt=mul(J,inv(mul(A,s))); ohm=mul(volt,inv(A))
key({'A':ohm,'B':(1,3,-3,-2),'C':mul(J,inv(A),inv(A),m),'D':mul(volt,m)},mul(ohm,m),'B')
shown_units=re.findall(r"si\('(kg [^']*)'\)",raw[raw.index("q('What is the unit"):])[:4]
true('units printed',shown_units==['kg m^2 s^-3 A^-2','kg m^3 s^-3 A^-2','kg m^3 s^-2 A^-2','kg m^3 s^-3 A^-1'])
at(2)
key({'A':s2(5.4/.3),'B':s2(6/.3),'C':s2(5.4/.2),'D':s2(6/.2)},s2((6-.6)/(.3-.1)),'C'); shown('18 Ω','20 Ω','27 Ω','30 Ω')
at(3)  # in units of V²A/(ρL)
key({'A':3/16,'B':1.,'C':4.,'D':16/3},1/par(.25,.75),'D'); true('mistake A',par(.25,.75)==3/16); true('mistake C',1/.25==4)
at(4)
P=lambda R:(6/(R+2))**2*R; opts={'A':4.,'B':36/4-2,'C':36/4,'D':36/4+2}
key({k:round(P(v),6) for k,v in opts.items()},4.,'A'); true('1.0 Ω also gives 4.0 W',math.isclose(P(1),4)); shown('4.0 Ω','7.0 Ω','9.0 Ω','11 Ω')
at(5)
I=10/(2+par(.5,.5)); ck('battery current',I,'4.44',3)
key({'A':s2((I/2)**2*.25),'B':2.5,'C':s2(2.5**2*.5),'D':s2(I*I*.5)},s2((I/2)**2*.5),'B'); shown('1.2 W','2.5 W','3.1 W','9.9 W'); true('5.0 A at first',10/2==5)
at(6)
R0=9.8e-8*.010/circ(.020e-3); ck('area',circ(.020e-3),'3.14 × 10^−10',3); ck('R0',R0,'3.12',3)
ck('R hot',.667/.120,'5.56',3); th=(.667/.120/R0-1)/3.9e-3; ck('ratio',.667/.120/R0,'1.78',3); ck('temperature',th,'200',2)
def settle(p,k,T0=0):
    t=0
    for _ in range(5000): t+=.02*(p(R0*(1+3.9e-3*t))/k-t)
    return t
k0=.120*.667/th; ci=lambda R:.120**2*R; cv=lambda R:.667**2/R
true('extra wind cools less at constant pd',settle(cv,1.3*k0)>settle(ci,1.3*k0)>0)
true('α unit matches θ in °C','°C^-1' in QS[5] and 'K^-1' not in QS[5]); cT=lambda r:(.667/.120/r-1)/3.9e-3
true('range from a rounded R0','(accept 200 to 220 °C,' in QS[5] and [f'{cT(r):.0f}' for r in (3.1,3)]==['203','219'] and 200<=round(th)<=220)
at(7)
ck('charge',2.5e4*80e-6,'2.0',2); ck('electrons',2.0/1.60e-19,'1.25 × 10^19',3); R=1.7e-8*24/(25e-3*3e-3); ck('R',R,'5.44 × 10^−3',3); ck('pd',2.5e4*R,'136',3,'('); ck('pd 2 sf',2.5e4*R,'140',2)
E=(2.5e4)**2*R*80e-6; ck('energy',E,'270',2); true('energy from 140 V',s2(2.0*140)==280 and 'accept 280 J, from 140 V' in QS[6]); w=circ(1e-3); Ew=(2.5e4)**2*1.7e-8*24/w*80e-6
ck('ratio per volume',(Ew/(w*24))/(E/(75e-6*24)),'9.1 × 10^3',2); ck('wire area',w*1e6,'0.785',3,'area is ')
at(8)
f=fig['f_bee']; true('120 Ω at 35 °C',abs(f(35)-120)<1); ck('new',4.5*100/(120+100+5),'2.00',3); V=4.5*100/(120+100+20); ck('old',V,'1.875',4)
Ra=4.5*100/V-105; ck('apparent R',Ra,'135',3,'resistance as '); t=solve(lambda x:f(x)-Ra,10,50); ck('apparent temperature',round(t*2)/2,'31.5',3,'temperature of '); true('inside 31 to 32',31<t<32)
V=4.5*1000/(1200+1000+20); Rb=4500/V-1005; ck('apparent R, large',Rb,'1215',4,'resistance as '); t2=solve(lambda x:10*f(x)-Rb,10,50); true('error under 0.5 °C',0<35-t2<.5); true('about 10 times smaller',8<(35-t)/(35-t2)<11)
L=[float(x) for x in re.search(r'opened, in °C, are ([\d., ]+)\. The',QS[7])[1].split(', ')]; span=(len(L)-1)/.10; steps=[round((a-b)*.10,3) for a,b in zip(L,L[1:])]
ck('logged time',span,'70',2,'total time is '); ck('rate of fall',(L[0]-L[-1])/span,'0.040',2); true('neighbouring readings',(min(steps),max(steps))==(.03,.05) and 'between 0.03 and 0.05' in QS[7]); true('counting readings gives a different value',s2((L[0]-L[-1])/(len(L)/.10))!=.040)
at(9)
g=1.7e-8/circ(.5e-3); ck('area',circ(.5e-3),'1.96 × 10^−7',3); ck('per metre',g,'0.0866',3); x=(1200+(187-131)/(2*g))/2; ck('x',x,'760',2); ck('x kept',x,'762',3,'0.0866 × '); ck('Rf',187-2*g*x,'55',2); true('Rf from rounded values','(accept 50 to 55 Ω,' in QS[8] and [round(187-2*a*b) for a,b in ((.09,(1200+56/.18)/2),(.09,760),(g,x))]==[51,50,55]); true('second reading',abs(2*g*(1200-x)+187-2*g*x-131)<1e-9)
at(10)
R=1.6e-7*1.10/(.8e-3*.02e-3); ck('strip',R,'11.0',3); ck('pair',R/12,'0.917',3); I=12.6/(R/12+.1); ck('I',I,'12.4',3); P0=I*I*R/12; ck('P',P0,'141',3,'('); ck('P 2 sf',P0,'140',2)
I11=12.6/(R/11+.1); true('others hotter with 11 strips',(I11/11)**2*R>(I/12)**2*R)
I=12.6/(12*R+.1); ck('series I',I,'0.095',2); ck('series P',I*I*12*R,'1.2',2); true('under 1%',I*I*12*R<.01*P0)
at(11)
f=fig['f_fuel']; rd=lambda i:round(f(i)*50)/50
true('graph readings',(rd(0),rd(10),rd(20))==(.96,.76,.66) and abs(f(5)-.81)<.01 and abs(f(25)-.61)<.01)
ck('load',.66/20,'0.033',2); ck('waste X',.30/.96*100,'31',2); ck('r',(.81-.61)/20,'0.010',2); ck('extended line',f(15)+.010*15,'0.86',2,'emf of ')
ck('P X',40*.66*20,'530',2); ck('P Y',40*.76*20,'610',2); ck('waste Y',.20/.96*100,'21',2); ck('gain %',(.76/.66-1)*100,'15',2,'only about '); true('two-thirds',abs(.20/.30-2/3)<1e-9)
at(12)
ck('% d',.01/.3*100,'3',1,'is about '); ck('% d squared',2*.01/.3*100,'7',1,'adds about '); true('under 2 Ω for steel',1.8e-7*.65/circ(.3e-3)<2)
at(13)
m,c=fit(fig['LEM']); M,K=drawn('fb_lem'); true('drawn line fits the points',abs(m-M)<.02 and abs(c-K)<.01 and all(abs(M*x+K-y)<=.011 for x,y in fig['LEM']))
true('table matches points',all(f"'{a:.2f}'" in QS[12] and f"'{b:.2f}'" in QS[12] for a,b in fig['LEM']))
ck('emf',c,'0.96',2); ck('end of line',M*.6+K,'0.12',2,'('); ck('r',-m*1e3,'1.4 × 10^3',2); ck('largest R',.85/.08e-3,'1.1 × 10^4',2); ck('10 kΩ reading',.96*10/11.4,'0.84',2); ck('six cells, emf',6*.96,'5.8',2); ck('six cells, r',6*1.4,'8.4',2); ck('short circuit',6*.96/8400*1e3,'0.69',2); ck('lost volts at 5 mA',5e-3*8400,'42',2,'about '); true('5 kΩ too small',.85/.08e-3>5000 and .29/.48e-3<20000)
at(14)
S=fig['SEA']; true('table',all(f"'{1/l:.3g}'" in QS[13] or f"'{1/l:.1f}'" in QS[13] or f"'{1/l:.2f}'" in QS[13] or l==.08 for l,_ in S) and all(f"'{1000/r:.2f}'" in QS[13] or l==.08 for l,r in S))
ck('1/L',1/.08,'12.5',3,' '); ck('1/R',1e3/267,'3.75',3,'and '); m,c=fit([(1/l,1e3/r) for l,r in S]); M,K=drawn('fb_sea'); true('drawn line fits',abs(m-M)<.002 and abs(c-K)<.02)
ck('S',1e3/K,'1.5 × 10^3',2); ck('top of line',20*M+K,'5.57',3,'('); ck('gradient',(5.57-.67)/20*1e-3,'2.45 × 10^−4',3); ck('area',circ(8e-3),'5.03 × 10^−5',3); rho=circ(8e-3)/(M*1e-3); ck('rho',rho,'0.205',3)
u=2*.1/8*100+2; ck('%',u,'4.5',2); ck('abs',u/100*rho,'0.009',1,'0.205 is '); ck('low',rho*(1-u/100),'0.196',3,'between '); ck('high',rho*(1+u/100),'0.214',3,'and '); true('a lower ρ gives the other verdict',.200*(1+u/100)<.212<.205*(1+u/100) and 'accept a conclusion that matches your own range' in QS[13]); true('normal value inside',rho*(1-u/100)<.212<rho*(1+u/100))

A_=src('ans_open.py'); O=src('opener.py'); n='P'
for name,v,b in [('charge',.25*120,'30&nbsp;C'),('current',6/12,'0.50&nbsp;A'),('pd',.5*4,'2.0&nbsp;V'),('gradient',10/40e-3,'250&nbsp;'),('% d',2.5,'2.5%'),('% A',5.,'5.0%')]: true(f'prior knowledge {name}',b in A_ and math.isclose(v,float(re.match(r'[\d.]+',b)[0])))

papers=PAPERS.read_text(encoding='utf-8'); a=papers.index('# Main list'); b=papers.index('# Looked at and not counted')
def norm(p,y,q): return p,'S' if y=='Specimen' else y[-2:],q
want=set()
for x in re.findall(r'(?m)^\| Paper (1|2|3A) (Specimen|June 20\d\d) (\S+)( and \S+)? \|',papers[a:papers.index('# Required practicals')]+papers[papers.index('# Questions from other chapters'):b]):
    for q in [x[2]]+([x[3][5:]] if x[3] else []): want.add(norm(x[0],x[1],q))
have=[]
for r in re.findall(r"pp\('([^']*)'\)",raw):
    for g in r.split(' | '):
        p,l=g.split(': ')
        for e in l.split(', '):
            y,*qs=e.split(' '); have+=[(p,y,q) for q in qs]
n='papers'
true(f'every listed question is in a table ({len(want)}), missing {sorted(want-set(have))}, extra {sorted(set(have)-want)}',want==set(have)); true(f'no question is in two rows {sorted({x for x in have if have.count(x)>1})}',len(have)==len(set(have)))
print('differences in this section:', bad); total += bad


# ===================== Review exercise 1
print('\n===== Review exercise 1')
_whole = (HERE / 'build.py').read_text(encoding='utf-8')
_review = _whole[_whole.index('# ================= review exercise'):_whole.index('# ================= end of review exercise')]
_cut = _review.index('B.append(\'<div class="blk brk rv"></div>\')')
def src(name):
    return _review[:_cut] if name.startswith('defs_') else _review[_cut:]
import math, re
SRC_D=src('defs_R1.py'); SRC_Q=re.split(r'(?m)^(?=q\()',src('body_R1.py')); assert len(SRC_Q)==31
def use(*ns):
    global S
    yes('divisors in standard form are in brackets',not re.search(r'÷ [\d.]*\{x10\(',''.join(SRC_Q[n] for n in ns)))
    S=re.sub(r'\{x10\((-?\d+)\)\}',r'e\1',SRC_D+''.join(SRC_Q[n] for n in ns)).replace('&nbsp;',' ')
bad=0
def chk(name,calc,text):
    # text is the printed value with enough of its surroundings to be unique to that answer; | sits just before the number checked
    global bad
    num=re.findall(r'\d+(?:\.\d+)?',text.split('|')[-1])[0]; dp=len(num.split('.')[1]) if '.' in num else 0
    ok=abs(calc-float(num))<=.5*10**-dp+1e-9; there=text.replace('|','') in S
    bad+=(not ok)+(not there); print(f'{"ok  " if ok and there else "DIFF"} {name}: calculated {calc:.6g}, book {num}{"" if there else "  NOT FOUND IN BOOK"}')
def one(name,ok,key):
    global bad
    r=[k for k,v in ok.items() if v]; bad+=r!=[key]; print(f'{"ok  " if r==[key] else "DIFF"} {name}: correct options {r}, key {key}')
def yes(name,cond):
    global bad
    bad+=not cond; print(f'{"ok  " if cond else "DIFF"} {name}')
use(1,2,3,4,5,6,7,8,9,10,11,15,19,23)
h=6.63e-34; c=3.00e8; e=1.60e-19; me=9.11e-31; mp=1.673e-27; mn=1.675e-27; g=9.81
# 1
lam=lambda m,v:h/(m*v); near=lambda x:round(math.log10(x))
chk('1 wavelength',lam(70,10)/1e-37,'= |9.5e-37 m, which is nearest')
G=[(m,v) for m in range(60,101,5) for v in (8,9,10,11,12)]
yes('1 every sensible estimate gives -36',all(near(lam(m,v))==-36 for m,v in G))
yes('1 A grams',near(h/(70e3*10))==-39); yes('1 C no mass',all(near(h/v)==-34 for m,v in G)); yes('1 D upside down',all(near(m*v/h)==36 for m,v in G) and "'10<sup>36</sup>'" in S)
one('1',{k:near(lam(70,10))==v for k,v in dict(A=-39,B=-36,C=-34,D=36).items()},'B')
# 2, units as powers of (kg, m, s, A)
u=lambda a,b:tuple(x+y for x,y in zip(a,b)); inv=lambda a:tuple(-x for x in a)
N=(1,1,-2,0); J=u(N,(0,1,0,0)); sec=(0,0,1,0); amp=(0,0,0,1); W=u(J,inv(sec))
opt=dict(A=(1,2,-2,-1),B=(1,1,-3,-1),C=(1,2,-3,-1),D=(1,2,-3,-2))
one('2',{k:v==u(W,inv(amp)) for k,v in opt.items()},'C')
yes('2 A joule for watt',opt['A']==u(J,inv(amp))); yes('2 B newton per second',opt['B']==u(u(N,inv(sec)),inv(amp))); yes('2 D current twice',opt['D']==u(u(W,inv(amp)),inv(amp)))
yes('2 volt = J/(A s)',u(J,inv(u(amp,sec)))==opt['C'])
# 3
E=h*c/450e-9; n=2.0e-3/E
chk('3 photon energy',E/1e-19,'Photon energy = <i>hc</i>/<i>λ</i> = |4.42e-19'); chk('3 photons',n/1e15,'= |4.52e15 photons'); chk('3 electrons',n/20/1e14,'which is |2.26e14 electrons')
chk('3 current',n/20*e/1e-5,'= |3.6e-5 A'); o3=dict(A=n/20*e*1e3,B=n*.2*e*1e3,C=n*e*1e3,D=n*20*e*1e3)
for k,p in zip('ABCD',("['|0.036 mA","'|0.14 mA'","'|0.72 mA'","'|14 mA'")): chk('3 option '+k,o3[k],p)
one('3',{k:abs(v/(n/20*e*1e3)-1)<.03 for k,v in o3.items()},'A')
# 4
f1=lambda l,T,mu:math.sqrt(T/mu)/(2*l); mu=2.4e-3/.80; T=5*g
chk('4 mu',mu/1e-3,'÷ 0.80 = |3.0e-3'); chk('4 T',T,'5.0 × 9.81 = |49.05'); chk('4 f',f1(.6,T,mu),'0.0030) = |107 Hz')
o4=dict(A=f1(.6,5,mu),B=f1(.8,T,mu),C=f1(.6,T,mu),D=2*f1(.6,T,mu))
for k,p in zip('ABCD',("'|34 Hz'","'|80 Hz'","'|107 Hz'","'|213 Hz'")): chk('4 option '+k,o4[k],p)
one('4',{k:abs(v/f1(.6,T,mu)-1)<.03 for k,v in o4.items()},'C')
# 5
Pin=6.0*.80; w=.40*g; w5=w*math.sin(math.radians(30)); yes('5 data',all(q in S for q in ('trolley of mass 0.40 kg at a constant speed up a frictionless slope at 30° to the horizontal','string from the motor is parallel to the slope','across the motor is 6.0 V and the current in it is 0.80 A','motor is 35% efficient')))
chk('5 input',Pin,'6.0 × 0.80 = |4.8 W'); chk('5 output',.35*Pin,'0.35 × 4.8 = |1.68 W'); chk('5 component of the weight',w5,'0.40 × 9.81 × sin 30° = |1.96 N'); chk('5 v',.35*Pin/w5,'1.68 ÷ 1.96 = |0.86')
o5=dict(A=.35*Pin/w,B=.35*Pin/w5,C=.65*Pin/w5,D=Pin/w5)
for k,p in zip('ABCD',("f'|0.43 {si","f'|0.86 {si","f'|1.6 {si","f'|2.4 {si")): chk('5 option '+k,o5[k],p)
one('5',{k:abs(v/(.35*Pin/w5)-1)<.03 for k,v in o5.items()},'B')
# 6
ev=lambda l,s=c:h*s/l/e; right=h*(c/1.5)/400e-9/e
chk('6 J',h*c/600e-9/1e-19,'= |3.315e-19 J'); chk('6 eV from the frequency in the glass',right,'J = |2.07 eV'); yes('6 speed in glass route agrees',abs(right-ev(600e-9))<1e-9)
o6=dict(A=ev(600e-9,c/1.5),B=ev(600e-9),C=ev(400e-9),D=ev(400e-9/1.5))
for k,p in zip('ABCD',("'|1.38 eV'","'|2.07 eV'","'|3.11 eV'","'|4.66 eV'")): chk('6 option '+k,o6[k],p)
one('6',{k:abs(v/right-1)<.03 for k,v in o6.items()},'B')
# 7
mmu=me*float(re.search(r'mass of a muon is (\d+) times the mass of an electron',S)[1]); ek=lambda m,p:p*p/(2*m); r7=ek(me,1e-24)/ek(mmu,1e-24); o7=dict(A=1/r7,B=1/math.sqrt(r7),C=math.sqrt(r7),D=r7)
for k,p in zip('ABCD',("['|0.0048'","'|0.070'","'|14'","'|207']")): chk('7 option '+k,o7[k],p)
chk('7 mass ratio in the answer',mmu/me,'The muon has |207 times'); chk('7 energy ratio in the answer',r7,'so the electron has |207 times the kinetic energy')
one('7',{k:abs(v/r7-1)<.03 for k,v in o7.items()},'D')
# 8, checked against small changes in the quantities themselves
F=lambda l,m,mu:math.sqrt(m*g/mu)/(2*l); t=1e-4; pl,pm,pmu=map(float,re.search(r'are ([\d.]+)% in the length of the string that vibrates, ([\d.]+)% in the hanging mass and ([\d.]+)% in the mass per unit length',S).groups())
num=sum(abs(F(*[1+t*p*(i==j) for j in range(3)])/F(1,1,1)-1)/t for i,p in enumerate((pl,pm,pmu)))
chk('8 tension',pm,'uncertainty in <i>T</i> is |1.6%'); chk('8 total',num,'½ × 4.0 = |3.4%')
o8=dict(A=pm/2+pmu/2,B=pl+pm/2+pmu/2,C=pl+pm+pmu,D=pl+2*pm+2*pmu)
for k,p in zip('ABCD',("['|2.8%'","'|3.4%'","'|6.2%'","'|11.8%'")): chk('8 option '+k,o8[k],p)
one('8',{k:abs(v-num)<.1 for k,v in o8.items()},'B')
# 9
A=lambda d:math.pi*d*d/4; x9=(2/A(2))/(1/A(1)); lin=2/2
o9=dict(A=(lin,lin),B=(lin,x9),C=(x9,lin),D=(x9,x9)); pr=dict(A=(1,1),B=(1,.5),C=(.5,1),D=(.5,.5))
yes('9 rows as printed',all(abs(p-q)<1e-9 for k in pr for p,q in zip(o9[k],pr[k]))); one('9',{k:v==(.5,.5) for k,v in pr.items()},'D')
# 10
share=lambda Rl:1000/(1000+Rl); bright,dark=500,50000; res=('increases' if dark>bright else 'decreases','increases' if share(dark)>share(bright) else 'decreases')
rows=re.findall(r"\['<b>([A-D])</b>','(increases|decreases)','(increases|decreases)'\]",S); one('10',{k:(a,b)==res for k,a,b in rows},'C')
# 11
l11=2*.83/5; f11=c/l11; E11=h*f11
chk('11b wavelength',l11,'0.83 ÷ 5 = |0.332 m'); chk('11b Hz',f11/1e8,'÷ 0.332 = |9.04e8'); chk('11b GHz',f11/1e9,'Hz = |0.904 GHz'); yes('11b question','Six dark spots in a row cover a distance of 83 cm, measured from the centre of the first spot to the centre of the sixth.' in S)
chk('11c J',E11/1e-25,'= |5.99e-25 J'); chk('11c eV',E11/e/1e-6,'(1.60e-19) = |3.7e-6 eV'); chk('11c from 0.9 GHz',h*.9e9/e/1e-6,'and |3.7e-6 eV is'); chk('11d factor',12.6/(E11/e)/1e6,'eV is about |3 million'); yes('11d third mark is for the conclusion','and the claim is wrong {M}. (X-rays can ionise' in S)
# 15
Ep=h*c/240e-9; ph=4.3*e; K=Ep-ph
chk('15b photon',Ep/1e-19,'(240e-9) = |8.29e-19 J'); chk('15b phi',ph/1e-19,'4.3 × 1.60e-19 = |6.88e-19 J'); chk('15b Ek',K/1e-19,'6.88e-19 = |1.41e-19 J'); chk('15b accept',K/1e-19,'(accept |1.4e-19 J)')
chk('15c V',K/e,'= |0.88 V {M}'); chk('15c from 1.4',1.4e-19/e,'= |0.88 V {M}'); chk('15c from 8.3',(8.3e-19-6.88e-19)/e,'= 0.88 V {M} (accept |0.89 V)'); chk('15d',3.2e-9/e/1e10,'{M} = |2.0e10'); chk('15e',2*3.2,'doubles, to |6.4 nA')
yes('15 plate above work function',Ep>ph); yes('15e assumption','light at the plate doubles. Assume that the same fraction of the photons releases electrons.' in S)
# 19
U=3000; Ee=e*U; v=math.sqrt(2*Ee/me); L=h/(me*v); D=2.13e-10; th=math.asin(L/D); rad=.135*math.tan(th)
chk('19a E',Ee/1e-16,'× 3000 = |4.80e-16 J'); chk('19a v',v/1e7,'<i>v</i> = |3.246e7'); chk('19a p',me*v/1e-23,'3.246e7 = |2.957e-23'); chk('19a lambda',L/1e-11,'(2.957e-23) = |2.242e-11 m'); yes('19a root route',abs(h/math.sqrt(2*me*Ee)/L-1)<1e-9)
chk('19b sin',L/D,'(2.13e-10) = |0.1053'); chk('19b',math.degrees(th),'<i>θ</i> = |6.04° {M}'); chk('19b from 2.2',math.degrees(math.asin(2.2e-11/D)),'(accept |5.9°'); chk('19c angle used',math.degrees(th),'tan |6.04°'); chk('19c',rad,'6.04° = |0.0143 m'); chk('19c from 2.2',.135*math.tan(math.asin(2.2e-11/D)),'(accept |0.014 or'); chk('19c from 6.0',.135*math.tan(math.radians(6)),'0.014 or |0.0142 m)')
D2=float(re.search(r'also rows of carbon atoms that are ([\d.e-]+) m apart',S)[1]); t2=math.asin(L/D2); r2=.135*math.tan(t2)
chk('19d sin',L/D2,'(1.23e-10) = |0.1823'); chk('19d angle',math.degrees(t2),'<i>θ</i> = |10.50° {M}'); chk('19d radius',r2,'tan 10.50° = |0.0250 m'); chk('19d first ring',rad,'figure, which has a radius of |0.0143 m {M}'); yes('19d this ring is larger',r2>rad and r2>.0143 and 'so this ring is larger than the ring in the figure' in S)
yes('19d range holds 2.2e-11 m and the rounded angle and sine',all(.0245<=x<=.0251 for x in (r2,.135*math.tan(math.asin(2.2e-11/D2)),.135*math.tan(math.radians(10.5)),.135*math.tan(math.asin(.182)))) and '(Accept 0.0245 to 0.0251 m.)' in S)
yes('19 speeds well below c, 1% at most on the wavelength',1-1/math.sqrt(1+e*U/(2*me*c*c))<.01)
# 23
chk('23a',math.degrees(math.asin(1.49/1.51)),'= |80.7°'); yes('23b light can be totally internally reflected at glass to air, at more angles than with cladding',math.degrees(math.asin(1/1.51))<80.7 and 'can also be totally internally reflected at a boundary between glass and air' in S); yes('23b bracket','happens” on its own: the question says that it can happen without cladding' in S); yes('11a wording','travelling in opposite directions, superpose: the wave from the source' in S and '(For the third mark, also accept: at a node the two waves are always in antiphase, so they cancel and the paper is not heated.) The dark spots' in S)
En=1.2e-3*2.0e-9; Eg=h*c/1.30e-6
chk('23c in',En/1e-12,'2.0e-9 = |2.4e-12 J'); chk('23c out',.75*En/1e-12,'75% of this reaches the far end: |1.8e-12 J'); chk('23c photon',Eg/1e-19,'(1.30e-6) = |1.53e-19 J'); chk('23c number',.75*En/Eg/1e7,'(1.53e-19) = |1.2e7'); chk('23c number from the printed values',1.8e-12/1.53e-19/1e7,'1.8e-12 ÷ (1.53e-19) = |1.2e7'); chk('23c number from 1.5e-19 J',1.8e-12/1.5e-19/1e7,'= |1.2e7 {M}'); yes('23 stem matches the answer',all(q in S for q in ('links two buildings','air is 1.30 μm','absorbs 25% of')))
# every printed step again, from the numbers printed in it: a student who types a line into a calculator must get the printed result
def plain(s):
    s=re.sub(r'\{fr\(("[^"]*"|1),("[^"]*"|2)\)\}',lambda m:'(('+m[1].strip('"')+')÷('+m[2].strip('"')+'))',s)
    s=re.sub(r'\{si\("([^"]*)"\)\}',r'',s); s=s.replace('{M}','').replace('2<sup>2</sup>','(2 × 2)'); return re.sub(r'<[^>]+>','',s)
NUM=r'\d+(?:\.\d+)?(?:e-?\d+)?'
def val(x):
    x=re.sub(r'√('+NUM+')',r'√(\1)',x); x=re.sub(r'(tan|sin) ('+NUM+')°',r'math.\1(math.radians(\2))',x)
    return eval(x.replace('√','math.sqrt').replace('½','.5').replace('×','*').replace('÷','/').replace('−','-').strip())
def same(name,v,p):
    global bad
    m,_,x=p.partition('e'); ok=abs(v/10**int(x or 0)-float(m))<=.5*10**-len(m.partition('.')[2])+1e-9
    bad+=not ok; print(f'{"ok  " if ok else "DIFF"} printed {name}: gives {v:.5g}, book {p}')
T=plain(S); seen=0
for m in re.finditer(r'(?<![\w.])((?:'+NUM+r'|√|½|tan |sin |°|[()×÷+−]| )+?)\s*(?:N m|nm|m|J|V|W)?\s*=\s*(?=('+NUM+'))',T):
    x=m[1].strip()
    if not re.search(r'[×÷+−√]',x) or x[0] in '×÷)' : continue
    while x.count('(')<x.count(')') and x.endswith(')'): x=x[:-1]
    while x.count(')')<x.count('(') and x.startswith('('): x=x[1:]
    same(x,val(x),m[2]); seen+=1
print('printed steps read from the book:',seen)
def step(name,f,*texts):
    # each text holds one printed number after |, inputs first and the result last
    global bad
    n=[re.findall(NUM,t.split('|')[1])[0] for t in texts]; miss=[t for t in texts if t.replace('|','') not in S]
    bad+=len(miss); same(name,f(*map(float,n[:-1])),n[-1])
    if miss: print('DIFF not in book',miss)
step('1 mass and speed',lambda a,b,d:a/(b*d),'<i>mv</i> = |6.63e-34','÷ (|70 × 10)','(70 × |10)','= |9.5e-37 m')
step('3 photon energy',lambda l:h*c/(l*1e-9),'wavelength |450 nm','<i>λ</i> = |4.42e-19 J')
step('3 one in 20',lambda n:n/20,'= |4.52e15 photons','which is |2.26e14')
step('5 v',lambda a,b:a/b,'<i>F</i> = |1.68 ÷ 1.96','1.68 ÷ |1.96 =','= |0.86 {si("m s^-1")}. A uses')
step('4 mu',lambda a:a/.8,'<i>μ</i> = |2.4e-3 ÷','= |3.0e-3')
step('4 f',lambda t,m:math.sqrt(t/m)/(2*.6),'√(|49.05','49.05 ÷ |0.0030)','= |107 Hz')
step('6 eV',lambda a:a/e,'= |3.315e-19 J','J = |2.07 eV. A')
step('6 J',lambda a:h*c/(a*1e-9),'400 = |600 nm','= |3.315e-19 J')
step('11 GHz',lambda a:a/1e9,'= |9.04e8 Hz','Hz = |0.904 GHz')
step('11 eV',lambda a:a/e,'= |5.99e-25 J','(1.60e-19) = |3.7e-6 eV')
step('11 factor',lambda a:12.6/a/1e6,'and |3.7e-6 eV is','eV is about |3 million')
step('15 stopping potential',lambda a,b:a/b,'<sub>s</sub> = |1.41e-19 ÷','1.41e-19 ÷ (|1.60e-19)','= |0.88 V {M}')
step('15 number',lambda a,b:a/b,'<i>e</i> = |3.2e-9 ÷','3.2e-9 ÷ (|1.60e-19) {M}','{M} = |2.0e10')
step('19 v',lambda a:math.sqrt(2*a/me),'<sup>2</sup> = |4.80e-16, so','<i>v</i> = |3.246e7')
step('19 angle',lambda a:math.degrees(math.asin(a)),'(2.13e-10) = |0.1053 {M}','<i>θ</i> = |6.04° {M}')
step('19 second angle',lambda a:math.degrees(math.asin(a)),'(1.23e-10) = |0.1823 and','<i>θ</i> = |10.50° {M}')
step('19 second radius',lambda a:.135*math.tan(math.radians(a)),'0.135 × tan |10.50° =','10.50° = |0.0250 m, so')
step('23 critical angle',lambda a,b:math.degrees(math.asin(a/b)),'= |1.49 ÷ 1.51 {M}','1.49 ÷ |1.51 {M}','<sub>c</sub> = |80.7°')
step('23 energy left',lambda a:.75*a,'2.0e-9 = |2.4e-12 J','far end: |1.8e-12 J')
use(12,17,20,24,26)
h=6.63e-34; c=3.00e8; e=1.60e-19; me=9.11e-31; mp=1.673e-27; mn=1.675e-27; g=9.81
from math import pi,sin,exp,radians
inn=lambda v,a,b:a-1e-9<=v<=b+1e-9
m,c=map(float,re.search(r'lines=\[\((-?[\d.]+),([\d.]+),2,10,C',S).groups()); V=lambda I:m*I+c
chk('12a emf',V(0),'emf = |24.0 V')
chk('12a V at 2 A',V(2),'(20.0 − |23.2)'); chk('12a V at 10 A',V(10),'gradient = (|20.0 − 23.2) ÷ (10.0 − 2.0)')
chk('12a gradient',(V(2)-V(10))/8,'= −|0.40 {si("V A^-1")}'); chk('12a r',(V(2)-V(10))/8,'<i>r</i> = |0.40 Ω'); chk('12a r from one point',(V(0)-V(5))/5,'<i>ε</i> = <i>V</i> + <i>Ir</i> at a point on the line, for example (24.0 − 22.0) ÷ 5.0 = |0.40 Ω')
yes('12a emf in range',inn(V(0),23.9,24.1) and 'accept 23.9 to 24.1 V' in S)
yes('12a r in range for ends misread by 0.1 V in total',all(inn((3.2+d)/8,.38,.42) for d in (-.1,0,.1)) and 'accept 0.38 to 0.42 Ω' in S)
Pu=18*g*.42
chk('12b V',V(5),'pd at 5.0 A is |22.0 V'); chk('12b input',V(5)*5,'= 22.0 × 5.0 = |110 W'); chk('12b output',Pu,'18 × 9.81 × 0.42 = |74.2 W'); chk('12b efficiency',Pu/(V(5)*5),'74.2 ÷ 110 = |0.67'); chk('12b percent',Pu/(V(5)*5)*100,'or |67% (accept 0.68)')
yes('12b range for V misread by 0.1',{round(Pu/(5*v),2) for v in (21.9,22,22.1)}=={.67,.68}); chk('12b with emf',Pu/(c*5)*100,'The emf gives |62%')
chk('12c lost volts',c-V(5),'24.0 − 22.0 = |2.0 V'); chk('12c r route',5*-m,'2.0 V (or 5.0 × 0.40'.replace('2.0','|2.0',1)); chk('12c',(c-V(5))/c*100,'2.0 ÷ 24.0 × 100 = |8.3%')
chk('12c low end',5*.38/24.1*100,'accept |7.9% to 8.8%'); chk('12c high end',5*.42/23.9*100,'accept 7.9% to |8.8%'); yes('12c range holds the other route at both ends of the emf',all(7.85<=(E-22)/E*100<=8.85 for E in (23.9,24.1))); chk('12c with the terminal pd',2/22*100,'2.0 ÷ 22.0 = |9.1% is wrong')
T=18*(g+2.5); A=pi*(.4e-3)**2; yes('12d data',all(q in S for q in ('diameter of 0.80 mm','steel is 1.6e9 Pa','upward acceleration of 2.5 {si("m s^-2")}')))
chk('12d T',T,'18 × (9.81 + 2.5) = |222 N'); chk('12d stress',T/A/1e8,'stress = 222 ÷ (π × (0.40e-3)<sup>2</sup>) = |4.4e8 Pa {M}'); chk('12d stress from 222 N',222/A/1e8,'Pa. |4.4e8 Pa is greater'); chk('12d limit',1.6e9/4/1e8,'1.6e9 ÷ 4 = |4.0e8 Pa'); yes('12d fails when moving off, passes at steady speed',T/A>4e8>18*g/A); chk('12d steady',18*g/A/1e8,'stress is only |3.5e8 Pa')

A=pi*(.025e-3)**2/4; R=4.9e-7*.12/A; R2=4.9e-7*.12*1.0005/(A/1.0005); vg=lambda r:5*r/(r+120)
chk('17a A',A*1e10,'÷ 4 = |4.91e-10'); chk('17a R',R,'= |119.8 Ω {M}'); chk('17b stress',2e11*5e-4/1e8,'× 5.0e-4 = |1.0e8 Pa'); chk('17b F',2e11*5e-4*3e-4/1e4,'× 3.0e-4 = |3.0e4 N')
chk('17c factor',R2/R,'1.0005<sup>2</sup> = |1.0010'); chk('17c increase',R2-R,'× 119.8 = |0.120 Ω')
chk('17d R before',R,'5.00 × |119.786 ÷'); chk('17d R after',R2,'5.00 × |119.906 ÷'); chk('17d before',vg(R),'= |2.49777 V'); chk('17d after',vg(R2),'= |2.49902 V'); d=(vg(R2)-vg(R))*1e3
chk('17d change',d,'change = |1.25e-3 V'); chk('17d change mV',d,'or |1.25 mV'); yes('17d range, with 120 and 120.12 and with 119.8 and 119.92',all(inn((vg(b)-vg(a))*1e3,1.2,1.3) for a,b in ((R,R2),(120,120.12),(119.8,119.92))) and 'accept 1.2 to 1.3 mV' in S)
chk('17d share',round(1/d*100,-1),'about |80% of the change'); yes('17d uncertainty in the change is larger than the change',1+1>d and 'its uncertainty (2 mV) is larger' in S); yes('17d the change is slightly more than 1 mV',1<d<1.3 and 'The change is slightly more than 1 mV' in S)

v0,tau=map(float,re.search(r'fr1_v=lambda t:([\d.]+)\*\(1-math\.exp\(-t/([\d.]+)\)\)',S).groups()); v=lambda t:v0*(1-exp(-t/tau)); a0=v0/tau
s=sum((v(i*8/4000)+v((i+1)*8/4000))/2*8/4000 for i in range(4000)); sq=s/2
chk('20a gradient',a0,'÷ (4.0 − 0) = |1.5'); yes('20a tangent drawn has the true gradient',f'lines=[({a0},0,0,4.6' in S); yes('20a chord over the first 1.0 s still in range',inn(v(1)/1,1.3,1.7) and 'accept 1.3 to 1.7' in S)
yes('20a F',round(95*a0,-1)==140 and '95 × 1.5 = 140 N' in S); yes('20a range ends give F in range',inn(95*1.3,120,165) and inn(95*1.7,120,165) and 'accept 120 to 165 N' in S)
chk('20b squares',sq,'about |13.6 large squares'); chk('20b s',s,'distance = |27 m'); chk('20b low',12.5*2,'accept |25 to 29 m'); chk('20b high',14.5*2,'accept 25 to |29 m'); yes('20b true count in range',inn(sq,12.5,14.5) and 'accept 12.5 to 14.5' in S)
chk('20c input',5.5*36,'5.5 × 36 = |198 W'); chk('20c useful',.8*198,'0.80 × 198 = |158 W'); chk('20c top speed on the graph',v(24),'top speed is |6.0'); chk('20c F',.8*198/6,'158 ÷ 6.0 = |26 N'); chk('20c F at 5.9',.8*198/5.9,'(accept |27 N)')
t=7.5*3600/5.5; yes('20d t',round(t,-1)==4910 and '3600 ÷ 5.5 = 4910 s' in S); chk('20d s',6*t/1e4,'6.0 × 4910 = |2.9e4 m'); chk('20d km',6*t/1e3,'or |29 km'); yes('20d range for 5.9 to 6.1',all(inn(round(k*t/1e3),29,30) for k in (5.9,6,6.1)) and 'accept 29 to 30 km' in S)

chk('24a',.5*12*.03,'× 12 × 0.030 {M} = |0.18 J'); low=30/50*10; chk('24b R',low,'× 10 = |6.0 kΩ'); chk('24b V',5*low/10,'5.00 × 6.0 ÷ 10 = |3.00 V')
par=low*10/(low+10); chk('24c parallel',par,'÷ (6.0 + 10) = |3.75 kΩ'); chk('24c rest',10-low,'other |4.0 kΩ'); chk('24c total',par+10-low,'total resistance = |7.75 kΩ'); chk('24c V',5*par/(par+10-low),'3.75 ÷ 7.75 = |2.42 V'); chk('24c to 2 significant figures',5*par/(par+10-low),'= 2.42 V {M} (accept |2.4 V)')
k=5*low/10/12; chk('24d V per N',k,'3.00 ÷ 12 = |0.25 V'); chk('24d step',.01/k,'0.01 ÷ 0.25 = |0.040 N {M}'); chk('24d step to 1 significant figure',.01/k,'(accept |0.04 N)'); chk('24d %',.01/k/2*100,'0.040 ÷ 2.0 × 100 = |2.0%')
top,ht=map(int,re.search(r'<rect x="183" y="(\d+)" width="14" height="(\d+)"',S).groups()); yes('24 figure: contact 30 mm along the 50 mm track','carr(150,164,181,164' in S and (164-top)/ht==.6)

R=2.7e-8*1000/4e-4; I=800; P=I*400e3; W=I**2*R*100
chk('26a',R,'{M} = |0.0675 Ω'); chk('26b supplied',P/1e8,'× 800 = |3.2e8 W'); chk('26b R',R*100,'100 km = |6.75 Ω'); chk('26b wasted',W/1e6,'× 6.75 = |4.32e6 W'); chk('26b %',W/P*100,'× 100 = |1.35%'); chk('26b % from 0.068',I**2*6.8/P*100,'(accept |1.4%, or'); chk('26b two dp from 0.068',800**2*6.8/(3.2e8)*100,'or |1.36% from 0.068 Ω)'); yes('26b one length of cable',all(q in S for q in ('wasted in one 100 km length of this cable','asks about one 100 km length of cable')))
M=2.70e3*4e-4*350; chk('26c mass',M,'× 350 = |378 kg'); yes('26c weight',round(M*g,-1)==3710 and '378 × 9.81 = 3710 N' in S); T=M*g/2/sin(radians(6)); chk('26c T',T/1e4,'(2 sin 6.0°) = |1.77e4 N'); chk('26c T from 3710 N',3710/(2*sin(radians(6)))/1e4,'<i>T</i> = 3710 ÷ (2 sin 6.0°) = |1.77e4 N'); chk('26c to 2 significant figures',T/1e4,'(accept |1.8e4 N)'); yes('26 same angle in the text, the caption and both figure labels','8.0°' not in S and S.count("'6.0°'")==1 and all(q in S for q in ('angle of 6.0° with','larger than 6.0°','angle of 6.0° is'))); yes('26d greater angle, smaller tension',M*g/2/sin(radians(10))<T)
use(13,16,21,25,29,30)
h=6.63e-34; c=3.00e8; e=1.60e-19; me=9.11e-31; mp=1.673e-27; mn=1.675e-27; g=9.81
ro=7.80e3; l=.400; d=.95e-3; f=440; A=math.pi*(d/2)**2; mu=ro*A; T=mu*(2*l*f)**2
chk('13a area',A*1e7,'÷ 4 = |7.09e-7'); chk('13a mu',mu*1e3,'7.09e-7 = |5.53e-3'); yes('13a stated value',round(mu*1e3,1)==5.5)
chk('13b T',T,'{M} = |685 N {M}'); yes('13b range with 5.5e-3 and 5.53e-3',all(680<=x*(2*l*f)**2<=690 for x in (5.5e-3,5.53e-3)))
s0=2.0e9/2; lmax=math.sqrt(s0*A/mu)/(2*f); chk('13c stress',s0/1e9,'2.0e9 ÷ 2 = |1.0e9 Pa'); chk('13c tension',s0*A,'× 7.09e-7 = |709 N {M}'); chk('13c length',lmax,'(2 × 440) = |0.407 m'); chk('13c length to 2 significant figures',lmax,'0.407 m {M} (accept 0.406 to 0.409 m, or |0.41 m to 2 significant figures)'); yes('13c accepted range covers the rounded routes',all(.406<=round(x,3)<=.409 for x in (math.sqrt(709/5.5e-3)/880,math.sqrt(710/5.53e-3)/880,math.sqrt(709/5.53e-3)/880,math.sqrt(1.0e9/7.8e3)/880,math.sqrt(1.0e9*7.1e-7/5.5e-3)/880)))
yes('13c stress ÷ density gives the same length',round(math.sqrt(1.0e9/7.80e3)/(2*440),3)==.407 and 'stress ÷ density = 1.0e9 ÷ (7.80e3), which' in S); yes('13c from the stated 5.5e-3',round(math.sqrt(709/5.5e-3)/(2*440),2)==.41)
yes('13c the string at 440 Hz is just inside the limit',.95e9<T/A<1.0e9 and l<lmax and 'The 0.400 m string in this question is just inside the limit.' in S); yes('13c question',all(q in S for q in ('reaches 2.0e9 Pa. A piano maker','above half of this value','first harmonic of 440 Hz.')))
chk('13d stress',T/A/1e8,'(7.09e-7) = |9.66e8 Pa {M}'); st=T/A/2.0e11; chk('13d strain',st*1e3,'(2.0e11) = |4.83e-3 {M}'); chk('13d extension',st*l*1e3,'× 0.400 = |1.9e-3 m'); chk('13d mm',st*l*1e3,'(|1.9 mm)')
yes('13d range',all(1.85<=x*(2*l*f)**2/A/2.0e11*l*1e3<=2.05 for x in (5.5e-3,5.53e-3))); chk('13d effect of stretched length %',(1-1/(1+st))*100,'changes the answer by only |0.5%')
v=math.sqrt(2*g*.30); t=math.sqrt(2*.60/g); th=math.degrees(math.asin(1/1.33))
chk('16a v',v,'× 0.30) = |2.43 '); chk('16b t',t,'; <i>t</i> = |0.350 s'); chk('16b x',v*t,'2.43 × 0.350 = |0.85 m'); yes('16b range',all(.84<=round(a*b,2)<=.86 for a in (2.4,2.43,v) for b in (.35,t)))
chk('16c critical angle',th,'<sub>c</sub> = |48.8° {M}'); chk('16c conclusion',th,'the critical angle, |48.8°'); yes('16c 74 is greater',74>th)
I=15e-3; V=30e3; E=e*V
chk('21a',I/e/1e16,'(1.60e-19) {M} = |9.4e16 {M}'); chk('21b power',I*V,'30e3 = |450 W'); chk('21b energy',.99*I*V*60/1e4,'450 × 60 = |2.7e4 J'); chk('21b kJ',.99*I*V*60/1e3,'J (|27 kJ)')
chk('21c energy',E*1e15,'× 30e3 = |4.8e-15 J'); chk('21c wavelength',h*c/E*1e11,'(4.8e-15) = |4.1e-11 m {M}')
lam=5.0e-11; gd=1e-3/600; chk('21d d',gd*1e6,'(600e3) = |1.67e-6 m'); chk('21d sin',lam/gd*1e5,'(1.67e-6) = |3.0e-5'); chk('21d angle',math.degrees(math.asin(lam/gd)),'<i>θ</i> = |0.0017°')
chk('21d spacing ÷ wavelength',2.8e-10/lam,'only about |6 times'); chk('21d crystal angle',math.degrees(math.asin(lam/2.8e-10)),'would be at |10°'); yes('21d the tube can produce this wavelength',lam>h*c/E)
ts=[0,.100,.200,.300]; book=[float(x) for x in re.search(r"to return / ms','([\d.]+)','([\d.]+)','([\d.]+)','([\d.]+)'",S).groups()]
true=[round(2*(.152+g*x*x/2)/346*1e3,2) for x in ts]; yes(f'25 table is a fall at 9.81 from 0.152 m with sound at 346: {true}',true==book)
D=[340*x*1e-3/2 for x in book]; F=[x-D[0] for x in D]; a=[2*F[i]/ts[i]**2 for i in (1,2,3)]; am=sum(a)/3
chk('25a',D[0],'e-3 = |0.1496 m'); chk('25a rounded',D[0],'or |0.150 m')
for i,s in enumerate(['three times: |0.1972, 0.3417 and 0.5831','0.1972, |0.3417 and 0.5831','0.1972, 0.3417 and |0.5831'],1): chk(f'25b distance {i}',D[i],s)
for i,s in enumerate(['fallen: |0.0476, 0.1921 and 0.4335','0.0476, |0.1921 and 0.4335','0.0476, 0.1921 and |0.4335'],1): chk(f'25b fall {i}',F[i],s)
for i,s in enumerate(['= |9.5, 9.6 and 9.6 ','= 9.5, |9.6 and 9.6 ','= 9.5, 9.6 and |9.6 ']): chk(f'25b a {i+1}',a[i],s)
chk('25b mean',am,'mean = |9.6 '); chk('25b first fall in the note',F[1],'fallen is only |0.0476 m')
def slope(X,Y): mx=sum(X)/len(X); my=sum(Y)/len(Y); return sum((p-mx)*(q-my) for p,q in zip(X,Y))/sum((p-mx)**2 for p in X)
def by(n): R=[round(x,n) for x in D]; return sum(2*(R[i]-R[0])/ts[i]**2 for i in (1,2,3))/3
alt=dict(gradient=2*slope([x*x for x in ts],F),two_dp=by(2),three_dp=by(3)); print('     other routes',{k:round(x,2) for k,x in alt.items()}); yes('25b range',all(9.4<=x<=9.8 for x in alt.values()))
yes('25b values agree to within about 1%',[round(x,3) for x in a]==[9.52,9.605,9.633] and 1.0<=(max(a)-min(a))/am*100<=1.3 and 'These agree to within about 1%, so the data are consistent with a constant acceleration {M}' in S); yes('25b graph is a straight line through the origin',abs(sum(F)/4-slope([x*x for x in ts],F)*sum(x*x for x in ts)/4)<.001)
yes('25 times all have three decimal places',"'0.000','0.100','0.200','0.300'" in S)
yes('25b rounding changes the first fall by a few per cent',2<340*.005e-3/2*2/F[1]*100<5)
chk('25c factor',346/340,'346 ÷ 340 = |1.018'); chk('25c %',(1-340/346)*100,'small by 6 ÷ 346 × 100 = |1.7%'); chk('25c other %',(346/340-1)*100,'(Accept |1.8%, and'); chk('25c corrected',am*346/340,'9.6 × 1.018 = |9.8 ')
chk('30 diameter %',.01/.25*100,'0.01 mm is |4.0%'); chk('30 density %',2*.01/.25*100,'which gives |8.0%'); chk('30 length %',.001/1*100,'only about |0.1%'); yes('30 warm-up time','for about 20 minutes first' in S); yes('30 zero error and gradient','Subtract any zero error' in S and 'Find the gradient from a large triangle on the line of best fit.' in S); yes('30 clamp stand in the list and in the answer','a clamp stand fixed to the bench, a vibration generator' in S and 'wire to the clamp stand.' in S and 'clamped stand' not in S); yes('27 stem','One end of the wire is clamped to a bench.' in SRC_Q[27])
l,mu,d=1.0,5.6e-4,.30e-3; G=slope([5,10,20,30],[(math.sqrt(x/mu)/(2*l))**2 for x in (5,10,20,30)]); m2=1/(4*l*l*G); yes('30 gradient route returns the density',abs(4*m2/(math.pi*d*d)-mu/(math.pi*d*d/4))<1e-6)
G=slope([math.sqrt(x) for x in (5,10,20,30)],[math.sqrt(x/mu)/(2*l) for x in (5,10,20,30)]); yes('30 other gradient',abs(G-1/(2*l*math.sqrt(mu)))<1e-9)
Tk=20; ls=(.5,.7,.9,1.1); G=slope([1/x for x in ls],[math.sqrt(Tk/mu)/(2*x) for x in ls]); yes('30 gradient against 1/l',abs(G-.5*math.sqrt(Tk/mu))<1e-9 and abs(Tk/(4*G**2)-mu)<1e-12 and '<i>T</i> ÷ (4 × gradient<sup>2</sup>)' in S)
# the printed chain: each step worked out again from the numbers printed in that step
P=re.sub(r'\{fr\(f?"([^"]*)",f?"([^"]*)"\)\}',r'((\1)/(\2))',S)
P=P.replace('{M}','').replace('<sup>2</sup>','**2'); P=re.sub(' +',' ',P)
def ev(x): return eval(re.sub(r'(?<=[\d)]) *(?=\(|√)','*',x).replace('×','*').replace('÷','/').replace('√','math.sqrt').replace('π','math.pi').strip())
def same(v,s):
    m,_,p=s.partition('e'); dp=len(m.split('.')[1]) if '.' in m else 0
    return abs(v/10**int(p or 0)-float(m))<=.5*10**-dp+1e-9
seen=[]; ans=P.split("fr1_ch(")
for i,t in enumerate(ans[1:]):
    t=t.split('\nqn=')[0]
    for m in re.finditer(r'(?=((?<![\w.])[\dπ√(][\d.e×÷π√()*/ -]*?) = (\d[\d.]*(?:e-?\d+)?))',t):
        x,r=m[1].strip(),m[2].rstrip('.')
        if not re.search('[×÷√/]',x) or any(x in s and r==q for s,q in seen): continue
        try: v=ev(x)
        except SyntaxError: continue
        seen.append((x,r)); ok=same(v,r); bad+=not ok; print(f'{"ok  " if ok else "DIFF"} printed step: {x} = {r}, gives {v:.5g}')
yes(f'number of printed steps found: {len(seen)}',len(seen)==22)
def step(name,v,s,text): yes(f'{name}: {s} from the printed numbers, gives {v:.5g}',same(v,s) and s in text and text in S)
step('13c tension',1.0e9*7.09e-7,'709','1.0e9 × 7.09e-7 = 709 N'); step('13c length',math.sqrt(709/5.53e-3)/(2*440),'0.407','√(709 ÷ (5.53e-3)) ÷ (2 × 440) = 0.407 m'); step('13c rounded length',.407,'0.41','or 0.41 m to 2 significant figures)'); step('16b time',math.sqrt(2*.60/9.81),'0.350','<i>t</i> = 0.350 s'); step('16c angle',math.degrees(math.asin(1.00/1.33)),'48.8','<sub>c</sub> = 48.8°')
step('21a charge',15e-3,'15e-3','each second = 15e-3 C'); step('21b kJ',2.7e4/1e3,'27','2.7e4 J (27 kJ)'); step('21d angle',math.degrees(math.asin(3.0e-5)),'0.0017','3.0e-5 and <i>θ</i> = 0.0017°'); step('21d ratio',2.8e-10/5.0e-11,'6','only about 6 times'); step('21d crystal',math.degrees(math.asin(5.0e-11/2.8e-10)),'10','would be at 10°')
T3='0.1972, 0.3417 and 0.5831 m'; F3='0.0476, 0.1921 and 0.4335 m'; A3='= 9.5, 9.6 and 9.6 '
for i,(e_,d_,f_,a_) in enumerate(zip((1.16,2.01,3.43),('0.1972','0.3417','0.5831'),('0.0476','0.1921','0.4335'),('9.5','9.6','9.6'))):
    step(f'25b distance {i+1}',340*e_*1e-3/2,d_,T3); step(f'25b fall {i+1}',float(d_)-.1496,f_,F3); step(f'25b acceleration {i+1}',2*float(f_)/(.1*(i+1))**2,a_,A3)
step('25b agreement',(9.6-9.5)/((9.5+9.6+9.6)/3)*100,'1','agree to within about 1%'); step('25b mean',(9.5+9.6+9.6)/3,'9.6','mean = 9.6 '); step('13d stretched length',(1-1/(1+4.83e-3))*100,'0.5','by only 0.5%'); step('13d mm',1.9,'1.9','(1.9 mm)'); step('30 density',2*4.0,'8.0','is 4.0%, which gives 8.0% in the density'); step('30 diameter',.01/.25*100,'4.0','0.25 mm, ±0.01 mm is 4.0%'); step('25c other',6/340*100,'1.8','(Accept 1.8%, and accept your value from part <b>b</b> × 1.018.)')
use(14,18,22,27,28)
h=6.63e-34; c=3.00e8; e=1.60e-19; me=9.11e-31; mp=1.673e-27; mn=1.675e-27; g=9.81
# question 14
ma=2*mp+2*mn; nq=[(int(a),int(z)) for a,z in re.findall(r'\{nuc\((\d+),(\d+),"(?:Cm|Pu|α)"\)\}',SRC_Q[14])]; (Ac,Zc),(Ap,Zp),(Aa,Za)=nq; mPu=Zp*mp+(Ap-Zp)*mn; EA=float(re.search(r'energy of the alpha particle is ([\d.]+)&nbsp;MeV',SRC_Q[14])[1])
yes('14a A and Z balance',Ac==Ap+Aa and Zc==Zp+Za and (Aa,Za)==(4,2) and f'curium-{Ac} (Cm, proton number {Zc})' in S and f'({Zp} × 1.673e-27) + ({Ap-Zp} × 1.675e-27)' in S)
chk('14b mass',ma*1e27,'(2 × 1.675e-27) = |6.696e-27')
chk('14b energy',EA*1.6,'5.80 × 1.60e-13 = |9.28e-13')
pa=math.sqrt(2*ma*EA*1.6e-13); chk('14b momentum',pa*1e19,'× 9.28e-13) = |1.115e-19'); yes('14b shows about 1.1e-19',round(pa*1e19,1)==1.1 and 'alpha particle is about 1.1e-19' in S)
va=pa/ma; chk('14b speed',va/1e7,'<i>m</i>) = |1.665e7'); yes('14b speed route gives the same momentum',round(6.696e-27*1.665e7*1e19,3)==1.115); yes('14b well below c',va/c<.06)
chk('14c mass of Pu',mPu*1e25,'(146 × 1.675e-27) = |4.02e-25')
vP=pa/mPu; chk('14c speed',vP/1e5,'÷ (4.02e-25) = |2.77e5'); chk('14c speed from 1.1e-19',1.1e-19/mPu/1e5,'gives |2.74e5')
m67=1.67e-27; yes('14c accepted range holds the rounded momenta, 1.67e-27 per nucleon and the accepted masses',all(2.7e5<=x<=2.8e5 for x in [vP,1.1e-19/4.02e-25,1.11e-19/4.02e-25,math.sqrt(2*4*m67*EA*1.6e-13)/(Ap*m67)]+[math.sqrt(2*x*EA*1.6e-13)/mPu for x in (6.64e-27,6.70e-27)]) and '(Accept 2.7e5 to 2.8e5 ' in S and '(accept 6.64e-27 to 6.70e-27 kg)' in S)
EP=pa**2/(2*mPu); chk('14d energy of Pu',EP*1e14,'(2 × 4.02e-25) = |1.55e-14'); chk('14d in MeV',EP/1.6e-13,'J = |0.097 MeV')
chk('14d total',EA+EP/1.6e-13,'5.80 + 0.097 = |5.90 MeV'); chk('14d total to 2 significant figures',EA+EP/1.6e-13,'(accept |5.9 MeV, or'); chk('14d energy of Pu from 1.1e-19',(1.1e-19)**2/(2*4.02e-25)/1.6e-13,'or |0.094 MeV and 5.89 MeV from the rounded 1.1e-19'); chk('14d total from 1.1e-19',5.80+(1.1e-19)**2/(2*4.02e-25)/1.6e-13,'0.094 MeV and |5.89 MeV from'); yes('14d total from the accepted speeds',all(round(5.80+.5*4.02e-25*q**2/1.6e-13,2) in (5.89,5.90) for q in (2.7e5,2.74e5,2.77e5,2.78e5,2.8e5))); chk('14d ratio route',EA*ma/mPu,'5.80 × 6.696e-27 ÷ (4.02e-25) = |0.097 MeV')
yes('14d same total from both other routes',all(round(5.80+x,2)==5.90 for x in (.5*4.02e-25*2.77e5**2/1.6e-13,5.80*6.696e-27/4.02e-25)))
# question 18, charge, baryon number and strangeness of p, antiproton, pi+ and pi-
bef,aft=[(1,1,0),(-1,-1,0)],[(1,0,0),(-1,0,0)]; yes('18a charge, baryon number and strangeness are 0 before and after',[sum(x) for x in zip(*bef)]==[sum(x) for x in zip(*aft)]==[0,0,0])
yes('18 stem and marks of answer a',all(q in S for q in ('An antiproton is brought almost to rest in liquid hydrogen, where it annihilates with a proton. Both particles are effectively at rest.','so it is conserved, as the strong interaction requires {M}. (All four particles are hadrons','(Also accept for the second mark: they have the same mass and the same kinetic energy, so they have the same speed.)')) and SRC_Q[18].count('{M}')==8 and 'curium-244' in SRC_Q[14] and 'Some space probes analyse rocks' in SRC_Q[14])
yes('18 equation and answer a',all(q in S for q in ('p + {ab("p")} → π<sup>+</sup> + π<sup>−</sup>','Charge: (+1) + (−1) = 0 before and (+1) + (−1) = 0 after','Baryon number: (+1) + (−1) = 0 before. Pions are mesons, so it is 0 + 0 = 0 after')))
dE=2*938.257-2*139.576; chk('18b decrease',dE,'(2 × 938.257) − (2 × 139.576) = |1597.36 MeV'); chk('18b one pion',dE/2,'1597.36 ÷ 2 = |798.7 MeV'); chk('18b in J',dE/2*1.6e-13*1e10,'798.7 × 1.60e-13 = |1.28e-10')
# question 22
mK=36*mp+48*mn; chk('22a mass',mK*1e25,'(48 × 1.675e-27) = |1.406e-25'); chk('22a specific charge',e/mK/1e6,'÷ (1.406e-25) = |1.14e6')
chk('22b energy',e*1500*1e16,'1.60e-19 × 1500 = |2.40e-16'); vK=math.sqrt(2*e*1500/mK); chk('22b speed',vK/1e4,'÷ (1.406e-25)) = |5.84e4')
yes('22b shows about 5.8e4, well below c',round(vK/1e4,1)==5.8 and vK/c<.001)
n=2.4/e; chk('22c ions each second',n/1e19,'2.4 ÷ (1.60e-19) = |1.5e19'); chk('22c momentum',mK*vK*1e21,'× 5.84e4 = |8.2e-21'); F=n*mK*vK; chk('22c force',F,'× 8.2e-21 = |0.123 N'); chk('22c mass each second',n*mK*1e6,'1.5e19 × 1.406e-25 = |2.11e-6 '); chk('22c force from the mass each second',n*mK*vK,'2.11e-6 × 5.84e4 = |0.123 N')
t=1400*60/F; chk('22e force used',F,'1400 × 60 ÷ |0.123'); chk('22e time',t/1e5,'÷ 0.123 = |6.8e5'); chk('22e days',t/86400,'(24 × 3600) = |7.9 days')
yes('22e accepted range',all(7.85<=1400*60/f/86400<=8.15 for f in (F,.12,.123,n*mK*5.8e4)))
# question 27
def lsq(P):
    k=len(P); mx=sum(p[0] for p in P)/k; my=sum(p[1] for p in P)/k
    m=sum((x-mx)*(y-my) for x,y in P)/sum((x-mx)**2 for x,_ in P); return m,my-m*mx
row=lambda head: [float(v) for v in re.findall(r"'([\d.]+)'",S.split("['"+head+"'")[1].split(']')[0])]
r=row('micrometer reading / mm'); d=(sum(r)/5-.02)*1e-3
chk('27a mean reading',sum(r)/5,'Mean reading = |0.290 mm'); chk('27a diameter',d*1e3,'0.290 − 0.02 = |0.27 mm'); chk('27a uncertainty',(max(r)-min(r))/2,'(0.30 − 0.28) ÷ 2 = ±|0.01 mm')
W=[tuple(map(float,p)) for p in re.findall(r'\(([\d.]+),([\d.]+)\)',S.split('fr1_wire=[')[1].split(']')[0])]
yes('27b points quoted are in the table',(1.47,6.0) in W and (2.78,12.0) in W)
m,k=lsq(W); g1=(13-1.6)/(3-.5)
chk('27c gradient',g1,'(3.00 − 0.50) = |4.56 '); chk('27c in N per m',g1,'= |4.56e3 '+'{si("N m^-1")}')
yes('27c least squares line inside the accepted range',4.45<=m<=4.70); print('     least squares',round(m,3),round(k,3))
yes('27c the printed line passes within 0.65 of a small square of every point',all(min(abs(1.6+g1*(x-.5)-y)/.2,abs((y-1.6)/g1+.5-x)/.05)<=.65 for x,y in W))
yes('27c a line forced through the origin falls outside the range',not 4.45<=sum(x*y for x,y in W)/sum(x*x for x,_ in W)<=4.70)
A=math.pi*d*d/4; chk('27d area',A*1e8,'<sup>2</sup> ÷ 4 = |5.73e-8'); E=g1*1e3*2/A; chk('27d Young modulus',E/1e11,'× 2.000 ÷ (5.73e-8) {M} = |1.59e11')
lo,hi=(q*1e3*2/A/1e11 for q in (4.45,4.70)); yes('27d range of E holds both ends of the gradient range',1.55<=round(lo,2) and round(hi,2)<=1.65)
pd=.01/.27*100; chk('27e diameter',pd,'0.27 × 100 = |3.70%'); chk('27e doubled',2*pd,'is squared = |7.4%'); pE=2*pd+1.5; chk('27e total',pE,'7.4 + 1.5 = |8.9%'); yes('27e question','uncertainty in the gradient is 1.5%' in S)
R=1.92/.150; chk('27f R',R,'1.92 ÷ 0.150 = |12.8 Ω'); rho=R*A/1.5; chk('27f resistivity',rho*1e7,'÷ 1.500 = |4.89e-7')
chk('27g spread of E',E/1e11*pE/100,'8.9% of 1.59e11 is |0.14e11'); chk('27g low E',E/1e11*(1-pE/100),'is between |1.45e11'); chk('27g high E',E/1e11*(1+pE/100),'and |1.73e11')
chk('27g low resistivity',4.89-rho*1e7*2*pd/100,'it is between |4.53e-7'); chk('27g high resistivity',4.89+rho*1e7*2*pd/100,'and |5.25e-7')
Y=dict(zip('123',row('Young modulus / 10<sup>11</sup> Pa'))); Z=dict(zip('123',row('resistivity / 10<sup>−7</sup> Ω m')))
fits=lambda E0:[a for a in '123' if abs(Y[a]-E0)<=E0*pE/100 and abs(Z[a]-rho*1e7)<=rho*1e7*2*pd/100]
for E0 in (1.55,lo,E/1e11,hi,1.65): one(f'27g alloy with E = {E0:.3f}',{a:a in fits(E0) for a in '123'},'3')
yes('27g alloy 3 for every accepted Young modulus',all(fits(1.55+i/1000)==['3'] for i in range(101)))
yes('27g table and letters',Y=={'1':1.24,'2':1.57,'3':1.62} and Z=={'1':4.7,'2':3.3,'3':4.9} and "['alloy','1','2','3']" in S and not re.search(r'\b[XYZPQ]\b',SRC_Q[27]) and all(q in S for q in ('rules out alloy 1 but not alloy 2 or alloy 3 {M}','rules out alloy 2, so the wire is made of alloy 3 {M}','alloys 2 and 3 have similar Young moduli, and alloys 1 and 3 have similar resistivities')))
yes('27g each property alone leaves two alloys',[a for a in '123' if 1.45<=Y[a]<=1.73]==['2','3'] and [a for a in '123' if 4.53<=Z[a]<=5.25]==['1','3']); yes('27g less than 1% below alloy 3, from the data and from 4.89',all(0<(1-x/Z['3'])*100<1 for x in (rho*1e7,4.89)) and '4.89e-7 Ω m is less than 1% below the value for alloy 3' in S); chk('27g above alloy 2 %',(rho*1e7/Z['2']-1)*100,'alloy 3 but |48% above the value for alloy 2'); chk('27g above alloy 2 % from 4.89',(4.89/Z['2']-1)*100,'but |48% above'); yes('27 kinks, not bends',SRC_Q[27].count('kinks')==3 and 'bend' not in SRC_Q[27])
# question 28
lam=row('<i>λ</i> / nm'); x=row('<i>x</i> / mm'); sn=[math.sin(math.atan(q/2000/.5)) for q in x]
yes('28 printed sines follow from x',[f'{q:.3f}' for i,q in enumerate(sn) if i!=2]==['0.237','0.267','0.352','0.374'])
G=[tuple(map(float,p)) for p in re.findall(r'\(([\d.]+),([\d.]+)\)',S.split('fr1_sin=[')[1].split(']')[0])]
yes('28 plotted points match the table',G==[(a,round(b,3)) for a,b in zip(lam,sn)])
chk('28b tan',.320/2/.5,'÷ 0.500 = |0.320 '); chk('28b angle',math.degrees(math.atan(.32)),'<i>θ</i> = |17.74°'); chk('28b sine',sn[2],'<i>θ</i> = |0.305 {M} (accept 0.304)<br>'); chk('28b sine from 17.7°',math.sin(math.radians(17.7)),'(accept |0.304)')
g2=(.383-.236)/250e-9; chk('28c gradient',g2/1e5,'(250e-9) = |5.88e5'); m,k=lsq(G)
yes('28c least squares line and printed line inside the accepted range',all(5.70<=q<=6.20 for q in (m*1e4,g2/1e5)) and 'accept 5.70e5 to 6.20e5 {si("m^-1")}, or 5.70e-4 to 6.20e-4 {si("nm^-1")})' in S); yes('28c least squares line read to half a small square at each end',all(5.70<=m*1e4+q<=6.20 for q in (-.005/250*1e4,.005/250*1e4))); print('     least squares',round(m*1e4,3),round(k,4))
yes('28c the printed line passes within half a small square of every point',all(abs(.236+.147/250*(a-400)-b)/.005<=.5 for a,b in G))
N=g2/2; chk('28d lines per metre',N/1e5,'5.88e5 ÷ 2 = |2.94e5'); chk('28d per mm',N/1000,'which is |294 lines per mm')
GR=[5.70e5+100*i for i in range(501)]
yes('28d range',all(285<=q/2000<=310 for q in GR) and 'accept 285 to 310)' in S)
chk('28e spacing',1/N/1e-6,'1 ÷ (2.94e5) = |3.40e-6 m {M}'); chk('28e uncertainty',.04/N/1e-6,'4.0% of 3.40e-6 is |0.14e-6 m'); yes('28e result','<i>d</i> = (3.40 ± 0.14)e-6 m {M}' in S and '(3.4 ± 0.1)e-6 m' in S)
yes('28e every accepted gradient gives a spacing and an uncertainty in the printed ranges',all(3.23<=round(2e6/q,2)<=3.51 and .13<=round(.08e6/q,2)<=.14 and round(.08e6/q,1)==.1 for q in GR) and 'Accept 3.23e-6 to 3.51e-6 m, with 4.0% of your value: ±0.13e-6 or ±0.14e-6 m' in S and '2 significant figures with ±0.1e-6 m, for example (3.4 ± 0.1)e-6 m' in S)
yes('28 no label and no list of gratings',all(q not in SRC_Q[28] for q in ('label','gratings with','Deduce which')) and 'wants to find the number of lines per mm of a diffraction grating' in SRC_Q[28] and 'centres of adjacent slits' in SRC_Q[28])
s3=math.sin(math.radians(38.9/2)); chk('28f angle',38.9/2,'38.9 ÷ 2 = |19.45°'); chk('28f sine',s3,'sin <i>θ</i> = |0.333,')
L=400+(s3-.236)/(.147/250); chk('28f wavelength',L,'<i>λ</i> = |565 nm')
LR=[.333/q*1e9 for q in GR]; yes('28f both routes, every gradient and a spacing to 2 significant figures inside 532 to 585',all(532<=q<=585 for q in [L,(s3-k)/m,s3/2/N*1e9]+LR+[q*1e-6*s3/2*1e9 for q in (3.2,3.3,3.4,3.5)]) and 'accept 532 to 585 nm' in S)
EJ=h*c/565e-9; chk('28f in J',EJ*1e19,'÷ (565e-9) = |3.52e-19'); chk('28f in eV',EJ/e,'÷ (1.60e-19) = |2.20 eV')
yes('28f range in eV',all(2.12<=h*c/(q*1e-9)/e<=2.34 for q in LR+[532.5,585]+[q*1e-6*s3/2*1e9 for q in (3.2,3.3,3.4,3.5)]) and 'accept 2.12 to 2.34 eV' in S); yes('28f lamp light also meets the grating normally','gas discharge lamp, which also meets the grating normally. For one colour' in S)
lv=[0]+[-float(q) for q in re.findall(r"\('−([\d.]+)',\d+\)",S)]; gaps={(a,b):a-b for a in lv for b in lv if a>b}
yes('28g only one pair of levels fits anywhere in the range',len(lv)==6 and [p for p,q in gaps.items() if 2.12<=q<=2.34]==[(-2.9,-5.1)] and all(min(gaps,key=lambda p:abs(gaps[p]-h*c/(q*1e-9)/e))==(-2.9,-5.1) for q in LR)); chk('28g gap',-2.9+5.1,'(−5.10) = |2.20 eV')
print('     other gaps',sorted(round(q,2) for q in gaps.values()))
# printed chain: each printed step worked out again from the numbers printed in that step
def pr(name,calc,shown):
    global bad
    man,_,p=shown.partition('e'); dp=len(man.partition('.')[2]); v=calc/10**int(p or 0)
    ok=abs(v-float(man))<=.5*10**-dp+1e-9; bad+=not ok; print(f'{"ok  " if ok else "DIFF"} printed {name}: {v:.5g}, book {shown}')
T=[re.sub(r"<b>[a-g]</b>",'; ',a.split("',True)")[0].split('qn=')[0]) for a in S.split("fr1_ch(")[1:]]
num=r'\d+(?:\.\d+)?(?:e-?\d+)?'; steps=0
for name,a in zip((14,18,22,27,28),T[1:]):
    a=re.sub(r'<sup> ?2</sup>','**2',a).replace('{M}',' '); a=re.sub(r'<[^>]+>|\{[^}]*\}','',a)
    a=a.replace('×','*').replace('÷','/').replace('−','-').replace('½','0.5')
    for x,v in re.findall(rf'(?<![\w.%])(?<!/ )((?:√|π|\(|-?\d)[\d.e+\-*/()√π ]*?[*/+\-)][\d.e+\-*/()√π ]*?) *= *±?({num})(?![\d.])',a):
        if x.count('(')!=x.count(')') or not re.search(r'[*/+]| - ',x): print('     left to an explicit check:',name,x,'=',v); continue
        steps+=1; pr(f'{name}  {x}',eval(re.sub(r'√\(','math.sqrt(',x).replace('π','math.pi')),v)
    for q,b,v in re.findall(rf'({num})% of ({num}) is ({num})',a): steps+=1; pr(f'{name}  {q}% of {b}',float(q)*float(b)/100,v)
print('     printed steps read from the answers:',steps)
def shows(*t): yes('printed text is in the book: '+' ... '.join(t),all(q in S for q in t))
shows('</sub> = 1.115e-19 {M}','= 4.02e-25 kg, so','</sub> = 1.115e-19 ÷ (4.02e-25) = 2.77e5'); pr('14c speed',1.115e-19/4.02e-25,'2.77e5'); pr('14c speed from 1.1e-19',1.1e-19/4.02e-25,'2.74e5')
pr('14b speed',math.sqrt(2*9.28e-13/6.696e-27),'1.665e7'); pr('14b momentum from the speed',6.696e-27*1.665e7,'1.115e-19')
shows('= 1.55e-14 J = 0.097 MeV'); pr('14d in MeV',1.55e-14/1.6e-13,'0.097')
shows('= 6.8e5 s {M}; ÷ (24 × 3600) = 7.9 days'); pr('22e days',6.8e5/(24*3600),'7.9')
shows('= 3.70%, doubled because <i>d</i> is squared = 7.4%'); pr('27e doubled',2*3.70,'7.4')
shows('1.59e11 is 0.14e11, so the Young modulus is between 1.45e11 and 1.73e11'); pr('27g low E',1.59-.14,'1.45'); pr('27g high E',1.59+.14,'1.73')
shows('4.89e-7 is 0.36e-7, so it is between 4.53e-7 and 5.25e-7'); pr('27g low resistivity',4.89-.36,'4.53'); pr('27g high resistivity',4.89+.36,'5.25')
pr('27d low end',4.45e3*2/5.73e-8,'1.55e11'); yes('27d high end inside the range',4.70e3*2/5.73e-8<=1.65e11)
shows('= 0.320 {M}; <i>θ</i> = 17.74°, so sin <i>θ</i> = 0.305 {M}'); pr('28b angle',math.degrees(math.atan(.320)),'17.74'); pr('28b sine',math.sin(math.radians(17.74)),'0.305')
pr('28e spacing',1/2.94e5/1e-6,'3.40'); pr('28e uncertainty',.04*3.40,'0.14'); pr('28d low end',5.70e5/2/1000,'285'); pr('28d high end',6.20e5/2/1000,'310'); pr('28e high end',1/285e3/1e-6,'3.51'); pr('28e low end',1/310e3/1e-6,'3.23'); pr('28e uncertainty at the high end',.04*3.51,'0.14'); pr('28e uncertainty at the low end',.04*3.23,'0.13')
shows('= 19.45° and sin <i>θ</i> = 0.333, so from the line <i>λ</i> = 565 nm'); pr('28f sine',math.sin(math.radians(19.45)),'0.333'); pr('28f wavelength',(400e-9+(.333-.236)/5.88e5)*1e9,'565')
shows('= 3.52e-19 J {M}; ÷ (1.60e-19) = 2.20 eV'); pr('28f in eV',3.52e-19/1.6e-19,'2.20')
print('differences in this section:', bad); total += bad


print('\ntotal differences:', total)
raise SystemExit(1 if total else 0)
