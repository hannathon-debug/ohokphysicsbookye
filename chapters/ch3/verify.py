"""Separate solutions for Chapter 3.

Every worked example and every question is recalculated here from the data in
the question, then compared with the value printed in the book. Run it after
any change to build.py:

    python chapters/ch3/verify.py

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


# ===================== 3.1 Progressive waves
print('\n===== 3.1 Progressive waves')
import math,re
D=src('defs_31.py'); T=src('body_31.py'); W=src('ans_31.py'); bad=0
def chk(name,calc,snip,where=D,dp=None,scale=1):
    global bad
    num=re.search('«(.+?)»',snip)[1]; book=float(num.replace('−','-').replace(' ',''))
    d=len(num.split('.')[1]) if '.' in num else 0
    d=d if dp is None else dp; s=1 if calc>=0 else -1
    val=s*math.floor(abs(calc)/scale*10**d+.5+1e-7)/10**d
    ok=abs(val-book)<1e-9; there=snip.replace('«','').replace('»','') in where; bad+=not(ok and there)
    print(f'{"ok  " if ok and there else "DIFF"} {name}: calculated {calc/scale:.6g}, book {num}{"" if there else ", NOT IN SOURCE"}')
def yes(name,cond):
    global bad
    bad+=not cond; print('ok  ' if cond else 'DIFF',name)
def one(name,truth,key):
    r=[k for k,v in truth.items() if v]; yes(f'{name}: correct options {r}, key {key}',r==[key])
def fig(pat,where=D):
    m=re.findall(pat,where); assert len(m)==1,(pat,len(m)); m=m[0]
    return [float(x) for x in (m if isinstance(m,tuple) else m.split(','))]
c=3.00e8; pi=math.pi; pc=lambda u,v:u/v*100

chk('Ex wire speed',.80/5.0e-3,'= «160»&nbsp;m',T)
chk('Ex scanner wavelength',1540/2.5e6,'= «6.2»{x10(-4)}',T,scale=1e-4); chk('Ex scanner waves',2.5e6*1.6e-6,'= «4.0»\'',T); chk('Ex scanner length',1540*1.6e-6,'= «2.5»{x10(-3)}',T,scale=1e-3)
chk('Ex phase wavelength',340/500,'= «0.68»&nbsp;m',T); yes('Ex phase X to Y is pi/2',math.isclose(.17/.68,1/4)); chk('Ex phase X to Z in pi',2*1.53/.68,'= «4.5»π',T); chk('Ex phase X to Z in rad',2*pi*1.53/.68,'give «14»&nbsp;rad',T)
yes('Ex phase Y and Z a whole cycle apart',math.isclose((1.53-.17)/.68%1,0,abs_tol=1e-9))
t=20.4/40; v=170/t; u=pc(.5,85)+pc(.3,20.4)
chk('Ex clap time',t,'= «0.510»&nbsp;s',T); chk('Ex clap speed',v,'= «333»&nbsp;m',T); chk('Ex clap %1',pc(.5,85),'= «0.59»%',T); chk('Ex clap %2',pc(.3,20.4),'= «1.5»%',T); chk('Ex clap total',u,'total = «2.1»%',T); chk('Ex clap absolute',u*v/100,'of 333 = «7»',T)
chk('Box light time',300/c,'takes «1.0»&nbsp;μs',T,scale=1e-6); chk('Box sound time',300/340,'about «0.9»&nbsp;s',T)
A,P,x0=fig(r'f31_s\(([\d.,]+)\),C\)\],\'0.5 ms'); chk('Ex scope end of 2 cycles',x0+2*P,'= «9.0» − 0.6',T); chk('Ex scope 2 cycles',2*P,'= «8.4» divisions',T); chk('Ex scope T',P*.5,'0.5 = «2.1»&nbsp;ms',T)
chk('Ex scope f',1/(P*.5e-3),'= «480»&nbsp;Hz\',\'1 mark: use',T,-1); chk('Ex scope unrounded',1/(P*.5e-3),'is «476»&nbsp;Hz',T); chk('Ex scope height',2*A,'highest = «5.2»',T); chk('Ex scope amplitude',A*5,'5 = «13»&nbsp;mV',T)
A,P,x0,o=fig(r'f31_s\(([\d.,]+)\),C\)\],\'20 μs'); pk=x0+P/4
yes('Ex off-centre peaks at 1.0 and 8.2',math.isclose(pk,1) and math.isclose(pk+2*P,8.2)); chk('Ex off-centre T',P*20,'20 = «72»&nbsp;μs',T); chk('Ex off-centre f',1/(P*20e-6),'= «1.4»{x10(4)}',T,scale=1e4); chk('Ex off-centre V',A*.2,'0.2 = «0.36»&nbsp;V',T)
up=P*(.5+math.asin(o/A)/pi); chk('Text part above line',up,'«2.3» divisions above the line',T); chk('Text part below line',P-up,'and «1.3» below',T)
P,d,_,_=fig(r'f31_pair\(([\d.,]+),\'50',T); chk('Ex two signals cycle',P,'0.8 = «6.4» divisions<br>',T); chk('Ex two signals T',P*50,'50 = «320»&nbsp;μs',T); chk('Ex two signals f',1/(P*50e-6),'= «3100»&nbsp;Hz',T,-2); chk('Ex two signals shift',d,'0.8 = «1.2» divisions',T); chk('Ex two signals phase',2*pi*d/P,'= «1.2»&nbsp;rad',T); chk('Ex two signals in pi',2*d/P,'or «0.38»π',T); chk('Ex two signals fraction',d/P,'«0.19» of a cycle',T)
a,_,b,_=fig(r'f31_echo\(\[\(([\d.]+),([\d.]+)\),\(([\d.]+),([\d.]+)\)\],\'2 ms',T); t=(b-a)*2e-3; chk('Ex lake divisions',b-a,'1.0 = «6.4» divisions',T); chk('Ex lake time',t*1e3,'= «12.8»&nbsp;ms',T); chk('Ex lake distance',1480*t,'= «18.9»&nbsp;m',T); chk('Ex lake depth',740*t,'= «9.5»&nbsp;m',T)
chk('Ex settings volts',60/8,'= «7.5», so',T); yes('Ex settings y-gain 10',min(g for g in (5,10,20,50) if 60/g<=8)==10); chk('Ex settings T',1e3/1250,'= «0.80»&nbsp;ms',T); yes('Ex settings time-base 0.2 only',[b for b in (.1,.2,.5,1) if 2<=10*b/.8<=3]==[.2])
chk('Ex settings before',pc(.1,60/50),'= «8.3»%',T); chk('Ex settings after',pc(.1,60/10),'= «1.67»%',T)
chk('Text cycle at 1 ms',.8/1,'covers «0.8» divisions',T); chk('Text cycle at 0.2 ms',.8/.2,'and «4.0» divisions at 0.2',T); chk('Text cycles at 0.2 ms',10*.2/.8,'shows «2.5» cycles instead',T); chk('Text cycles at 1 ms',10*1/.8,'instead of «12.5»',T); yes('Settings figures show 30 mV, 1.25 kHz','f31_s(.6,.8,0)' in T and 'f31_s(3,4,0),C)],u=26' in T and .6*50==3*10==30 and math.isclose(.8*1,4*.2))

f=6.0/2.4; one('Q1',{k:(A,F)==(4.0,f) for k,A,F in (('A',8,.4),('B',8,2.5),('C',4,2.5),('D',4,5))},'C'); chk('Q1 f',f,'2.4 = «2.5»&nbsp;Hz'); yes('Q1 slips: period 0.40, half wavelength 5.0',math.isclose(1/f,.4) and 6/1.2==5)
y=lambda x,t:math.cos(2*pi*(x/1.2+t)); vel=lambda x:(y(x,1e-6)-y(x,-1e-6))/2e-6
one('Q2',{'A':math.isclose((.45-.15)/1.2*2,1/4),'B':vel(.15)>0,'C':math.isclose(abs(vel(.6)),2*pi,rel_tol=1e-3),'D':math.isclose(vel(.9),2*pi,rel_tol=1e-3)},'D')
l=c/9.4e9; r=c*84e-6/2; chk('Q3a',l,'(«3.19»{x10(-2)}',scale=1e-2); chk('Q3b',9.4e9*.25e-6,'= «2350» (accept'); chk('Q3b pulse length',c*.25e-6,'pulse is «75»&nbsp;m'); chk('Q3c there and back',2*r,'= «2.52»{x10(4)}',scale=1e4); chk('Q3c',r,'aircraft = «1.26»{x10(4)}',scale=1e4); chk('Q3d angle',l/2.4,'2.4 = «0.0133»&nbsp;rad'); chk('Q3d',r*l/2.4,'= «170»&nbsp;m (accept 160',dp=-1)
l=340/850; chk('Q4a wavelength',l,'850 = «0.40»&nbsp;m'); chk('Q4a degrees',.15/l*360,'= «135»°'); yes('Q4a 3pi/4',math.isclose(2*.15/l,3/4)); chk('Q4a rad',2*pi*.15/l,'accept «2.4»&nbsp;rad'); chk('Q4b',.15/340,'340 = «4.4»{x10(-4)}',scale=1e-4); chk('Q4c',l/2-.15,'0.15 = «0.05»&nbsp;m'); chk('Q4d',340/.15,'= «2270»&nbsp;Hz',dp=-1)
_,l,_=fig(r'f31_s\(([\d.,]+)\),0,2\.4,C,\'\'\)\],\[\(\.8'); A2,P,_=fig(r'f31_s\((-[\d.,]+)\),0,\.6'); v=l/P; chk('Q5a',v,'0.50 = «3.2»&nbsp;m')
prof=lambda x,t,s:3*math.sin(2*pi*(x-s*v*t)/l); hist=lambda t:A2*math.sin(2*pi*t/P)
fit={s:all(abs(prof(.8,k/50,s)-hist(k/50))<1e-9 for k in range(31)) for s in (1,-1)}; yes(f'Q5b only travel to the left fits Figure 2 {fit}',fit=={1:False,-1:True})
yes('Q5c crests 0, 1.6; trough 0.8; zeros 0.4, 1.2, 2.0',all(abs(prof(x,.125,-1)-h)<1e-9 for x,h in ((0,3),(1.6,3),(.8,-3),(.4,0),(1.2,0),(2,0))))
yes('Q5d pi/4',math.isclose(2*(1-.8)/l,1/4)); first={n:max(range(500),key=lambda k:prof(x,k*P/500,-1)) for n,x in (('P',.8),('Q',1.))}; yes(f'Q5d Q peaks first {first}',first['Q']<first['P'])
yes('Q6a 2pi/3',math.isclose((4/.75-4/.8)%1,1/3)); chk('Q6a rad',2*pi/3,'(«2.1»&nbsp;rad)'); t=1/(1/.75-1/.8); chk('Q6b',t,'0.80 = «12»&nbsp;s'); chk('Q6c',t/2,'<b>c</b> «6.0»&nbsp;s'); yes('Q6b both have whole cycles',all(math.isclose(t/p,round(t/p)) for p in (.8,.75)))
k=100/8/math.sqrt(100); chk('Q7a speed',100/8,'8.00 = «12.5»&nbsp;m'); chk('Q7a',k,'= «1.25» {M}; unit'); v=k*math.sqrt(225); chk('Q7b speed',v,'= «18.75»&nbsp;m'); chk('Q7b',v/225,'225 = «0.083»&nbsp;Hz'); chk('Q7b k 1.3',1.3*15/225,'accept «0.087»&nbsp;Hz'); chk('Q7c root',k*10.4,'10.4 = «13.0»'); chk('Q7c',(k*10.4)**2,'= «169»&nbsp;m'); chk('Q7c k 1.3',(1.3*10.4)**2,'or «180»&nbsp;m',dp=-1)
pts=[tuple(map(float,q)) for q in re.findall(r'\((\.37|\.66|\.96|1\.25|1\.54),(\d00)\)',D)]; n=len(pts); mx=sum(p[0] for p in pts)/n; my=sum(p[1] for p in pts)/n
m=sum((x-mx)*(y-my) for x,y in pts)/sum((x-mx)**2 for x,_ in pts); yes(f'Q8 five points, best-fit gradient {m:.1f} inside 330 to 355',n==5 and 330<m<355)
chk('Q8a',500/c,'= «1.7»{x10(-6)}',scale=1e-6); chk('Q8c',400/1.17,'= «340»&nbsp;m',dp=-1); chk('Q8d intercept',mx-my/m,'about «0.08»&nbsp;s too long')
w=[.31,.44,.35,.40,.35]; h=(max(w)-min(w))/2; chk('Q8e half range',h,'2 = «0.065»&nbsp;s'); chk('Q8e mean',sum(w)/5,'mean is «0.37»&nbsp;s'); chk('Q8e 100 m',pc(h,sum(w)/5),'so «18»%'); chk('Q8e 500 m',pc(.07,1.54),'= «4.5»%')
g=(6/3,25/5); one('Q9',{k:q==g for k,q in {'A':(.5,5),'B':(.5,10),'C':(2,10),'D':(2,5)}.items()},'D'); yes('Q9 figure: 3 div high, 5 div per cycle','(1,0),(1,3),(3.5,3),(3.5,0),(6,0)' in D); yes('Q9 half-cycle slip gives 10 ms',25/2.5==10)
P,d,_,_=fig(r'f31_pair\(([\d.,]+),\'2 ms'); chk('Q10a T',P*2,'2 = «12»&nbsp;ms'); chk('Q10a',1/(P*2e-3),'= «83»&nbsp;Hz'); chk('Q10b',2*pi*d/P,'= «1.5»&nbsp;rad'); chk('Q10b in pi',2*d/P,'(«0.47»π'); chk('Q10c time',d*2,'2 = «2.8»&nbsp;ms'); chk('Q10c',3/(d*2e-3),'= «1100»&nbsp;m',dp=-2); chk('Q10d',(d+P)*2,'= «14.8»&nbsp;ms')
yes('Q10 accepted ranges hold for readings 0.1 div out',all(82<=round(1e3/(2*q))<=85 for q in (5.9,6,6.1)) and all(1.3<=2*pi*e/q<=1.65 and 1000<=3/(e*2e-3)<=1200 for e in (1.3,1.4,1.5) for q in (5.9,6,6.1)))
A,P,x0,o=fig(r'f31_s\(([\d.,-]+)\),C\)\],\'1 ms'); yes('Q11 five peaks on the screen',[0<=x0+P/4+i*P<=10 for i in range(6)]==[True]*5+[False]); chk('Q11a four cycles',4*P,'4 cycles = «8.3» divisions'); chk('Q11a T',P,'= «2.08»&nbsp;ms'); chk('Q11a',1/(P*1e-3),'= «480»&nbsp;Hz (accept 475',dp=-1); yes('Q11a range',all(475<=4e3/q<=490 for q in (8.2,8.3,8.4)))
chk('Q11b divisions',2*A,'point = «4.8» divisions'); chk('Q11b',A*5,'5 = «12»&nbsp;mV'); chk('Q11c offset',-o,'middle is «0.6» divisions'); yes('Q11c part above is shorter',P*(.5+math.asin(o/A)/pi)<P/2)
yes('Q11d only 2 cycles fit at 0.5 ms',int(10/(2*P))==2); chk('Q11d one cycle',2*P,'about «4.2» divisions'); chk('Q11d before',pc(.1,4*P),'is «1.2»% as before'); chk('Q11d after',pc(.1,2*2*P),'is «1.2»% as before')
A,P,_,o=fig(r'f31_s\((\.6,\.7,0,1)\)'); one('Q12',{k:s=='y' and dv<0 and dt<0 for k,s,dv,dt in (('A','x',-1,-1),('B','y',-1,-1),('C','y',-1,1),('D','y',1,-1))},'B'); yes('Q12 waveform is above centre, short, with many cycles',o>0 and 2*A<2 and 10/P>3)
chk('Q13a',3/8,'8 = «0.375»&nbsp;V'); yes('Q13a 0.5 V',min(q for q in (.2,.5,1,2) if 3/q<=8)==.5); chk('Q13a 0.2 V',3/.2,'need «15» divisions'); chk('Q13b T',1e6/125e3,'= «8.0»&nbsp;μs'); yes('Q13b 2 μs only',[b for b in (1,2,5,10) if 2<=10*b/8<=3]==[2]); chk('Q13b cycles',10*2/8,'shows «2.5» cycles')
chk('Q13c amplitude',1.5/.5,'amplitude of «3.0» divisions'); chk('Q13c cycle',8/2,'every «4.0» divisions'); chk('Q13d amplitude',1/.5,'Amplitude «2.0» divisions'); chk('Q13d shift',3/8*4,'it is «1.5» divisions'); chk('Q13d first peak',4/4+1.5,'peak at «2.5» divisions'); chk('Q13e cycles',30/8,'has «3.75» cycles'); chk('Q13e cycles before',16/8,'instead of «2», and'); chk('Q13e divisions',30/2,'needs «15» divisions instead'); chk('Q13e divisions before',16/2,'instead of «8» {M}'); chk('Q13e cycles on the screen',min(30,10*2)/8,'the first «2.5» cycles'); chk('Q13e one cycle at 5 μs',8/5,'covers «1.6» divisions instead of 4.0'); chk('Q13e burst at 5 μs',30/5,'in «6.0» divisions'); yes('Q13 answer figure','f31_s(3,4,0),C),(f31_s(2,4,1.5)' in D)
X,_,Y,_,Z,_=fig(r'f31_echo\(\[\(([\d.]+),([\d.]+)\),\(([\d.]+),([\d.]+)\),\(([\d.]+),([\d.]+)\)\]'); t=(Y-X)*.2e-3; s=(Z-Y)*.2e-3
chk('Q14a divisions',Y-X,'0.4 = «3.6» divisions'); chk('Q14a time',t*1e3,'= «0.72»&nbsp;ms'); chk('Q14a there and back',1480*t,'= «1.07»&nbsp;m'); chk('Q14a',740*t,'= «0.53»&nbsp;m'); chk('Q14b divisions',Z-Y,'4.0 = «4.2» divisions'); chk('Q14b time',s*1e3,'= «0.84»&nbsp;ms'); chk('Q14b',675*s,'= «0.57»&nbsp;m'); chk('Q14c',pc(.2,Z-Y),'= «4.8»%'); chk('Q14d',2*(Z-Y),'covers «8.4» divisions')
yes('Q14 ranges hold for readings 0.2 div out',all(.505<=740*q*.2e-3<=.555 for q in (3.5,3.6,3.7)) and all(.535<=675*q*.2e-3<=.605 for q in (4,4.2,4.4))); yes('Q14d Z is off the screen at 0.1 ms, but Y to Z fits',2*Z>10>2*(Z-Y)); yes('Q14d only 0.1 ms halves it',[b for b in (.1,.2,.5,1) if math.isclose(b/.2,.5)]==[.1])
t=1.8/1480*1e3; chk('Q14e time',t,'1480 = «1.22»&nbsp;ms'); chk('Q14e divisions',t/.2,'which is «6.1» divisions'); z=X+t/.2+Z-Y; chk('Q14e Z',z,'4.2 = «10.7» divisions'); ends={b:X+(z-X)*.2/b for b in (.1,.2,.5,1)}; yes('Q14e fastest setting with Z on the screen is 0.5 ms',z>10 and min(b for b in ends if ends[b]<10)==.5); chk('Q14e Z at 0.5 ms',ends[.5],'about «4.5» divisions')
l=.856/6; v=2400*l; u=pc(2,856)+pc(5,2400); l5=(.856-.143)/5; u5=pc(4,713)+pc(5,2400); chk('Challenge wavelength',l,'6 = «0.1427»&nbsp;m',W); chk('Challenge b',v,'= «342»&nbsp;m',W); chk('Challenge b five wavelengths',l5,'5 = «0.1426»&nbsp;m',W); yes('Challenge b same speed by both methods',round(2400*l5)==round(v)); chk('Challenge c distance',pc(2,856),'= «0.23»%',W); chk('Challenge c frequency',pc(5,2400),'= «0.21»%',W); chk('Challenge c total',u,'giving «0.44»%',W); chk('Challenge c absolute',u*v/100,'is «1.5»',W); yes('Challenge c rounds up to 2',1<u*v/100<=2 and '(342 ± 2)' in W); chk('Challenge c five wavelengths distance',pc(4,713),'which is «0.56»%',W); chk('Challenge c five wavelengths total',u5,'then «0.77»%',W); yes('Challenge c five wavelengths rounds up to 3',2<u5*2400*l5/100<=3 and '(342 ± 3)' in W); chk('Challenge d cycles',.5/l,'= «3.505» cycles',W); chk('Challenge d',.5/l%1*360,'or «182»°',W); yes('Challenge data agree: first position is one wavelength',abs(.143-l)<.002)
print('differences in this section:', bad); total += bad


# ===================== 3.2 Longitudinal and transverse waves
print('\n===== 3.2 Longitudinal and transverse waves')
import math,re
D=src('defs_32.py'); T=src('body_32.py'); W=src('ans_32.py'); bad=0
def chk(name,calc,snip,where=D,dp=None,scale=1):
    global bad
    num=re.search('«(.+?)»',snip)[1]; book=float(num); d=len(num.split('.')[1]) if '.' in num else 0
    d=d if dp is None else dp; val=math.floor(calc/scale*10**d+.5+1e-7)/10**d
    ok=abs(val-book)<1e-9; there=snip.replace('«','').replace('»','') in where; bad+=not(ok and there)
    print(f'{"ok  " if ok and there else "DIFF"} {name}: calculated {calc/scale:.6g}, book {num}{"" if there else ", NOT IN SOURCE"}')
def yes(name,cond):
    global bad
    bad+=not cond; print('ok  ' if cond else 'DIFF',name)
def one(name,truth,key):
    r=[k for k,v in truth.items() if v]; yes(f'{name}: correct options {r}, key {key}',r==[key])
def centres(lam,A,shift,xm):
    # displaced positions of closely spaced coils: a compression is where neighbours end up closest
    n=4000; h=2*lam/n; q=lambda x:x+A*math.sin(2*math.pi*(x-shift)/lam); gap=lambda x:q(x+h)-q(x-h)
    xs=[i*lam/200 for i in range(round(xm/lam*200)+1)]
    return [round(x,3) for x in xs if gap(x)<gap(x-lam/200) and gap(x)<gap(x+lam/200)]
transmitted=lambda deg:math.cos(math.radians(deg))**2

yes('Text and example: compressions at 0.20 and 0.60 m',centres(.4,.03,0,.8)==[.2,.6] and 'f32_long(.4,3,.8' in T and 'compression at 0.20&nbsp;m and not at 0.40' in T)
yes('Text: maximum at 0, 180, 360 and zero at 90, 270',[a for a in range(0,361,10) if transmitted(a)>.9999]==[0,180,360] and [a for a in range(0,361,10) if transmitted(a)<1e-9]==[90,270])
waves={'longitudinal':{'diffract','interfere'},'transverse':{'diffract','interfere','polarise'}}
only=lambda e:e in waves['transverse'] and e not in waves['longitudinal']
one('Q1',{'A':only('diffract'),'B':only('polarise'),'C':only('interfere'),'D':False},'B')
f={'infrared':3e13,'gamma':3e20}; t={k:1/3e8 for k in f}
one('Q2',{'A':t['gamma']<t['infrared'],'B':3e8/f['gamma']==3e8/f['infrared'],'C':t['gamma']==t['infrared'] and f['gamma']>f['infrared'],'D':t['infrared']<t['gamma']},'C')
d=36/(1/3.4-1/5.8); chk('Q3b',d,'= «296»&nbsp;km'); chk('Q3b 2 sf',d*1e3,'; «3.0»{x10(5)}',scale=1e5); yes('Q3b check: arrival times differ by 36 s',math.isclose(d/3.4-d/5.8,36)); chk('Q3c',3.4e3/1.6,'1.6 = «2.1»{x10(3)}',scale=1e3)
s=lambda x,t:math.sin(2*math.pi*(x-250*t)); vP=lambda t:(s(.5,t+1e-7)-s(.5,t-1e-7))/2e-7; dens=lambda t:-(s(.5+1e-4,t)-s(.5-1e-4,t))/2e-4; top=2*math.pi*250
yes('Q4 set-up: x = 0.5 is the centre of a compression at t = 0',math.isclose(dens(0),2*math.pi,rel_tol=1e-3))
one('Q4',{'A':abs(s(.5,0))>.99,'B':math.isclose(vP(0),top,rel_tol=1e-3),'C':abs(vP(0))<.01*top,'D':math.isclose(dens(4e-3),-2*math.pi,rel_tol=1e-3)},'B')
chk('Q4 period',1e3/250,'D: «4.0»&nbsp;ms'); chk('Q4 rarefaction',next(k for k in range(1,400) if dens(k*1e-5)<-6.283)*1e-2,'after «2.0»&nbsp;ms')
lam,A,xm,st=[float(q) for q in re.search(r"f32_long\((\.8),(5),(1\.2),(\.1),6,420,False\)",D).groups()]
chk('Q5a',2.4/lam,'0.80 = «3.0»&nbsp;Hz'); s=[A*math.sin(2*math.pi*i*st/lam) for i in range(13)]
yes('Q5b coils that have not moved',[i for i in range(13) if abs(s[i])<1e-9]==[0,4,8,12]); yes('Q5b 5 cm right at 0.2, 1.0; left at 0.6',all(math.isclose(s[i],v) for i,v in ((2,5),(10,5),(6,-5)))); chk('Q5b others',abs(s[1]),'are «3.5»&nbsp;cm'); yes('Q5b directions of the others',[i for i in (1,3,5,7,9,11) if s[i]>0]==[1,3,9,11])
yes('Q5c compressions',centres(lam,.05,0,1.2)==[.4,1.2]); chk('Q5d distance moved',2.4*.5/3,'wavelength, «0.40»&nbsp;m'); yes('Q5d compressions',centres(lam,.05,.4,1.2)==[0,.8])
yes('Q5c, Q5d printed','<b>c</b> 0.40&nbsp;m {M}' in D and 'another compression at 1.20&nbsp;m' in D and 'now at 0.80&nbsp;m {M}' in D and 'is at 0.)' in D)
r=[transmitted(a) for a in range(361)]; n=sum(r[a]>r[a-1] and r[a]>r[(a+1)%360] for a in range(1,360))+1
one('Q6',{k:v==n*3.0 for k,v in {'A':1.5,'B':3,'C':6,'D':12}.items()},'C')
kind={'X':'unpolarised','Y':'plane-polarised','Z':'partly polarised'}
rows=re.findall(r"\['<b>(\w)</b>','([\w -]+polarised)','([\w -]+polarised)','([\w -]+polarised)'\]",D); one('Q7',{q[0]:q[1:]==tuple(kind.values()) for q in rows},'D')
yes('Q8b R at 30 degrees in both figures','f32_arrow(500,52,math.pi/6,34)' in D and '(390,math.pi/6)' in D and '30° to the vertical' in D)
chk('Q10a',3.00e8/578e6,'= «0.519»&nbsp;m'); yes('Q10d zero at 90, maximum at 180',transmitted(90)<1e-9 and math.isclose(transmitted(180),1))
R=dict(zip((0,30,60,90,120,150,180),map(int,re.search(r"\['reading / lux',([\d',]+)\]",D)[1].replace("'",'').split(','))))
plot=dict((int(a),int(b)) for a,b in re.findall(r'\((\d+),(\d+)\)',re.search(r"d=\[(\(0,282\).*)",D)[1])); yes('Q11 plotted points equal the table',plot==R)
m=sum(R[a] for a in range(0,180,30))/6; cs=sum(R[a]*math.cos(math.radians(2*a)) for a in range(0,180,30))/3; sn=sum(R[a]*math.sin(math.radians(2*a)) for a in range(0,180,30))/3
chk('Q11b angle of maximum from a fit to the data',math.degrees(math.atan2(sn,cs))/2,'<b>b</b> «30»° (accept'); amp=math.hypot(cs,sn); yes(f'Q11 drawn curve fits the data (mean {m:.0f}, amplitude {amp:.0f})',max(abs(200+160*math.cos(math.radians(2*(a-30)))-v) for a,v in R.items())<=5)
chk('Q11c 210',R[210-180],'about «358»&nbsp;lux'); chk('Q11c 300',R[300-180],'about «40»&nbsp;lux')
z=[a for a in range(0,360) if transmitted(a)*transmitted(90-a)<1e-9]; yes(f'Challenge c zeros at {z}',len(z)==4 and 'c</b> Four times' in W); yes('Challenge b some light at 45 degrees',transmitted(45)**2>0)
print('differences in this section:', bad); total += bad


# ===================== 3.3 Superposition and stationary waves
print('\n===== 3.3 Superposition and stationary waves')
import math,re
bad=0; S=src('defs_33.py')+src('body_33.py')+src('ans_33.py'); S=re.sub(r"\{x10\((-?\d+)\)\}|'\+x10\((-?\d+)\)\+'",lambda m:'e'+(m[1] or m[2]),S).replace('&nbsp;',' ')
def chk(name,calc,text):
    # text is the printed value with enough of its surroundings to be unique to that answer
    global bad
    num=re.findall(r'\d+(?:\.\d+)?',text.split('|')[-1])[0]; dp=len(num.split('.')[1]) if '.' in num else 0
    ok=abs(calc-float(num))<=.5*10**-dp+1e-9; there=text.replace('|','') in S
    bad+=(not ok)+(not there); print(f'{"ok  " if ok and there else "DIFF"} {name}: calculated {calc:.6g}, book {num}{"" if there else "  NOT FOUND IN BOOK"}')
def one(name,ok,key):
    global bad
    r=[k for k,v in ok.items() if v]; bad+=r!=[key]; print(f'{"ok  " if r==[key] else "DIFF"} {name}: correct options {r}, key {key}')
c=3.00e8
# worked examples
T=1/2.5; chk('Ex rope period',T,'= |0.40 s, so draw two cycles')
rope=lambda x:30*math.sin(math.pi*x/1.2); chk('Ex rope P',rope(.2),'P: amplitude |15 mm'); chk('Ex rope Q',abs(rope(1.8)),'Q: amplitude |30 mm')
bad+=not (rope(.2)>0>rope(1.8))
lam=c/9.40e9; chk('Ex microwave wavelength',lam,'= |0.0319 m'); chk('Ex microwave spacing',lam/2,'= |0.01596 m'); chk('Ex microwave distance',10*lam/2,'10 × 0.01596 = |0.160 m')
lam=2*(.494-.160); chk('Ex tube wavelength',lam,'(0.494 − 0.160) = |0.668 m'); chk('Ex tube frequency',342/lam,'= |512 Hz')
# exercise 3C
tri=lambda c0,h,b:(lambda x:h*max(0,1-abs(x-c0)/b))
pair=lambda a,b:(lambda x:a(x)+b(x))
grid=[i/20 for i in range(201)]; after=pair(tri(7,2,1),tri(3,-1,1))
opts={'A':pair(tri(3,2,1),tri(7,-1,1)),'B':tri(5,1,1),'C':pair(tri(3,-1,1),tri(7,1,1)),'D':pair(tri(3,-1,1),tri(7,2,1))}
one('Q1',{k:all(abs(f(x)-after(x))<1e-9 for x in grid) for k,f in opts.items()},'D')
def at(t): return pair(tri(3+t,2,2),tri(11-t,-1,2))
for t,pts in ((3,{4:0,6:2,7:.5,8:-1,10:0}),(4,{5:0,7:1,9:0})):
    ok=all(abs(at(t)(x)-y)<1e-9 for x,y in pts.items()); bad+=not ok; print('ok  ' if ok else 'DIFF','Q2 shape at t =',t,pts)
rows={'A':(1,1,0),'B':(0,1,1),'C':(1,1,1),'D':(1,0,1)}; one('Q3',{k:all(v) for k,v in rows.items()},'C')
sm=lambda x,n:2*math.sin(2*math.pi*(x/12-n))+2*math.sin(2*math.pi*(x/12+n)); peak=lambda n:max(abs(sm(x/10,n)) for x in range(181))
chk('Q4a peak at T/6',peak(1/6),'which is |2 squares'); bad+=abs(peak(0)-4)>1e-9 or peak(1/4)>1e-9
nod=[x for x in range(19) if all(abs(sm(x,n))<1e-9 for n in (0,.1,1/6))]; bad+=nod!=[0,6,12,18]; print('Q4b nodes',nod)
chk('Q4d',9.0/2,'<b>d</b> |4.5 mm')
ph=lambda a,b:0 if int(a/.5)%2==int(b/.5)%2 else 1
v=(ph(.10,.40),ph(.10,.70)); one('Q5',{'A':v==(0,1),'B':v==(0,1.2),'C':v==(.6,1),'D':v==(.6,1.2)},'A'); chk('Q5 progressive X-Y /π',2*.30,'|0.6π'); chk('Q5 progressive X-Z /π',2*.60,'|1.2π')
s=17.1/12; chk('Q6b spacing',s,'17.1 ÷ 12 = |1.425 cm'); chk('Q6b wavelength',2*s,'2 × 1.425 = |2.85 cm'); chk('Q6c /1e10',c/(2*s/100)/1e10,'= |1.05e10 Hz')
chk('Q6d twelve',2/171*100,'2 ÷ 171 × 100 = |1.2%'); chk('Q6d one',2/(10*s)*100,'2 ÷ 14.25 × 100 = |14%')
T=2*.10; chk('Q7a period',T,'2 × 0.10 = |0.20 s'); chk('Q7a frequency',1/T,'1/<i>T</i> = |5.0 Hz')
e=lambda x:40*math.sin(math.pi*x/.8); chk('Q7b amplitude',-e(1.0),'starts at +|28 mm'); chk('Q7c distance',1.0-.8,'node between them (|0.20 m)'); bad+=abs(e(1.0)+e(.6))>1e-9
t={'A':3.1,'B':6.3,'C':12.5,'D':25}; one('Q8',{k:abs(x-1000/40/4)<=.051 for k,x in t.items()},'B'); chk('Q8 A',25/8,'|3.1 ms')
w=lambda x:math.cos(2*math.pi*x/200); sg={k:w(x) for k,x in dict(J=130,K=80,L=180,M=330).items()}
ok=sg['J']*sg['K']>0 and sg['L']*sg['K']<0 and sg['M']*sg['K']>0 and abs(sg['K'])>abs(sg['J']); bad+=not ok; print('Q9 phases and amplitudes',ok)
D=.533-.182; o={'A':319,'B':484,'C':638,'D':969}; one('Q10',{k:abs(x-340/(2*D))<.6 for k,x in o.items()},'B')
chk('Q10 A',340/(2*.533),"'|319 Hz"); chk('Q10 C',340/.533,"'|638 Hz"); chk('Q10 D',340/D,"'|969 Hz"); chk('Q10 wavelength',2*D,'(0.533 − 0.182) = |0.702 m')
pts=[(1/.85,.202),(1/1.1,.155),(1/1.4,.123),(1/1.7,.101),(1/2.2,.078),(1/3,.057)]; g=sum(a*b for a,b in pts)/sum(a*a for a,_ in pts)*1000
print('Q12 gradient through the plotted points',round(g,1),'line drawn 171.5'); bad+=abs(g-171.5)>1.5
chk('Q12b spacing',.615/5,'0.615 ÷ 5 = |0.123 m'); chk('Q12b 1/f',1000/1400,'1 ÷ 1400 = |0.71'); G=.206/1.20e-3
chk('Q12c gradient',G,'= |172 m'); chk('Q12c speed',2*G,'2 × gradient = |343 m'); chk('Q12d',5/6*2*G,'× 343 = |286 m'); chk('Q12d low',335*5/6,'accept |279 to'); chk('Q12d high',350*5/6,'279 to |292 m')
s=18.5/3; v=2.45e9*2*s/100; chk('Q11b spacing',s,'18.5 ÷ 3 = |6.17 cm'); chk('Q11b wavelength',2*s,'2 × 6.17 = |12.3 cm'); chk('Q11b speed /1e8',v/1e8,'× 0.1233 = |3.02e8'); chk('Q11b from 12.3 cm',2.45*.123*10,'(accept |3.01e8')
chk('Q11c %',1/18.5*100,'1.0 ÷ 18.5 × 100 = |5.4%'); chk('Q11c difference',(v-c)/c*100,'by only |0.7%')
d=4.0*35.5; chk('Challenge distance',d,'4.0 × 35.5 = |142 mm'); chk('Challenge wavelength',2*d/10,'2 × 14.2 = |28.4 mm'); chk('Challenge f /1e10',c/(2*d/1e4)/1e10,'÷ 0.0284 = |1.06e10'); chk('Challenge c',d/10/4.0,'<b>c</b> |3.55 s')
print('differences in this section:', bad); total += bad


# ===================== 3.4 Stationary waves on strings
print('\n===== 3.4 Stationary waves on strings')
import math,re
from itertools import product
bad=0; S=src('defs_34.py')+src('body_34.py')+src('ans_34.py'); S=re.sub(r'\{x10\((-?\d+)\)\}',r'e\1',S).replace('&nbsp;',' ')
def chk(name,calc,text):
    # text is the printed value with enough of its surroundings to be unique to that answer
    global bad
    num=re.findall(r'\d+(?:\.\d+)?',text.split('|')[-1])[0]; dp=len(num.split('.')[1]) if '.' in num else 0
    ok=abs(calc-float(num))<=.5*10**-dp+1e-9; there=text.replace('|','') in S
    bad+=(not ok)+(not there); print(f'{"ok  " if ok and there else "DIFF"} {name}: calculated {calc:.6g}, book {num}{"" if there else "  NOT FOUND IN BOOK"}')
def one(name,ok,key):
    global bad
    r=[k for k,v in ok.items() if v]; bad+=r!=[key]; print(f'{"ok  " if r==[key] else "DIFF"} {name}: correct options {r}, key {key}')
g=9.81; f1=lambda l,T,mu:math.sqrt(T/mu)/(2*l)
# worked examples
mu=7.80e3*math.pi*.20e-3**2; chk('Ex steel mu',mu*1e4,'= |9.80e-4'); chk('Ex steel tension',5*g,'5.00 × 9.81 = |49.1 N'); f=f1(.65,5*g,mu); chk('Ex steel first',f,'= |172 Hz'); chk('Ex steel third',3*f,'3 × 172 = |516 Hz')
chk('Ex ratio tension',math.sqrt(1.1),'√1.10 = |1.049'); chk('Ex ratio',220*math.sqrt(1.1)/.8,'× 1.25 = |288 Hz')
for T,f,b in ((.981,20.5,'20.5","√0.981")} = |20.7'),(2.94,35.5,'35.5","√2.94")} = |20.7'),(5.89,49.5,'49.5","√5.89")} = |20.4')): chk(f'Ex constant {T} N',f/math.sqrt(T),b)
D=[(.1,20.5),(.2,28.5),(.3,35.5),(.4,40.5),(.5,46.0),(.6,49.5)]; s=sum(m*g*f*f for m,f in D)/sum((m*g)**2 for m,_ in D); print('Ex gradient of the plotted points through the origin',round(s,1)); bad+=abs(s-422)>4
G=(2320-210)/(5.5-.5); chk('Ex gradient',G,'= |422 Hz'); chk('Ex mu /1e-4',1e4/(4*.8**2*G),'= |9.3e-4'); chk('Ex line at 5.5 N',round(422*5.5,-1),'"|2320 − 210"'); chk('Ex line at 0.5 N',round(422*.5,-1),'2320 − |210"')
# exercise 3D
l=.90; o={'A':(.225,4),'B':(.225,5),'C':(.45,4),'D':(.45,5)}; one('Q1',{k:v==(round(2*l/4,3),5) for k,v in o.items()},'D')
lam=180*4.0e-3; o={'A':.36,'B':.90,'C':1.80,'D':3.60}; one('Q2',{k:abs(x-5*lam/2)<.005 for k,x in o.items()},'C'); print('   wrong options:',lam/2,5*180*2e-3/2,5*lam); chk('Q2 wavelength',lam,'= |0.72 m')
k=(1.5*.75); o={'A':.79,'B':1.06,'C':1.13,'D':1.27}; one('Q3',{a:abs(x-k*k)<.005 for a,x in o.items()},'D'); print('   wrong options:',1/k**2,k**.5,k)
o={'A':.40,'B':.60,'C':1.35,'D':2.03}; same=lambda m:3*f1(1,m*g,1e-3)/(2*f1(1,.90*g,1e-3)); one('Q4',{a:abs(same(x)-1)<.005 for a,x in o.items()},'A'); print('   wrong options:',.9*2/3,.9*3/2,.9*2.25)
rho=[2700,7800,8900,19300]; fs=[f1(1,50,r*1e-7) for r in rho]; gr={'A':lambda r:r**-.5,'B':lambda r:1/r,'C':lambda r:r**-2,'D':lambda r:r**.5}
one('Q5',{a:max(f/h(r) for f,r in zip(fs,rho))/min(f/h(r) for f,r in zip(fs,rho))<1.0001 for a,h in gr.items()},'A')
v=262*1.24; chk('Q6a',v,'262 × 1.24 = |325 m'); mu=650/v**2; chk('Q6b mu',mu*1e3,'= |6.16e-3 kg'); bad+=abs(f1(.62,650,mu)-262)>1e-6; A=mu/7.80e3; chk('Q6b area',A*1e7,'= |7.9e-7'); chk('Q6b diameter mm',math.sqrt(4*A/math.pi)*1e3,'(|1.00 mm)')
n=next(n for n in range(1,9) if abs(n*.155/.62-round(n*.155/.62))<1e-9); bad+=n!=4; chk('Q6c',n*262,'(|1048 Hz)'); chk('Q6d factor',(277/262)**2,'= |1.118, which'); chk('Q6d %',((277/262)**2-1)*100,'an increase of |11.8%'); chk('Q6d % to 2 sf',((277/262)**2-1)*100,'(accept |12%)')
R=[(.42e-3,59.5),(.95e-3,40.1),(1.70e-3,29.6)]; r=[f*math.sqrt(m) for m,f in R]; chk('Q7a 1',r[0],'it is |1.22 and'); chk('Q7a 2',r[1],'1.22 and |1.24'); chk('Q7a 3',r[2],'and |1.22 for the third'); print('   spread %',(max(r)-min(r))/min(r)*100); bad+=(max(r)-min(r))/min(r)>.0155
chk('Q7b 1',59.5*.42,'59.5 × 0.42 = |25'); chk('Q7b 2',40.1*.95,'40.1 × 0.95 = |38'); m=[4*.7**2*f*f*u/g for u,f in R]; chk('Q7c tension',m[0]*g,'= |2.91 N'); chk('Q7c mass',m[0],'÷ 9.81 = |0.30 kg'); chk('Q7c low',min(m),'(accept |0.297'); chk('Q7c high',max(m),'0.297 to |0.305')
chk('Q7d expected',math.sqrt(2.5),'√2.5 = |1.58'); chk('Q7d measured',63.0/40.1,'63.0 ÷ 40.1 = |1.57'); chk('Q7d expected f',40.1*math.sqrt(2.5),'40.1 × 1.58 = |63.4 Hz')
chk('Q8a expected',151*math.sqrt(4.00/1.00),'which is |302 Hz'); chk('Q8a difference',312-302,'is |10 Hz higher'); bad+=not 2<311/152<313/150; chk('Q8a spread of the prediction and the reading',2*1+1,'only about |3 Hz'); chk('Q8b ratio',302/312,'302 ÷ 312 = |0.968'); chk('Q8b %',(1-302/312)*100,'diameter is |3.2% smaller'); bad+=not 3.2<=(1-math.sqrt(4/2.07**2))*100<=3.45; chk('Q8c tension',4*g,'= |39.2 N'); mu=4*g/(4*.795**2*312**2); chk('Q8c mu',mu*1e4,'= |1.59e-4 kg'); chk('Q8c mu from 39.2 N',39.2/(4*.795**2*312**2)*1e4,'= |1.59e-4 kg')
x0=36/9; x=x0+2.5*.6; chk('Q9a extension',x,'new extension is |5.5 mm'); chk('Q9a tension',9*x,'New tension = |49.5 N'); chk('Q9a f',294*math.sqrt(9*x/36),'= |345 Hz'); chk('Q9a low',294*math.sqrt(49/36),'(accept |343'); chk('Q9a high',294*math.sqrt(50/36),'343 to |346'); T=36*(330/294)**2; chk('Q9b T',T,'= |45.4 N'); chk('Q9b extension',T/9,'from the graph = |5.0 mm'); chk('Q9b turns',(T/9-x0)/.6,'= |1.7 turns')
mu=7.80e3*math.pi*.125e-3**2; chk('Q10 mu',mu*1e4,'= |3.83e-4 kg'); T=.3*g; chk('Q10 T',T,'0.300 × 9.81 = |2.94 N'); v=math.sqrt(T/mu); chk('Q10 v',v,'= |87.7 m'); chk('Q10 fifth wavelength',v/200,'87.7 ÷ 200 = |0.438 m'); ok=[i/1000 for i in range(300,3000) if 2*f1(i/1000,T,mu)>=60 and 5*f1(i/1000,T,mu)<=200]; chk('Q10 longest',max(ok),'87.7 ÷ 60 = |1.46 m'); chk('Q10 shortest',min(ok),'is at least |1.10 m'); bad+=(60/2,200/5)!=(30,40)
tot=sorted({200+a+b+c for a in (0,100) for b in (0,100) for c in (0,500)}); ok=tot==[200,300,400,700,800,900] and tot[-1]-tot[0]==700 and max(b-a for a,b in zip(tot,tot[1:]))==300 and all(t in S for t in ('200, 300, 400, 700, 800 and 900 g','(700 g)','between 400 g and 700 g','two of 100 g and one of 500 g','hanger has a mass of 200 g')); bad+=not ok; print('ok  ' if ok else 'DIFF','Q11e',tot)
L=[(1.2,15),(1.0,19),(.8,23),(.6,32),(.5,37),(.4,47)]; X=[1/l for l,_ in L]; Y=[f for _,f in L]
for l,b in ((1.2,"'1.200','|0.833'"),(1.0,"'1.000','|1.00'"),(.8,"'0.800','|1.25'"),(.6,"'0.600','|1.67'"),(.5,"'0.500','|2.00'"),(.4,'<i>l</i> = |2.50 m')): chk(f'Q12 1/l for {l}',1/l,b)
chk('Q12b mean',(46+49+47)/3,'142 ÷ 3 = |47 Hz'); mx,my=sum(X)/6,sum(Y)/6; ls=sum((a-mx)*(b-my) for a,b in zip(X,Y))/sum((a-mx)**2 for a in X); print('Q12d least squares',round(ls,2),'accept 18.0 to 19.8'); bad+=not 18<=ls<=19.8
P=[(a,b+e) for a,b in zip(X,Y) for e in (-2,2)]; W=[]
for (a,b),(c,d) in product(P,P):
    if a<c:
        m=(d-b)/(c-a); q=b-m*a
        if all(abs(m*u+q-w)<=2+1e-9 for u,w in zip(X,Y)): W.append(m)
chk('Q12f steepest',max(W),'steepest |21.3 or'); chk('Q12f shallowest',min(W),'shallowest |16.8 Hz'); chk('Q12d',47.0/2.5,'gradient = |18.8 Hz'); T=.25*g; chk('Q12e T',T,'0.250 × 9.81 = |2.45 N'); mu=T/(4*18.8**2); chk('Q12e mu',mu*1e3,'= |1.7e-3'); chk('Q12e low',T/(4*19.8**2)*1e3,'(accept |1.6e-3'); chk('Q12e high',T/(4*18.0**2)*1e3,'to |1.9e-3')
u=(max(W)-18.8)/18.8*100; chk('Q12f %',u,'× 100 = |13%'); chk('Q12f % mu',2*u,'so double it: |27%'); d=2*u/100*mu*1e3; chk('Q12g mu',3.6/2,'÷ 2.00 = |1.80e-3'); chk('Q12g unc',d,'is about |0.5e-3'); chk('Q12g low',round(1.7-.5,1),'about |1.2e-3'); chk('Q12g high',round(1.7+.5,1),'to |2.2e-3'); bad+=not mu*1e3-d<1.8<mu*1e3+d; chk('Q12h',1/.7,'0.83 to |1.43 m')
lam=2*(78-8)/4; chk('Q13a',lam,'70.0 ÷ 2 = |35.0 cm'); chk('Q13b',1/70*100,'70.0 × 100 = |1.4%'); v=1.2*lam; chk('Q13c v',v,'120 × 0.350 = |42.0 m'); chk('Q13c T',v*v*1.95e-3,'= |3.44 N'); chk('Q13c m',v*v*1.95e-3/g,'3.44 ÷ 9.81 = |0.351 kg'); bad+=abs(f1(.175,v*v*1.95e-3,1.95e-3)-120)>1e-6
v=math.sqrt(1.60e9/7.80e3); chk('Challenge v',v,'= |453 m'); chk('Challenge f',v/2/.648,'(2 × 0.648) = |349 Hz'); chk('Challenge l',v/2/392,'length (about |0.58 m')
print('differences in this section:', bad); total += bad


# ===================== 3.5 Interference
print('\n===== 3.5 Interference')
import math, itertools, re
bad=0
T=src('defs_35.py')+src('body_35.py')+src('ans_35.py')
def see(name,calc,dp,ctx):
    """The recalculated value, rounded to dp places, must appear in this exact place in the chapter source."""
    global bad
    s=f'{calc:.{dp}f}'.replace('-','−'); ok=ctx.replace('@',s) in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g} -> {s}')
def true(name,cond):
    global bad
    bad+=not cond; print(f'{"ok  " if cond else "DIFF"} {name}')
def one(name,opts,test,key):
    r=[k for k,v in opts.items() if test(v)]; true(f'{name}: options that satisfy the question {r}, key {key}',r==[key] and f"<b>{key}</b> {{M}}" in T)
near=lambda a,b,t=.006:abs(a-b)<=t*abs(b)
pyth=math.hypot
def limits(pts,e):
    ends=[(x,y+s*e) for x,y in pts for s in (1,-1)]; L=[]
    for (a,b),(c,d) in itertools.combinations(ends,2):
        if a!=c:
            m=(d-b)/(c-a); k=b-m*a
            if all(abs(m*x+k-y)<=e+1e-9 for x,y in pts): L.append((m,k))
    return max(L),min(L)
# worked examples
see('Ex path difference',49.0-41.5,1,'49.0 − 41.5 = @&nbsp;cm'); see('Ex in wavelengths',(49.0-41.5)/3.0,1,'= @, so it is 2.5<i>λ</i>')
g1=pyth(60,20-12); g2=pyth(60,20+12)
see('Ex G1P',g1,3,'8<sup>2</sup>) = @&nbsp;m'); see('Ex G2P',g2,3,'32<sup>2</sup>) = @&nbsp;m'); see('Ex harbour path difference',g2-g1,2,'<br>&emsp;= @&nbsp;m'); see('Ex harbour in wavelengths',(g2-g1)/5.0,2,'= @, so it is close to 1.5<i>λ</i>')
true('Ex harbour with rounded lengths gives the same conclusion',abs((round(g2,1)-round(g1,1))/5-1.5)<.02)
w=21.6/8; see('Ex w',w,2,'{fr("21.6","8")} = @&nbsp;mm'); see('Ex wavelength /1e-7',w*1e-3*.45e-3/1.92/1e-7,1,'&emsp;= @{x10(-7)}&nbsp;m'); see('Ex new w /mm',450e-9*2.40/.45e-3*1e3,1,'&nbsp;m (@&nbsp;mm)')
D=[(1.0,2.2),(1.4,3.0),(1.8,4.0),(2.2,4.7),(2.6,5.7),(3.0,6.4)]
true('Graph data are those in the figure',f"D35={D}".replace(' ','') in T.replace(' ',''))
(a,ca),(b,cb)=limits(D,.2)
see('Graph steepest',a,2,'The gradients of the two lines are @{x10(-3)}'); see('Graph shallowest',b,2,' and @{x10(-3)}. Determine'); see('Graph intercept, steepest',ca,1,'the intercepts are @&nbsp;mm'); see('Graph intercept, shallowest',cb,1,'and +@&nbsp;mm. Zero lies')
true('Lines drawn in the figure are the limiting lines',all(near(float(x),y,1e-4) for x,y in zip(re.search(r'lines=\[\(([\d.-]+),([\d.-]+),\.8.*?\(([\d.-]+),([\d.-]+),\.8',T).groups(),(a,ca,b,cb))))
m=(2.30+1.94)/2; see('Ex mean gradient',m,2,'<br>&emsp;= @{x10(-3)}'); lam=m*1e-3*.30e-3; see('Ex wavelength from graph',lam/1e-7,1,'0.30{x10(-3)}<br>&emsp;= @{x10(-7)}')
pg=(2.30-1.94)/2/m*100; ps=.01/.30*100; see('Ex % gradient',pg,1,'"2.12")} × 100 = @%'); see('Ex % s',ps,1,'"0.30")} × 100 = @%'); see('Ex % total',pg+ps,0,'8.5 + 3.3 = @%'); see('Ex absolute',(pg+ps)/100*lam/1e-7,1,'(6.4 ± @)')
# multiple choice
pd=22.2-15.0; see('Q1',pd/2.4,1,'7.2 ÷ 2.4 = @<i>λ</i>')
true('Q1: only A has the right path difference and result',near(pd/2.4,3) and near((22.2+15.0)/2.4,15.5) and '<b>A</b> {M} Path difference = 22.2' in T)
fr_=lambda lam=1,D=1,s=1:lam*D/s
one('Q2',{'A':fr_(lam=1.2),'B':fr_(D=1.2),'C':fr_(s=1.2),'D':fr_()},lambda v:v<1,'C')
one('Q3',{'A':.64,'B':1.0,'C':1.25,'D':1.56},lambda v:near(fr_(.80,v,1.25),1),'D')
true('Q3 traps',near(.80/1.25,.64) and near(1.25*.80,1.0))
L4={'A':450,'B':480,'C':514,'D':720}; k4={k:6*600/v for k,v in L4.items()}
one('Q4',k4,lambda v:near(v%1,.5),'B'); true('Q4 other options are bright fringes, as printed',[round(k4[k],1) for k in 'ACD']==[8,7,5] and k4['B']==7.5 and 'A gives 8, C gives 7.0 and D gives 5' in T and '480&nbsp;nm gives 7.5' in T)
p=83.2-71.2; one('Q5',{'A':3.4,'B':4.0,'C':4.8,'D':12.0},lambda v:near(p/v,3),'B'); true('Q5 traps',near(p/3.5,3.4,.01) and near(p/2.5,4.8))
# Q7 to Q14
l=2*31.1/4; see('Q7 wavelength',l,2,'62.2 ÷ 4 = @&nbsp;cm'); see('Q7 speed',2.20e3*l/100,0,'× 0.1555 = @&nbsp;m'); see('Q7 trap',2.20e3*l/200,0,'(@&nbsp;m&nbsp;s<sup>−1</sup> comes from')
l=3e8/1.20e6; see('Q8 wavelength',l,0,'1.20{x10(6)} = @&nbsp;m'); true('Q8 path difference is 2 wavelengths',near(500/l,2)); see('Q8 max 3',3*3e8/500/1e6,2,'maxima are at @&nbsp;MHz (3<i>λ</i>)'); see('Q8 max 4',4*3e8/500/1e6,2,'and @&nbsp;MHz (4<i>λ</i>)'); see('Q8 min 1',2.5*3e8/500/1e6,2,'minima are at @&nbsp;MHz'); see('Q8 min 2',3.5*3e8/500/1e6,2,'and @&nbsp;MHz.)')
P=pyth(.21,.11); see('Q9 S2P',P,5,'0.110<sup>2</sup>) = @&nbsp;m {M}; path'); see('Q9 path difference',(P-.21)*1e3,1,'0.0271&nbsp;m = @&nbsp;mm'); n=(P-.21)/8.5e-3; see('Q9 in wavelengths',n,1,'8.50 = @, so'); see('Q9 number of maxima',int(n),0,'so there are @ maxima')
see('Q9 S2P at 0.71',pyth(.71,.11),5,'(0.71<sup>2</sup> + 0.110<sup>2</sup>) = @'); see('Q9 path at 0.71',(pyth(.71,.11)-.71)*1e3,2,'path difference is @&nbsp;mm'); see('Q9 exact position',(.11**2-.0085**2)/(2*.0085),3,'to get <i>x</i> = @&nbsp;m')
f=[5.6+3.6*i for i in range(9)]; w=(f[-1]-f[0])/8
see('Q10 last fringe',f[-1],1,'5.6&nbsp;mm and @&nbsp;mm'); see('Q10 w',w,1,'28.8 ÷ 8 = @&nbsp;mm'); see('Q10 trap',28.8/9,1,'28.8 ÷ 9 = @&nbsp;mm'); see('Q10 s',633e-9*2.5/(w*1e-3)/1e-4,1,'{M} = @{x10(-4)}&nbsp;m {M}')
see('Q10 s low',633e-9*2.5/3.7e-3/1e-4,1,'accept @ to'); see('Q10 s high',633e-9*2.5/3.5e-3/1e-4,1,'to @{x10(-4)}&nbsp;m)')
N=2*int(24/w)+1; see('Q10 number',N,0,'6 + 6 + 1 = @'); true('Q10 number is the same for w from 3.5 to 3.7 mm',{2*int(24/x)+1 for x in (3.5,3.6,3.7)}=={13})
w2=w*528/633; see('Q10 new w',w2,1,'528 ÷ 633 = @&nbsp;mm'); true('Q10 centres',[round(20+k*w2) for k in (-3,-2,-1,1,2,3)]==[11,14,17,23,26,29] and '11, 14, 17, 23, 26 and 29' in T)
for x in (450,650): see(f'Q11 w {x}',x*1e-9*2/.5e-3*1e3,1,f'{x}&nbsp;nm gives @&nbsp;mm')
k=7.8e-3*.5e-3/2*1e9; see('Q11 n lambda',k,0,'= @&nbsp;nm {M}. <i>n</i> = 3'); v=[i for i in range(1,12) if 400<=k/i<=700]; true(f'Q11 visible orders {v}',v==[3,4]); see('Q11 n=3',k/3,0,'= 3 gives @&nbsp;nm'); see('Q11 n=4',k/4+1e-6,0,'= 4 gives @&nbsp;nm'); see('Q11 n=2',k/2,0,'= 2 gives @&nbsp;nm'); see('Q11 n=5',k/5,0,'= 5 gives @&nbsp;nm')
w=630e-9*.40/.25e-3*1e3; see('Q12 w',w,1,'10<sup>−3</sup>")} = @&nbsp;mm {M}. The uncertainty'); see('Q12 %',100/w,0,'× 100 = @%')
S=[.50,.40,.30,.25,.20]; X=[10,11,16,20,24]; pts=[(1/a,b/5) for a,b in zip(S,X)]
see('Q14 1/s',pts[2][0],2,'1/<i>s</i> = @&nbsp;mm'); see('Q14 w',pts[2][1],1,'16 ÷ 5 = @&nbsp;mm'); true('Q14 table',all(f"'{a:.2f}'" in T and f"'{b:.1f}'" in T for i,(a,b) in enumerate(pts) if i!=2)); true('Q14 plotted points','P35=[(2,2.0),(2.5,2.2),(10/3,3.2),(4,4.0),(5,4.8)]' in T)
(a,ca),(b,cb)=limits(pts,.2); see('Q14 steepest',a,2,'(5.00 − 2.00) = @ (accept'); see('Q14 shallowest',b,2,'(4.00 − 2.50) = @ (accept'); m=(a+b)/2; see('Q14 mean',m,2,'Mean gradient = @&nbsp;mm'); lam=m*1e-6/1.80*1e9; see('Q14 wavelength',lam,0,'(@&nbsp;nm; accept'); see('Q14 low',.98/1.8*1e3,0,'accept @ to 567'); see('Q14 high',1.02/1.8*1e3,0,'to @&nbsp;nm)')
pg=(a-b)/2/m*100; pD=.01/1.80*100; see('Q14 % gradient',pg,1,'0.067 ÷ 1.00 × 100 = @%'); see('Q14 % D',pD,2,'1.80 × 100 = @%'); see('Q14 % total',pg+pD,1,'Add them: @%'); see('Q14 absolute',(pg+pD)/100*lam,0,'556&nbsp;nm = @&nbsp;nm'); see('Q14 lower',lam*(1-(pg+pD)/100),0,'range is @&nbsp;nm'); see('Q14 upper',lam*(1+(pg+pD)/100),0,'to @&nbsp;nm (accept 516'); see('Q14 % difference',(lam-532)/532*100,1,'difference is @% of 532'); see('Q14 intercept 1',ca,1,'lines give @&nbsp;mm'); see('Q14 intercept 2',cb,1,'and +@&nbsp;mm, which lie')
see('Q14 % accept low',(1.05-.95)/2/1.0*100+pD,1,'accept @ to'); see('Q14 % accept high',(1.09-.91)/2/1.0*100+pD,1,'to @% from your')
# challenge
A=pyth(1,.448-.25); Bb=pyth(1,.448+.25); see('Ch S1P',A,4,'0.198<sup>2</sup>) = @&nbsp;m'); see('Ch S2P',Bb,4,'0.698<sup>2</sup>) = @&nbsp;m'); see('Ch path difference',Bb-A,3,'path difference is @&nbsp;m, which is one'); see('Ch equation',.2*1/.5,3,'÷ 0.500 = @&nbsp;m'); see('Ch % error',(.448-.4)/.448*100,0,'0.448 × 100 = @%'); true('Ch identity',near(Bb-A,2*.448*.5/(A+Bb),1e-9))
print('differences in this section:', bad); total += bad


# ===================== 3.6 Diffraction
print('\n===== 3.6 Diffraction')
import math
bad=0
T=src('defs_36.py')+src('body_36.py')+src('ans_36.py')
def see(name,calc,dp,ctx):
    """The recalculated value, rounded to dp places, must appear in this exact place in the chapter source."""
    global bad
    s=f'{calc:.{dp}f}'.replace('-','−'); ok=ctx.replace('@',s) in T; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g} -> {s}')
def true(name,cond):
    global bad
    bad+=not cond; print(f'{"ok  " if cond else "DIFF"} {name}')
def one(name,opts,test,key,start):
    r=[k for k,v in opts.items() if test(v)]; true(f'{name}: options that satisfy the question {r}, key {key}',r==[key] and f"<b>{key}</b> {{M}} {start}" in T)
near=lambda a,b,t=.006:abs(a-b)<=t*abs(b)
sp=lambda N:1e-3/N
ang=lambda n,l,d:math.degrees(math.asin(n*l*1e-9/d))
top=lambda l,d:int(d/(l*1e-9))
# worked examples and text
d=sp(400); see('Text d',d*1e6,2,'"400")} = @{x10(-6)}&nbsp;m. A grating'); see('Ex sin',2*546e-9/d,4,'10<sup>−6</sup>")} = @<br>'); t=ang(2,546,d); see('Ex angle',t,1,'<i>θ</i> = @°\''); see('Ex both sides',2*t,1,'25.9° = @°'); see('Ex d/lambda',d/546e-9,2,'= @<br>highest order'); see('Ex highest',top(546,d),0,'highest order = @'); see('Ex total',2*top(546,d)+1,0,'2 × 4 + 1 = @')
true('Text overlap 640 and 480',3*640==4*480 and '3 × 640 = 4 × 480' in T)
true('Text finer grating: same angles, and first order clear of the second',all(near(ang(1,l,sp(500)),ang(5,l,sp(100))) for l in (400,550,700)) and 1*700<2*400)
true('White-light figure: orders 2 and 3 overlap from 1200 to 1400 nm',near(1200e-9/sp(300),.36) and near(1400e-9/sp(300),.42) and 'X(.36)' in T and 'X(.42)' in T)
h=1.271/2; t=math.atan(h/1.50); see('Ex h',h,4,'"2")} = @&nbsp;m'); see('Ex theta',math.degrees(t),2,'so <i>θ</i> = @°'); see('Ex wavelength /1e-7',sp(200)*math.sin(t)/3/1e-7,2,'(f\'&emsp;= @{x10(-7)}&nbsp;m')
G=[.131,.259,.390,.522,.648]; mx=3; my=sum(G)/5; g=sum((i+1-mx)*(y-my) for i,y in enumerate(G))/10; g0=sum((i+1)*y for i,y in enumerate(G))/55
see('Graph gradient through origin',g0,3,'"6.0")} = @</p>'); true('Line drawn in the figure is the best line',near(g,.13) and near(g0,.13) and 'lines=[(.13,0,0,6' in T); see('Graph wavelength /1e-7',round(g0,3)*5e-6/1e-7,2,'<p>&emsp;= @{x10(-7)}')
# multiple choice
d=sp(300); k=top(589,d); see('Q1 d/lambda',d/589e-9,2,'<i>d</i>/<i>λ</i> = @, so'); one('Q1',{'A':5,'B':6,'C':10,'D':11},lambda v:v==2*k+1,'D','<i>d</i> = 1.00'); true('Q1 traps',(k,k+1,2*k)==(5,6,10))
N=lambda a,n:1e-3/(n*480e-9/math.sin(math.radians(a)))
see('Q2 d',1e-3/N(31,3)*1e6,2,'sin&nbsp;31.0° = @{x10(-6)}'); see('Q2 lines',N(31,3),0,'which gives @ lines'); one('Q2',{'A':360,'B':610,'C':1100,'D':1800},lambda v:near(v,N(31,3),.03),'A','<i>θ</i> = 62.0°'); true('Q2 traps',near(N(62,3),610,.03) and near(N(31,1),1100,.03) and near(N(62,1),1800,.03))
# width of the central maximum varies as wavelength x distance / slit width; brightness as slit width squared / (wavelength x distance) squared
c=lambda l=1,D=1,a=1:(l*D/a,(a/(l*D))**2); one('Q3',{'A':c(a=1.5),'B':c(a=.7),'C':c(l=.8),'D':c(D=.7)},lambda v:v[0]>1 and v[1]<1,'B','A narrower slit')
one('Q4',{'A':2,'B':3,'C':6,'D':8},lambda v:v==(4-1)*2,'C','In the second order')
# written questions
d=sp(250); see('Q7 sin',3*630e-9/d,4,'4.00{x10(-6)} = @, so'); see('Q7 angle',ang(3,630,d),1,'so <i>θ</i> = @° {M}'); v=[n for n in range(1,12) if n!=3 and 400<=1890/n<=700]; true(f'Q7 visible orders {v}',v==[4]); see('Q7 wavelength',1890/4+1e-6,0,'1890 ÷ 4 = @&nbsp;nm'); see('Q7 n=2',1890/2,0,'need @&nbsp;nm'); see('Q7 n=5',1890/5,0,'fifth order @&nbsp;nm'); see('Q7 sin 6',6*630e-9/d,3,'3780 ÷ 4000 = @'); see('Q7 angle 6',ang(6,630,d),0,'at @° {M}')
co=[(a,b) for a in range(1,7) for b in range(1,9) if a*630==b*472.5]; true(f'Q7 coincidences {co}',co==[(3,4),(6,8)] and top(472.5,d)==8)
true('Q8',1*700<2*400 and 3*400<2*700)
d=sp(800); a,b=ang(1,540,d),ang(1,580,d); see('Q9 low',a,1,'540 ÷ 1250 gives @°'); see('Q9 high',b,1,'580 ÷ 1250 gives @°'); see('Q9 range',b-a,2,'range is @° (accept'); a,b=ang(2,540,d),ang(2,580,d); see('Q9 low 2',a,1,'1250 give @°'); see('Q9 high 2',b,1,'and @°, a range'); see('Q9 range 2',b-a,1,'a range of @°'); see('Q9 limit',sp(1800)*1e9,0,'&nbsp;m = @&nbsp;nm')
d=sp(300); t1,t3=ang(1,633,d),ang(3,633,d); see('Q10 theta 1',t1,2,'0.190 and <i>θ</i> = @°'); see('Q10 theta 3',t3,2,'0.570 and <i>θ</i> = @°'); h1=2*math.tan(math.radians(t1)); h3=math.tan(math.radians(t3)); see('Q10 h1',h1,3,'10.95° = @&nbsp;m'); see('Q10 h3',h3,3,'34.73° = @&nbsp;m'); dr=3.33e-6; see('Q10 h1 rounded angle',2*math.tan(math.radians(round(t1,1))),3,'0.387&nbsp;m (accept @ to 0.389&nbsp;m)'); see('Q10 h1 angle 11',2*math.tan(math.radians(11)),3,'(accept 0.385 to @&nbsp;m)'); see('Q10 h3 rounded angle',math.tan(math.radians(round(t3,1))),3,'0.693&nbsp;m (accept @ to 0.695&nbsp;m)'); true('Q10 h3 from rounded d is inside the range',.692<=math.tan(math.asin(3*633e-9/dr))<=.695); see('Q10 % 1',.2/h1,2,'387 × 100 = @%'); see('Q10 % 3',.7/h3,1,'693 × 100 = @%'); see('Q10 h doubled',2*h3,2,'doubles, to @&nbsp;m')
sep=lambda n,g:ang(n,634,sp(g))-ang(n,632,sp(g)); true('Q10 e same separation, and the first order exists',near(sep(1,900),sep(3,300)) and 3*300==1*900 and top(633,sp(900))==1)
H=[212,436,712,1076,1724]; true('Q11 data','H36='+str(H).replace(' ','') in T.replace(' ','')); s=[math.sin(math.atan(x/2/650)) for x in H]
for i in (0,1,3): see(f'Q11 table n={i+1}',s[i],3,"'@'")
see('Q11 n=3 angle',math.degrees(math.asin(s[2])),1,'<i>θ</i> = @°, sin&nbsp;<i>θ</i> = 0.480'); see('Q11 n=3',s[2],3,'28.7°, sin&nbsp;<i>θ</i> = @'); see('Q11 n=5 angle',math.degrees(math.asin(s[4])),1,'<i>θ</i> = @°, sin&nbsp;<i>θ</i> = 0.798'); see('Q11 n=5',s[4],3,'53.0°, sin&nbsp;<i>θ</i> = @')
g=sum((i+1)*y for i,y in enumerate(s))/55; see('Q11 gradient',g,3,'(6.0 − 0) {M} = @ (accept'); see('Q11 d',532e-9/.160*1e6,3,'0.160 = @{x10(-6)}&nbsp;m'); see('Q11 lines per mm',1e-3/3.325e-6,0,'3.325{x10(-6)} = @ {M}'); see('Q11 low',.158/532e-9/1e3,0,'(accept @ to 305)'); see('Q11 high',.162/532e-9/1e3,0,'297 to @)'); true('Q11 label',294<=.160/532e-9/1e3<=306); t=math.asin(.96); see('Q11 sixth',math.degrees(t),0,'<i>θ</i> = @°, so the maximum'); true('Q11 sixth more than 2 m away',.65*math.tan(t)>2)
true('Q12 peaks are cadmium lines','S36=[(468,46),(480,72),(509,88),(644,64)]' in T and "'468, 480, 509, 644'" in T); d=sp(600); see('Q12 d',d*1e6,3,'600 = @{x10(-6)}&nbsp;m'); see('Q12 sin',2*644e-9/1.667e-6,3,'1.667{x10(-6)} = @ {M}'); see('Q12 angle',ang(2,644,d),1,'<i>θ</i> = @° (accept'); see('Q12 ratio',d/644e-9,1,'1667 ÷ 644 = @'); true('Q12 highest order for all lines',top(644,d)==2)
see('Q13 wavelength',340/500,2,'340 ÷ 500 = @&nbsp;m'); see('Q13 wavelength 2',340/5000,3,'340 ÷ 5000 = @&nbsp;m')
# challenge
lo,hi=max(4*650,7*405),min(5*650,8*405); fit=[N for N in (300,350,400,500) if lo<=1e6/N<hi]; fit650=[N for N in (300,350,400,500) if 4*650<=1e6/N<5*650]; true(f'Ch gratings that fit {fit}, 650 nm alone {fit650}',fit==[350] and fit650==[350] and '2600&nbsp;nm to 3250&nbsp;nm is 308 to 385 lines per mm' in T and '7 × 405 = 2835&nbsp;nm and less than 8 × 405 = 3240&nbsp;nm' in T); see('Ch 650 fewest lines',1e6/3250,0,'is @ to 385'); see('Ch 650 most lines',1e6/2600,0,'308 to @ lines'); see('Ch fewest lines',1e6/hi,0,'which is @ to 353'); see('Ch most lines',1e6/lo,0,'309 to @ lines'); see('Ch sin',7*405/(1e6/350),3,'÷ 2857 = @'); see('Ch angle',ang(7,405,sp(350)),0,'<i>θ</i> = @°. The light')
lo,hi=max(4*650,6*405),min(5*650,7*405); true(f'Ch if missed: d from {lo} to {hi}, gratings {[N for N in (300,350,400,500) if lo<=1e6/N<hi]}',not [N for N in (300,350,400,500) if lo<=1e6/N<hi] and f'{lo}&nbsp;nm to {hi}&nbsp;nm' in T); see('Ch missed most',1e6/lo,0,'353 to @ lines')
print('differences in this section:', bad); total += bad


# ===================== 3.7 Refraction and total internal reflection
print('\n===== 3.7 Refraction and total internal reflection')
import math
bad=0; D=src('defs_37.py'); B=src('body_37.py'); A=src('ans_37.py')
S=lambda t:math.sin(math.radians(t)); T=lambda t:math.tan(math.radians(t)); I=lambda s:math.degrees(math.asin(s)); c=3.00e8
def chk(name,calc,book,dp,text=D,shown=None):
    """The rounded result must equal the book's value, and that value must be printed in the source."""
    global bad
    s=shown or f'{book:.{dp}f}'; ok=abs(round(calc,dp)-book)<1e-9 and s in text; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {s}')
