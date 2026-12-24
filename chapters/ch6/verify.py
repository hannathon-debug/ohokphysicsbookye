"""Separate solutions for Chapter 6.

Every worked example and every question is recalculated here from the data in
the question, then compared with the value printed in the book. Run it after
any change to build.py:

    python chapters/ch6/verify.py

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


# ===================== 6.1 Circular motion
print('\n===== 6.1 Circular motion')
import math, re
bad=0
_t=re.sub(r'</?[a-z][^>]*>','',src('defs_61.py')+src('body_61.py')+src('ans_61.py')).replace('&nbsp;',' ')
# units and powers of ten are helper calls in the source, so turn them into plain text before searching
_t=re.sub(r"\{x10\((-?\d+)\)\}",r' x10^\1',_t); _t=re.sub(r'''\{si\(["']([^"']*)["']\)\}|'\+si\('([^']*)'\)\+?'?''',lambda m:m[1] or m[2],_t)
_t=re.sub(r'&(emsp|ensp|thinsp);','',_t)
def sf(v,n):
    r=float(f'{v:.{n-1}e}'); return f'{r:.{max(0,n-1-math.floor(math.log10(abs(r))))}f}'
def sci(v,n): m,e=f'{v:.{n-1}e}'.split('e'); return f'{m} x10^{int(e)}'
def chk(name,val,n,where,f=sf):
    # where is the printed text with # in the place of the number
    global bad
    s=where.replace('#',f(val,n)); ok=s in _t; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {val:.6g}, looked for "{s}"')
def true(name,c):
    global bad
    bad+=not c; print(f'{"ok  " if c else "DIFF"} {name}')
def only(name,opts,val,key,tol=.03):
    true(f'{name}: only {key} is correct',[k for k,v in opts.items() if abs(v-val)<=tol*abs(val)]==[key])
g=9.81; G=6.67e-11; tau=2*math.pi; rad=math.radians; deg=math.degrees
# teaching pages
chk('1 rad',deg(1),3,'1 rad = #°'); chk('Ex camera angle',rad(35),3,'= # rad'); chk('Ex camera arc',48*rad(35),2,'48 × 0.611= # m'); chk('Ex camera in degrees',48*35,3,'would give # m')
w=tau*12/60; chk('Ex turbine w',w,3,'2π × 0.20 = # rad s^-1'); chk('Ex turbine T',tau/w,2,'= # s\',\'Or 60'); chk('Ex turbine tip',w*45,2,'1.257 × 45 = # m s^-1'); chk('Ex turbine half',w*22.5,2,'1.257 × 22.5 = # m s^-1')
t=math.sqrt(2*.45/g); f=130/360/t; chk('Ex paint t',t,3,'= # s\',\'1 mark: the time'); chk('Ex paint turns',130/360,3,'= #\',\'1 mark: or'); chk('Ex paint rad',rad(130),3,'130° to # rad'); chk('Ex paint w',rad(130)/t,3,'ω = # rad s^-1'); chk('Ex paint f',f,3,'= # per second'); chk('Ex paint rpm',f*60,2,'= # revolutions per minute'); chk('Ex paint rpm 3 sf',f*60,3,'(# to 3 significant')
w=tau*60; a=w*w*.085; chk('Ex centrifuge w',w,3,'= # rad s^-1\',\'1 mark: convert'); chk('Ex centrifuge a',a,2,'× 0.085= # m s^-2',sci); chk('Ex centrifuge a/g','x' and a/g,2,'over # times'); chk('Ex centrifuge F',a*4e-3,2,'× 1.21 x10^4= # N')
w=tau/86400; chk('Ex Earth w',w,3,'= # rad s^-1',sci); chk('Ex Earth F',70*w*w*6.4e6,2,'6.4 x10^6= # N'); chk('Ex Earth weight',70*g,2,'about # N')
true('KE factor of 16',2**2*2**2==16)
T=.15*g/math.cos(rad(35)); r=.8*math.sin(rad(35)); v=math.sqrt(T*math.sin(rad(35))*r/.15)
chk('Ex cone T',T,2,'T = # N\',\'1 mark (1.796'); chk('Ex cone T 4 sf',T,4,'(# N; keep'); chk('Ex cone r',r,3,'0.80 sin 35° = # m'); chk('Ex cone v',v,2,'"1.796 × sin 35° × 0.459","0.15"))} = # m s^-1'); true('Ex cone: tan route agrees',abs(v-math.sqrt(r*g*math.tan(rad(35))))<1e-9)
N=78*g/math.cos(rad(42)); chk('Ex cyclist N',N,3,'N = # N\',\'1 mark: larger'); chk('Ex cyclist weight',78*g,3,'the weight, # N'); v=math.sqrt(N*math.sin(rad(42))*25/78); chk('Ex cyclist v',v,2,'v = # m s^-1\',\'1 mark (14.9)'); chk('Ex cyclist v 3 sf',v,3,'1 mark (#)'); chk('Ex cyclist N=mg',math.sqrt(25*g*math.sin(rad(42))),3,'would give #, which')
w=math.sqrt(g/120); chk('Station w',w,2,'÷ 120) = # rad s^-1'); chk('Station rpm',w/tau*60,2,'about # revolutions per minute')
top=.2*(3.2**2/.6-g); v2=3.2**2+2*g*1.2; bot=.2*(v2/.6+g); chk('Ex vertical top',top,2,'− 1.96 = # N'); chk('Ex vertical top 3 sf',top,3,'1 mark (# N)'); chk('Ex vertical terms',.2*3.2**2/.6,3,'T = # − 1.96'); chk('Ex vertical v2',v2,3,'= # m^2 s^-2'); chk('Ex vertical bottom term',.2*v2/.6,3,'T = # + 1.96'); chk('Ex vertical bottom',bot,2,'+ 1.96 = # N'); chk('Ex vertical bottom 3 sf',bot,3,'1 mark (# N)'); true('Ex vertical above minimum speed',3.2>math.sqrt(.6*g))
r3=G*7.3e10*1.5e5**2/4/math.pi**2; chk('Ex probe r3',r3,3,'= # m3',sci); chk('Ex probe r',r3**(1/3),2,'r = # m',sci)
# exercise
o={'A':2.3e-5,'B':7.3e-5,'C':1.5e-4,'D':8.7e-3}; only('Q1',o,tau/43200,'C',.04); true('Q1 mistakes',all(abs(o[k]/x-1)<.03 for k,x in (('A',1/43200),('B',tau/86400),('D',tau/720)))); chk('Q1 answer',tau/43200,2,'(12 × 3600) = #',sci)
o={'A':.75,'B':1.5,'C':2.25,'D':4.5}; only('Q2',o,.5**2*3**2,'C'); true('Q2 mistakes',(o['A'],o['B'],o['D'])==(.5**2*3,.5*3,.5*3**2))
w=tau*1400/60; chk('Q3a rev per s',1400/60,3,'1400 ÷ 60 = # rev'); chk('Q3a w',w,3,'2π × 23.33 = # rad s^-1'); chk('Q3b T',tau/w,2,'(or 60 ÷ 1400) = # s'); chk('Q3c a',w*w*.25,2,'× 0.25 = # m s^-2',sci); chk('Q3c low',w*w*.2,2,'(accept #',sci); chk('Q3c high',w*w*.3,2,' to #)',sci); chk('Q3c multiple',w*w*.25/g,2,'so about #g'); chk('Q3c multiple low',w*w*.2/g,2,'(accept #g'); chk('Q3c multiple high',w*w*.3/g,2,'to #g)')
o={'A':.5,'B':.71,'C':1.4,'D':2}; only('Q5',o,2**-.5,'B'); true('Q5 mistakes',o['A']==1/2 and abs(o['C']-2**.5)<.02 and o['D']==2)
m,v,r=.3,5.,.4; hi=m*v*v/r+m*g; lo=m*v*v/r-m*g; u=math.sqrt(v*v+4*g*r); o={'A':0,'B':1,'C':2,'D':6}; only('Q6',o,(hi-lo)/(m*g),'C'); true('Q6 D is the free string case',abs((m*u*u/r+m*g-lo)/(m*g)-6)<1e-9)
w=tau/15; th=rad(2.2); chk('Q7a w',w,2,'2π ÷ 15 = # rad s^-1'); chk('Q7b angle',th,3,'÷ 360 = # rad'); chk('Q7b width',9000*th,2,'9000 × 0.0384 = # m'); chk('Q7b width 3 sf',9000*th,3,'(# m)c '.replace('c ','')); chk('Q7c t',th/w,2,'0.0384 ÷ 0.419 = # s'); true('Q7c by speed and by fraction',abs(9000*th/(w*9000)-2.2/360*15)<1e-9)
w=math.sqrt(110/32/1.5); chk('Q8b w',w,2,'ω = # rad s^-1 {M} (1.51)'); chk('Q8b w 3 sf',w,3,'{M} (#)'); chk('Q8c rpm',w/tau*60,2,'× 60 = # revolutions per minute'); chk('Q8c rpm 3 sf',w/tau*60,3,'(#; accept'); true('Q8d outer child needs more friction',32*w*w*1.5>32*w*w*.75)
N=65*math.pi**2*2.4; chk('Q9c N',N,2,'× 2.4 = # N',sci); chk('Q9c N 3 sf',N,3,'(# N)'); chk('Q9d friction',.45*N,2,'0.45 × 1540 = # N'); chk('Q9d weight',65*g,2,'65 × 9.81 = # N'); true('Q9d does not slide',.45*N>65*g)
F=7.26*27**2/1.9; A_=F/(1.6e9/4); chk('Q10a F',F,3,'÷ 1.9 {M} = # N'); chk('Q10b w',27/1.9,3,'27 ÷ 1.9 = # rad s^-1'); chk('Q10b f',27/1.9/tau,2,'ω/2π = # rev'); chk('Q10c area',A_,2,'= # m2',sci); chk('Q10c d',math.sqrt(4*A_/math.pi),2,'(4A/π) = # m',sci); chk('Q10d weight',7.26*g,2,'7.26 × 9.81 = # N'); chk('Q10d ratio',7.26*g/F*100,2,'only #% of the tension'); chk('Q10d angle',deg(math.atan(7.26*g/F)),2,'= #° to the horizontal')
r=3+4*math.sin(rad(40)); T=75*g/math.cos(rad(40)); H=T*math.sin(rad(40)); v=math.sqrt(H*r/75); chk('Q11b reach',4*math.sin(rad(40)),3,'4.0 sin 40° = # m'); chk('Q11b r',r,3,'3.0 + 2.57 = # m'); chk('Q11c T',T,2,'T = # N {M}d'.replace('d','')); chk('Q11d H',H,3,'T sin 40° = # N'); chk('Q11d v',v,2,'× 5.57 ÷ 75) = # m s^-1'); true('Q11 angle consistent',abs(math.tan(rad(40))-v*v/r/g)<1e-9)
tn=32**2/45/g; th=math.atan(tn); N=390*g/math.cos(th); chk('Q12c tan',tn,3,'(45 × 9.81) = #,'); chk('Q12c angle',deg(th),2,'so θ = #°'); chk('Q12c N',N,2,'cos 66.7° {M} = # N',sci); chk('Q12c with 67',390*g/math.cos(rad(67)),2,'to #)',sci); true('Q12 N sin = mv2/r',abs(N*math.sin(th)-390*32**2/45)<1e-6); chk('Q12d sine',tn,3,'v2/rg = #, which is impossible')
c=650*81/14; v2=81+2*g*11; chk('Q13a mv2/r',c,3,'÷ 14 = # N'); chk('Q13a N',650*g-c,2,'− 3760 = # N',sci); chk('Q13a weight',650*g,3,'N = # − 3760'); chk('Q13b v',math.sqrt(14*g),3,'(14 × 9.81) = # m s^-1'); chk('Q13b v 2 sf',math.sqrt(14*g),2,'(accept #)'); chk('Q13c v',math.sqrt(v2),2,'9.81 × 11) = # m s^-1'); chk('Q13c v 3 sf',math.sqrt(v2),3,'{M} (#)'); chk('Q13d v2',v2,4,'1 + # ÷ (18'); chk('Q13d ratio',1+v2/18/g,2,'(18 × 9.81) = # {M}'); chk('Q13d ratio from 17',1+289/18/g,2,'(accept # from 17'); chk('Q13d N',650*(g+v2/18),2,'use N = # N',sci); chk('Q13d weight',650*g,2,'weight = # N',sci); true('Q13d obeys',1+v2/18/g<3.5)
ra=3.9*50/130; rb=3.9-ra; w=tau/4; F=80*w*w*ra; chk('Q14b rA',ra,2,'so rP = # m'); chk('Q14b rB',rb,2,'(and rQ = # m)'); chk('Q14b w',w,3,'2π ÷ 4.0 = # rad s^-1'); chk('Q14b F',F,2,'× 1.5 = # N'); chk('Q14b F 3 sf',F,3,'(# N)'); true('Q14 forces equal',abs(F-50*w*w*rb)<1e-9); true('Q14c B greater',.5*50*(w*rb)**2>.5*80*(w*ra)**2); true('Q14d p = F/w',abs(80*w*ra-F/w)<1e-9)
D=[(1.082e11,1.941e7),(2.279e11,5.936e7),(7.784e11,37.43e7)]; ac=[(tau/T)**2*r for r,T in D]
chk('Q15a w',tau/D[0][1],4,'(1.941 x10^7) = # rad s^-1',sci); chk('Q15a a',ac[0],4,'ω2r = # m s^-2',sci); chk('Q15a entry',ac[0]*1e3,4,'the entry is # {M}'); chk('Q15a entry 3 sf',ac[0]*1e3,3,'(accept #)'); chk('Q15 table Mars',ac[1]*1e3,4,"'5.936','#'"); chk('Q15 table Jupiter',ac[2]*1e3,4,"'37.43','#'")
k=[float(f'{a_:.{n-1}e}')*r*r for a_,n,(r,_) in zip(ac,(4,4,4),D)]; chk('Q15b Venus',k[0],3,'ar2 are #,',sci); chk('Q15b Mars',k[1],3,', # and',sci); chk('Q15b Jupiter',k[2],3,'and # m^3 s^-2',sci); true('Q15b within 1%',max(k)/min(k)-1<.01); chk('Q15b Venus 4 sf',k[0]/1e20,4,'(#, '); chk('Q15b Mars 4 sf',k[1]/1e20,4,', # and 1.329'); chk('Q15b Jupiter 4 sf',k[2]/1e20,4,'and #; allow'); true('Q15b Venus from 11.3',f'{11.3e-3*D[0][0]**2:.2e}'=='1.32e+20' and 'allow 1.32 for Venus from 11.3' in _t)
vJ=tau*D[2][0]/D[2][1]; chk('Q15d Jupiter',vJ,3,'(37.43 x10^7) = # m s^-1',sci); chk('Q15d Saturn',vJ*math.sqrt(7.784/14.27),2,'÷ 14.27) {M} = # m s^-1',sci); true('Q15c v2r constant',all(abs((tau*r/T)**2*r/(vJ**2*D[2][0])-1)<.01 for r,T in D))
m,B,Q=3.98e-26,.25,1.6e-19; r=m*1.8e5/B/Q; f=B*Q/tau/m; chk('Q16b r',r,2,'x10^-19) = # m'); chk('Q16c f',f,2,'x10^-26) = # revolutions per second',sci); true('Q16c from v and r',abs(1.8e5/tau/r-f)<1e-3); true('Q16d factors',abs(m*3.6e5/B/Q/r-2)<1e-9)
T=math.sqrt(3*math.pi/G/2500); chk('Challenge T',T,2,'= # s = 2.1 hours',sci); chk('Challenge hours',T/3600,2,'s = # hours'); R=300.; M=4/3*math.pi*R**3*2500; true('Challenge b matches a direct solution',abs(tau*math.sqrt(R**3/G/M)-T)<1e-6); true('Challenge c too fast',1.6*3600<T)
print('differences in this section:', bad); total += bad


# ===================== 6.2 Simple harmonic motion
print('\n===== 6.2 Simple harmonic motion')
import math, re
bad=0
S62=src('defs_62.py')+src('body_62.py')+src('ans_62.py')
def num(v,f):
    if f.endswith('e'):
        m,e=f'{v:.{f[:-1]}e}'.split('e'); return m.replace('-','−')+'{x10('+str(int(e))+')}'
    return f'{v+math.copysign(1e-9,v):.{f}f}'.replace('-','−')
def chk(name,calc,f,before,after):
    global bad
    t=before+num(calc,f)+after; ok=t in S62; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, looked for "{re.sub("<[^>]+>","",t).replace("&nbsp;"," ")}"')
def true(name,c):
    global bad; bad+=not c; print(f'{"ok  " if c else "DIFF"} {name}')
def mc(name,opts,right,wrong):
    # opts: values of options A to D; wrong: letter -> value that the named mistake gives
    global bad
    hit=[k for k,v in opts.items() if abs(v-right)<=.005*max(abs(right),1e-9)]
    ok=len(hit)==1 and all(abs(opts[k]-v)<=.005*max(abs(v),1e-9) for k,v in wrong.items()) and set(wrong)|set(hit)==set(opts)
    start=S62.index(name[1]); key=re.search(r"f'<b>([A-D])</b> \{M\}",S62[start:])[1]
    ok=ok and hit[0]==key; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name[0]}: correct {hit}, key printed {key}, mistakes reproduced {sorted(wrong)}')
pi=math.pi; cos=math.cos; sin=math.sin; rt=math.sqrt
SI='&nbsp;m&nbsp;s<sup>−1</sup>'; SA='&nbsp;m&nbsp;s<sup>−2</sup>'
print('Worked examples')
w=2*pi/1.6; chk('ex2 omega',w,'2','("2π","1.6")} = ',' rad s'); chk('ex2 a',-w*w*.035,'2','&emsp;= ',' m s<sup>−2</sup><br>')
g=(-3.6-3.6)/.048; chk('ex3 gradient',g,'0','<br>&emsp;= ',' s<sup>−2</sup>'); chk('ex3 omega',rt(-g),'1','= 150, so <i>ω</i> = ',' rad'); chk('ex3 T',2*pi/rt(-g),'2','("2π","12.25")} = ',' s')
true('ex3 figure line',"lines=[(-24,3.6,24,-3.6" in S62)
k=2.0e11*.020*(1e-3)**3/(4*.15*.25**3); chk('ex4 omega^2',k,'0','&emsp;= ',', so <i>ω</i> = 20.7'); chk('ex4 omega',rt(k),'1','427, so <i>ω</i> = ',' rad'); chk('ex4 T',2*pi/rt(k),'2','("2π","<i>ω</i>")} = ',' s')
a=2*pi/.72*.5; chk('ex5 angle',a,'2','("2π","0.72")} × 0.50 = ',' rad'); chk('ex5 x',45*cos(a),'0','cos(4.363) = ',' mm'); true('ex5 moving up',-sin(a)>0)
a1,a2=math.acos(5/8),math.acos(-2/8); chk('ex6 angle 1',a1,'3','<i>ωt</i><sub>1</sub> = ',' rad'); chk('ex6 angle 2',a2,'3','<i>ωt</i><sub>2</sub> = ',' rad'); chk('ex6 time',(a2-a1)/(2*pi/2.4),'2','("1.823 − 0.896","2π ÷ 2.4")} = ',' s')
w=2*pi*.5; r=rt(.15**2-.09**2); chk('ex7 root',r,'2','0.090<sup>2</sup>) = ',' m'); chk('ex7 v',-w*r,'2','−3.14 × 0.12 = ',' m s'); chk('ex7 x',rt(.75)*.15,'2','× 0.15 = ±',' m'); chk('ex7 % at half A',100*rt(.75),'0','speed is still ','% of the maximum')
w=2*pi/1.6; X=lambda t:4*cos(w*t); v=-4*w*sin(w*.3); chk('ex9 tangent at 0.10',X(.3)+v*(.1-.3),'1',"'(0.10, ",")'"); chk('ex9 tangent at 0.70',X(.3)+v*(.7-.3),'1',"'(0.70, ",")'")
chk('ex9 gradient',(-4.3-4.4)/.6,'1','<i>v</i> = ',' cm s'); chk('ex9 x at P',X(.3),'1','<i>A</i> = 4.0 cm, <i>x</i> = ',' cm'); chk('ex9 check',w*rt(16-1.5**2),'1','1.5<sup>2</sup>) = ',' cm s'); true('ex9 within 1%',abs(w*rt(16-2.25)/14.5-1)<.01)
z=(2*pi/2.2e-3)**2*3e-4; chk('ex10 a',z,'0','&emsp;= ',' = 2.4 × 10<sup>3</sup>'); true('ex10 rounds to 2.4, twice-rounded 2.5',f'{z:.1e}'=='2.4e+03' and math.floor(245.0/10+.5)==25 and f'{z:.2e}'=='2.45e+03'); true('ex10 figure','.3*s62(t/2.2)' in S62)
w=4*pi; chk('ex11 omega',w,'1','2π × 2.0 = ',' rad'); chk('ex11 a',w*w*.03,'2','&emsp;= ',' m s<sup>−2</sup>'); chk('ex11 label',-w*w*.03,'2',"'(0.030, ",")'")
print('Text'); true('T/6 is A/2, T/3 is -A/2',abs(cos(pi/3)-.5)<1e-9 and abs(cos(2*pi/3)+.5)<1e-9 and abs(1/4-1/6-1/12)<1e-12)
print('Multiple choice')
f,A=2,.5; mc(('Q1 (factor)','The frequency of an object moving with simple harmonic motion is doubled. At'),{'A':1/f,'B':f*A,'C':f*f*A,'D':f*f},2,{'A':.5,'B':1,'D':4})
true('Q2 only row B is (pi/2, pi)',[r for r in re.findall(r'<b>([A-D])</b></td><td>π/2 rad</td><td>π rad',S62)]==['B']*S62.count('def x6B'))
T=[i/3600 for i in range(3601)]; pk=lambda h:max(T[:-1],key=h); true('Q2 v leads x by 1/4 cycle, a by 1/2',abs((pk(lambda t:cos(2*pi*t))-pk(lambda t:-sin(2*pi*t)))%1-.25)<1e-3 and abs(pk(lambda t:-cos(2*pi*t))-.5)<1e-3)
mc(('Q3','What is its speed when its displacement is 0.80'),{'A':.20,'B':.36,'C':.60,'D':.80},rt(1-.64),{'A':1-.8,'B':1-.64,'D':.8})
mc(('Q4','What is the shortest time in which it can move from <i>x</i> = +½'),{'A':1/12,'B':1/6,'C':1/4,'D':1/3},(math.acos(-.5)-math.acos(.5))/(2*pi),{'A':(math.acos(0)-math.acos(.5))/(2*pi),'C':1/4,'D':math.acos(-.5)/(2*pi)})
print('Exercise 6B')
w=2*pi*.45; x=6*cos(w*.9); chk('Q5a omega',w,'2','2π × 0.45 = ','&nbsp;rad'); chk('Q5a',x,'1','(2.83 × 0.90) {M} = ','&nbsp;cm'); chk('Q5a 3 sf',x,'2','(','&nbsp;cm) {M}. The minus'); chk('Q5b T',1/.45,'2','1 ÷ 0.45 = ','&nbsp;s'); chk('Q5b T/2',.5/.45,'2','<i>T</i>/2 = ','&nbsp;s'); chk('Q5b T/4',.25/.45,'2','<i>T</i>/4 = ','&nbsp;s')
true('Q5b moving away',x*(-sin(w*.9))>0); chk('Q5c angle',math.acos(-.5),'2','so <i>ωt</i> = ','&nbsp;rad {M}; <i>t</i>'); chk('Q5c',math.acos(-.5)/w,'2','2.09 ÷ 2.83 = ','&nbsp;s'); chk('Q5d degrees',6*cos(math.radians(w*.9)),'2','Another student obtains ','&nbsp;cm')
A,T=[float(v) for v in re.search(r'lambda t:-([\d.]+)\*s62\(t/(\d+)\),0,100',S62).groups()]; A*=1e-6; T*=1e-6; w=2*pi/T
chk('Q6a',1/T,'1e','{x10(-6)}) = ','&nbsp;Hz'); chk('Q6b',w*A,'2','× 6.8{x10(-6)} = ',SI); chk('Q6c',w*w*A,'1e','{M} = ',SA); chk('Q6c 3 sf',w*w*A,'2e','(','; accept'); chk('Q6c from 6.7',w*w*6.7e-6,'2e','; accept ',' to'); chk('Q6c from 6.9',w*w*6.9e-6,'2e',' to ',' from an amplitude'); true('Q6c rounded omega',1-(1.3e5/w)**2>.01 and 'makes the answer more than 1% too small' in S62); chk('Q6d',T/4*1e6,'0','<b>d</b> ','&nbsp;μs {M}')
true('Q6d a is greatest at 12 us',max(range(0,101),key=lambda t:round(w*w*A*sin(w*t*1e-6),6))==12)
A,h=[float(v) for v in re.search(r'def f62_mot.*?f=lambda t:([\d.]+)\*s62\(t/([\d.]+)\)',S62,re.S).groups()]; w=2*pi/h; x=A*sin(w*.24); v=A*w*cos(w*.24)
chk('Q7a',h/2,'1','<b>a</b> ','&nbsp;s {M}. The velocity'); chk('Q7b tangent at 0',x-v*.24,'1','(7.4 − ',')'); chk('Q7b tangent at 0.48',x+v*.24,'1','(',' − 0.8)'); chk('Q7b',(7.4-.8)/.48,'0','(0.48 − 0) {M} = ','&nbsp;cm'); true('Q7b range holds the true value',12.5<v<15)
chk('Q7c x',x,'1','<i>x</i> = ','&nbsp;cm (accept 4.0'); chk('Q7c',w*rt(36-4.1**2),'1','4.1<sup>2</sup>) = ','&nbsp;cm'); lo,hi=[float(v) for v in re.search(r'\(accept ([\d.]+) to ([\d.]+)\) \{M\}<br><b>d</b> A tangent',S62).groups()]; true(f'Q7c range {lo} to {hi} is what x = 4.2 and x = 4.0 give',0<w*rt(36-4.2**2)-lo<.1 and 0<hi-w*rt(20)<.1); chk('Q7d %',(13.8-13)/13.8*100,'0','differ by ','%)')
w=2*pi*900/60; chk('Q8a omega',w,'1','2π × 15 = ','&nbsp;rad'); chk('Q8b',w*.016,'1','94.2 × 0.016 = ',SI); v=w*rt(.016**2-.01**2); chk('Q8c',v,'1','0.010<sup>2</sup>) {M} = ',SI); chk('Q8c 3 sf',v,'2','(',') {M}<br><b>d'); chk('Q8d a',w*w*.016,'0','× 0.016 = ',SA); chk('Q8d F',.018*w*w*.016,'1','0.018 × 142 = ','&nbsp;N')
W=(.42**2-.28**2)/(.05**2-.03**2); A=rt(.42**2/W+.03**2); chk('Q9 omega^2',W,'2','<i>ω</i><sup>2</sup> = ',' and'); chk('Q9 omega',rt(W),'2','61.25 and <i>ω</i> = ','&nbsp;rad'); chk('Q9 T',2*pi/rt(W),'2','2π ÷ 7.83 = ','&nbsp;s'); chk('Q9 A^2',A*A,'2e','0.030<sup>2</sup> = ','&nbsp;m'); chk('Q9 A',A,'3','so <i>A</i> = ','&nbsp;m (61'); true('Q9 check second speed',abs(rt(W)*rt(A*A-.0025)-.28)<1e-9)
w=.36/.24; A=.24/w; chk('Q10a omega',w,'1','0.36 ÷ 0.24 = ','&nbsp;rad'); chk('Q10a A',A,'3','0.24 ÷ 1.5 = ','&nbsp;m'); chk('Q10b end',-w*w*A,'2','ends at (0.16, ',')'); chk('Q10c end',-w*w*.08,'2','ends at (0.080, ',')'); chk('Q10d end',-(w/2)**2*A,'3','to (0.16, ',')')
true('Q10 figure lines','(-.16,.36,.16,-.36' in S62 and '(-.16,.09,.16,-.09' in S62)
xs,P,Q=[[float(v.replace('−','-')) for v in re.findall(r"'(−?[\d.]+)'",s)] for s in (re.search(r"Two trolleys, P and Q.*?tb\(\['<i>x</i> / mm',(.*?)\]",S62)[1],re.search(r"<i>a</i> for P[^']*',(.*?)\]",S62)[1],re.search(r"<i>a</i> for Q[^']*',(.*?)\]",S62)[1])]
p=[a/x*1e3 for a,x in zip(P,xs)]; q=[a/x*1e3 for a,x in zip(Q,xs)]; j=lambda L:', '.join(num(v,'1') for v in L[:3])+' and '+num(L[3],'1')
for n,l in (('P',p),('Q',q)): true(f'Q11a {n}: {j(l)}',f'{n}: {j(l)}&nbsp;s' in S62)
true('Q11a P spread about 2%, Q more than doubles',1.5<(max(p)-min(p))/abs(sum(p)/4)*100<2.5 and q[3]/q[0]>2); W=-sum(p)/4; chk('Q11b omega^2',W,'1','four values = ','&nbsp;s'); chk('Q11b T',2*pi/rt(W),'1','√39.4 = ','&nbsp;s')
def period(A,law):
    x,v,t,dt=A,0,0,1e-5
    while x>0: v+=law(x)*dt; x+=v*dt; t+=dt
    return 4*t
def lawQ(x):
    X=[0]+[i/1e3 for i in xs]; Y=[0]+Q; i=min(3,int(x/.02)); return Y[i]+(Y[i+1]-Y[i])*(x-X[i])/.02
true(f'Q11d Q period falls: {period(.03,lawQ):.2f} s at 30 mm, {period(.08,lawQ):.2f} s at 80 mm',period(.08,lawQ)<period(.03,lawQ))
w=2*pi/.8; chk('Q12a v',w*.03,'2','× 0.030 = ',SI); chk('Q12a a',w*w*.03,'1','× 0.030</span> = ',SA); chk('Q12a a 3 sf',w*w*.03,'2','(',') {M}<br><b>b</b> Velocity'); true('Q12 v up first, a starts positive',w*.03*sin(w*.01)>0 and w*w*.03*cos(0)>0); chk('Q12c lead',.8/4,'2','each maximum ','&nbsp;s earlier')
F,L,m=60,.5,2.5e-3; y=1e-4; true('Q13a small-y force',abs(2*F*y/rt(y*y+L*L/4)/(4*F*y/L)-1)<1e-5); W=4*F/(m*L); chk('Q13c omega^2',W,'2e','× 0.50")} = ',' {M}'); chk('Q13c omega',rt(W),'0','<i>ω</i> = ','&nbsp;rad&nbsp;s<sup>−1</sup> {M}; <i>T</i>'); chk('Q13c T',2*pi/rt(W),'3','2π ÷ 438 = ','&nbsp;s'); chk('Q13c T 3 sf',2*pi/rt(W),'4','(','&nbsp;s) {M}'); true('Q13 weight negligible',m*9.81<F/1000)
A=(8-2)/2; w=2*pi/12.4; t=math.acos(-1/A)/w; chk('Q14a A',A,'1','÷ 2 = ','&nbsp;m {M}; <i>ω'); chk('Q14a omega',w,'3','2π ÷ 12.4 = ','&nbsp;rad'); chk('Q14b angle',math.acos(-1/3),'2','so <i>ωt</i> = ','&nbsp;rad and'); chk('Q14b t',t,'2','1.91 ÷ 0.507 = ','&nbsp;h'); chk('Q14b total',2*t,'1','2 × 3.77 = ','&nbsp;hours')
n=100000; chk('Q14b by counting',12.4*sum(5+3*cos(2*pi*i/n)>=4 for i in range(n))/n,'1','2 × 3.77 = ','&nbsp;hours'); chk('Q14c',w*A,'1','0.507 × 3.0 = ','&nbsp;m&nbsp;h')
A=4e-3; W=9.81/A; f=rt(W)/(2*pi); chk('Challenge b omega^2',round(W,-1),'0','(4.0{x10(-3)}) = ',','); chk('Challenge b omega',rt(W),'1','so <i>ω</i> = ','&nbsp;rad&nbsp;s<sup>−1</sup> and <i>f'); chk('Challenge b f',f,'1','÷ 2π = ','&nbsp;Hz'); w=1.1*rt(W); chk('Challenge c omega',w,'1','1.10 × 49.5 = ','&nbsp;rad'); x=9.81/w**2; chk('Challenge c x',x*1e3,'1','54.5<sup>2</sup> = ','&nbsp;mm'); chk('Challenge c x 3 sf',x*1e3,'2','(','{x10(-3)})<sup>2</sup>) ='); chk('Challenge c v',w*rt(A*A-x*x),'2','<sup>2</sup>) = ','&nbsp;m&nbsp;s<sup>−1</sup>, upwards')
print('differences in this section:', bad); total += bad


# ===================== 6.3 Mass-spring systems and the simple pendulum
print('\n===== 6.3 Mass-spring systems and the simple pendulum')
import math, re
bad=0
D63=src('defs_63.py'); S63=D63+src('body_63.py')+src('ans_63.py')
def num(v,f):
    if f.endswith('e'):
        m,e=f'{v:.{f[:-1]}e}'.split('e'); return m.replace('-','−')+'{x10('+str(int(e))+')}'
    return f'{v+math.copysign(1e-9,v):.{f}f}'.replace('-','−')
def chk(name,calc,f,before,after):
    global bad
    t=before+num(calc,f)+after; ok=t in S63; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, looked for "{re.sub("<[^>]+>","",t).replace("&nbsp;"," ")}"')
def true(name,c):
    global bad; bad+=not c; print(f'{"ok  " if c else "DIFF"} {name}')
def mc(name,start,opts,right,wrong):
    global bad
    near=lambda a,b:abs(a-b)<=.03*abs(b)
    hit=[k for k,v in opts.items() if near(v,right)]
    ok=len(hit)==1 and all(near(opts[k],v) for k,v in wrong.items()) and set(wrong)|set(hit)==set(opts)
    printed=re.search(r"f'<b>([A-D])</b> \{M\}",D63[D63.index(start):])[1]
    ok=ok and hit[0]==printed; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: correct {hit}, key printed {printed}, mistakes reproduced {sorted(wrong)}')
def fit(x,y):
    a,b=sum(x)/len(x),sum(y)/len(y); m=sum((p-a)*(q-b) for p,q in zip(x,y))/sum((p-a)**2 for p in x); return m,b-m*a
def lists(name): return [float(v) for v in re.search(rf'\b{name}=\[([^\]]*)\]',D63)[1].split(',')]
def swing(l,A,dt=1e-4):
    # exact pendulum equation, integrated from release to the lowest point
    th,w,t=A,0,0
    while th>0: w-=9.81/l*math.sin(th)*dt; th+=w*dt; t+=dt
    return 4*t
pi=math.pi; rt=math.sqrt; g=9.81; P=4*pi**2
N='&nbsp;'; KG=N+'kg'; MS='&nbsp;m&nbsp;s<sup>−1</sup>'; NM='&nbsp;N&nbsp;m<sup>−1</sup>'
print('Teaching pages')
for d,pc in ((5,'0.1%'),(10,'0.5%'),(20,'2%'),(30,'5%')):
    r=math.radians(d); s=math.sin(r); true(f'small angles {d}°',f"['{d}°','{r:.4f}','{s:.4f}','{pc}']" in S63 and abs((r-s)/s*100-float(pc[:-1]))<.5*10**-(1 if '.' in pc else 0))
T0=2*pi*rt(1/g); a,b=swing(1,math.radians(10))/T0-1,swing(1,math.radians(30))/T0-1
true(f'real pendulum longer by {a*100:.2f}% at 10° and {b*100:.2f}% at 30°',a<.0021 and .016<b<.02)
true('pendulum 1 m long: period about 2 s',abs(T0-2)<.05)
T=2*pi*rt(.45/32); w=2*pi/T; chk('ex1 T',T,'3','("0.45","32")}) = ',' s'); chk('ex1 f',1/T,'1','<i>T</i>")} = ',' Hz'); chk('ex1 omega',w,'2','("32","0.45")}) = ',' rad'); chk('ex1 v',w*.04,'2','&emsp;= ',' m s<sup>−1</sup>')
k=.6*g/.090; chk('ex2 k',k,'1','&emsp;= ',' N m<sup>−1</sup>'); chk('ex2 T',2*pi*rt(.6/k),'2','("0.60","65.4")}) = ',' s'); chk('ex2 T from rounded k',2*pi*rt(.6/65.4),'2','("0.60","65.4")}) = ',' s')
r=1.1**2/.8**2; m=.5/(r-1); chk('ex3 ratio',r,'3','0.80<sup>2</sup>")} = ',"'"); chk('ex3 M',m,'2','("0.50","0.891")} = ',' kg'); chk('ex3 k',P*m/.64,'0','&emsp;= ',' N m'); true('ex3 second pair',round(P*(m+.5)/1.21)==35)
l=g*1.5**2/P; chk('ex4 l',l,'3','&emsp;= ',' m'); chk('ex4 g',P*l/2.44**2,'2','&emsp;= ',' N kg')
n=next(n for n in range(1,99) if abs(n*1.6/1.5-round(n*1.6/1.5))<1e-9); chk('ex5 N',n,'0','("1.50","0.10")} = ',"'"); chk('ex5 time',n*1.6,'0','15 × 1.60 = ',' s'); rows=lambda c,x:f"['<i>g</i> doubled','{c}','{x}']" in S63; true(f'table: g doubled divides the pendulum period by {T0/(2*pi*rt(1/(2*g))):.3f} = √2',rows('no change','÷ √2') and abs(T0/(2*pi*rt(1/(2*g)))-rt(2))<1e-9 and '<b>multiplied</b> by √2' in S63); true('ex5 antiphase at 12 s',abs((12/1.5-12/1.6)-.5)<1e-9)
W=2*g/.42; chk('ex6 omega^2',W,'1','"0.42")} = ',', so'); chk('ex6 omega',rt(W),'2','so <i>ω</i> = ',' rad s'); chk('ex6 T',2*pi/rt(W),'2','("2π","6.83")} = ',' s'); chk('ex6 a',W*.015,'2','46.7 × 0.015 = ',' m s')
L,t=lists('D63l'),lists('D63t'); y=[(v/10)**2 for v in t]; G,c=fit(L,y)
true(f'ex7 drawn line is the best fit ({G:.4f}, {c:.4f})',f'({G:.4f},{c:.4f},0,1.4,'.replace(',0.',',.') in D63)
true('ex7 triangle corners on the line to half a small square',abs(G*.1+c-.40)<.05 and abs(G*1.35+c-5.45)<.05)
q=(5.45-.40)/1.25; chk('ex7 T',t[4]/10,'3','20.12 ÷ 10 = ',' s'); chk('ex7 T^2',y[4],'2','2.012<sup>2</sup> = ',' s'); chk('ex7 gradient',q,'2','&emsp;= ',' s<sup>2</sup>'); chk('ex7 g',P/q,'2','"4.04")} = ',' m s'); u=(4.14-q)/q; chk('ex7 %',u*100,'1','× 100 = ','%'); chk('ex7 abs',u*P/q,'2','2.5% of 9.77 = ','<br>'); chk('ex7 abs from rounded values',.025*9.77,'2','2.5% of 9.77 = ','<br>'); chk('ex7 low',9.77-.24,'2','range is ',' to 10.01'); true('ex7 agrees',9.53<g<10.01)
z=[27.80,27.66,27.84,27.70]; true('ex8 data',all(f'{v:.2f}&nbsp;s' in S63 for v in z)); me=sum(z)/4; h=(max(z)-min(z))/2/me; G8=P*.85/(me/15)**2; tot=.002/.85+2*h; true('ex8 number of oscillations','A student times 15 oscillations of a pendulum' in S63)
chk('ex8 mean',me,'2','Mean = ',' s, so'); chk('ex8 T',me/15,'3','<i>T</i> = ',' s'); chk('ex8 g',G8,'2','1.850<sup>2</sup>")} = ',' m s'); chk('ex8 %T',h*100,'2','"27.75")} × 100 = ','%'); chk('ex8 largest',max(z),'2','½(',' − '); chk('ex8 smallest',min(z),'2',' − ',')","27.75")'); chk('ex8 %l',.2/.85,'2','"0.850")} × 100 = ','%'); chk('ex8 total',tot*100,'2','(2 × 0.32) = ','%'); chk('ex8 abs',tot*G8,'2','of 9.80 = ','<br>'); chk('ex8 abs from rounded values',.0088*9.80,'2','0.88% of 9.80 = ','<br>'); chk('ex8 final',G8,'2','<i>g</i> = ',' ± 0.09'); true('ex8 timing matters more than the length',2*h>.002/.85)
pts=[tuple(map(float,v)) for v in re.findall(r'\((\.\d),(\.\d\d)\)',D63[D63.index('def f63_tm'):D63.index('def f63_sys')])]; G9,c9=fit(*zip(*pts))
true(f'ex9 seven points fit the drawn line ({G9:.3f}, {c9:.3f})',len(pts)==7 and abs(G9-1.0966)<.01 and abs(c9-.0658)<.005 and '(1.0966,.0658,' in D63)
true('ex9 triangle corners on the line',abs(1.0966*.05+.0658-.12)<.01 and abs(1.0966*.8+.0658-.94)<.01)
q=(.94-.12)/.75; i=.94-q*.8; chk('ex9 gradient',q,'3','"0.80 − 0.05")} = ',' s'); chk('ex9 k',P/q,'0','"1.093")} = ',' N m'); i=.94-round(q,3)*.8; chk('ex9 intercept',i,'3','× 0.80) = ',' s'); chk('ex9 m0',round(i,3)/round(q,3),'3','("0.066","1.093")} = ',' kg')
print('Exercise 6C')
f=lambda k,m:rt(k/m)
mc('Q1','A mass <i>m</i> on a light spring',dict(A=.41,B=.67,C=.82,D=1.2),f(2,3),dict(A=f(.5,3),B=2/3,D=1/f(2,3)))
rows=dict(A=(.67,1),B=(1.5,1.5),C=(2.25,1),D=(1.5,1)); hit=[k for k,v in rows.items() if v==(rt(2.25),1)]
true(f'Q2 correct {hit}; A is 1/√2.25, C is 2.25',hit==['D'] and "f'<b>D</b> {M} For a pendulum" in D63 and round(1/rt(2.25),2)==.67)
L0=.5/(1-1/1.5**2); mc('Q3','When the length of a simple',dict(A=.40,B=.90,C=1.1,D=1.5),L0,dict(A=L0-.5,C=.5*2.25,D=.5/(1-1/1.5)))
kq=3/2; mc('Q4','hangs at rest from a light spring P',dict(A=rt(2),B=rt(3),C=2,D=rt(6)),rt(3/kq),dict(B=rt(3),C=3/kq,D=rt(3/.5)))
mc('Q5','Two pendulums, X and Y',dict(A=1.7,B=7.5,C=15,D=60),1/(40/60-36/60),dict(A=60/36,B=.5/(4/60),D=60))
k=P*20/.95**2; tm=k*2.03**2/P; chk('Q6a',k,'0','{M} = ',NM); chk('Q6b total',tm,'1','{M} = ',KG); chk('Q6b mass',tm-20,'1','91.3 − 20.0 = ',KG)
T=2*pi*rt(67/g); chk('Q7a',T,'1','("67.0","9.81")}) {M} = ','&nbsp;s'); chk('Q7c angle',3/67,'3','("3.0","67.0")} = ','&nbsp;rad'); chk('Q7c degrees',math.degrees(3/67),'1','{M} = ','°'); true('Q7c sine',f'{math.sin(3/67):.4f}'=='0.0448'==f'{3/67:.4f}'); chk('Q7d omega',2*pi/T,'3','2π ÷ 16.4 = ','&nbsp;rad'); chk('Q7d v',2*pi/T*3,'1','0.383 × 3.0 = ',MS); chk('Q7d v 3 sf',2*pi/T*3,'2','(',') {M}<br><b>e'); chk('Q7e',g*16/P,'2','{M} = ','&nbsp;m {M}. This'); true('Q7e does not fit',g*16/P>3.8)
chk('Q9c',2*pi*rt(.048/g),'2','(0.048 ÷ 9.81) = ','&nbsp;s'); true('Q9e goes slack',60>48)
T=28.6/12; d=5*g*T*T/(28*pi**2); true('Q10 data','The time for 12 complete oscillations is 28.6&nbsp;s' in D63 and 'measured time is ±0.2&nbsp;s' in D63); chk('Q10a T',T,'3','28.6 ÷ 12 = ','&nbsp;s'); chk('Q10a R−r',d,'2','28π<sup>2</sup>")} = ','&nbsp;m'); chk('Q10a R',d+.0095,'2','1.01 + 0.0095 = ','&nbsp;m'); true('Q10a back-check',abs(2*pi*rt(7*(1.02-.0095)/5/g)-T)<.005); chk('Q10b',T/2,'2','2.383 ÷ 2 = ','&nbsp;s'); chk('Q10c',20/28.6,'2','"28.6")} × 100 = ','%'); chk('Q10c repeated for part b',.2/24/(T/2)*100,'2','uncertainty of ','% {M}.<br><b>d'); chk('Q10d omega',2*pi/T,'2','2π ÷ 2.383 = ','&nbsp;rad'); chk('Q10d a',(2*pi/T)**2*.025,'2','2.64<sup>2</sup> × 0.025 = ','&nbsp;m')
F=rt(480/1.67e-27)/2/pi; chk('Q11a',F,'1e','{M} = ','&nbsp;Hz {M}'); chk('Q11b',3e8/F,'1e','"8.53 × 10<sup>13</sup>")} = ','&nbsp;m'); chk('Q11b from 9e13',3e8/9e13,'1e','(accept ','&nbsp;m from'); chk('Q11c',F/rt(2),'1e','÷ √2 = ','&nbsp;Hz'); chk('Q11c from 9e13',9e13/rt(2),'1e','(accept ','&nbsp;Hz from'); true('Q11b infrared',7e-7<3e8/F<1e-3)
R=[float(v) for v in re.search(r"\['time for 20 oscillations / s',([^\]]*)\]",D63)[1].replace("'",'').split(',')]; z=[v for v in R if v!=16.52]; me=sum(z)/4; h=(max(z)-min(z))/2; k=P*.4/(me/20)**2; u=1+200*h/me
chk('Q12b mean',me,'2','other four = ','&nbsp;s'); chk('Q12b T',me/20,'3','15.70 ÷ 20 = ','&nbsp;s'); chk('Q12c half range',h,'3','÷ 2 = ','&nbsp;s'); chk('Q12c %',h/me*100,'2','15.70 × 100 = ','%'); chk('Q12d k',k,'1','{M} = ',NM); chk('Q12d %',u,'1','(2 × 0.41) = ','%'); chk('Q12d abs',u*k/100,'1','1.8% of 25.6 is ',', so')
true('Q12a pin is midway between the dashed lines',(70+55+140+55)/2==160 and 'M354 160 H232' in D63)
true('Q13 (plan) gives k from T against √m',abs(P/(rt(P/25))**2-25)<1e-9)
L,t=lists('Q63l'),lists('Q63t'); T=[v/20 for v in t]; y=[round(v*v,2) for v in T]; G,c=fit(L,y)
true('Q14 printed table rows',"'1.007','1.265','','1.676','','2.003'" in D63 and [f'{T[i]:.3f}' for i in (0,1,3,5)]==['1.007','1.265','1.676','2.003'] and "'1.01','1.60','','2.81','','4.01'" in D63 and [f'{y[i]:.2f}' for i in (0,1,3,5)]==['1.01','1.60','2.81','4.01'])
for i,s in ((2,'0.550'),(4,'0.850')): chk(f'Q14a T {s}',T[i],'3',f'<i>l</i> = {s}&nbsp;m: <i>T</i> = ','&nbsp;s'); chk(f'Q14a T^2 {s}',T[i]**2,'2','&nbsp;2</sup> = ','&nbsp;s<sup>2</sup> {M}')
true(f'Q14b drawn line is close to the best fit ({G:.3f}, {c:.4f})',abs(G-4.019)<.03 and abs(4.019*.6+.0045-(G*.6+c))<.02 and '(4.019,.0045,0,1.15,' in D63)
true('Q14c triangle points on the line',abs(4.019*.1+.0045-.40)<.05 and abs(4.019*1.1+.0045-4.42)<.05); q=4.42-.40; chk('Q14c',q,'2','{M} = ','&nbsp;s<sup>2</sup>&nbsp;m'); chk('Q14d',P/q,'1','39.48 ÷ 4.02 = ','&nbsp;m'); chk('Q14d high',P/3.9,'1','(accept 9.5 to ',') {M}<br><b>e'); chk('Q14d low',P/4.15,'1','(accept ',' to 10.1) {M}<br><b>e'); true('Q14c best fit inside accepted range',3.9<G<4.15)
chk('Q14e %t',15/20.14,'2','20.14 × 100 = ','%'); chk('Q14e %T^2',30/20.14,'1','so double it: ','%'); chk('Q14f',.025*P/q,'1','2.5% of 9.8 is ',', so'); true('Q14f agrees',9.5<g<9.9)
m,c=-P/g,P*6.5/g; true('Q15 drawn line is H = 6.50 m, g = 9.81',f'({m:.4f},{c:.3f},0,1.0,' in D63); ds=[float(v) for v in re.search(r'zip\(D63h,\(([^)]*)\)',D63)[1].split(',')]; hs=lists('D63h'); G,c2=fit(hs,[m*a+c+b for a,b in zip(hs,ds)]); true(f'Q15 best fit of the points {G:.2f}, {c2:.2f}',abs(G-m)<.06 and abs(c2-c)<.04)
true('Q15b triangle points on the line',abs(m*.1+c-25.75)<.05 and abs(m*.9+c-22.55)<.05); q=(22.55-25.75)/.8; chk('Q15b gradient',q,'1','{M} = ','&nbsp;s<sup>2</sup>'); chk('Q15b g',-P/q,'1','÷ 4.0 {M} = ','&nbsp;m'); chk('Q15c',-26.15/q,'1','26.15 ÷ 4.0 = ','&nbsp;m'); chk('Q15c low',26.15/4.15,'1','(accept ',' to 6.7&nbsp;m)'); chk('Q15c high',26.15/3.9,'1','to ','&nbsp;m) {M}')
G2,c3=fit([a-.12 for a in hs],[m*a+c for a in hs]); true(f'Q15d gradient unchanged, H becomes {-c3/G2:.2f} m',abs(G2-m)<1e-9 and abs(-c3/G2-6.38)<1e-9)
Bs,Ts=(20,40,60),(1.79,1.26,1.04); K=[t*t*b for t,b in zip(Ts,Bs)]; J=[t*rt(b) for t,b in zip(Ts,Bs)]
true('Q16a T²B','= %.1f, %.1f and %.1f (or'%tuple(K) in D63); true('Q16a T√B','= %.2f, %.2f and %.2f)'%tuple(J) in D63); true('Q16a spreads about 2% and 1%',round((max(K)-min(K))/K[0]*100)==2 and round((max(J)-min(J))/J[0]*100)==1)
B=sum(K)/3/1.84**2; chk('Q16b mean',sum(K)/3,'1','fr("','","1.84'); chk('Q16b T',36.8/20,'2','36.8 ÷ 20 = ','&nbsp;s'); chk('Q16b B',B,'1','{M} = ','&nbsp;μT'); true('Q16b accepted range',18.7<=min(K)/1.84**2+.06 and max(K)/1.84**2<=19.2)
a=pi*rt(1/g); l2=((1.7-a)/pi)**2*g; chk('Challenge b left',a,'3','(1.00 ÷ 9.81) = ','&nbsp;s'); chk('Challenge b right',1.7-a,'3','1.70 − 1.003 = ','&nbsp;s'); chk('Challenge b length',l2,'3','(0.697 ÷ π)<sup>2</sup> = ','&nbsp;m'); chk('Challenge b d',1-l2,'2','<i>d</i> = ','&nbsp;m'); chk('Challenge c',rt(l2),'2','("0.483","1.00")}) = ','.')
print('differences in this section:', bad); total += bad


# ===================== 6.4 Energy and damping in oscillations
print('\n===== 6.4 Energy and damping in oscillations')
import math, re
bad=0
S=src('defs_64.py')+src('body_64.py')+src('ans_64.py'); D=src('defs_64.py')
def num(v,f):
    if f.endswith('e'):
        m,e=f'{v:.{f[:-1]}e}'.split('e'); return m.replace('-','−')+'{x10('+str(int(e))+')}'
    if f.endswith('w'):
        m,e=f'{v:.{f[:-1]}e}'.split('e'); return m+' × 10<sup>'+str(int(e)).replace('-','−')+'</sup>'
    return f'{v+math.copysign(1e-9,v):.{f}f}'.replace('-','−')
def chk(name,calc,f,before,after):
    global bad
    t=before+num(calc,f)+after; ok=t in S; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, looked for "{re.sub("<[^>]+>","",t).replace("&nbsp;"," ")}"')
def true(name,c):
    global bad; bad+=not c; print(f'{"ok  " if c else "DIFF"} {name}')
def key(stem):
    return re.search(r"f'<b>([A-D])</b> \{M\}",S[S.index(stem):])[1]
def mc(name,stem,opts,right,wrong):
    global bad
    hit=[k for k,v in opts.items() if abs(v-right)<=.02*abs(right)]
    ok=len(hit)==1 and all(abs(opts[k]-v)<=.05*abs(v) for k,v in wrong.items()) and set(wrong)|set(hit)==set(opts) and hit[0]==key(stem)
    bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name}: correct {hit}, key printed {key(stem)}, mistakes reproduced {sorted(wrong)}')
pi=math.pi; rt=math.sqrt; g=9.81
SV='&nbsp;m&nbsp;s<sup>−1</sup>'
print('Text and worked examples')
true('x = A/2 leaves 3/4 kinetic',1-.5**2==.75); chk('0.80 cubed',.8**3,'2','0.80<sup>3</sup> = ',' of'); chk('0.80 squared',.8**2,'2','0.80<sup>2</sup> = ',' of the value')
v=2*pi*80*2e-3; E=.5*.015*v*v; chk('ex loudspeaker v',v,'3','&emsp;= ',' m s<sup>−1</sup>'); chk('ex loudspeaker E',E,'1w','&emsp;= ',' J'); Ep=E*(1.5/2)**2; chk('ex loudspeaker Ep',Ep,'1w','&emsp;= ',' J'); chk('ex loudspeaker %',Ep/E*100,'0','1 mark: ','% of the total'); chk('ex loudspeaker Ek',E-Ep,'1w','4.26 × 10<sup>−3</sup><br>&emsp;= ',' J')
chk('ex equal energies',40/rt(2),'0','("40","√2")} = ',' mm')
m1=re.search(r'lambda x:([\d.]+)\*\(x/([\d.]+)\)\*\*2,-\.08',D); Em,A=map(float,m1.groups()); k=2*Em/A**2; w=2*pi*1.5; m=k/w**2; U=.5*k*.05**2; vv=rt(2*(Em-U)/m)
chk('ex graph k',k,'0','0.080<sup>2</sup>")} = ',' N m'); chk('ex graph omega',w,'2','2π × 1.5 = ',' rad'); chk('ex graph m',m,'2','9.425<sup>2</sup>")} = ',' kg'); chk('ex graph m 3 sf',m,'3','Keep ',' for part'); chk('ex graph Ep',U,'4','&emsp;= ',' J'); chk('ex graph Ek',Em-U,'3','0.0938 = ',' J'); chk('ex graph v',vv,'2','"0.844")}) = ',' m s'); true('ex graph check',abs(vv-w*rt(A*A-.0025))<1e-9)
chk('ex lamp A5',50*.94**5,'0','0.94<sup>5</sup> = ',' mm'); chk('ex lamp square',.94**2,'3','0.94<sup>2</sup> = ',''); chk('ex lamp loss',(1-.94**2)*100,'0','= 0.116, so ','%'); chk('ex lamp power 10',.94**10,'3','0.94<sup>10</sup> = ',''); chk('ex lamp lost',(1-.94**10)*100,'0','&emsp;','% has been lost')
a=lambda T:39.81*math.exp(-1.1094*math.exp(-.03*(T-20))); true('ex oil curve is the one in the figure','a64=lambda T:39.81*math.exp(-1.1094*math.exp(-.03*(T-20)))' in D)
chk('ex oil 30',a(30),'1','',' mm at 30'); chk('ex oil 60',a(60),'1','',' mm at 60'); chk('ex oil %',(a(60)-a(30))/a(30)*100,'0','× 100 = ','%\''); chk('ex oil range low',(28-17.5)/17.5*100,'0','Values from ','%'); chk('ex oil range high',(29.5-17.5)/17.5*100,'0','% to ','% fit')
print('Exercise 6D')
Y=lambda x:4*(1-x*x); true('Q1 Y(A/2) = 3, speed would be 3.5',Y(.5)==3 and round(4*rt(.75),1)==3.5 and 'lambda x:4*(1-x*x)' in D and key('how a quantity <i>Y</i> varies')=='D')
o=[x.replace(',True','') for x in re.findall(r'f64_opt\(lambda p:(.*?)\)(?=,f64_opt|\]\))',D[D.index('maximum <b>negative</b>'):][:900])]; n=[i/40 for i in range(41)]
F=[eval('lambda p:'+x,{'c64':lambda p:math.cos(2*pi*p),'s64':lambda p:math.sin(2*pi*p)}) for x in o]; x2=lambda p:math.cos(2*pi*p)**2
true('Q2 one graph is x squared, and it is the key',['ABCD'[i] for i,f in enumerate(F) if all(abs(f(p)-x2(p))<1e-9 for p in n)]==[key('maximum <b>negative</b>')])
f,A,E=3.,.2,5.; q=lambda c:E/c; mc('Q3','Its total energy is <i>E</i>. What is the mass',{'A':2*E/(f*A)**2,'B':E/(2*pi**2*f*f*A*A),'C':E/(4*pi**2*f*f*A*A),'D':E/(pi*f*A)},2*E/(2*pi*f*A)**2,{'A':2*E/(f*A)**2,'C':E/(2*pi*f*A)**2,'D':2*E/(2*pi*f*A)})
X=[i/1000 for i in range(1001)]; dx=lambda p:-math.sin(2*pi*p)
xx=lambda p:math.cos(2*pi*p); vel=lambda p:-math.sin(2*pi*p); acc=lambda p:-math.cos(2*pi*p); up=lambda h,p:h(p+1e-5)>h(p-1e-5)
P=[i/997+.0003 for i in range(996)]
true('Q4 only A holds',[all(up(lambda t:abs(acc(t)),p) for p in P if up(lambda t:xx(t)**2,p)),all(up(lambda t:abs(xx(t)),p) for p in P if up(lambda t:vel(t)**2,p)),abs(max(P,key=lambda p:abs(vel(p)))-max(P,key=lambda p:abs(acc(p))))<.01,all(acc(p)*vel(p)>0 for p in P if not up(lambda t:abs(vel(t)),p))]==[True,False,False,False] and key('Damping is negligible. Which statement is correct')=='A')
mc('Q5','Objects X and Y move',{'A':.13,'B':.25,'C':.35,'D':.50},rt(1/(2*2**2)),{'A':1/8,'B':1/rt(4*4),'D':1/rt(2*2)})
v=2*pi*110*1.2e-3; E=.5*2.4e-3*v*v; chk('Q6a v',v,'3','1.2{x10(-3)} = ',SV); chk('Q6a',E,'1e','0.829<sup>2</sup> = ','&nbsp;J'); chk('Q6b',E*(.5/1.2)**2,'1e',')<sup>2</sup> {M} = ','&nbsp;J'); chk('Q6b E used',E,'2e','{EP64} = ',' × ('); chk('Q6c',rt(.8)*1.2,'1','√0.80 × 1.2 = ','&nbsp;mm')
v=2*pi*1.4*.06; m=2*.021/v**2; k=2*.021/.06**2; chk('Q7a v',v,'3','1.4 × 0.060 = ',SV); chk('Q7a',m,'2','{M} = ','&nbsp;kg (0.151'); chk('Q7a 3 sf',m,'3','(','&nbsp;kg) {M}<br><b>b</b> Max'); chk('Q7b',k,'0','{M} = ','&nbsp;N&nbsp;m<sup>−1</sup> (11.7)'); chk('Q7b 3 sf',k,'1','(',') {M}. Or'); chk('Q7b from rounded mass',.15*(2*pi*1.4)**2,'1','accept ',' from a mass'); true('Q7b three routes agree',abs(m*(2*pi*1.4)**2-k)<1e-9); chk('Q7c',6*rt(2),'1','6.0 × √2 = ','&nbsp;cm'); true('Q7 spring stays stretched, also at 12 cm',m*g/k>.12)
w2=2*2e-3/(.025*.08**2); chk('Q8c omega^2',w2,'0','<i>ω</i><sup>2</sup> = ',' and'); chk('Q8c omega',rt(w2),'1','25 and <i>ω</i> = ','&nbsp;rad'); chk('Q8c T',2*pi/rt(w2),'1','2π ÷ 5.0 = ','&nbsp;s'); chk('Q8c T 3 sf',2*pi/rt(w2),'2','(','&nbsp;s) {M}<br><b>d</b> <i>mg'); chk('Q8a crossing',8/rt(2),'1','close to ±','&nbsp;cm'); chk('Q8b',8*rt(.25),'1','<i>x</i>&nbsp;=&nbsp;±','&nbsp;cm {M}'); chk('Q8d',2e-3/(.025*g),'1e','(0.025 × 9.81) = ','&nbsp;m'); true('Q8 figure','lambda x:2*(x/8)**2' in D)
true('Q8 bowl is shallow (radius from g/omega^2)',.08/(g/w2)<.21)
v=rt(2*500/320); A=v*8/(2*pi); l=g*64/(4*pi**2); chk('Q9b',v,'1','500 ÷ 320) = ',SV); chk('Q9b 3 sf',v,'2','(',') {M}<br><b>c</b> <i>v'); chk('Q9c',A,'1','÷ 2π {M} = ','&nbsp;m (2.25'); chk('Q9c 3 sf',A,'2','(','&nbsp;m) {M}. Using'); chk('Q9c wrong period',A/2,'1','4.0&nbsp;s gives ','&nbsp;m'); chk('Q9e',l,'0','÷ 4π<sup>2</sup> {M} = ','&nbsp;m (15.9'); chk('Q9e 3 sf',l,'1','(','&nbsp;m) {M}'); true('Q9 figure: period 8 s, small angle','500*s64(t/8)**2' in D and A/l<math.radians(10))
def settle(z):
    # time after which the displacement stays within 2% of its starting value, by stepping the motion
    x,v,t,dt,last=1.,0.,0.,1e-4,0
    while t<8:
        a=-(2*pi)**2*x-2*z*2*pi*v; v+=a*dt; x+=v*dt; t+=dt
        if abs(x)>.02: last=t
    return last
true(f'Q10 critical settles first: light {settle(.0761):.2f}, critical {settle(1):.2f}, heavy {settle(2.6):.2f} periods',settle(1)<min(settle(.0761),settle(2.6)))
pk=[.8*.8**n for n in range(5)]; true('Q11 figure','.8*f64_light(.8)(t/4),0,16' in D); true('Q11b peaks printed',', '.join(num(p,'2') for p in pk[:4])+' and '+num(pk[4],'2') in S); chk('Q11a',1/4,'2','1 ÷ 4.0 = ','&nbsp;Hz'); chk('Q11b ratio 1',.64/.80,'2','0.64 ÷ 0.80 = ',''); chk('Q11b ratio 2',.51/.64,'2','0.51 ÷ 0.64 = ',''); chk('Q11b ratio 3',.41/.51,'2','0.41 ÷ 0.51 = ',''); chk('Q11c',(1-.8**2)*100,'0','{M} and ','% is transferred'); chk('Q11d',.8*.8**7,'2','0.80<sup>7</sup> {M} = ','&nbsp;m'); n=next(i for i in range(99) if .64**i<.05); chk('Q11e',n,'0','so ',' cycles'); chk('Q11e 6',.64**6,'3','0.64<sup>6</sup> = ',''); chk('Q11e 7',.64**7,'3','0.64<sup>7</sup> = ','')
r=[float(x) for x in re.findall(r"'([\d.]+)'",re.search(r"\[\['<i>t</i> / s',(.*?)\]\]",D)[1])]; r=[x for x in r if x!=43.1]; mean=sum(r)/len(r); h=(max(r)-min(r))/2; chk('Q12b mean',mean,'1','mean = ','&nbsp;s {M}; half'); chk('Q12b half range',h,'2','÷ 2 = ','&nbsp;s {M}; 0.65'); chk('Q12b %',h/mean*100,'1','48.2 × 100 = ','%')
c=lambda s:9160/(50+s); true('Q12 curve in figure, mean lies on it','k64=lambda S:9160/(50+S)' in D and abs(c(140)-mean)<.1); chk('Q12d at 100',c(100),'0','<i>t</i>&nbsp;=&nbsp;','&nbsp;s at 100'); chk('Q12d at 250',c(250),'1','about ','&nbsp;s at 250'); chk('Q12d %',(c(250)-c(100))/c(100)*100,'0','÷ 61 × 100 = ','%'); true('Q12d range 29 to 32 s gives 47% to 53%',abs((61-32)/61*100-47.5)<.6 and abs((61-29)/61*100-52.5)<.6)
for s,z in ((50,92),(100,61),(200,37)): true(f'Q12e {s} x {z}: point {c(s):.1f}, product {s*z}',round(c(s))==z and f'{s} × {z} = {s*z}' in S)
true(f'Q12e last is about 60% larger: {(7400/4600-1)*100:.0f}%',abs(7400/4600-1.6)<.05)
for i,t in ((1,'0.75<i>A</i>'),(2,'0.56<i>A</i>'),(3,'0.42<i>A</i>')): true(f'Q13a peak {i}: {.75**i:.3f}',f'{.75**i:.2f}<i>A</i>'==t and t in S)
chk('Q13c amplitude',.75**2,'4','0.75<sup>2</sup> = ',' of'); chk('Q13c energy',.75**4,'2','0.5625<sup>2</sup> = ',' {M}')
T=2*pi*rt(1/g); chk('Q14c T',T,'3','9.81) = ','&nbsp;s'); chk('Q14c 5',.2/(5*T)*100,'2','10.03 × 100 = ','%'); chk('Q14c 20',.2/(20*T)*100,'2','40.1 × 100 = ','%'); chk('Q14b angle',math.degrees(math.asin(.15)),'0','is about ','°')
M,mm,k=.40,.10,25.; vf=M/(M+mm); ratio=(.5*(M+mm)*vf**2)/(.5*M); chk('Challenge a loss',(1-ratio)*100,'0','so ','% of the energy is lost'); chk('Challenge a A',90*rt(ratio),'0','× 90 = ','&nbsp;mm'); chk('Challenge c before',2*pi*rt(M/k),'2','(0.40 ÷ 25) = ','&nbsp;s'); chk('Challenge c after',2*pi*rt((M+mm)/k),'2','(0.50 ÷ 25) = ','&nbsp;s')
print('differences in this section:', bad); total += bad


# ===================== 6.5 Forced vibrations and resonance
print('\n===== 6.5 Forced vibrations and resonance')
import math, re
bad=0
S=src('defs_65.py')+src('body_65.py')+src('ans_65.py'); D=src('defs_65.py')
def num(v,f):
    if f.endswith('e'):
        m,e=f'{v:.{f[:-1]}e}'.split('e'); return m.replace('-','−')+'{x10('+str(int(e))+')}'
    return f'{v+math.copysign(1e-9,v):.{f}f}'.replace('-','−')
def chk(name,calc,f,before,after):
    global bad
    t=before+num(calc,f)+after; ok=t in S; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, looked for "{re.sub("<[^>]+>","",t).replace("&nbsp;"," ")}"')
def true(name,c):
    global bad; bad+=not c; print(f'{"ok  " if c else "DIFF"} {name}')
def key(stem): return re.search(r"f'<b>([A-D])</b> \{M\}",S[S.index(stem):])[1]
pi=math.pi; rt=math.sqrt; g=9.81; SK='&nbsp;N&nbsp;m<sup>−1</sup>'; SV='&nbsp;m&nbsp;s<sup>−1</sup>'
def drive(f,f0,z,a=1):
    # steady amplitude and phase lag of a mass whose support moves as a cos(2 pi f t), found by stepping the motion
    w0=2*pi*f0; w=2*pi*f; dt=1/max(f,f0)/2000; x=v=t=0.; T=max(12/(z*w0),12/f); N=int(1/f/dt); c=s=0
    for i in range(int(T/dt)+N):
        v+=(-w0*w0*(x-a*math.cos(w*t))-2*z*w0*v)*dt; x+=v*dt; t+=dt
        if i>=int(T/dt): c+=x*math.cos(w*t)*2/N; s+=x*math.sin(w*t)*2/N
    return math.hypot(c,s),math.atan2(s,c)
A=lambda f,f0,z,a=1:a/math.hypot(1-(f/f0)**2,2*z*f/f0)
true('curve equation in the figures is the one checked here','f65_amp=lambda f0,z,a=1:lambda f:a/math.hypot(1-(f/f0)**2,2*z*f/f0)' in D)
print('Teaching: shapes of the curves and phase, against the motion stepped in time')
for f in (.2,1.,1.9): d=drive(f,1,.085); true(f'amplitude at f = {f}: stepped {d[0]:.3f}, equation {A(f,1,.085):.3f}, lag {d[1]:.2f} rad',abs(d[0]/A(f,1,.085)-1)<.02)
p=lambda z:max((A(i/1000,1,z),i/1000) for i in range(1,2400)); W=lambda z:sum(A(i/1000,1,z)>p(z)[0]/rt(2) for i in range(1,2400))
true('more damping: lower, broader, lower frequency',p(.085)[0]>p(.16)[0]>p(.32)[0] and W(.085)<W(.16)<W(.32) and p(.085)[1]>p(.16)[1]>p(.32)[1])
true('low damping: lag near 0, pi/2, pi',drive(.2,1,.02)[1]<.05 and abs(drive(1,1,.02)[1]-pi/2)<.03 and drive(3,1,.02)[1]>3)
print('Worked examples')
k=.25*(2*pi*4)**2; chk('ex mass k 3 sf',k,'0','(',")'"); chk('ex mass f',4*rt(.25/.4),'1','("0.25","0.40")} = ',' Hz')
chk('ex train v',1.1*18,'1','(',")'"); chk('ex train f',45/18,'1','("45","18")} = ',' Hz')
f=rt(4/1.2e-3)/1.6; chk('ex string f1',f,'0','&emsp;= ',' Hz'); chk('ex string f1 4 sf',f,'2','1 mark: ','&nbsp;Hz.'); chk('ex string f2',2*f,'0','2 × 36.08 = ',' Hz'); chk('ex string f3',3*f,'0','third: ',' Hz'); true('ex string two in range',[n for n in range(1,9) if n*f<=100]==[1,2])
print('Exercise 6E')
true('Q1 key B',key('forced to vibrate by a support')=='B')
m,f=.35,3.2; o={'A':3.6,'B':7.0,'C':44,'D':140}; r=m*(2*pi*f)**2; wr={'A':m*f*f,'B':m*2*pi*f,'C':4*pi**2*m*f}
true(f'Q2 {r:.1f}: one option right, mistakes give {[round(x,2) for x in wr.values()]}',[c for c,v in o.items() if abs(v-r)<.02*r]==[key('oscillates with maximum amplitude at 3.2')] and all(abs(o[c]-v)<.02*v for c,v in wr.items()))
op=[tuple(map(float,x)) for x in re.findall(r'f65_mopt\(([\d.]+),([\d.]+)\)',D)]; pk=lambda f0,z:max((A(i/1000,f0,z),i/1000) for i in range(1,2400)); base=pk(1,.09)
true('Q3 only the key keeps the frequency and has a higher peak',['ABCD'[i] for i,(f0,z) in enumerate(op) if abs(pk(f0,z)[1]-base[1])<.03 and pk(f0,z)[0]>base[0]]==[key('The damping is then <b>reduced')])
f0,z,a=2.5,1/12,4; true('Q5 figure','f65_amp(2.5,1/12,4)' in D); q=max((A(i/1000,f0,z,a),i/1000) for i in range(1,6000)); true(f'Q5a peak read as 2.5 Hz (curve {q[1]:.2f} Hz, {q[0]:.1f} mm)',abs(q[1]-2.5)<.05 and q[0]<25); chk('Q5b',A(1e-6,f0,z,a),'0','<b>b</b> ','&nbsp;mm {M}'); chk('Q5c',.8*(2*pi*2.5)**2,'0','(','; a peak read as'); true('Q5c from 2.45 Hz',f'{.8*(2*pi*2.45)**2:.2g}'=='1.9e+02' and '2.45&nbsp;Hz gives 190)' in D); true('Q5c 2 sf',f'{.8*(2*pi*2.5)**2:.1e}'=='2.0e+02'); true('Q5d damped curve below, lower peak',all(A(i/100,f0,.18,a)<A(i/100,f0,z,a) for i in range(1,600)))
k=48*(2*pi*4.5)**2; chk('Q6b f',270/60,'1','270 ÷ 60 = ','&nbsp;Hz'); chk('Q6b k',k,'1e','<sup>2</sup> = ',SK); n=rt(k/55)/(2*pi)*60; chk('Q6c',n,'0','(',') {M}. (Accept'); chk('Q6a top speed',1200/60,'0','(','&nbsp;Hz) is far')
ms=[float(x) for x in re.findall(r"'([\d.]+)'",re.search(r"tb\(\['<i>m</i> / kg',(.*?)\]",D)[1])]; fs=[float(x) for x in re.findall(r"'([\d.]+)'",re.search(r"\[\['<i>f</i><sub>0</sub> / Hz',(.*?)\]",D)[1])]
j=lambda L:', '.join(num(v,'3') for v in L[:4])+' and '+num(L[4],'3'); u=[f*rt(m) for f,m in zip(fs,ms)]; w=[f*f*m for f,m in zip(fs,ms)]; true('Q7b f root m: '+j(u),j(u)+'&nbsp;Hz' in S); true('Q7b f squared m: '+j(w),j(w)+'&nbsp;Hz' in S); true(f'Q7b spread {(max(u)-min(u))/(sum(u)/5)*100:.1f}%',(max(u)-min(u))/(sum(u)/5)<.015); mw=sum(w)/5; chk('Q7c mean',mw,'3','4π<sup>2</sup> × ',' (the mean'); chk('Q7c',4*pi**2*mw,'0','{M} = ',SK+' {M}<br><b>d</b> Water')
true('Q8 figure','f65_amp(30,.09,.4)' in D); chk('Q8b total',.6*(30/20)**2,'2','(30 ÷ 20)<sup>2</sup> = ','&nbsp;kg'); chk('Q8b block',.6*1.5**2-.6,'2','1.35 − 0.60 = ','&nbsp;kg')
fn=2/rt(1+5/3); chk('Q9a',1/.5,'1','so <i>f</i> = ','&nbsp;Hz {M}'); d=drive(2,fn,.01,5); true(f'Q9c support 5 mm at 2.0 Hz and natural frequency {fn:.2f} Hz give {d[0]:.2f} mm, lag {d[1]:.2f} rad',abs(d[0]-3)<.05 and abs(d[1])>3.05)
true('Q9d lag of a quarter of a cycle in the drawn answer','s64(2*p-.25)' in D and max(range(0,500),key=lambda i:math.sin(2*pi*(2*i/1000-.25)))-max(range(0,500),key=lambda i:math.sin(2*pi*2*i/1000))==125)
chk('Q10a',1.5/.6,'1','1.5 ÷ 0.60 = ','&nbsp;Hz {M}<br><b>b</b> Max'); chk('Q10b relative',3*.6,'1','3.0 × 0.60 = ',SV); chk('Q10b wheel',3*.6-1.5,'2',') at ',SV); chk('Q10c',1.5/.6,'1','held still is ','&nbsp;Hz'); true('Q10b the other direction needs more than the limit',3*.6+1.5>.5)
mu=3e-3; F=lambda M:rt(M*g/mu)/2.4; chk('Q11b tension',.4*g,'2','0.400 × 9.81 = ','&nbsp;N'); chk('Q11b f',F(.4),'1','<sup>−3</sup>")} = ','&nbsp;Hz'); true(f'Q11c 45 Hz is harmonic {45/F(.4):.2f}',abs(45/F(.4)-3)<.02); M=mu/g*(2.4*22.5)**2; chk('Q11d',M,'2','15.07)<sup>2</sup> = ','&nbsp;kg'); true('Q11d second harmonic at that load',abs(2*F(M)-45)<1e-6)
chk('Q12b',(5/2.4)**2,'1','(5.0 ÷ 2.4)<sup>2</sup> = ',' {M}'); chk('Q12d',2.4/rt(2),'1','2.4 ÷ √2 = ','&nbsp;Hz')
k=90*g/6e-3; f=rt(k/240)/(2*pi); chk('Challenge a k',k,'2e','(6.0{x10(-3)}) = ',SK); chk('Challenge a f',f,'2','÷ 240) = ','&nbsp;Hz'); chk('Challenge a v',f*.8,'1','3.94 × 0.80 = ',SV); chk('Challenge b',f*.8*rt(240/600),'1','(240 ÷ 600) = ',SV); true(f'Challenge c 3 m/s gives {3/.8:.2f} Hz (3.8)','3 ÷ 0.80 = 3.8&nbsp;Hz' in S and abs(3/.8-3.75)<1e-9); chk('Challenge c high',12/.8,'0','it is ','&nbsp;Hz')
print('differences in this section:', bad); total += bad


# ===================== 6.6 Thermal energy transfer
print('\n===== 6.6 Thermal energy transfer')
import ast, math, re
bad=0
def text(h):
    h=re.sub(r"\{fr\(\s*(['\"])(.*?)\1\s*,\s*(['\"])(.*?)\3\s*\)\}",r'(\2)/(\4)',h)
    h=re.sub(r'\{x10\((-?\d+)\)\}',lambda m:'e'+m[1],h)
    for a,b in (('{M}',''),('{J66}','J kg-1 K-1'),('{Jl66}','J kg-1'),('&nbsp;',' '),('&thinsp;',' '),('&ensp;',' '),('&emsp;',' '),(' × 10<sup>−','e-'),(' × 10<sup>','e'),('−','-')): h=h.replace(a,b)
    return re.sub(r'\s+',' ',re.sub('<[^>]+>','',h))
D=src('defs_66.py'); BK=text(src('body_66.py')); AN=text(src('ans_66.py'))
D=D[D.index('def x6F():'):]; D=D[:re.search(r'\n(?=\S)',D).start()] if re.search(r'\n(?=\S)',D) else D
SRC=[text(s) for s in re.split(r"\n    q\(",D)[1:]]
def of(k): return next(s for s in SRC if k in s)
def chk(name,calc,sf,shown,where):
    """The value is rounded to sf figures here, then its printed form (shown, with {} for the number) must be in the text."""
    global bad
    e=math.floor(math.log10(abs(float(f'{calc:.{sf-1}e}')))); r=f'{calc:.{sf-1}e}'
    if 'e#' in shown: s=shown.replace('{}e#',f'{float(r.split("e")[0]):.{sf-1}f}e{int(r.split("e")[1])}')
    else: s=shown.replace('{}',f'{float(r):.{max(0,sf-1-e)}f}')
    ok=s in where; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, looked for "{s}"')
def true(name,cond):
    global bad
    bad+=not cond; print(f'{"ok  " if cond else "DIFF"} {name}')
def mc(name,s,right,wrong,unit='K'):
    """wrong lists the value that each mistake produces; every option must be explained and one only may be right."""
    global bad
    o=re.search(r"mcq\(\[(.*?)\]\)",s)[1]; o=[float(v) for v in re.findall(r"'(-?[\d.]+) "+unit+"'",o)]
    key=re.search(r"f'([A-D]) ",s)[1]; near=lambda a,b:a in (float(f'{b:.2g}'),float(f'{b:.3g}'))
    hit=['ABCD'[i] for i,v in enumerate(o) if near(v,right)]
    rest=[v for v in o if not near(v,right)]
    ok=len(o)==4 and hit==[key] and all(any(near(v,w) for w in wrong) for v in rest) and len(wrong)==3
    bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name}: correct value {right:.4g}, options {o}, matching {hit}, key {key}, mistakes give {[round(w,3) for w in wrong]}')
cw,ci,lf,lv=4200,2100,3.34e5,2.26e6; g=9.81
# worked examples and values in the text
chk('Ex 2 energy',1500*5*60,2,'= {}e# J',BK); cap=8.5*1900+6*450; true('Ex 2 heat capacity 18 850',cap==18850 and '18 850' in BK); chk('Ex 2 rise',1500*300/cap,2,'= {} K',BK)
chk('Ex 3 rise',50*g*.8/128,2,'= {} K',BK); chk('Ex 3 one fall',g*.8/128,2,'only {} K',BK)
E=12.1*3.95*600; c4=E/29.5; chk('Ex 4 energy',E,3,'= {}e# J',BK); chk('Ex 4 rise',47-17.5,3,'= {} K',BK); chk('Ex 4 c',c4,3,'= {} J kg-1 K-1',BK); chk('Ex 4 percentage',(c4-900)/9,2,'= {}%',BK)
chk('Ex 5 energy',.25*cw*5,4,'= {} J',BK); chk('Ex 5 c',5250/(.18*77),4,'before rounding is {}.',BK); chk('Ex 5 c, 2 sf',5250/(.18*77),2,'= {} J kg-1 K-1',BK)
pts=lambda n:ast.literal_eval(re.search(rf'^{n}=(\[.*\])$',src('defs_66.py'),re.M)[1])
H=pts('H66'); dt=(H[4][0]-H[3][0])*60; true('Ex 6 readings',H[2][0]==9 and H[3]==(15.5,110) and H[4][0]==30 and H[1][1]==50)
chk('Ex 6 boiling time',dt,3,'= {} s',BK); chk('Ex 6 l',40*dt/.12,2,'= {}e# J kg-1',BK); chk('Ex 6 l with minutes',40*dt/60/.12,2,'gives {}e#',BK)
dl=(H[3][0]-H[2][0])*60; chk('Ex 6 liquid time',dl,3,'= {} s',BK); chk('Ex 6 c',40*dl/(.12*(H[3][1]-H[2][1])),2,'= {}e# J kg-1 K-1',BK)
warm=.06*ci*8; melt=.06*lf; th=(.3*cw*25-warm-melt)/(.36*cw); chk('Ex 7 warming ice',warm,3,'= {} J',BK); true('Ex 7 melting 20 040',round(melt)==20040 and '20 040 J' in BK); chk('Ex 7 final temperature',th,2,'= {} °C',BK)
true('Ex 7 enough energy to melt all the ice',.3*cw*25>warm+melt and '31 500' in BK and round(.3*cw*25)==31500 and abs(.3*cw*25-warm-melt-10450)<5 and '10 450' in BK)
c8=(157.4-90)/(2e-3*8); chk('Ex 8 c',c8,2,'= {}e# J kg-1 K-1',BK); chk('Ex 8 c unrounded',c8,5,'× {} × 8.0',BK); chk('Ex 8 loss',90-2.5e-3*c8*8,2,'= {} W',BK); chk('Ex 8 one experiment',90/(2.5e-3*8),2,'gives {}',BK)
# exercise
s=of('Liquid wax'); true('Wax: only D has constant kinetic and falling potential energy',[('kinetic energy stays constant' in o and 'potential energy decreases' in o) for o in re.findall(r"'(mean kinetic[^']*)'",s)]==[False,False,False,True] and "f'D " in s)
mc('Liquid X and Y',of('Liquid X flows'),12/(.5*2),[12/2,12/.5,12*2*2])
mc('l over c',of('A solid at 20'),50*10/4,[50*4/10,50,50*10])
k=.5*.5*12**2; mc('Hammer',of('A hammer of mass'),10*.6*k/(.03*450),[10*k/(.03*450),10*.6*2*k/(.03*450),10*2*k/(.03*450)]); chk('Hammer energy',10*.6*k,3,'= {} J',of('A hammer of mass'))
s=of('An aquarium'); m=1030*.18; Q=m*3990*6; t=Q/(.85*300)
chk('Aquarium mass',m,3,'= {} kg',s); chk('Aquarium energy',Q,3,'= {}e# J',s); chk('Aquarium useful power',.85*300,3,'= {} W',s); chk('Aquarium time',t,3,'= {}e# s',s); chk('Aquarium hours',t/3600,2,'= {} hours',s); chk('Aquarium hours with 190 kg',190*3990*6/255/3600,2,'to {} hours',s); chk('Aquarium loss',45*3600,3,'= {}e# J',s); chk('Aquarium fall',45*3600/(m*3990),2,'= {} K',s); chk('Aquarium fall with 190 kg',45*3600/(190*3990),2,'accept {} K',s)
s=of('A passenger on a train'); Q=.35*cw; chk('Coffee energy',Q,4,'= {} J',s); chk('Coffee shakes',Q/.45,3,'= {} shakes',s); chk('Coffee minutes',Q/.45/150,2,'= {} minutes',s); chk('Coffee seconds',Q/.45/150*60,2,'({}e# s)',s)
s=of('solid lead'); W=(165-15)*330; ml=.8*2.3e4; chk('Lead net energy',W,3,'= {}e# J',s); chk('Lead melting',ml,3,'= {}e# J',s); chk('Lead warming',W-ml,3,'= {}e# J',s); chk('Lead c',(W-ml)/(.8*300),2,'= {} J kg-1 K-1',s)
s=of('An electric distiller'); W=.9*900*3600; n=cw*85+lv; n2=cw*55+lv
chk('Distiller energy',W,3,'= {}e# J',s); chk('Distiller energy for 1 kg',n,3,'= {}e# J',s); chk('Distiller mass',W/n,2,'masses, {} kg',s); chk('Distiller power',.9*900,3,'powers, {} W',s); chk('Distiller power needed',n/3600,3,'with {} W',s); true('Distiller claim is correct',W>n and 'claim is correct' in s); true('Distiller power restated for the better design','still 900 W, and 90% of the energy supplied is still' in s); chk('Distiller warmed',n2,3,'= {}e# J',s); chk('Distiller warmed mass',W/n2,2,'= {} kg',s); chk('Distiller warmed mass, 3 sf',W/n2,3,'accept {} kg',s)
s=of('A heat pump'); q1,q2,q3=1.9e3*30,3.1e5,2.8e3*10; P=.024*(q1+q2+q3)
chk('Heat pump vapour',q1,2,'= {}e# J',s); chk('Heat pump liquid',q3,2,'= {}e# J',s); chk('Heat pump total',q1+q2+q3,3,'total {}e# J',s); chk('Heat pump rate',P,2,'= {}e# W',s); chk('Heat pump rate, 3 sf',P,3,'({}e#)',s); w1,w2=map(float,re.search(r'water enters at ([\d.]+) °C and leaves at ([\d.]+) °C',s).groups()); chk('Heat pump flow',P/(cw*(w2-w1)),2,'= {} kg s-1',s)
true('Heat pump: the question says that the flows are in opposite directions','in the opposite direction to the refrigerant' in s); wc=w1+(w2-w1)*q3/(q1+q2+q3); true(f'Heat pump: refrigerant is hotter than the water all along a counterflow exchanger ({w1} < 30, {wc:.1f} < 40, {w2} < 70)',w1<30 and wc<40 and w2<70)
s=of('A blacksmith'); A=1.5*490*750; w=.5*cw*80
chk('Steel energy',A/1e3,3,'= {} kJ',s); chk('Steel: warm the water',w/1e3,3,'= {} kJ',s); chk('Steel: left over',(A-w)/1e3,3,'= {} kJ',s); chk('Steel: boil all',.5*lv/1e3,3,'= {} kJ',s); true('Some boils, not all',0<A-w<.5*lv); chk('Steel: mass',(A-w)/lv,2,'= {} kg',s)
s=of('An electric shower'); f=9800/(cw*28); chk('Shower flow',f,3,'= {} kg s-1',s); chk('Shower per minute',f*60,2,'= {} kg',s); f2=9800/(cw*35)*60; chk('Shower in winter',f2,2,'= {} kg per minute',s); true('Shower not comfortable',f2<4.5 and 'isn’t comfortable' in s); chk('Shower power needed',4.5/60*cw*35/1e3,2,'needs {} kW',s); chk('Shower outlet',5+9800*60/(4.5*cw),2,'leave at {} °C',s)
s=of('A cooling unit'); Z=pts('C66'); d=(Z[2][0]-Z[1][0])*60; l=30*d/.15
chk('Cooling interval',d/60,3,'{} minutes',s); chk('Cooling seconds',d,3,'= {} s',s); chk('Cooling l',l,3,'= {}e# J kg-1',s); chk('Cooling l in kJ',l/1e3,3,'= {} kJ kg-1',s)
T={'W':113,'X':149,'Y':173,'Z':202}; true('Table values printed',all(f"'{v}'" in s for v in T.values())); near=min(T,key=lambda x:abs(T[x]-l/1e3)); true(f'Nearest material is {near}',f'material {near} ' in s)
for off,b in ((-24,168),(24,178)): v=30*(d+off)/.15/1e3; true(f'One small square out gives {v:.1f}: still {near}, printed limit {b}',abs(v-b)<=.7 and str(b) in s and min(T,key=lambda x:abs(T[x]-v))==near)
cl=30*Z[1][0]*60/(.15*(Z[0][1]-Z[1][1])); cs=30*(Z[3][0]-Z[2][0])*60/(.15*(Z[2][1]-Z[3][1])); true(f'Liquid c {cl:.0f} is greater than solid c {cs:.0f}',cl>cs and 'the liquid has the greater one' in s)
h=[0]
for (a0,b0),(a1,b1),c in zip(Z,Z[1:],(cl,None,cs)): h.append(h[-1]+(.075*c*(b0-b1) if c else .075*l)/30/60)
for v in h[1:]: chk('Half mass time',v,3 if v>10 else 2,'{} minutes',s)
s=of('granite'); G=(.3*cw+.08*385)*(28.3-19); c=G/(.21*71.7); chk('Granite energy',G,3,'= {}e# J',s); chk('Granite c',c,3,'({})',s); true('Granite 800',round(c,-1)==800 and '= 800 J' in s)
s=of('A brass block'); r=lambda T:28800/(.85*(T-20)); th=20+48/.30*(1-math.exp(-.30*600/(.85*380))); chk('Brass final temperature',th,2,'= {} - 20',s); chk('Brass c from 68 K',r(88),2,'= {} J kg-1 K-1',s)
true(f'Brass accepted range, 87.5 to 89 °C gives {r(89):.0f} to {r(87.5):.0f}',485<=r(89) and r(87.5)<=505 and 'accept 485 to 505' in s)
gr=48/(.85*380); chk('Brass tangent',gr*60,2,'= {} K per minute',s); gm=float(re.search(r'gradient = ([\d.]+) K per minute',s)[1]); chk('Brass gradient from the printed K per minute',gm/60,3,'= {} K s-1',s); chk('Brass gradient in the last line',gm/60,3,'(48)/(0.85 × {})',s); chk('Brass better c',48/(.85*float(f'{gm/60:.3f}')),2,'= {} J kg-1 K-1 (accept 360',s)
true(f'Brass range from tangents {48/(.85*9.4/60):.0f} to {48/(.85*8.4/60):.0f}',360<=round(48/(.85*9.4/60)) and 48/(.85*8.4/60)<=405 and 'accept 360 to 405' in s)
chk('Brass percentage',(r(88)-380)/3.8,2,'= {}%',s); true(f'Brass percentage range {(485-380)/3.8:.1f} to {(505-380)/3.8:.1f}','accept 27% to 33%' in s and 27<(485-380)/3.8 and (505-380)/3.8<33)
L=(155-95)*600/((37.4-21.5)*1e-3); chk('Challenge l',L,3,'= {}e# J kg-1',AN); chk('Challenge R',95-.0215*L/600,2,'= {} W',AN); chk('Challenge low power',95*600/.0215,3,'= {}e# J kg-1',AN); chk('Challenge high power',155*600/.0374,3,'= {}e# J kg-1',AN); true('Higher power is closer',abs(155*600/.0374-lv)<abs(95*600/.0215-lv))
print('differences in this section:', bad); total += bad


# ===================== 6.7 The gas laws and absolute zero
print('\n===== 6.7 The gas laws and absolute zero')
import math, re
bad=0
S67=src('defs_67.py')+src('body_67.py')+src('ans_67.py')
g=9.81; pa=1.01e5; K=lambda t:t+273
def chk(name,calc,dp,text):
    # text holds % where the printed value must stand, so a changed digit in the book is not found
    global bad
    v=f'{calc+math.copysign(1e-9,calc):.{dp}f}'.replace('-','−'); ok=text.replace('%',v,1).replace('¤','%') in S67; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, looked for {re.sub("<[^>]+>|&[a-z]+;"," ",text.replace("%",v,1).replace("¤","%"))}')
def true(name,c):
    global bad; bad+=not c; print(f'{"ok  " if c else "DIFF"} {name}')
def mc(name,start,opts,right,wrong,tol=.02):
    global bad
    near=lambda a,b:abs(a-b)<=tol*abs(b)
    hit=[k for k in 'ABCD' if near(opts[k],right)]; key=re.search(r"<b>([A-D])</b> \{M\}",S67[S67.index(start):])[1]
    ok=hit==[key] and all(near(opts[k],v) for k,v in wrong.items()) and sorted([*wrong,*hit])==list('ABCD'); bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: correct {hit}, key printed {key}, mistakes reproduced {sorted(wrong)}')
def fit(pts):
    n=len(pts); mx=sum(a for a,_ in pts)/n; my=sum(b for _,b in pts)/n
    m=sum((a-mx)*(b-my) for a,b in pts)/sum((a-mx)**2 for a,_ in pts); return m,my-m*mx
print('Worked examples')
p1=pa+1200/8e-3; p2=pa+2100/8e-3
chk('trailer p1',p1/1e5,2,'&emsp;= %{x10(5)}&nbsp;Pa'); chk('trailer p2',p2/1e5,3,'&emsp;= %{x10(5)}&nbsp;Pa'); chk('trailer height',20*p1/p2,1,'= %&nbsp;cm')
T=K(20)*4/3.2; chk('can T',T,0,'"3.2")} = %&nbsp;K'); chk('can C',T-273,0,'366 − 273 = %&nbsp;°C'); chk('can wrong',20*4/3.2,0,'in the ratio gives %&nbsp;°C')
m=(117.5-97.5)/(64-8); chk('flask gradient',m,3,'&emsp;= %&nbsp;kPa'); chk('flask drop',97.5/m,0,'"0.357")} = %&nbsp;°C'); chk('flask zero',8-97.5/m,0,'8.0 − 273 = %&nbsp;°C')
chk('balloon',1.01e5*2.8*K(-48)/(K(17)*2.6e4),1,'&emsp;= %&nbsp;m<sup>3</sup>'); chk('balloon T2',K(-48),0,'<i>T</i><sub>2</sub> = %&nbsp;K')
true('isotherm 450 K points',all(abs(p*v-6*450/300)<1e-9 for v,p in ((1.5,6),(2,4.5),(3,3),(4.5,2),(6,1.5))) and 'lambda v:6/v' in S67 and 'lambda v:9/v' in S67)
a,b=1e5*6e-4,2.5e5*2.7e-4; chk('test pV 1',a,1,'<i>p</i><sub>1</sub><i>V</i><sub>1</sub> = %&nbsp;J'); chk('test pV 2',b,1,'<i>p</i><sub>2</sub><i>V</i><sub>2</sub> = %&nbsp;J'); chk('test difference',(b/a-1)*100,1,'<i>pV</i> is %¤ larger')
A=math.pi*.0148**2/4; d=.8*g/A/1e3; u=d*2*.1/14.8
chk('syringe A',A*1e4,3,'&emsp;= %{x10(-4)}&nbsp;m'); chk('syringe drop',d,1,'101 − % = 55.4'); chk('syringe p',101-d,1,'45.6 = %&nbsp;kPa'); chk('syringe % in A',200*.1/14.8,2,'× 100 = %¤'); chk('syringe unc',u,1,'(55.4 ± %)&nbsp;kPa'); chk('text % in p',u/(101-d)*100,1,'55.4 × 100 = %¤. The volume'); chk('text % in V',.3/7.3*100,1,'an uncertainty of %¤')
D=eval(re.search(r'f67_D=(\[.*?\])\n',S67)[1]); true('syringe pressures',all(abs(101-.2*i*g/A/1e3-p)<.05 for i,(p,_) in enumerate(D)))
w=[p*v for p,v in D]; chk('pV least',min(w),0,'between % and 407'); chk('pV most',max(w),0,'between 401 and %&nbsp;kPa'); true('spread under 2%',max(w)/min(w)<1.02); true('drawn constant 404',abs(sum(w)/6-404)<1)
n=(1.72-2.32)/(1.7-1.1); lk=2.32-1.1*n
LG=eval(re.search(r'f67_G=(\[.*?\])\n',S67)[1]); gm,gc=fit([(math.log10(v),math.log10(p)) for v,p in LG]); lm,lc,la,lb=map(float,re.search(r'f67_G\],lines=\[\(([-\d.]+),([\d.]+),([\d.]+),([\d.]+),',S67).groups())
chk('log 16',math.log10(16),3,'log 16.0 = %&emsp;'); chk('log 166',math.log10(166),3,'log 166 = %\''); true('example a is the second plotted point',LG[1]==(16.0,166))
true('example b working','"1.72 − 2.32","1.70 − 1.10"' in S67); chk('log gradient',n,2,"('&emsp;= %','1 mark: the minus sign"); chk('log k',lk,2,'(1.00 × 1.10) = %\''); chk('log k in text',lk,2,'gives log <i>k</i> = %, which is far above'); chk('k',10**lk/1e3,1,'10<sup>3.42</sup> = %{x10(3)}&nbsp;kPa&nbsp;cm<sup>3</sup>')
true('log line drawn through the points used',abs(1.1*lm+lc-2.32)<1e-9 and abs(1.7*lm+lc-1.72)<1e-9); true('log line is the best fit',all(abs(gm*x+gc-lm*x-lc)<.004 for x in (1.08,1.74))); true('log points and line on the grid',all(1<=math.log10(v)<=1.8 and 1.6<=math.log10(p)<=2.4 for v,p in LG) and all(1.6<=lm*x+lc<=2.4 for x in (la,lb))); true('log pV within 2% of k',all(abs(v*p/10**lk-1)<.02 for v,p in LG)); true('oil level drawn at the reading in the text',abs(20+23.5*5-138)<1 and '23.5&nbsp;cm<sup>3</sup>.' in S67 and 'M371 {Y(23.5)} H424' in S67 and 'V196 H346' in S67 and 'y="138" width="26"' in S67); true('oil scale marked every 0.5 cm3','v=21.5+i/2; o+=' in S67 and 'has a mark every 0.5 cm³' in S67 and 'one division is 0.5&nbsp;cm' in S67 and 'one division = 0.5 cm³' in S67)
chk('10^2.3',round(10**2.3,-1),0,'10<sup>2.3</sup> = %.')
m=(266-221.5)/60; c=221.5-30*m; chk('Charles m',m,5,'&emsp;= %&nbsp;mm'); chk('Charles c',c,2,'&emsp;= %&nbsp;mm'); chk('Charles c retyped',221.5-.74167*30,2,'&emsp;= %&nbsp;mm'); chk('Charles zero unrounded',-c/m,2,'"0.74167")} = %<br>'); chk('Charles zero retyped',-199.25/.74167,2,'"0.74167")} = %<br>'); chk('Charles zero',-c/m,0,'−268.65<br>&emsp;= %&nbsp;°C'); chk('Charles % diff',(273-c/m)/273*100,1,'"273 − 268.65","273")} × 100 = %¤<br>The result')
ch=eval(re.search(r'f67_ch=(\[.*?\])\n',S67)[1]); fm,fc=fit(ch); true('drawn line is the best fit',all(abs(fm*x+fc-m*x-c)<.3 for x in (20,92)))
mx=sum(x for x,_ in ch)/6; ly=m*mx+c; true('3% steeper moves zero by about 10 C',8.5<(mx-ly/(1.03*m))+c/m<11.5)
print('Exercise 6G')
V=lambda p:18*1e5/p; mc('Q1','A syringe is clamped vertically with its plunger at the top',dict(A=13.5,B=14.4,C=22.5,D=72),V(1e5+4/1.6e-4),dict(A=18*.75,C=18*1.25,D=V(4/1.6e-4)))
mc('Q2','The pressure of an ideal gas in a sealed rigid container is 88',dict(A=.30,B=.35,C=2.9,D=4.4),88/K(-20),dict(A=88/293,C=253/88,D=88/20))
mc('Q3','A fixed mass of ideal gas is at 57',dict(A=2,B=48,C=68,D=123),K(57)*5/6-273,dict(B=57*5/6,C=57*6/5,D=K(57)*6/5-273))
mc('Q4','A fixed mass of ideal gas is at 27',dict(A=41,B=177,C=450,D=1527),K(27)*3/2-273,dict(A=27*1.5,C=K(27)*1.5,D=K(27)*6-273))
B=262/math.sqrt(K(16)); chk('Q5a',B,1,'√289 = % {M}'); chk('Q5b K',(270/B)**2,0,'<i>T</i> = %&nbsp;K {M} = 34'); chk('Q5b C',(270/B)**2-273,0,'307&nbsp;K {M} = %&nbsp;°C')
p=98*K(75)/K(15); chk('Q6e',p,0,'"288")} {M} = %&nbsp;kPa'); q6=S67[S67.index('Air is sealed in a rigid flask'):S67.index('A fixed mass of ideal gas is in state P')]; e6=float(re.search(r'to −(\d+)&nbsp;°C and reads',q6)[1]); chk('Q6c extrapolated',98*K(-e6)/K(15),0,'pressure of about %&nbsp;kPa'); chk('Q6c kelvin',K(-e6),0,'−285&nbsp;°C is %&nbsp;K'); chk('Q6d half the mass',98/2,1,'halved (%&nbsp;kPa at 15')
pr=[float(re.search(t,q6)[1]) for t in (r'pressure of the air is ([\d.]+)&nbsp;kPa, which is also the atmospheric',r'pressure falls to ([\d.]+)&nbsp;kPa')]; true('Q6f air stops escaping at atmospheric pressure, not below it',pr[1]>=pr[0])
chk('Q6f left',98/p,3,'98.0 ÷ 118.4 = % {M}'); chk('Q6f escaped',(1-98/p)*100,0,'{M}; %¤ escaped'); chk('Q6f from 120',(1-98/120)*100,0,'accept %¤ from 120')
T=K(17)*2.4/1.5; chk('Q7a T',T,0,'"1.5")} = %&nbsp;K'); chk('Q7a change',T-K(17),0,'464 − 290 = %&nbsp;K'); q_,r_=1.2e5*2.4e-3,2.5e5*1e-3
chk('Q7b Q',q_,0,'10<sup>−3</sup> = %&nbsp;J; at R'); chk('Q7b R',r_,0,'10<sup>−3</sup> = %&nbsp;J {M}'); chk('Q7b %',(1-r_/q_)*100,0,'<i>pV</i> falls by %¤'); chk('Q7b isothermal p',q_/1e-3/1e5,1,'law predicts % × 10'); chk('Q7c K',T*r_/q_,0,'{M} = %&nbsp;K = 130'); chk('Q7c C',T*r_/q_-273,0,'403&nbsp;K = %&nbsp;°C')
true('Q7 curve ends',abs(1.2*2.4**(math.log(2.5/1.2)/math.log(2.4))-2.5)<1e-9 and 'math.log(2.5/1.2)/math.log(2.4)' in S67)
chk('Q8 ratio',K(27)/K(127),2,'= % of the value at 127'); true('Q8 points',all(abs(12*.75/v-p)<1e-9 for v,p in ((1.5,6),(3,3),(6,1.5))) and '(k(12),1.5,8' in S67 and 'k(9),1.125,8' in S67)
e=.42e-3*g/.8e-6; chk('Q9b extra',e,0,'"0.80 × 10<sup>−6</sup>")} = %&nbsp;Pa'); chk('Q9b p',(pa+e)/1e5,2,'5150 = % × 10'); chk('Q9b length',150*pa/(pa+e),0,'"1.0615")} = %&nbsp;mm')
V0=float(re.search(r'A syringe contains (\d+)&nbsp;cm<sup>3</sup> of air at atmospheric pressure. Its nozzle',S67)[1]); pV=pa/2*40; chk('Q10b volume with no resultant force',pV/pa,0,'zero when the volume is %&nbsp;cm'); true('Q10b same as the starting volume',pV/pa==V0); chk('Q10c',(pa-pa/2)*1.5e-4,1,'10<sup>−4</sup> = %&nbsp;N {M}'); chk('Q10d',pa*1.5e-4,0,'10<sup>−4</sup> {M} = %&nbsp;N')
v=[float(x) for x in re.search(r"\['<i>V</i> / cm<sup>3</sup>','60.0'(.*?)\]",S67)[0].replace("['<i>V</i> / cm<sup>3</sup>',","").strip("]").replace("'","").split(',')]; p=[float(x) for x in re.search(r"'<i>p</i> / kPa','101','120'(.*?)\]",S67)[0].replace("'<i>p</i> / kPa',","").strip("]").replace("'","").split(',')]
w=[a*b for a,b in zip(v,p)]; chk('Q11a first',w[0],0,'101 × 60.0 = % and'); chk('Q11a last',w[-1],0,'281 × 20.0 = %&nbsp;kPa'); chk('Q11a %',(1-w[-1]/w[0])*100,1,'the second is %¤ smaller')
u1,u2=.5/60*100+1,.5/20*100+1; chk('Q11a u1',u1,1,'60.0 × 100 + 1 = %¤'); chk('Q11a u2',u2,1,'20.0 × 100 + 1 = %¤'); chk('Q11a total',u1+u2,1,'a total of %¤'); true('Q11a ranges 5950-6170, 5420-5820',[round(x,-1) for x in (w[0]*(1-u1/100),w[0]*(1+u1/100),w[-1]*(1-u2/100),w[-1]*(1+u2/100))]==[5950,6170,5420,5820] and '5950 to 6170 and 5420 to 5820' in S67)
z=[(a+2.5)*b for a,b in zip(v,p)]; chk('Q11d first',round(z[0],-1),0,'101 × 62.5 = %,'); chk('Q11d last',round(z[-1],-1),0,'281 × 22.5 = %&nbsp;kPa'); chk('Q11d 2',z[1],0,'others are %, 6290'); chk('Q11d 3',z[2],0,'6300, % and'); chk('Q11d 4',z[3],0,'6290 and %)'); true('Q11d spread under 1%',max(z)/min(z)<1.01)
A=math.pi*.0202**2/4; P=lambda m:101-m*g/A/1e3
chk('Q12c area',A*1e4,2,'÷ 4 = % × 10'); chk('Q12c drop 1.6',101-P(1.6),1,'101 − % = 52.0'); chk('Q12c 1.6',P(1.6),1,'49.0 = %&nbsp;kPa'); chk('Q12c drop 2',101-P(2),1,'101 − % = 39.8'); chk('Q12c 2.0',P(2),1,'61.2 = %&nbsp;kPa'); chk('Q12c 1/V',1/9.7,3,'<i>V</i> = % and 0.0787'); chk('Q12c 1/V',1/12.7,4,'0.103 and %&nbsp;cm')
for m,t in ((.4,'88.8'),(.8,'76.5'),(1.2,'64.3')): true(f'Q12 table p at {m} kg',f'{P(m):.1f}'==t and f"'{t}'" in S67)
for x,t in ((5,'0.200'),(5.7,'0.175'),(6.6,'0.152'),(7.9,'0.127')): true(f'Q12 table 1/V at {x}',f'{1/x:.3f}'==t and f"'{t}'" in S67)
Bp=[(1/x,y) for x,y in ((5,101),(5.7,P(.4)),(6.6,P(.8)),(7.9,P(1.2)),(9.7,P(1.6)),(12.7,P(2)))]; fm,fc=fit(Bp); chk('Q12e gradient',101/.2,0,'÷ 0.200 {M} = % (accept'); true('Q12e in range, through origin',490<fm<520 and abs(fc)<1); true('Q12f pV within 1%',max(y/x for x,y in Bp)/min(y/x for x,y in Bp)<1.01); chk('Q12b misread',5+(9.7-5)/.5*.1,1,'records it as %&nbsp;cm'); true('Q12b figure at 9.7','X(9.7)' in S67)
M=eval(re.search(r'f67_M=(\[.*?\])\n',S67)[1]); k=[v*(101-(m+.25)*g/.25) for m,v in M]; Vo=sum(k)/6/101
chk('Q13c',Vo,1,'<b>c</b> %&nbsp;cm<sup>3</sup> (accept 5.3'); chk('Q13c at m = 0',Vo*101/(101-.25*g/.25),1,'<i>m</i> = 0 gives %&nbsp;cm'); true('Q13 points fit the drawn curve',all(abs(555.5/(101-(m+.25)*g/.25)-v)<.06 for m,v in M))
p=101*5.5/10.7; chk('Q13d p',p,1,'"10.7")} = %&nbsp;kPa'); chk('Q13d diff',101-p,1,'101 − 51.9 = %&nbsp;kPa'); chk('Q13d load',1.25*g,1,'1.25 × 9.81 = %&nbsp;N'); chk('Q13d area',1.25*g/(101-p)/1e3*1e4,1,'10<sup>3</sup>) = % × 10'); ar=[1.25*g/(101-101*x/10.7)*10 for x in (5.3,5.8)]; true('Q13d range 2.4 to 2.7',2.35<=ar[0] and ar[1]<=2.75)
n=(1.86-2.475)/.6; lk=2.475-1.5*n
chk('Q15a',n,2,'{M} = % (accept −1.05'); chk('Q15c wrong value',10**2.475,0,'10<sup>2.475</sup> = %&nbsp;kPa'); chk('Q15c log k',lk,4,'{M} = %, so <i>k</i>'); chk('Q15c k',10**lk/1e4,1,'<i>k</i> = % × 10<sup>4</sup> {M}'); true('Q15c range',.9e4<=10**3.96<=10**(2.475+1.5*1.05)<=1.2e4); true('Q15 line drawn','(-1.025,4.0125,1.5,2.1' in S67)
LQ=[(math.log10(v),math.log10(p)) for v,p in eval(re.search(r'f67_Q=(\[.*?\])\n',S67)[1])]; qm,qc=fit(LQ); true('Q15 drawn line is the best fit of the plotted points',all(abs(qm*x+qc-n*x-lk)<.001 for x in (1.5,2.1))); true('Q15 points scatter by no more than 1.5 small squares and are on the grid',all(.002<abs(y-n*x-lk)<.015 and 1.5<x<2.1 and 1.8<y<2.5 for x,y in LQ))
t1,t2=map(float,re.search(r'temperature of the gas was (\d+)&nbsp;K\. The experiment is repeated with the same gas at a constant temperature of (\d+)&nbsp;K',S67).groups()); chk('Q15d ratio',t2/t1,2,'348 ÷ 290 = % times'); chk('Q15d shift',math.log10(t2/t1),3,'adds log 1.20 = % to every'); chk('Q15d shift in the conclusion',math.log10(t2/t1),3,'new line is % higher')
R=[193,203,212,221,230,239]; t=[20,34,48,62,76,90]; L=[x-5 for x in R]; true('Q16 table data',"'"+"','".join(map(str,R))+"'" in S67 and "'"+"','".join(map(str,t))+"'" in S67); true('Q16b lengths','{}, {}, {} and {}&nbsp;mm'.format(*L[2:]) in S67)
m,c=fit(list(zip(t,L))); true('Q16 drawn line is the best fit',abs(m-.65306)<1e-4 and abs(c-175.415)<1e-2)
chk('Q16d at 100',100*m+c,1,'(% − 188.5)'); chk('Q16d at 20',20*m+c,1,'240.7 − %)'); chk('Q16d gradient',m,3,'(100 − 20) = %&nbsp;mm'); chk('Q16d c',c,1,'(0.653 × 20) = %&nbsp;mm'); chk('Q16d zero',-c/m,0,'175.4 ÷ 0.653 = %&nbsp;°C'); chk('Q16e c',c+5,1,'−% ÷ 0.653'); chk('Q16e zero',-(c+5)/m,0,'180.4 ÷ 0.653 = %&nbsp;°C')
z0=lambda l1,l2:t[0]-l1*(t[5]-t[0])/(l2-l1); ga=(L[5]-L[0])/(t[5]-t[0]); gb=(L[5]+1-L[0])/(t[5]-t[0]); za,zb=z0(L[0],L[5]),z0(L[0],L[5]+1); chk('Q16f gradient',ga,3,'(234 − 188) ÷ 70 = %&nbsp;mm'); chk('Q16f zero',za,0,'(188 ÷ 0.657) = %&nbsp;°C'); chk('Q16f zero retyped',20-188/.657,0,'(188 ÷ 0.657) = %&nbsp;°C'); chk('Q16f wrong length',L[5]+1,0,'With %&nbsp;mm, the gradient'); chk('Q16f wrong gradient',gb,3,'47 ÷ 70 = %&nbsp;mm'); chk('Q16f wrong zero',zb,0,'(188 ÷ 0.671) = %&nbsp;°C'); chk('Q16f wrong zero retyped',20-188/.671,0,'(188 ÷ 0.671) = %&nbsp;°C'); chk('Q16f change',zb-za,0,'about %&nbsp;°C higher'); true('Q16f error under 0.5%',1/L[5]<.005)
lx=48*350/640; chk('Challenge b length',lx,2,'= %&nbsp;cm, and'); chk('Challenge b distance',lx-24,2,'− 24.0 = %&nbsp;cm'); chk('Challenge c ratio',24/(48-lx),3,"' = %. The pressure"); chk('Challenge c %',(24/(48-lx)-1)*100,0,'increases by %¤'); chk('Challenge c check',350/290*24/lx,3,"' = %.)")
print('differences in this section:', bad); total += bad


# ===================== 6.8 The ideal gas equation
print('\n===== 6.8 The ideal gas equation')
import math, re
bad=0
S68=src('defs_68.py')+src('body_68.py')+src('ans_68.py')
R=8.31; NA=6.02e23; k=1.38e-23; u=1.661e-27; pa=1.01e5; K=lambda t:t+273
def chk(name,calc,dp,text):
    # text holds % where the printed value must stand, so a changed digit in the book is not found
    global bad
    v=f'{calc+math.copysign(1e-9,calc):.{dp}f}'.replace('-','−'); ok=text.replace('%',v,1).replace('¤','%') in S68; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, looked for {re.sub("<[^>]+>|&[a-z]+;"," ",text.replace("%",v,1).replace("¤","%"))}')
def true(name,c):
    global bad; bad+=not c; print(f'{"ok  " if c else "DIFF"} {name}')
def mc(name,start,opts,right,wrong,tol=.02):
    global bad
    near=lambda a,b:abs(a-b)<=tol*abs(b)
    hit=[c for c in 'ABCD' if near(opts[c],right)]; key=re.search(r"<b>([A-D])</b> \{M\}",S68[S68.index(start):])[1]
    ok=hit==[key] and all(near(opts[c],v) for c,v in wrong.items()) and sorted([*wrong,*hit])==list('ABCD'); bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: correct {hit}, key printed {key}, mistakes reproduced {sorted(wrong)}')
def squares(f,a,b,base,dx,dy):
    # the rule taught in the section: count a square if at least half of it lies under the curve
    n=0
    for i in range(round((b-a)/dx)):
        xs=[a+(i+(j+.5)/40)*dx for j in range(40)]
        for r in range(200):
            y=base+r*dy; n+=sum(min(max((f(x)-y)/dy,0),1) for x in xs)/40>=.5
    return n
def area(f,a,b,n=20000): h=(b-a)/n; return sum(f(a+(i+.5)*h) for i in range(n))*h
print('Teaching text')
for g,M,d,e in (('helium',4,1,-27),('nitrogen',28,2,-26),('air',29,2,-26),('carbon',44,2,-26)): chk('mass of a molecule, '+g,M/1e3/NA/10**e,d,"'%'+x10("+str(e)+')')
chk('CO2 from u',44*u/1e-26,2,"' = %'+x10(-26)+'&nbsp;kg, as in"); chk('k',R/NA/1e-23,2,'= %{x10(-23)}&nbsp;{si("J K^-1")}'); chk('molar volume',R*293/pa,3,'takes up about %&nbsp;m')
print('Worked examples')
n=.35e-3/.0202; chk('neon n',n,4,'"0.0202")} = %&nbsp;mol'); chk('neon N',n*NA/1e22,2,'&emsp;= %{x10(22)}'); chk('neon m',.0202/NA/1e-26,2,'&emsp;= %{x10(-26)}&nbsp;kg')
N=78e3*95e-6/k/295; chk('lamp N',N/1e21,2,'&emsp;= %{x10(21)}'); chk('lamp n from printed N',1.82e21/NA*1e3,3,'= %{x10(-3)}&nbsp;mol'); chk('lamp n from R',78e3*95e-6/R/295*1e3,3,'= %{x10(-3)}&nbsp;mol'); chk('lamp mass',N/NA*.0399*1e4,2,'&emsp;= %{x10(-4)}&nbsp;kg'); chk('lamp mass from printed n',3.023e-3*.0399*1e4,2,'mass = 3.023{x10(-3)} × 0.0399<br>&emsp;= %{x10(-4)}&nbsp;kg')
a,b=[pa*2200/R/K(t) for t in (15,95)]; chk('balloon n1',a/1e4,3,'"8.31 × 288")} = %{x10(4)}'); chk('balloon n2',b/1e4,3,'"8.31 × 368")} = %{x10(4)}'); chk('balloon mass',(a-b)*.029,0,'&emsp;= %&nbsp;kg'); chk('balloon from printed values',(9.284-7.266)*1e4*.029,0,'&emsp;= %&nbsp;kg')
a,b=[p*2.4e-3/R/294 for p in (9.5e5,3.2e5)]; dm=3.6472-3.6225; chk('bottle first n',a,3,'two amounts, %&nbsp;mol'); chk('bottle second n',b,3,'and %&nbsp;mol, and subtract'); chk('bottle change',a-b,3,'&emsp;= %&nbsp;mol'); chk('bottle mass',dm,4,'&emsp;= %&nbsp;kg'); chk('bottle M',dm/(a-b),4,'"0.619")} = %&nbsp;')
n=1.2e5/R/290; x,y=.4/R/290,.6/R/400; chk('tanks n',n,1,'"8.31 × 290")} = %&nbsp;mol'); chk('tanks X',x*1e4,3,'<i>p</i>(%{x10(-4)}'); chk('tanks Y',y*1e4,3,' + %{x10(-4)}) = 49.8'); chk('tanks p',n/(x+y)/1e5,2,'<i>p</i> = %{x10(5)}&nbsp;Pa'); chk('tanks limit',1.2*400/290,2,"pressure would be %'+x10(5)")
d=80/1.6e5; chk('80 J change',d*1e4,1,'&emsp;= %{x10(-4)}&nbsp;m<sup>3</sup>'); chk('80 J volume',(2.5e-3+d)*1e3,1,'&emsp;= %{x10(-3)}&nbsp;m<sup>3</sup>'); chk('80 J temperature',290*(2.5e-3+d)/2.5e-3,0,'"2.5")} = %&nbsp;K'); chk('80 J pV before',1.6e5*2.5e-3,0,'rises from %&nbsp;J'); chk('80 J pV after',1.6e5*2.5e-3+80,0,'to %&nbsp;J, so')
f=lambda v:4/v; sq=squares(f,1,4,1,.2,.2); true('graph X to Y drawn from p = 4/V','f=lambda v:4/v' in S68); chk('X to Y one square',.2e5*.2e-3,0,'&emsp;= %&nbsp;J'); chk('X to Y rectangle',1e5*3e-3,0,'10<sup>−3</sup>'.replace('10<sup>−3</sup>','{x10(-3)} = %&nbsp;J<br>above'))
true(f'X to Y squares above the rectangle: rule counts {sq}, 64 printed',abs(sq-64)<=2 and 'above it: 64 squares' in S68); W=area(f,1,4)*100; true(f'X to Y true area {W:.1f} J, printed 556, both in 530 to 580',abs(W-556)<4 and 530<300+4*sq<580 and '530 to 580&nbsp;J' in S68); chk('X to Y total',300+64*4,0,'total = %&nbsp;J'); chk('X to Y additional',64*4,0,'squares × 4&nbsp;J = %&nbsp;J')
V=.02/.598; w=pa*(V-.02/958); Q=.02*2.26e6; chk('steam V',V,5,'"0.598")} = %&nbsp;m'); chk('water V',.02/958*1e5,1,'"958")} = %{x10(-5)}'); chk('steam W',w/1e3,2,'&emsp;= %{x10(3)}&nbsp;J'); chk('steam Q',Q/1e4,2,'&emsp;= %{x10(4)}&nbsp;J'); chk('steam %',w/Q*100,1,'× 100 = %¤'); chk('steam rest',100-w/Q*100,1,'The other %¤')
print('Exercise 6H')
X=lambda M,q=1:1.2/M*NA*q
mc('Q1','A tank contains 1.2',dict(A=4.5e22,B=4.5e25,C=5.6e25,D=2.3e26),X(.016),dict(A=X(16),C=X(.013),D=X(.016,5)))
n=1.5e-6/59.9; chk('Q2a n',n*1e8,2,'"59.9")} = %{x10(-8)}'); chk('Q2a N',n*NA/1e16,1,'6.02{x10(23)} = %{x10(16)}'); n=3.2e19/NA; chk('Q2b n',n*1e5,2,'= %{x10(-5)}&nbsp;mol'); chk('Q2b mass',n*.0899*1e6,1,'0.0899 = %{x10(-6)}'); chk('Q2b by u',3.2e19*89.9*u*1e6,1,'0.0899 = %{x10(-6)}')
v=R*250/5e6; chk('Q3c V',v*1e4,2,'= %{x10(-4)}&nbsp;m<sup>3</sup> {M}. The measured'); chk('Q3c %',(1-3.6e-4/v)*100,0,'volume is %¤ smaller'); chk('Q3c pV',5e6*3.6e-4,0,'<i>pV</i> = %&nbsp;J with'); chk('Q3c nRT',round(R*250,-1),0,'<i>nRT</i> = %&nbsp;J')
mc('Q4','Two rigid containers hold the same gas',dict(A=3,B=3.5,C=3.6,D=4),(2*1+3*6)/5,dict(A=(3*1+2*6)/5,B=(1+6)/2,C=3*6/5),.005)
r,s=1/450,3/300; mc('Q5','Two containers R and S',dict(A=1/4,B=2/11,C=2/9,D=1/3),r/(r+s),dict(A=1/(1+3),C=r/s,D=450/(450+900)),.001)
n=640/R/K(-58); chk('Q6a',1/n,2,'"1.0 × 8.31 × 215","640")} = %&nbsp;m<sup>3</sup> {M}'); chk('Q6b',n*.044,4,'"0.0440","2.79")} = %&nbsp;kg'); chk('Q6b from printed volume',.044/2.79,4,'"0.0440","2.79")} = %&nbsp;kg'); chk('Q6c',n*NA/1e23,1,'10<sup>23</sup>","2.79")} = %{x10(23)}'); chk('Q6d n',n*25,2,'10<sup>−3</sup>","2.79")} = %{x10(-3)}'); p=n*.025*R*293/40e-6; chk('Q6d p',p/1e5,1,'{M} = %{x10(5)}&nbsp;Pa {M} (accept 5.4'); true('Q6d by ratio',abs(640*.025/40e-6*293/215-p)<1)
n=9.2e6*4.6e-3/R/290; d=3.7e6*4.6e-3/R/290; e=pa*3e-3/R/290; chk('Q7a',n,1,'{M} = %&nbsp;mol {M}<br><b>b</b> Amount used'); chk('Q7b n',d,2,'= %&nbsp;mol {M}; mass = 7.06'); chk('Q7b mass',d*.032,3,'0.0320 = %&nbsp;kg'); chk('Q7c rate',e,3,'{M} = %&nbsp;mol {M}; time'); chk('Q7c time',d/e,0,'0.126 = %&nbsp;minutes'); true('Q7c range covers 2 sf rounding',all(55<=round(a/b)<=57 for a,b in ((7.1,.13),(7.1,.126),(7.06,.126))) and '(accept 55 to 57&nbsp;minutes' in S68); g=9.2e6*4.6e-3/R/K(42); chk('Q7d ratio',g/n,3,'"290","315")} = % {M}'); chk('Q7d %',(1-g/n)*100,1,'the amount is %¤ less'); chk('Q7d amount',g,1,'this cylinder, %&nbsp;mol'); true('Q7d range covers 3 sf rounding',all(7.7<=round((1-a/b)*100,1)<=8.2 for a in (g,16.17,16.2) for b in (n,17.6)) and '(accept 7.7 to 8.2%.' in S68); chk('Q7c volume',3.7e6*4.6/pa,0,'Pa, %&nbsp;dm')
r=1.3/2/math.pi; v=math.pi*r*r*2.4; n=.55/.029; p=n*R*285/v; chk('Q8a r',r,3,'"2π")} = %&nbsp;m'); chk('Q8a V',v,3,'2.40 = %&nbsp;m<sup>3</sup> {M}'); chk('Q8a n',n,1,'0.0290 = %&nbsp;mol'); chk('Q8a p',p/1e5,2,'<i>p</i> = %{x10(5)}&nbsp;Pa {M}; this'); chk('Q8a above',(p-pa)/1e5,2,'this is %{x10(5)}'); chk('Q8b p',p/1e5,3,'"(% − 1.31)'); dn=(p-1.31e5)*v/R/285; chk('Q8b n',dn,1,'"8.31 × 285")} = %&nbsp;mol'); chk('Q8b mass',dn*.029,3,'0.0290 = %&nbsp;kg {M} (accept 0.030'); h=math.pi*.21**2*2.4; chk('Q8b with radius 0.21 m',(.55/.029*R*285/h-1.31e5)*h/R/285*.029,3,'0.21&nbsp;m gives %&nbsp;kg'); true('Q8b range',.030<=.08e5*v/R/285*.029<=.035)
n=1e5*350e-6/R/293; x=1.12e5*250e-6/R/273; T=1.12e5*1e-4/R/(n-x); chk('Q9b',n,5,'{M} = %&nbsp;mol {M} (at least 4'); chk('Q9b question',n,4,'total amount of gas is about %&nbsp;mol'); chk('Q9c X',x,5,'"8.31 × 273")} = %&nbsp;mol'); chk('Q9c total',n,5,'amount in Y = % −'); chk('Q9c Y',n-x,5,'0.01234 = %&nbsp;mol'); chk('Q9c K',T,0,'"8.31 × 0.00203")} = %&nbsp;K'); chk('Q9c C',T-273,0,'{M} = %&nbsp;°C {M} (663&nbsp;K'); chk('Q9c rounded amounts',1.12e5*1e-4/R/(.0144-.0123)-273,0,'0.0144 − 0.0123 gives %&nbsp;°C'); true('Q9c range covers 3 sf rounding',all(360<=1.12e5*1e-4/R/(a-b)-273<=410 for a in (.0144,.01437) for b in (.0123,.01234)) and 'Accept 360 to 410&nbsp;°C' in S68)
D=eval(re.search(r'f68_D=(\[.*?\])\n',S68)[1]); mx=sum(a for a,_ in D)/5; my=sum(b for _,b in D)/5; g=sum((a-mx)*(b-my) for a,b in D)/sum((a-mx)**2 for a,_ in D); true(f'Q10 drawn line is the best fit (gradient {g:.5f}, intercept {my-g*mx:.3f})',abs(g-.0225)<1e-4 and abs(my-g*mx-312.4)<.02 and 'lambda p_:312.40+.0225*p_' in S68)
chk('Q10b read-off',312.4+2.25,2,'"% − 312.40"'); chk('Q10b',(314.65-312.4)/100,4,'{M} = %&nbsp;g&nbsp;kPa'); M=2.25e-8*R*294/1.25e-3; chk('Q10c',M,4,'{M} = %&nbsp;kg&nbsp;mol<sup>−1</sup> {M} (accept 0.043'); true('Q10c range names one gas',all(min((28,39.9,44,58.1),key=lambda m:abs(m-G*R*294/1.25e-3*1e-3))==44 and .043<=round(G*1e-6*R*294/1.25e-3,3)<=.045 for G in (.0220,.0225,.0230)))
w=dict(A=0,B=1,C=3*.5,D=-.8); true('Q11 C is the most work',max(w,key=w.get)=='C' and '<b>C</b> {M} No work' in S68); chk('Q11 C',w['C'],1,'0.5<i>V</i> = %<i>pV</i>')
z=2e5*6e-3; mc('Q12','A fixed mass of ideal gas has a pressure of 2.0',dict(A=27,B=95,C=227,D=260),400*(z-300)/z-273,dict(B=127*(z-300)/z,C=400*(z+300)/z-273,D=400*z/(z-300)-273))
p=pa+60/3.2e-3; w=p*3.2e-3*.15; chk('Q13a piston',60/3.2e-3/1e5,3,'= %{x10(5)}&nbsp;Pa {M}; <i>p</i>'); chk('Q13a',p/1e5,3,'0.188{x10(5)} = %{x10(5)}'); chk('Q13b dV',3.2e-3*.15*1e4,1,'0.15 = %{x10(-4)}'); chk('Q13b',w,1,'4.8{x10(-4)} = %&nbsp;J'); chk('Q13b from printed pressure',1.198e5*4.8e-4,1,'4.8{x10(-4)} = %&nbsp;J'); chk('Q13b alt',1.2e5*4.8e-4,0,'(accept 57 or %&nbsp;J)'); chk('Q13c Ep',60*.15,1,'increases by %&nbsp;J'); chk('Q13c force',pa*3.2e-3,0,'{x10(-3)} = %&nbsp;N'); chk('Q13c work',pa*4.8e-4,0,'0.15 = %&nbsp;J'); chk('Q13d',200-w,1,'200 − 57.5 = %&nbsp;J')
chk('Q14a',1e5*4e-3/k/295/1e22,1,'{M} = %{x10(22)}'); chk('Q14c dV',4-1.6,1,'= %{x10(-3)}&nbsp;m<sup>3</sup> {M}; <i>W</i> = 3.2'); chk('Q14c',round(3.2e5*2.4e-3,-1),0,'2.4{x10(-3)} = %&nbsp;J')
q=math.log(3.2)/math.log(2.5); f=lambda v:(4/v)**q; sq=squares(f,1.6,4,0,.2,.2); W=area(f,1.6,4)*100; true('Q14 curve ends at A and B, drawn from this equation',abs(f(1.6)-3.2)<1e-9 and f(4)==1 and 'f68_n=math.log(3.2)/math.log(2.5)' in S68); true(f'Q14d rule counts {sq}, 104 printed; true work {W:.1f} J, 420 printed',abs(sq-104)<=2 and 'about 104 squares' in S68 and abs(W-420)<6 and 390<4*sq<440 and '= 420&nbsp;J {M} (accept 390 to 440' in S68)
f=lambda v:60000/v; chk('Q15a',80e3*450e-6,0,'450{x10(-6)} = %&nbsp;J'); chk('Q15b square',10e3*20e-6,2,'20{x10(-6)} = %&nbsp;J'); sq=squares(f,300,740,80,20,10); W=area(f,300,750)*1e-3; true(f'Q15b rule counts {sq} up to 740 cm3, 95 printed; true additional work {W-36:.2f} J',abs(sq-95)<=3 and 'about 95 squares' in S68 and abs(W-36-19)<.1 and 17<.2*sq<21); true(f'Q15b whole area {W:.1f} J in 53 to 57',53<W<57 and '53 to 57&nbsp;J' in S68); true('Q15 X and Y on the curve',f(300)==200 and f(750)==80 and 'f=lambda v:60000/v' in S68)
n=.015/.044; v=n*R*K(-78)/pa; w=pa*(v-.015/1560); e=.015*5.7e5; chk('Q16a n',n,3,'0.0440 = %&nbsp;mol'); chk('Q16a V',v*1e3,2,'= %{x10(-3)}&nbsp;m<sup>3</sup> {M}; volume of solid'); chk('Q16a solid',.015/1560*1e6,1,'1560 = %{x10(-6)}'); chk('Q16a work',round(w,-1),0,'5.47{x10(-3)} = %&nbsp;J'); chk('Q16a energy',e,0,'5.7{x10(5)} = %&nbsp;J'); chk('Q16a %',w/e*100,0,'so only about %¤ does'); true('Q16a below a quarter',w/e<.25)
chk('Challenge a',4.5/5,2,"'<i>p</i><sub>1</sub> = %<i>p</i>"); chk('Challenge c 21',.9**21,3,'<sup>21</sup> = %'); chk('Challenge c 22',.9**22,3,'<sup>22</sup> = %'); true('Challenge c least',min(s for s in range(99) if .9**s<.1)==22 and 'so 22 strokes' in S68); p=pa*.9**100; chk('Challenge d p',p,2,'<sup>100</sup> = %&nbsp;Pa'); chk('Challenge d N/V',p/k/293/1e20,1,"' = %'+x10(20)")
print('differences in this section:', bad); total += bad


# ===================== 6.9 The kinetic theory model
print('\n===== 6.9 The kinetic theory model')
import math, re
bad=0
def text(h):
    h=re.sub(r"si\('([^']*)'\)",lambda m:m[1],h)
    for _ in range(3): h=re.sub(r"\{(?:f610_rt\()?fr\(\s*f?(['\"])((?:(?!\1).)*)\1\s*,\s*f?(['\"])((?:(?!\3).)*)\3\s*\)\)?\}",r'(\2)/(\4)',h)
    h=re.sub(r'\{x10\((-?\d+)\)\}',lambda m:'e'+m[1],h)
    for a,b in (('{M}',''),('{V69}','m s-1'),('{MV69}','kg m s-1'),('{V610}','m s-1'),('{KM610}','kg mol-1'),('{SQ610}','m2 s-2'),('{CR69}','crms'),('{CR610}','crms'),('{CQ69}','crms2'),('{CQ610}','crms2'),('&nbsp;',' '),('&ensp;',' '),('&emsp;',' '),(' × 10<sup>−','e-'),(' × 10<sup>','e'),('−','-')): h=h.replace(a,b)
    return re.sub(r'\s+',' ',re.sub('<[^>]+>','',h))
def of(k):
    r=[s for s in SRC if k in s]; assert len(r)==1,(k,len(r)); return r[0]
def chk(name,calc,sf,shown,where):
    """The value is rounded to sf figures here, then its printed form (shown, with {} for the number) must be in the text."""
    global bad
    r=f'{calc:.{sf-1}e}'; e=int(r.split('e')[1])
    if 'e#' in shown: s=shown.replace('{}e#',f'{float(r.split("e")[0]):.{sf-1}f}e{e}')
    else: s=shown.replace('{}',f'{float(r):.{max(0,sf-1-e)}f}')
    ok=s in where; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, looked for "{s}"')
def true(name,cond):
    global bad
    bad+=not cond; print(f'{"ok  " if cond else "DIFF"} {name}')
def mc(name,s,right,wrong,tail=''):
    """wrong holds the value of each mistake: together with the right one they must account for all four options."""
    global bad
    o=re.search(r'mcq\(\[(.*?)\]\)',s)[1]; o=[(float(v),t.strip()) for v,t in re.findall(r"f?'(-?[\d.]+(?:e-?\d+)?)([^']*)'",o)]
    key=re.search(r"f'([A-D]) ",s[s.index('mcq('):])[1]; near=lambda a,b:abs(a-float(f'{b:.2g}'))<1e-9*abs(a)
    if not isinstance(right,tuple): right=(right,None); wrong=[(w,None) for w in wrong]
    fit=lambda p,q:near(p[0],q[0]) and (q[1] is None or q[1] in p[1])
    hit=['ABCD'[i] for i,v in enumerate(o) if fit(v,right)]; rest=[v for v in o if not fit(v,right)]
    ok=len(o)==4 and hit==[key] and len(wrong)==3 and all(sum(fit(v,w) for w in wrong)==1 for v in rest)
    bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name}: right {right}, options {o}, matching {hit}, key {key}, mistakes {wrong}')
k,R,NA=1.38e-23,8.31,6.02e23
D=src('defs_69.py'); BK=text(src('body_69.py')); AN=text(src('ans_69.py'))
# src() may return the whole chapter, so the exercise ends at the next line that starts at the left margin
SRC=[text(s) for s in re.split(r'\n    q\(',re.split(r'\n(?=\S)',D[D.index('def x6I'):])[0])[1:]]
true('15 questions',len(SRC)==15)
# worked examples
c=[300,400,500,600,700]; ms=sum(v*v for v in c)/5
chk('Ex 1 mean square',ms,3,'= {}e# m2 s-2',BK); chk('Ex 1 rms',ms**.5,3,'= {} m s-1',BK); chk('Ex 1 mean',sum(c)/5,3,'mean speed is {} m s-1',BK)
m,v,l=4.7e-26,500,.25; dp=-m*v-m*v; t=2*l/v
chk('Ex 2 momentum',dp,2,'= {}e# kg m s-1',BK); chk('Ex 2 time',t,2,'= {}e# s',BK); chk('Ex 2 force on molecule',dp/t,2,'= {}e# N',BK); chk('Ex 2 force on wall',-dp/t,2,'force on wall = {}e# N',BK)
true('Ex 2 about 10^23 molecules in a few litres of air',.5e23<1.01e5*4e-3/(k*293)<2e23)
chk('Ex 3 pressure',6.5e23*4.65e-26*510**2/(3*.025),3,'= {}e# Pa',BK)
# derivation, followed numerically for random molecules in a box
import random
rn=random.Random(1); L,A,mm=.3,.02,5e-26; vs=[[rn.gauss(0,300) for _ in range(3)] for _ in range(200000)]
F=sum((2*mm*abs(x))/(2*L/abs(x)) for x,_,_ in vs); cr2=sum(x*x+y*y+z*z for x,y,z in vs)/len(vs)
true('Derivation: force ÷ area = Nm crms2 / 3V to 1%',abs(F/A/(len(vs)*mm*cr2/(3*L*A))-1)<.01)
# exercise
s=of('Tiny droplets'); true('Droplets key A',"f'A " in s and "['It is made of particles that move at random.'" in s)
s=of('Four molecules'); u=[1,1,3,5]; mc('Rms of four',s,(sum(a*a for a in u)/4)**.5,[sum(u)/4,sum(a*a for a in u)**.5,sum(a*a for a in u)/4])
s=of('A cylindrical gas bottle'); Nm,r,LL,cc=2.,.7,1.9,3.; true_f=Nm*cc**2/(3*math.pi*r*r*LL)*math.pi*r*r
opt=[Nm*cc**2/LL,Nm*cc**2/(3*LL),Nm*cc**2/(3*math.pi*r*r),Nm*cc**2/(3*math.pi*r*r*LL)]
true('Bottle: only B equals the force',[abs(o-true_f)<1e-12 for o in opt]==[False,True,False,False] and "f'B " in s)
true('Bottle: printed options in that order',re.search(r'mcq\(\[(.*?)\]\)',s)[1].replace("f'",'').replace("'",'')=='fr(Nmcrms2,L),fr(Nmcrms2,3L),fr(Nmcrms2,3πr2),fr(Nmcrms2,3πr2L)')
s=of('Which statement is an assumption'); true('Assumption key C',"f'C " in s and re.findall(r"'([^']*)'",re.search(r'mcq\(\[(.*?)\]\)',s)[1])[2].startswith('There are no forces between the molecules except'))
s=of('angle of 35°'); q=5.3e-26*480; th=math.radians(35)
mc('Angle',s,(2*q*math.cos(th),'away'),[(2*q*math.sin(th),'away'),(2*q*math.sin(th),'parallel'),(2*q*math.cos(th),'towards')]); chk('Angle value',2*q*math.cos(th),2,'35° = {}e# kg m s-1',s)
s=of('contains 1.9e25'); pr,V,N,mk=1.95e6,.04,1.9e25,1.39e-25; c2=3*pr*V/(N*mk)
chk('Krypton mean square',c2,3,'= {}e# m2 s-2',s); chk('Krypton rms',c2**.5,3,'crms = {} m s-1',s); chk('Krypton rms 2 sf',c2**.5,2,'accept {} m s-1',s); fac=.6*.95**2; chk('Krypton factor',fac,4,'= {} . New',s); chk('Krypton new pressure',fac*pr,3,'= {}e# Pa',s); chk('Krypton new pressure, 2 sf',fac*pr,2,'accept {}e# Pa',s)
s=of('twice as many molecules as before'); v2=.5**.5; true('Tank: half the kelvin temperature divides two factors by √2, so the pressure halves',abs((v2*v2)*2-1)<1e-12 and 'half its temperature in kelvin' in s and '√2 × √2 = 2' in s)
s=of('A teacher models'); d=.25e-3*(1.6+2.4); f=50*d
chk('Ball momentum',d,2,'= {}e# kg m s-1',s); chk('Ball force',f,2,'= {} N, upwards',s); chk('Ball force on pan',f,2,'{} N downwards',s)
s=of('A student tries to derive'); true('Derivation answers',all(x in s for x in ('-mc - mc = -2mc','(2L)/(c)','+(mc2)/(L)','(Nmcrms2)/(3V)')))
r_=.7; true('Challenge: 2mc cos θ over 2r cos θ / c is mc²/r; area × r = 3V',all(abs(2*3*5*math.cos(a)/(2*r_*math.cos(a)/5)-3*25/r_)<1e-9 for a in (.1,.6,1.2)) and abs(4*math.pi*r_**3-3*(4/3*math.pi*r_**3))<1e-12)
print('differences in this section:', bad); total += bad


# ===================== 6.10 Molecular speeds, kinetic energy and temperature
print('\n===== 6.10 Molecular speeds, kinetic energy and temperature')
import math, re
bad=0
def text(h):
    h=re.sub(r"si\('([^']*)'\)",lambda m:m[1],h)
    for _ in range(3): h=re.sub(r"\{(?:f610_rt\()?fr\(\s*f?(['\"])((?:(?!\1).)*)\1\s*,\s*f?(['\"])((?:(?!\3).)*)\3\s*\)\)?\}",r'(\2)/(\4)',h)
    h=re.sub(r'\{x10\((-?\d+)\)\}',lambda m:'e'+m[1],h)
    for a,b in (('{M}',''),('{V69}','m s-1'),('{MV69}','kg m s-1'),('{V610}','m s-1'),('{KM610}','kg mol-1'),('{SQ610}','m2 s-2'),('{CR69}','crms'),('{CR610}','crms'),('{CQ69}','crms2'),('{CQ610}','crms2'),('&nbsp;',' '),('&ensp;',' '),('&emsp;',' '),(' × 10<sup>−','e-'),(' × 10<sup>','e'),('−','-')): h=h.replace(a,b)
    return re.sub(r'\s+',' ',re.sub('<[^>]+>','',h))
def of(k):
    r=[s for s in SRC if k in s]; assert len(r)==1,(k,len(r)); return r[0]
def chk(name,calc,sf,shown,where):
    """The value is rounded to sf figures here, then its printed form (shown, with {} for the number) must be in the text."""
    global bad
    r=f'{calc:.{sf-1}e}'; e=int(r.split('e')[1])
    if 'e#' in shown: s=shown.replace('{}e#',f'{float(r.split("e")[0]):.{sf-1}f}e{e}')
    else: s=shown.replace('{}',f'{float(r):.{max(0,sf-1-e)}f}')
    ok=s in where; bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, looked for "{s}"')
def true(name,cond):
    global bad
    bad+=not cond; print(f'{"ok  " if cond else "DIFF"} {name}')
def mc(name,s,right,wrong,tail=''):
    """wrong holds the value of each mistake: together with the right one they must account for all four options."""
    global bad
    o=re.search(r'mcq\(\[(.*?)\]\)',s)[1]; o=[(float(v),t.strip()) for v,t in re.findall(r"f?'(-?[\d.]+(?:e-?\d+)?)([^']*)'",o)]
    key=re.search(r"f'([A-D]) ",s[s.index('mcq('):])[1]; near=lambda a,b:abs(a-float(f'{b:.2g}'))<1e-9*abs(a)
    if not isinstance(right,tuple): right=(right,None); wrong=[(w,None) for w in wrong]
    fit=lambda p,q:near(p[0],q[0]) and (q[1] is None or q[1] in p[1])
    hit=['ABCD'[i] for i,v in enumerate(o) if fit(v,right)]; rest=[v for v in o if not fit(v,right)]
    ok=len(o)==4 and hit==[key] and len(wrong)==3 and all(sum(fit(v,w) for w in wrong)==1 for v in rest)
    bad+=not ok; print(f'{"ok  " if ok else "DIFF"} {name}: right {right}, options {o}, matching {hit}, key {key}, mistakes {wrong}')
k,R,NA=1.38e-23,8.31,6.02e23
D=src('defs_610.py'); BK=text(src('body_610.py')); AN=text(src('ans_610.py'))
# src() may return the whole chapter, so the exercise ends at the next line that starts at the left margin
SRC=[text(s) for s in re.split(r'\n    q\(',re.split(r'\n(?=\S)',D[D.index('def x6J'):])[0])[1:]]
true('14 questions',len(SRC)==14)
# worked examples and values in the text
m=.028/NA; a=(3*k*293/m)**.5; b=(3*R*293/.028)**.5
chk('Ex 1 mass',m,3,'= {}e# kg',BK); chk('Ex 1 rms, k route',a,3,'= {} m s-1',BK); chk('Ex 1 rms, R route',b,3,'= {} m s-1',BK)
chk('Slip: k with molar mass',(3*k*293/.028)**.5,1,'such as {}e# m s-1',BK); chk('Slip: R with molecular mass',(3*R*293/m)**.5,1,'you get {}e# m s-1',BK)
H,He=[(3*R*293/M)**.5 for M in (.002,.004)]; true('Hydrogen and helium between about 1000 and 2000 m s-1, others hundreds',1000<He<H<2000 and 'between about 1000 and 2000 m s-1' in BK and all(100<(3*R*293/M)**.5<1000 for M in (.016,.018,.02,.028,.032,.04,.044)))
T=.016*680**2/(3*R); chk('Ex 2 T',T,3,'= {} K',BK); chk('Ex 2 Celsius',T-273,2,'- 273 = {} °C',BK)
chk('Ex 3 rms',(3*1.01e5/1.84)**.5,3,'= {} m s-1',BK)
T=290*1.25**2; chk('Ex 4 factor',1.25**2,5,'T × {}',BK); chk('Ex 4 T',T,3,'= {} K',BK); true('Ex 4 Celsius 180',round(T-273)==180 and '= 180 °C' in BK); chk('Ex 4 change',T-290,3,'= {} K',BK)
chk('Ex 5 ratio',(.032/.018)**.5,3,'= {}',BK)
U=1.5*.25*R*100; W=.25*R*100; chk('Ex 6 internal energy',U,3,'= {} J',BK); chk('Ex 6 work',W,3,'= {} J',BK); true('Ex 6 total 520',abs(U+W-520)<1 and '312 + 208 = 520 J' in BK)
chk('Graph: 3 times T',3**.5,2,'√3 = {} times',BK)
# exercise
s=of('compressed slowly to one third'); o=re.findall(r"'(mean kinetic[^']*)'",s); true('Compression: only B',[('kinetic energy unchanged' in x and 'density × 3' in x) for x in o]==[False,True,False,False] and "f'B " in s)
s=of('increases by 20%'); mc('Volume increase',s,100*(1.2**2-1),[100*(1.2**.5-1),20,2*20]); chk('Root of 1.20',1.2**.5,4,'({})',s)
s=of('mass of a neon atom'); x=k*310/3.35e-26; mc('Neon mean square',s,3*x,[x,2*x,6*x]); chk('Neon value',3*x,2,'= {}e# m2 s-2',s)
s=of('Gas X is 2.0'); mc('Total kinetic energy ratio',s,2*300/(3*400),[2*27/(3*127),2/3,300/400])
s=of('multiplied by √2'); true('√2: only rms speed',"f'D " in s and s.index("the rms speed of the molecules'")>s.index("the pressure of the gas'"))
s=of('Neutrons for'); E=1.5*k*110; c=(2*E/1.675e-27)**.5; lam=6.63e-34/(1.675e-27*c)
chk('Neutron energy',E,3,'= {}e# J',s); chk('Neutron eV',E/1.6e-19,2,'= {} eV',s); chk('Neutron rms',c,3,'= {} m s-1',s); true('Neutron: about 1600',round(c,-2)==1600 and 'about 1600' in s); chk('Neutron wavelength',lam,2,'= {}e# m',s)
s=of('Sulfur hexafluoride'); c=(3*1.01e5/6.1)**.5; mm=.146/NA; T=mm*c*c/(3*k)
chk('SF6 rms',c,3,'= {} m s-1',s); chk('SF6 mass',mm,4,'= {}e# kg',s); chk('SF6 mass in the substitution',mm,4,'({}e# ×',s); chk('SF6 mean square',c*c,4,'× {}e#)',s); chk('SF6 T from the printed factors',float(f'{mm:.3e}')*float(f'{c*c:.3e}')/(3*k),3,'= {} K',s); chk('SF6 T',T,3,'= {} K',s); chk('SF6 Celsius',T-273,2,'= {} °C',s); true('SF6 T from R agrees',abs(.146*c*c/(3*R)-T)<1)
s=of('atmosphere of Titan'); mm=.028/NA; c=(3*k*150/mm)**.5; lim=2600/6; big=3*R*150/lim**2
chk('Titan mass',mm,3,'= {}e# kg',s); chk('Titan rms',c,3,'= {} m s-1',s); true('Titan rms from R agrees',round((3*R*150/.028)**.5)==round(c)); chk('Titan limit',lim,3,'= {} m s-1',s); chk('Titan molar mass',big,2,'= {} kg mol-1',s); true('Titan loses methane only',.016<big<.028 and 'lose methane but not nitrogen' in s)
s=of('halogen lamp'); T=298*1.6**2; chk('Lamp factor',1.6**2,3,'= {} times',s); chk('Lamp T',T,3,'= {} K',s); chk('Lamp change',T-298,3,'298 = {} K',s); chk('Lamp pressure ratio',T/298,3,'ratio is {}',s); true('Lamp wrong value 40',25*1.6==40)
s=of('contains 0.80 mol of neon'); e=1.5*k*60; n=.8*NA; W=.8*R*60
chk('Neon speed ratio',(350/290)**.5,3,'= {} ',s); chk('Neon atoms',n,3,'or {}e# atoms',s); chk('Neon internal energy',1.5*.8*R*60,3,'= {} J',s); true('Neon routes within 597 to 600',597<=n*e<=600 and 597<=4.82e23*1.24e-21<=600); chk('Neon work',W,3,'= {} J',s); chk('Neon total',1.5*.8*R*60+W,3,'= {} J',s); true('Neon total: rounded routes within 995 to 1000',all(995<=a+b<=1000 for a in (597,598,600) for b in (398.9,399)) and 'accept 995 to 1000 J' in s)
s=of('A sealed container of volume'); N=.35*NA; E=7.2e-21; P=2*N*E/(3*4e-3); mm=9.8e-3/N; T=E/(1.5*k)
chk('Sealed N',N,3,'= {}e#',s); chk('Sealed N, 4 sf',N,4,'2 × {}e#',s); chk('Sealed pressure',P,2,'= {}e# Pa',s); chk('Sealed T',T,3,'T = {} K',s); true('Sealed: nRT/V agrees',abs(.35*R*T/4e-3/P-1)<.01); chk('Sealed molecule',mm,3,'= {}e# kg',s); chk('Sealed rms',(2*E/mm)**.5,3,'= {} m s-1',s); chk('Sealed rms, 2 sf',(2*E/mm)**.5,2,'accept {} m s-1',s); chk('Sealed rms from rounded N',(2*E*2.11e23/9.8e-3)**.5,3,'or {} m s-1 from N = 2.11e23',s)
s=of('Bromine is'); mm=.16/NA; c=(3*k*293/mm)**.5; chk('Bromine mass',mm,3,'= {}e# kg',s); chk('Bromine rms',c,3,'= {} m s-1',s); chk('Bromine time',.5/c,2,'= {}e# s',s)
s=of('timing them'); d0=src('defs_610.py'); peak=lambda tp:max((x/100 for x in range(50,1001)),key=lambda t:(tp/t)**4*math.exp(2-2*(tp/t)**2))
true('Drawn curves peak at 3.0 and 2.0 ms, heights 6 and 9 units','cv(3,6,C)' in d0 and 'cv(2,9,R610)' in d0 and peak(3)==3 and peak(2)==2)
area=lambda tp,h:sum(h*(tp/t)**4*math.exp(2-2*(tp/t)**2)*.01 for t in (x/100 for x in range(10,20000)))
true('Both curves enclose the same number of molecules',abs(area(3,6)/area(2,9)-1)<.01)
f=(630/280)**.5; chk('TOF speed',1.5/3e-3,3,'= {} m s-1',s); chk('TOF factor',f,2,'= {} ',s); chk('TOF new time',3/f,2,'= {} ms',s); chk('TOF mass ratio',(4.5/3)**2,3,'= {} ',s); true('TOF ranges for ±0.1 ms',480<=1.5/3.1e-3 and 1.5/2.9e-3<=520 and 2.1<=(4.5/3.1)**2 and (4.5/2.9)**2<2.45)
s=of('two gases, heated'); x,y=1.5*.06*R*38,1.5*.075*R*40; chk('Gas X',x,3,'= {} J',s); chk('Gas Y',y,3,'= {} J',s); true('Only Y matches the energy supplied',abs(y/37.5-1)<.01 and x/48<.7 and 'Y has molecules that are single atoms' in s); chk('Gas X per mole',48/(.06*38),2,'= {} J',s); chk('Gas X per mole, 3 sf',48/(.06*38),3,'but {} for X',s); chk('Gas Y per mole',37.5/(.075*40),3,': {} for Y',s); chk('Molar value for single atoms',1.5*R,3,'(3/2)R = {} ',s)
r=(22/20)**.5; n=math.log10(90/9.8)/math.log10(1.049)
chk('Challenge ratio',r,4,'= {}',AN); chk('Challenge log',math.log10(90/9.8),3,'x = {} ÷',AN); chk('Challenge log 1.049',math.log10(1.049),5,'÷ {} =',AN); chk('Challenge walls from the printed line',.963/.020775,3,'= {},',AN); chk('Challenge walls',n,3,'= {},',AN); true('Challenge 47 walls',math.ceil(n)==47==math.ceil(math.log(90/9.8)/math.log(r)) and '47 walls' in AN); chk('Challenge uranium',(352/349)**.5,5,'= {}',AN)
print('differences in this section:', bad); total += bad


# ===================== Mixed exercise
print('\n===== Mixed exercise')
import math, re
bad=0
S=src('back.py'); O=src('ans_open.py')+src('opener.py')
g=9.81; R=8.31; k=1.38e-23; e=1.60e-19; K=lambda t:t+273
def chk(name,calc,dp,text,where=None):
    # text holds % where the printed value must stand, so a changed digit in the book is not found
    global bad
    v=f'{calc+math.copysign(1e-9,calc):.{dp}f}'.replace('-','−'); ok=text.replace('%',v,1).replace('¤','%') in (where or S); bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: calculated {calc:.6g}, looked for {re.sub("<[^>]+>|&[a-z]+;"," ",text.replace("%",v,1).replace("¤","%"))}')
def true(name,c):
    global bad; bad+=not c; print(f'{"ok  " if c else "DIFF"} {name}')
def mc(name,start,opts,right,wrong,tol=.02):
    global bad
    near=lambda a,b:abs(a-b)<=tol*abs(b)+1e-12
    hit=[x for x in 'ABCD' if near(opts[x],right)]; key=re.search(r"<b>([A-D])</b> \{M\}",S[S.index(start):])[1]
    ok=hit==[key] and all(near(opts[x],v) for x,v in wrong.items()) and sorted([*wrong,*hit])==list('ABCD'); bad+=not ok
    print(f'{"ok  " if ok else "DIFF"} {name}: correct {hit}, key printed {key}, mistakes reproduced {sorted(wrong)}')
def options(start):
    # the four printed options of a numerical question, read from the source
    t=S[S.index(start):]; t=t[t.index('mcq(['):]; t=t[:t.index('])')]
    return dict(zip('ABCD',[float(x) for x in re.findall(r"'([0-9.]+)(?:&nbsp;[a-zA-Z]+)?'",t)]))
def fit(P):
    n=len(P); mx=sum(a for a,_ in P)/n; my=sum(b for _,b in P)/n
    m=sum((a-mx)*(b-my) for a,b in P)/sum((a-mx)**2 for a,_ in P); return m,my-m*mx
print('Prior knowledge check')
chk('horizontal',25*math.sin(math.radians(35)),0,'sin 35° = %&nbsp;N',O); chk('vertical',25*math.cos(math.radians(35)),1,'20&nbsp;N (%)',O)
chk('acceleration',6/1.5,1,'6.0 ÷ 1.5 = %&nbsp;',O); a=6/1.5; chk('kinetic energy by v² = 2as',.5*1.5*2*a*2,0,'6.0 × 2.0 = %&nbsp;J',O)
chk('spring',5/.04,0,'5.0 ÷ 0.040 = %&nbsp;',O); chk('period',1/50,3,'1 ÷ 50 = %&nbsp;s',O); true('heater energy',12*3*5*60==10800 and '1.1 × 10<sup>4</sup>&nbsp;J (10&nbsp;800&nbsp;J)' in O)
chk('pressure',60/.02/1e3,1,'0.020 = % × 10<sup>3</sup>&nbsp;Pa',O); chk('kelvin',K(27),0,'27 + 273 = %&nbsp;K',O)
print('Mixed 1 to 5')
m,l,A=.2,1.3,.05; w=math.sqrt(g/l)
E=lambda t:m*g*l*(1-math.cos(t)); extra=2*E(A/l)/l
opts={'A':0,'B':m*g*A*A/2/l/l,'C':m*g*A*A/l/l,'D':m*g*A/l}
true('1 options as printed',"mcq(['zero',fr('<i>mgA</i><sup>2</sup>','2<i>l</i><sup>2</sup>'),fr('<i>mgA</i><sup>2</sup>','<i>l</i><sup>2</sup>'),fr('<i>mgA</i>','<i>l</i>')])" in S)
mc('1 tension minus weight, from energy','The bob of a simple pendulum has mass',opts,extra,{'A':0,'B':.5*m*(w*A)**2/l,'D':m*w*w*A})
o=options('A fixed mass of an ideal gas expands'); mc('2 rms ratio','A fixed mass of an ideal gas expands',o,math.sqrt(3/4),{'A':math.sqrt(1/4),'B':.75**2,'C':3/4})
f=lambda m,k:math.sqrt(k/m)/2/math.pi; ke=lambda m,k,A:.5*m*(2*math.pi*f(m,k)*A)**2
rf,re_=f(4,9)/f(1,9),ke(4,9,.1)/ke(1,9,.1); W={'one quarter of the original':.25,'one half of the original':.5,'the same as before':1,'four times the original':4}
rows=re.findall(r"\['<b>([A-D])</b>','([^']+)','([^']+)'\]",S); hit=[x for x,p_,q_ in rows if abs(W[p_]-rf)<1e-9 and abs(W[q_]-re_)<1e-9]
true(f'3 resonance rows: correct {hit}',len(rows)==4 and hit==['C'] and "f'<b>C</b> {M} With very light damping" in S)
true('3 mistakes: halved speed with old mass; four times mass with old speed',W['one quarter of the original']==.5**2 and W['four times the original']==4)
n,p=1e20,3.2e3; kT=p/n/e; mc('4 plasma eV','A plasma is a gas of charged',options('A plasma is a gas of charged'),1.5*kT,{'A':.5*kT,'B':kT,'D':3*kT})
chk('4 kT',p/n/1e-17,1,'= %{x10(-17)}&nbsp;J, which is 200&nbsp;eV'); chk('4 energy',1.5*p/n/1e-17,1,'<i>kT</i> = %{x10(-17)}&nbsp;J = 300&nbsp;eV')
q_=1.5*.5*R; mc('5 argon time','A sealed, rigid container holds 0.50',options('A sealed, rigid container holds 0.50'),q_*40/12,{'A':.5*R*40/12,'C':3*.5*R*40/12,'D':q_*333/12},.03); chk('5 energy',q_*40,0,'8.31 × 40 = %&nbsp;J')
print('Mixed 6 fan')
w=2*math.pi*(24/360)*60; chk('a angle',math.radians(24),3,'= %&nbsp;rad {M}'); chk('a',w,1,'{fr("1","60")} = %&nbsp;'); chk('b',.02*w*w*.5,1,'{M} = %&nbsp;N {M}')
ks=5.5*g/.015; chk('d k',ks/1e3,1,'"0.015")} = %{x10(3)}&nbsp;'); chk('d natural',math.sqrt(ks/5.5)/2/math.pi,1,'√(<i>k</i>/<i>m</i>) = %&nbsp;Hz'); chk('d driving',w/2/math.pi,1,'25.1 ÷ 2π = %&nbsp;Hz')
print('Mixed 7 steam')
Q=.2*3900*(65-5); L_=2.26e6+4200*(100-65); ms=Q/L_; chk('b energy',Q/1e4,2,'3900 × 60 = %{x10(4)}&nbsp;J'); chk('b cooling',4200*35/1e5,2,'4200 × 35 = %{x10(5)}&nbsp;J'); chk('b total',L_/1e6,2,'f"%{x10(6)}")} ='); chk('b mass',ms,4,'= %&nbsp;kg {M}.<br><b>c</b>')
chk('c moles',ms/.018,2,'0.018 = %&nbsp;mol'); chk('c volume',ms/.018*R*K(100)/1.01e5,3,'{M} = %&nbsp;m<sup>3</sup> {M}'); chk('c volume from 0.019',.019/.018*R*K(100)/1.01e5,3,'(%&nbsp;m<sup>3</sup> from 0.019')
chk('d percentage',ms/.2*100,1,'÷ 0.20 = %¤ {M}'); chk('d 10%',.1*.2,3,'10% is %&nbsp;kg'.replace('10%','10¤')); chk('d margin',(.02/ms-1)*100,0,'only about %¤ more')
print('Mixed 8 robot'); chk('b',30*2.5**2/1.2,0,'÷ 1.2 = %&nbsp;N'); true('b slips',30*2.5**2/1.2>120)
print('Mixed 9 classroom'); N=1e5*210/(k*293); true('a total = N(3/2)kT',abs(N*1.5*k*293/(1.5*1e5*210)-1)<1e-9); chk('a',1.5*1e5*210/1e7,0,'× 210 = %{x10(7)}&nbsp;J'); chk('a volume',10*7*3,0,'10 × 7 × 3 = %&nbsp;m')
true('b total unchanged',abs((1e5*210/(k*278))*1.5*k*278-(1e5*210/(k*293))*1.5*k*293)<1)
print('Mixed 10 train')
T=23.7/20; chk('a T',T,3,'÷ 20 = %&nbsp;s'); chk('a l',g*T*T/4/math.pi**2,3,'4π<sup>2</sup> = %&nbsp;m {M}'); v=math.sqrt(240*g*math.tan(math.radians(7.8))); chk('c',v,1,'tan 7.8°) = %&nbsp;'); chk('c more',v,2,'(%) {M}')
true('e normal to floor along the strap',abs(math.degrees(math.atan(18**2/(240*g)))-7.8)<.1)
print('Mixed 11 absolute zero')
P=eval(re.search(r'fb_P=(\[.*?\])\n',S)[1]); mb,cb=fit(P); lines=[tuple(map(float,x)) for x in re.findall(r"\((\.\d+),([\d.]+),0,100,",S)]
true(f'line of best fit drawn {lines[0]}, calculated {mb:.4f}, {cb:.2f}',abs(lines[0][0]-mb)<2e-4 and abs(lines[0][1]-cb)<.05)
ends=[(a,b+s) for a,b in P for s in (-1,1)]; ok=[]
for a,b in ends:
    for c,d in ends:
        if c>a:
            m_=(d-b)/(c-a); c_=b-m_*a
            if all(abs(m_*x+c_-y)<=1+1e-9 for x,y in P): ok.append((m_,c_))
ms_=max(ok); true(f'steepest line drawn {lines[1]}, calculated {ms_[0]:.4f}, {ms_[1]:.2f}',abs(lines[1][0]-ms_[0])<2e-4 and abs(lines[1][1]-ms_[1])<.05)
at=lambda L,x:L[0]*x+L[1]; chk('b at 0',at(lines[0],0),1,'(0, %) and'); chk('b at 100',at(lines[0],100),0,'(100, %.0)'); m1=(128-94.3)/100; chk('b gradient',m1,3,'"100")} = %&nbsp;'); z1=-94.3/m1; chk('b zero',z1,0,'÷ 0.337 = %&nbsp;°C')
chk('c at 100',at(lines[1],100),1,'{fr("% − 93.3","100")}'); m2=(129.1-93.3)/100; chk('c gradient',m2,3,'= %&nbsp;{si("kPa °C^-1")}, so'); z2=-93.3/m2; chk('c zero',z2,0,'÷ 0.358 = %&nbsp;°C'); chk('c uncertainty',round(z2)-round(z1),0,'280 − 261 = %, or'); true('d −273 inside',z1-20<-273<z1+20)
half=[-(94.3+i)/((128+j-94.3-i)/100) for i in (-.5,.5) for j in (-.5,.5)]; true(f'b accepted range covers half-square readings {min(half):.0f} to {max(half):.0f}',-290<=min(half) and max(half)<=-270)
air=lambda t,f:101*(K(t)/(1+f*K(t)/293))/(293/(1+f)); a0,b0=fit([(x,air(x,.02)) for x,_ in P]); a1,b1=fit([(x,air(x,0)) for x,_ in P]); true(f'e model of air in the tube: gradient {a0:.4f} below {a1:.4f}, zero {-b0/a0:.0f} below {-b1/a1:.0f}',a0<a1 and -b0/a0<-b1/a1)
print('Mixed 12 rope')
T=2*math.pi*math.sqrt(4/g); chk('a T',T,2,'4.0 ÷ 9.81) = %&nbsp;s'); chk('a quarter',T/4,1,'one quarter of a period: %&nbsp;s'); h=4-4*math.cos(math.radians(60)); chk('c h',h,1,'cos 60° = %&nbsp;m'); v=math.sqrt(2*g*h); chk('c v',v,2,'× 2.0) = %&nbsp;')
F=60*g+60*v*v/4; chk('d',F/1e3,1,'÷ 4.0 = %{x10(3)}&nbsp;N'); chk('e limit',100*g,0,'100 × 9.81 = %&nbsp;N'); chk('e mass',100*g/(F/60),0,'(2 × 9.81) = %&nbsp;kg')
true('e tension the same for any length',all(abs(60*g+60*2*g*(x/2)/x-F)<1e-6 for x in (3,4,6)))
print('Mixed 13 ball')
p,A,m,V=1.02e5,2e-4,.0165,1e-2; x=1e-4; dp=p*V/(V+A*x)-p; true('a small x',abs(dp/(-p*A*x/V)-1)<1e-4); ac=dp*A/m; w2=-ac/x; chk('c ω²',w2,1,'= %&nbsp;{si("rad^2 s^-2")}'); chk('c T',2*math.pi/math.sqrt(w2),2,'√24.7 = %&nbsp;s'); T2=2*math.pi/math.sqrt(1.4*w2); chk('d measured period, fast compression of air',T2,2,'The measured period is %&nbsp;s')
print('Mixed 14 rod')
D=eval(re.search(r'fb_D=(\[.*?\])\n',S)[1]); true('table matches the plotted data',all(f"'{a:.3f}','{b:.1f}'" in S for a,b in D)); true('given rows',all(f"'{b/10:.2f}','{1/a:.2f}'" in S for a,b in D[:4]))
chk('b T5',D[4][1]/10,2,'<i>T</i> = %&nbsp;s and 1/<i>d</i> = 5.00'); chk('b T6',D[5][1]/10,2,'<i>T</i> = %&nbsp;s and 1/<i>d</i> = 6.25'); chk('b 1/d',1/D[5][0],2,'1/<i>d</i> = %&nbsp;{si("m^-1")} {M}')
G,c=fit([(1/a,b/10) for a,b in D]); true(f'line drawn {G:.4f}, {c:.4f}',f'(.{round(G*1e4)},−.{abs(round(c*1e4)):04d},'.replace('−','-') in S); chk('d gradient from the triangle',(3.74-.62)/5,3,'{M} = %&nbsp;m&nbsp;s'); true('d triangle on the line',abs(G*6+c-3.74)<.01 and abs(G+c-.62)<.01)
gg=lambda G:4*math.pi**2*.6**2*.8/3/G**2; chk('d g',gg(.624),1,'0.624<sup>2</sup>")} = %&nbsp;'); true(f'd accepted range {gg(.64):.2f} to {gg(.61):.2f}',9.2<=gg(.64) and gg(.61)<=10.2)
I=.6**2/12; tq=g*D[0][0]**2/4/.8; true('given equation agrees with torque on the rod',abs(2*math.pi*math.sqrt(I/tq)-2*math.pi*.6/.5*math.sqrt(.8/3/g))<1e-9)
uL,uh=.001/.6*100,.001/.8*100; chk('e L',uL,2,'in <i>L</i>, %¤'); chk('e h',uh+1e-6,2,'in <i>h</i>, %¤'); pc=2*2+2*uL+uh; chk('e total',pc,1,'{M} = %¤ {M}'); chk('e absolute',pc/100*gg(.624),1,'× 9.7 = ±%&nbsp;'); true('e range includes 9.81',9.3<=9.81<=10.1 and '9.3 to 10.1' in S)
print('differences in this section:', bad); total += bad


print('\ntotal differences:', total)
raise SystemExit(1 if total else 0)