def true(name,ok):
    global bad
    bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name}')
def mcq(name,opts,right,key,wrong,tol):
    """Exactly one option is right, and each other option is what the named mistake gives."""
    hit=[k for k,v in opts.items() if abs(v-right)<=tol]; true(f'{name} correct options {hit}, key {key}',hit==[key])
    for k,(why,v) in wrong.items(): true(f'{name} {k} = {why}: {v:.4g}',abs(v-opts[k])<=tol)
def given(name,text,*phrases):
    """The data used below are the data printed in the question."""
    for p in phrases: true(f'{name} data: {p}',p in text)
given('Ex',B,'wavelength of 589&nbsp;nm in air','refractive index of 1.47','at an angle of 52° to the surface of the glass','1.33 for water and 1.52 for glass','angles of 30°, 60° and 90°, and a refractive index of 1.50','angle of incidence of 45°','1.511 for red light and 1.528 for blue light','angle of incidence of 41.2°')
given('Q1-4',D,'Light of wavelength 590&nbsp;nm in air enters ethanol, which has a refractive index of 1.36','travel 4.0&nbsp;m in a glass of refractive index 1.53, it travels 4.6&nbsp;m','an angle of 32° with the surface','from a glass to water is 61.0°','2.26{x10(8)}','travel 30&nbsp;mm through the glass')
given('Q5-8',D,'The refractive index of the plastic is 1.49','prism of refractive index 1.680','suddenly bright at 62.4°','1.494 when its water content is 17.0%. It falls by 0.0025 for each extra 1.0%','0.10% less than 1.680','refractive index 1.74','for green light falls to 1.470','angle of incidence of 40.0°','acrylic plate of refractive index 1.49 and thickness 4.0&nbsp;mm','angle of incidence of 55°','skin oil of refractive index 1.46','plastic sheet of refractive index 1.40',"['red','1.470','1.464'],['green','1.474','1.474'],['blue','1.481','1.489']",'angle of incidence of 85.0°')
given('Q9-13',D,'The refractive index of the glass is 1.52','each sloping face at 65° to its horizontal base','angle between the two faces is 65°, and the refractive index of the glass is 1.58','<i>i</i> = 10° and <i>i</i> = 50°','glass of refractive index 1.66','drops of water of refractive index 1.33 on the second face','The refractive index of the plastic is 1.56','water of refractive index 1.33','uncertainty of ±0.02','f37_D=[(20,14.5),(30,21.0),(40,28.0),(50,33.5),(60,39.0),(70,42.5)]')
# worked examples and text
chk('Ex glycerol speed',c/1.47/1e8,2.04,2,B); chk('Ex glycerol wavelength',589/1.47,401,0,B); chk('Ex glycerol f',c/589e-9/1e14,5.09,2,B)
g=I(1.33*S(90-52)/1.52); chk('Ex tank glass',g,32.6,1,B); chk('Ex tank air',I(1.52*S(g)),55.0,1,B); chk('Text n sin',1.33*S(38),0.819,3,B)
chk('Protractor refraction',I(S(40)/1.33),28.9,1,B); chk('Text critical 1.50',I(1/1.5),41.8,1,B)
chk('Ex diver critical',I(1/1.33),48.8,1,B); true('Ex diver 52 > critical',52>I(1/1.33)); true('Ex diver oil index greater',1.47>1.33)
true('Ex prism 30-60-90 X reflects, Y does not',60>I(1/1.5)>30); chk('Ex prism Y',I(1.5*S(30)),48.6,1,B)
r1=I(S(45)/1.5); r2=180-60-(90-r1); r2=90-r2; chk('Ex 60 prism r1',r1,28.1,1,B); chk('Ex 60 prism r2',r2,31.9,1,B); chk('Ex 60 prism out',I(1.5*S(r2)),52.4,1,B); chk('Ex 60 prism out from 31.9',I(1.5*S(31.9)),52.4,1,B); true('Ex 60 prism leaves',r2<I(1/1.5))
chk('Ex colour red',I(1/1.511),41.4,1,B); chk('Ex colour blue',I(1/1.528),40.9,1,B); true('Ex colour between',I(1/1.528)<41.2<I(1/1.511))
# multiple choice
h=6.63e-34; E=h*c/590e-9*1e19; row={'A':(2.48,590),'B':(3.37,434),'C':(3.37,590),'D':(4.58,434)}
hit=[k for k,(e,l) in row.items() if abs(e-E)<.01 and abs(l-590/1.36)<.5]; true(f'Q1 correct rows {hit}',hit==['B'])
chk('Q1 A energy divided by n',E/1.36,2.48,2); chk('Q1 D energy from 434 nm',h*c/(590e-9/1.36)*1e19,4.58,2); chk('Q1 energy',E,3.37,2)
v=c/1.53*4.6/4.0
mcq('Q2',{'A':.87,'B':1.15,'C':1.33,'D':1.76},c/v,'C',{'A':('4.0/4.6',4/4.6),'B':('4.6/4.0',4.6/4),'D':('multiplied',1.53*4.6/4)},.0051)
i=90-32; r=180-90-i
mcq('Q3',{'A':.62,'B':1.18,'C':1.60,'D':1.89},S(i)/S(r),'C',{'A':('inverse',S(32)/S(58)),'B':('1/sin 58',1/S(58)),'D':('1/sin 32',1/S(32))},.0055)
w=2.26e8; t=lambda u:.030/u*1e10
mcq('Q4',{'A':1.16,'B':1.33,'C':1.52,'D':2.74},t(w*S(61)),'C',{'A':('divides by sine',t(w/S(61))),'B':('speed in water',t(w)),'D':('cosine',t(w*S(29)))},.0051)
# Q5 block
chk('Q5b',I(S(50)/1.49),30.9,1); chk('Q5 low',I(S(49)/1.49),30,0); chk('Q5 high',I(S(51)/1.49),31,0); chk('Q5d leaves at',I(1.49*S(I(S(50)/1.49))),50,0)
# Q6 refractometer
n=1.680*S(62.4); chk('Q6b',n,1.489,3); W=lambda n:17+(1.494-n)/.0025; chk('Q6c water',W(n),19.1,1); chk('Q6c from 1.489',W(1.489),19.0,1); chk('Q6d index',n*.999,1.4873,4); chk('Q6d water',W(n*.999),19.7,1); true('Q6 under 20',W(n*.999)<20); true('Q6e no critical angle',1.74>1.680)
# Q7 touch screen
chk('Q7a one crossing',4*T(55),5.71,2); chk('Q7a',2*4*T(55),11.4,1); chk('Q7b',1.49*S(55),1.22,2); chk('Q7c',I(1.49*S(55)/1.46),56.7,1); true('Q7 reflected with air outside',55>I(1/1.49))
k=I(1.40/1.49); r=I(1.49*S(55)/1.40); chk('Q7d plate to sheet critical',k,70.0,1); true('Q7d light enters the sheet',55<k); chk('Q7d angle in sheet',r,60.7,1); chk('Q7d sheet to air critical',I(1/1.40),45.6,1); true('Q7d reflected with no finger',r>I(1/1.40)); true('Q7d no critical angle from sheet to oil',1.46>1.40); true('Q7d comparison with b gives the same result',1<1.49*S(55)<1.40)
# Q8 rod
chk('Q8c blue critical',I(1.481/1.489),84.1,1); true('Q8c blue reflects',85>I(1.481/1.489)); chk('Q8c red refracted',I(1.464*S(85)/1.470),82.8,1); chk('Q8d blue-air',I(1/1.481),42.5,1); chk('Q8d red-air',I(1/1.470),42.9,1); chk('Q8d red-oil',I(1.464/1.470),84.8,1); true('Q8d blue has none',1.489>1.481); chk('Q8e',I(1.470*S(40)/1.474),39.9,1); chk('Q8e change',40-I(1.470*S(40)/1.474),.1,1,shown='only 0.1°'); chk('Q8e % change of index',(1.474-1.470)/1.474*100,.3,1,shown='only 0.3%')
# Q9 prism, by tracing directions instead of triangles
r=I(S(35)/1.52); d=-(35-r)            # direction of the ray above the horizontal; the normal at P points 35 degrees below it
chk('Q9b',r,22.2,1); j=35-d; chk('Q9c incidence at Q',j,47.8,1); k=I(1/1.52); chk('Q9c critical',k,41.1,1); true('Q9c reflects',j>k)
d2=2*(35+90)-d; b=abs(270-d2); chk('Q9d incidence at base',b,7.2,1); chk('Q9d leaves',I(1.52*S(b)),10.9,1); chk('Q9d from 7.0, using 22 degrees at P',I(1.52*S(7.0)),10.7,1); chk('Q9d from 7.4',I(1.52*S(7.4)),11.3,1); r2=I(S(25)/1.52); chk('Q9f refraction',r2,16.1,1); chk('Q9f ray to face',90-r2,73.9,1); j2=90-(180-50-(90-r2)); chk('Q9f incidence at the other face',j2,33.9,1); true('Q9f no total internal reflection',j2<k)
# Q10 scanner
for m,crit,imax in ((1.58,39.3,43.3),(1.66,37.0,51.1)):
    k=I(1/m); chk(f'Q10 critical {m}',k,crit,1); lim=max(x/1000 for x in range(0,90000) if 65-I(S(x/1000)/m)>=k); chk(f'Q10 greatest i {m}',lim,imax,1)
chk('Q10b r',65-I(1/1.58),25.7,1); chk('Q10d r',65-I(1/1.66),28.0,1); chk('Q10d r at 50',I(S(50)/1.66),27.5,1); chk('Q10d second face',65-I(S(50)/1.66),37.5,1)
k=I(1.33/1.58); chk('Q10c critical with water',k,57.3,1); chk('Q10c r with water',65-k,7.7,1); lim=max(x/1000 for x in range(0,90000) if 65-I(S(x/1000)/1.58)>=k); chk('Q10c greatest i with water',lim,12.2,1); chk('Q10c from 7.7',I(1.58*S(7.7)),12.2,1)
# Q11 sloping block, Q12 liquids
chk('Q11a',I(1/1.56),39.9,1); chk('Q11b',90-(90-52),52,0); true('Q11 reflects',52>I(1/1.56))
r=I(1.33*S(55)/1.63); chk('Q12a refraction',r,42,0); chk('Q12c',1.33*S(55)/S(r),1.63,2); lo,hi=1.33*S(54)/S(43),1.33*S(56)/S(41); print('Q12c range from 1 degree errors',round(lo,3),round(hi,3)); true('Q12c accepted range','accept 1.58 to 1.68' in D and round(lo,2)==1.58 and round(hi,2)==1.68); chk('Q12d',1.33*S(55),1.09,2)
# Q13 data
a=[20,30,40,50,60,70]; b=[14.5,21.0,28.0,33.5,39.0,42.5]; y=[round(S(v),3) for v in a]; x=[round(S(v),3) for v in b]
chk('Q13b sin 30',y[1],.500,3); chk('Q13b sin 21',x[1],.358,3); chk('Q13b sin 60',y[4],.866,3); chk('Q13b sin 39',x[4],.629,3)
mx,my=sum(x)/6,sum(y)/6; m=sum((p-mx)*(q-my) for p,q in zip(x,y))/sum((p-mx)**2 for p in x); chk('Q13e least squares',m,1.39,2); chk('Q13e triangle',(.970-.415)/.4,1.39,2)
def fits(g): return max(q-.02-g*p for p,q in zip(x,y))<=min(q+.02-g*p for p,q in zip(x,y))
gs=[g/1000 for g in range(1000,2000) if fits(g/1000)]; chk('Q13f shallowest',gs[0],1.31,2); chk('Q13f steepest',gs[-1],1.49,2); chk('Q13f %',(1.39-1.31)/1.39*100,5.8,1); print('Q13f % from the steepest',round((gs[-1]-m)/m*100,1),'(accepted range 4.0 to 7.5)')
# challenge
k=I(1/1.52); chk('Challenge critical',k,41.1,1,A); chk('Challenge b',90-k,48.9,1,A); chk('Challenge c',1/S(45),1.41,2,A); chk('Challenge d',I(1.33/1.52),61.0,1,A)
print('differences in this section:', bad); total += bad


# ===================== 3.8 Optical fibres
print('\n===== 3.8 Optical fibres')
import math
bad=0; D=src('defs_38.py'); B=src('body_38.py'); A=src('ans_38.py')
S=lambda t:math.sin(math.radians(t)); I=lambda s:math.degrees(math.asin(s)); c=3.00e8
def chk(name,calc,book,dp,text=D,shown=None):
    """The rounded result must equal the book's value, and that value must be printed in the source."""
    global bad
    s=shown or f'{book:.{dp}f}'; ok=abs(round(calc,dp)-book)<1e-9 and s in text; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, book {s}')
def true(name,ok):
    global bad
    bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name}')
def given(name,text,*phrases):
    """The data used below are the data printed in the question."""
    for p in phrases: true(f'{name} data: {p}',p in text)
given('Ex',B,'core of refractive index 1.49 and cladding of refractive index 1.40','of length 800&nbsp;m','1.50 for the core and 1.47 for the cladding')
given('Q2-5',D,'refractive index of 1.50. The critical angle at the core–cladding boundary is 78.0°','Each core has a refractive index of 1.53','body fluid of refractive index 1.35','angle of incidence of 50.0°','core has a refractive index of 1.52','is 35.0° or less','water of refractive index 1.33')
given('Q6-10',D,'1.55 for the core and 1.40 for the cladding','length 2.50&nbsp;km. The refractive index is 1.480 for the core and 1.460 for the cladding','1.50 for the core and 1.41 for the cladding','halves for every 14&nbsp;km','Each pulse lasts 0.40&nbsp;ns','8.0{x10(-3)}&nbsp;ns for every kilometre','1.0&nbsp;ns after the start of the one before','from 0.640&nbsp;μm to 0.660&nbsp;μm')
k=I(1.40/1.49); chk('Ex end face critical',k,69.98,2,B); chk('Ex end face r',90-k,20.02,2,B); chk('Ex end face i',I(1.49*S(90-k)),30.7,1,B)
chk('Ex modal axis /us',800*1.5/c*1e6,4.00,2,B); chk('Ex modal sine',1.47/1.5,.980,3,B); L=800/(1.47/1.5); chk('Ex modal path',L,816.3,1,B); chk('Ex modal extra /1e-8',(L-800)*1.5/c*1e8,8.2,1,B)
# Q2
o={'A':1.96,'B':2.00,'C':2.04,'D':2.93}; v=c/(1.5*S(78))/1e8; hit=[a for a,b in o.items() if abs(b-v)<.0051]; true(f'Q2 correct options {hit}',hit==['C'])
chk('Q2 cladding index',1.5*S(78),1.467,3); chk('Q2 A core speed x sine',2*S(78),1.96,2); chk('Q2 B core speed',c/1.5/1e8,2.00,2); chk('Q2 D c x sine',3*S(78),2.93,2)
# Q3: a Gaussian pulse of energy E and width w has peak proportional to E/w
cmp=lambda a,b:'the same' if a==b else 'longer/larger' if a>b else 'smaller'
def row(w,E): return ('longer' if w>1 else 'the same',cmp(E/w,1),cmp(E,1))
opts={'A':('longer','smaller','smaller'),'B':('longer','smaller','the same'),'C':('longer','the same','smaller'),'D':('the same','smaller','smaller')}
true('Q3 both effects',[a for a,b in opts.items() if b==row(2,.5)]==['A']); true('Q3 B is dispersion alone',row(2,1)==opts['B']); true('Q3 D is absorption alone',row(1,.5)==opts['D'])
# Q4, Q5, Q6
chk('Q4c air',I(1/1.53),40.8,1); chk('Q4c fluid',I(1.35/1.53),61.9,1); true('Q4c 50 between',I(1/1.53)<50<I(1.35/1.53))
r=I(S(35)/1.52); chk('Q5a r',r,22.2,1); chk('Q5a critical',90-r,67.8,1); chk('Q5a cladding',1.52*S(90-r),1.41,2); chk('Q5b',I(1.52*S(r)/1.33),25.5,1); chk('Q5b from 22.2',I(1.52*S(22.2)/1.33),25.6,1)
f=lambda m:I(1.52*S(90-I(m/1.52))); true('Q5c smaller cladding index, greater entry angle',f(1.38)>f(1.41))
r=I(S(35)/1.55); k=I(1.40/1.55); chk('Q6a',r,21.7,1); chk('Q6a from 34',I(S(34)/1.55),21.1,1); chk('Q6a from 36',I(S(36)/1.55),22.3,1); chk('Q6b incidence',90-r,68.3,1); chk('Q6b critical',k,64.6,1); true('Q6b reflects',90-r>k); chk('Q6d r',90-k,25.4,1); chk('Q6d',I(1.55*S(90-k)),41.7,1)
# Q7 modal
s=1.460/1.480; chk('Q7a sine',s,.9865,4); chk('Q7a critical',I(s),80.6,1); L=2500/s; chk('Q7a path',L,2534.2,1); chk('Q7a extra',L-2500,34.2,1); chk('Q7a from 80.6',2500/S(80.6)-2500,34.0,1); chk('Q7b speed',c/1.48/1e8,2.03,2); t=(L-2500)*1.48/c; chk('Q7b /1e-7',t*1e7,1.69,2); chk('Q7c /1e6',1/t/1e6,5.9,1)
# Q8 bend
k=I(1.41/1.50); chk('Q8b',k,70.1,1); true('Q8b 60 < critical',60<k); chk('Q8c',I(1.5*S(60)/1.41),67,0); true('Q8c accepted range covers 59 to 61',65<=I(1.5*S(59)/1.41)<I(1.5*S(61)/1.41)<=69 and '65° to 69°' in D)
# Q9 repeaters
km=0; p=1
while p/2>=1/64: p/=2; km+=14
chk('Q9b',km,84,0); chk('Q9c',(1.0-.40)/8e-3,75,0); true('Q9d dispersion is the limit',75<84); chk('Q9e',(.5-.40)/8e-3,12.5,1)
# Q10 plastic: least squares on the plotted points
P=eval(D.split('f38_P=')[1].split('\n')[0]); x=[1/l**2 for l,_ in P]; y=[n for _,n in P]; mx,my=sum(x)/5,sum(y)/5; b=sum((p-mx)*(q-my) for p,q in zip(x,y))/sum((p-mx)**2 for p in x); a=my-b*mx
chk('Q10b a',a,1.479,3); true('Q10b claim is right for any reading in the accepted range',1.478>1.477 and b>0 and 'greater than 1.477 for every wavelength' in D); chk('Q10c b /1e-3',b*1e3,4.5,1); chk('Q10c triangle',(1.5012-1.4787)/5*1e3,4.5,1)
for q in (4.2,4.5,4.8): print(f'Q10d with b = {q}e-3: dt = {50*q*1e-3*(1/.64**2-1/.66**2)/c*1e10:.3f}e-10 s')
dn=4.5e-3*(1/.64**2-1/.66**2); chk('Q10d dn /1e-4',dn*1e4,6.6,1); chk('Q10d /1e-10',50*dn/c*1e10,1.1,1); true('Q10d range',all(.95<50*q*1e-3*(1/.64**2-1/.66**2)/c*1e10<1.25 for q in (4.2,4.8)))
# challenge
R=max(r/1000 for r in range(1,40000) if (r/1000)/((r/1000)+1)<1.40/1.49); chk('Challenge b',R,15.6,1,A); chk('Challenge b ratio',1.40/1.49,.9396,4,A); chk('Challenge d',R*.0625,.97,2,A)
print('differences in this section:', bad); total += bad


# ===================== Mixed exercise
print('\n===== Mixed exercise')
import math, re
bad=0; B=src('back.py'); O=src('opener.py'); K=src('ans_open.py')
R=math.radians; S=lambda t:math.sin(R(t)); I=lambda s:math.degrees(math.asin(s)); c=3.00e8; V=340
def true(name,ok):
    global bad
    bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name}')
def chk(name,calc,book,dp,shown,text=B):
    ok=abs(round(calc,dp)-book)<1e-9 and shown in text; true(f'{name}: calculated {calc:.6g}, book {shown}',ok)
def rng(name,calc,lo,hi,shown): true(f'{name}: calculated {calc:.6g}, accepted {lo} to {hi}',lo<=calc<=hi and shown in B)
def given(name,*ph,text=B):
    for p in ph: true(f'{name} data: {p}',p in text)
def one(name,opts,want,right,tol):
    hit=[k for k,v in opts.items() if abs(v-want)<=tol]; true(f'{name}: correct options {hit}',hit==[right])
# prior knowledge check
given('PK','98&nbsp;MHz','2.5 × sin 24°','sine is 0.62','(24.0 ± 0.3)&nbsp;mm','620&nbsp;nm',text=O)
chk('PK1',c/98e6,3.1,1,'3.1&nbsp;m',K); chk('PK2a',2.5*S(24),1.02,2,'1.02',K); chk('PK2b',I(.62),38.3,1,'38.3°',K); chk('PK3',.3/24*100,1.25,2,'1.25%',K); chk('PK4',6.63e-34*c/620e-9*1e19,3.21,2,'3.21{x10(-19)}',K)
# Q1: ratio of wavelengths = ratio of speeds
given('Q1','340&nbsp;{si("m s^-1")} in air and 1480&nbsp;{si("m s^-1")}')
rows={'A':('decreases','decreases'),'B':('decreases','increases'),'C':('increases','decreases'),'D':('increases','increases')}
w=lambda r:'increases' if r>1 else 'decreases'; true('Q1',[k for k,v in rows.items() if v==(w(1480/340),w(1/1.33))]==['C'])
# Q2: add the two displacements over a whole cycle
given('Q2','1.36&nbsp;kHz','2.000&nbsp;m from X and 2.625&nbsp;m from Y','0.80<i>A</i>')
l=V/1360; ph=2*math.pi*(2.625-2.000)/l; amp=max(math.sin(t/500*math.pi)+.8*math.sin(t/500*math.pi-ph) for t in range(1000))
chk('Q2 wavelength',l,.250,3,'0.250&nbsp;m'); true('Q2 antiphase',abs(ph/math.pi-5)<1e-9); one('Q2 amplitude',{'A':.2,'B':0},amp,'A',.001)
# Q3: y = sin(kx) cos(wt) about a node
k=2*math.pi/12; true('Q3 opposite displacements each side of the node',math.sin(k*1)*math.sin(-k*1)<0); chk('Q3 distractor D /pi',2*2/12,round(1/3,3),3,'2π × 2.0 ÷ 12.0')
# Q4, Q5
one('Q4',{'A':3.3,'B':4.0,'C':4.8,'D':5.8},4*math.sqrt(1.44),'C',.05); true('Q4 traps',round(4/1.2,1)==3.3 and round(4*1.44,1)==5.8)
hi=lambda r:max(n for n in range(50) if n*r<1); r=S(17.0); one('Q5',{'A':4,'B':5,'C':7,'D':9},2*hi(r/1.4)+1,'D',.1); true('Q5 traps',hi(r/1.4)==4 and 2*hi(r*1.4)+1==5 and 2*hi(r)+1==7)
# Q6
given('Q6',"['empty (air)','128'],['full of paraffin','86']",'±2&nbsp;mm','first minimum to the ninth minimum')
l=2*128/8; chk('Q6b',l,32.0,1,'32.0&nbsp;mm'); chk('Q6b f',c/l*1e3/1e9,9.4,1,'9.4{x10(9)}'); n=128/86; chk('Q6c',n,1.49,2,'= 1.49'); chk('Q6c l',2*86/8,21.5,1,'21.5&nbsp;mm'); u=2/128*100+2/86*100; chk('Q6d',u,3.9,1,'3.9%'); m=n*(1-u/100); chk('Q6e n',m,1.43,2,'= 1.43'); chk('Q6e',I(1/round(m,2)),44.4,1,'44.4°'); rng('Q6e unrounded',I(1/m),43.9,44.5,'43.9° to 44.5°'); rng('Q6e from 1.5',I(1/(1.5*(1-u/100))),43.9,44.5,'43.9° to 44.5°'); true('Q6e shorter route',1/math.sin(math.radians(45))<1.43 and '1 ÷ sin 45° = 1.41' in B); chk('Q6e mean',I(1/n),42,0,'critical angle is 42°'); true('Q6e extreme values',I(88/126)<45)
# Q7: follow the ray with vectors
given('Q7','600 lines per mm','at 20.7°','refractive index 2.42','each at 40° to it','refractive index 1.52')
chk('Q7a',1e-3/600*S(20.7)*1e7,5.89,2,'5.89{x10(-7)}'); chk('Q7b',589/2.42,243,0,'243&nbsp;nm'); k1=I(1/2.42); chk('Q7c',k1,24.4,1,'24.4°')
def refl(d,n): q=2*(d[0]*n[0]+d[1]*n[1]); return (d[0]-q*n[0],d[1]-q*n[1])
def inc(d,n): return math.degrees(math.acos(abs(d[0]*n[0]+d[1]*n[1])))
nl=(-S(40),-math.cos(R(40))); nr=(S(40),-math.cos(R(40))); d0=(0,-1); d1=refl(d0,nl); d2=refl(d1,nr)
chk('Q7c incidence',inc(d0,nl),40,6,'angle of incidence at X is 40°'); chk('Q7d Y',inc(d1,nr),60,6,'angle of incidence at Y is 60°'); chk('Q7d Z',inc(d2,(0,1)),20,6,'90° − 70° = 20°'); chk('Q7d out',I(2.42*S(20)),55.9,1,'55.9°'); chk('Q7d 10 above',math.degrees(math.atan2(d1[1],d1[0])),10,6,'10° above the horizontal')
true('Q7c, d total reflection at X and Y, not at Z',40>k1 and 60>k1 and 20<k1); chk('Q7f',I(1/1.52),41.1,1,'41.1°'); true('Q7f not reflected',40<I(1/1.52))
y=-(1-.4)*math.tan(R(40)); t=(-(1+.4)*math.tan(R(40))-y)/(d1[1]-d1[0]*math.tan(R(40)))
yx,yy=-.4+t*d1[0],y+t*d1[1]; zx=yx+(-yy/d2[1])*d2[0]; true(f'Q7 Y is on the right-hand face and Z is on the top face (x = {yx:.2f}, {zx:.2f})',0<yx<1 and yx<zx<1)
# Q8
given('Q8','1.20&nbsp;m further on','f31_s(1.6,2.8,.6)','2 ms div⁻¹','0.5 V div⁻¹','2.8&nbsp;ms later')
T=2.8*2e-3; chk('Q8a f',1/T,179,0,'179&nbsp;Hz'); true('Q8a range covers a reading error of 0.1 division',176<=3/(8.5*2e-3)<3/(8.3*2e-3)<=182); chk('Q8a V',1.6*.5,.80,2,'0.80&nbsp;V'); l=V*T; chk('Q8c l',l,1.90,2,'1.90&nbsp;m'); p=2*math.pi*1.2/l; chk('Q8c',p,4.0,1,'4.0&nbsp;rad'); rng('Q8c over the accepted frequencies',2*math.pi*1.2*176/V,3.9,4.1,'3.9 to 4.1&nbsp;rad'); rng('Q8c over the accepted frequencies, top',2*math.pi*1.2*182/V,3.9,4.1,'3.9 to 4.1&nbsp;rad'); rng('Q8c other',2*math.pi-p,2.2,2.4,'2.2 to 2.4&nbsp;rad')
s=lambda f,dt:max(math.sin(2*math.pi*f*x/1e5)+math.sin(2*math.pi*f*(x/1e5-dt)) for x in range(1200)); true('Q8e cancels, then doubles',s(1/T,2.8e-3)<1e-6 and abs(s(2/T,2.8e-3)-2)<.001)
# Q9
given('Q9','(62.5 ± 0.5)&nbsp;Hz','(1.500 ± 0.003)&nbsp;m',"'0.405','0.185','0.104','0.065','0.046'",'gradient is 2.5%')
D=[(2,.405),(3,.185),(4,.104),(5,.065),(6,.046)]; W={k:m*9.81 for k,m in D}; X={k:W[k]**-.5 for k in W}
for k,a,b in ((2,3.97,.502),(4,1.02,.990),(5,.638,1.25)): true(f'Q9 table n={k}: {W[k]:.4g}, {X[k]:.4g}',abs(W[k]/a-1)<.005 and abs(X[k]/b-1)<.005)
chk('Q9a T3',W[3],1.81,2,'1.81 and 0.742'); chk('Q9a x3',X[3],.742,3,'1.81 and 0.742'); chk('Q9a T6',W[6],.451,3,'0.451 and 1.49'); chk('Q9a x6',X[6],1.49,2,'0.451 and 1.49')
mx=sum(X.values())/5; g=sum((X[k]-mx)*(k-4) for k in X)/sum((X[k]-mx)**2 for k in X); rng('Q9d gradient, free fit',g,3.9,4.1,'accept 3.9 to 4.1'); g0=sum(k*X[k] for k in X)/sum(v*v for v in X.values()); chk('Q9d through origin',g0,4.02,2,'4.02'); rng('Q9 intercept',4-g*mx,-.1,.1,'near the origin')
mu=lambda g:(g/(2*1.5*62.5))**2; chk('Q9d root',math.sqrt(mu(4.02)),.0214,4,'0.0214'); chk('Q9d',mu(4.02)*1e4,4.6,1,'4.6{x10(-4)}'); chk('Q9d low',mu(3.9)*1e4,4.3,1,'4.3{x10(-4)}'); chk('Q9d high',mu(4.1)*1e4,4.8,1,'4.8{x10(-4)}')
true('Q9c equation gives n',abs(2*1.5*62.5*math.sqrt(mu(g0))*X[4]-4)<.05); chk('Q9e',2*(2.5+.003/1.5*100+.5/62.5*100),7.0,1,'7.0%'); chk('Q9f',4*.405,1.62,2,'1.62&nbsp;kg'); rng('Q9f from the line',g0**2/9.81,1.54,1.72,'1.54 to 1.72'); rng('Q9f lowest accepted gradient',3.9**2/9.81,1.54,1.72,'1.54 to 1.72'); rng('Q9f highest accepted gradient',4.1**2/9.81,1.54,1.72,'1.54 to 1.72'); chk('Q9a from rounded tension',1/math.sqrt(1.81),0.743,3,'accept 0.743')
# Q10
given('Q10','(0.25 ± 0.01)&nbsp;mm','(2.000 ± 0.005)&nbsp;m','(51 ± 1)&nbsp;mm','(300 ± 3) lines per mm','is 388&nbsp;mm','sin&nbsp;<i>θ</i> is 0.7%')
a=51/10*1e-3*.25e-3/2*1e9; chk('Q10a',a,637.5,1,'638&nbsp;nm'); u=1/51*100+.01/.25*100+.005/2*100; chk('Q10a %',u,6.2,1,'6.2%'); chk('Q10a nm',round(a*u/100,-1),40,0,'±40&nbsp;nm')
th=math.degrees(math.atan(.388/2)); chk('Q10b angle',th,10.98,2,'10.98°'); b=1e6/300*S(th); chk('Q10b',b,635,0,'635&nbsp;nm'); chk('Q10b nm',b*.017,11,0,'±11&nbsp;nm')
true('Q10c ranges',round(a-40,-1)==600 and round(a+40,-1)==680 and '624 to 646' in B and 635-11==624 and 635+11==646 and a-40<650<a+40 and 646<650)
# Q11
given('Q11','40.0&nbsp;km',"'1310','1.447'","'1550','1.444'",'600 lines per mm','700 lines per mm')
chk('Q11a',40e3*(1.447-1.444)/c*1e7,4.0,1,'4.0{x10(-7)}'); p,q=1310e-9*6e5,1550e-9*6e5; chk('Q11c',I(p),51.8,1,'51.8°'); chk('Q11c 2',I(q),68.4,1,'68.4°'); chk('Q11c diff',I(q)-I(p),16.6,1,'16.6°'); chk('Q11d',1550e-9*7e5,1.085,3,'= 1.09')
# Q12, Q13
given('Q12','160&nbsp;MHz','1.90&nbsp;GHz','2.0&nbsp;m wide','1.5&nbsp;{si("m s^-1")}'); l=c/160e6; chk('Q12a',l,1.875,3,'1.88&nbsp;m'); chk('Q12a phone',c/1.9e9,.158,3,'0.158&nbsp;m'); chk('Q12d',l/2/1.5,.625,3,'0.63&nbsp;s')
given('Q13','1.06&nbsp;m','73.4&nbsp;Hz'); chk('Q13 string',2*1.06,2.12,2,'2.12&nbsp;m'); chk('Q13 air',V/73.4,4.63,2,'4.63&nbsp;m'); chk('Q13 speed',73.4*2.12,156,0,'156&nbsp;'); true('Q13 less than half',73.4*2.12<V/2)
# past paper tables: every question in the main list of papers.md, and nothing that is not in the file
P=PAPERS.read_text(encoding='utf-8'); yr=lambda t:'S' if t=='Specimen' else t[-2:]
def rows_in(t): return {(a,yr(b),d) for a,b,d in re.findall(r'^\| Paper (1|2|3A|3B) (Specimen|June \d{4}) (Q\d+|\d+\.\d+) ',t,re.M)}
main=set()
for h,t in re.findall(r'^## (3\.3\.\d\.\d)[^\n]*\n(.*?)(?=^#)',P+'\n#',re.S|re.M): main|=rows_in(t)
osc=re.search(r'\*\*Oscilloscope questions in Chapter 3.s past paper table\*\*(.*)',P).group(1); want=set()
for a,b,d in re.findall(r'Paper (1|2|3A|3B) (Specimen|June \d{4}) ((?:Q\d+|\d+\.\d+)(?:(?:, | and )(?:Q\d+|\d+\.\d+))*)',osc): want|={(a,yr(b),x) for x in re.findall(r'Q\d+|\d+\.\d+',d)}
def codes(t):
    out=[]
    for s in re.findall(r"pp\('([^']*)'\)",t):
        for part in s.split(' | '):
            pa,items=part.split(': ',1)
            for it in items.split(', '): y,*qs=it.split(' '); out+=[(pa,y,x) for x in qs]
    return out
Z=B[B.index('Past paper questions: progressive'):]; i=Z.index('Past paper questions: oscilloscope'); t1,t2=codes(Z[:i]),codes(Z[i:])
# Paper 3A June 2025 1.2 is in papers.md as a general skill that Chapter 1 left for this chapter, so it has a table row without being in the main list
print(len(main),'questions in the main list,',len(t1),'in the topic tables,',len(t2),'in the oscilloscope table'); true('119 in the main list',len(main)==119); true('no question listed twice',len(set(t1+t2))==len(t1+t2)); true(f'missing from the tables: {sorted(main-set(t1+t2))}',main<=set(t1+t2)); skill={('3A','25','1.2')}; true(f'not in the main list: {sorted(set(t1)-main-skill)}',set(t1)<=main|skill and 'Paper 3A June 2025 1.2 |' in P); true('oscilloscope table',set(t2)==want)
size=dict(A=14,B=11,C=12,D=13,E=14,F=13,G=13,H=10); C=B[B.index("AQA specification requirement: waves"):]; refs=re.findall(r'(?:3([A-H])|(Mixed)): ([0-9, ]+)',' ; '.join(re.findall(r"'([^'\n]*)'\](?=[,\]])",C))); true(f'{len(refs)} exercise references exist',all(1<=int(x)<=(size[a] if a else 13) for a,m,z in refs for x in z.split(',') if x.strip()))
print('differences in this section:', bad); total += bad


print('\ntotal differences:', total)
raise SystemExit(1 if total else 0)
