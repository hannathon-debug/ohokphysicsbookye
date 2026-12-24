import math, os, pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]; os.chdir(ROOT)  # fonts load from ROOT/node_modules
from playwright.sync_api import sync_playwright
C='#0f7173'; L='#dcecec'; 
def nuc(A,Z,S): return f'<span class="nuc"><span class="az"><b>{A}</b><b>{Z}</b></span><span>{S}</span></span>'
def fr(a,b): return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'
def x10(n): return f'&nbsp;×&nbsp;10<sup>{str(n).replace("-","−")}</sup>'
CK=' C&nbsp;kg<sup>−1</sup>'
NUBAR='<span class="bar">ν</span><sub>e</sub>'
B=[]
def add(h,cls=''): B.append(f'<div class="blk {cls}">{h}</div>')
def sec(n,t): add(f'<div class="sec"><span class="pill">{n}</span><span class="st">{t}</span></div>','kwn')
def p(h): add(f'<p>{h}</p>')
def key(h,note=''): add(note+f'<div class="key"><span class="sq"></span><div>{h}</div></div>')
def note(kind,h):
    c=' x' if kind=='Examiner report' else ''
    return f'<div class="note{c}"><span class="nl{c}">{kind}</span> {h}</div>'
def pill(t,n): return f'<div class="exh"><span class="pill">{t}</span><span class="circ">{n}</span></div>'
exn=0
def ex(q,steps,side='',fig=''):
    global exn; exn+=1
    add(pill('Example',exn)+f'{fig}<div class="q">{q}</div>','kwn')
    w='';a=''
    for i,(s,n) in enumerate(steps):
        w+=f'<div class="s" data-k="{i if n else ""}"><span>{s}</span></div>'
        if n: a+=f'<div class="ann" data-k="{i}">{n}</div>'
    add(f'<div class="ex"><div class="work">{w}</div><div class="anns">{a}{side}</div></div>')
qn=0;cur='';K={};CNT={}
def exercise(n):
    global qn,cur; qn=0;cur=n
    add(pill('Exercise',n),'kwn')
def Q(h,tag='',hint='',m=None,k=None):
    global qn; qn+=1;CNT[cur]=qn
    if k: K[k]=f'{cur} Q{qn}'
    t=f'<span class="tag {"star" if "*" in tag else "r"}">{tag}</span>' if tag else ''
    mk=f'<span class="mk">({m} mark{"s" if m>1 else ""})</span>' if m else ''
    add(f'{hint}<div class="ques">{t}<b class="qn">{qn}</b><div class="qb">{h}{mk}</div></div>')
def parts(l,cols=1):
    o=''
    for i,x in enumerate(l):
        t,m=(x if isinstance(x,tuple) else (x,None))
        o+=f'<div><b>{"abcdefghij"[i]}</b><span>{t}</span>'+(f'<em>({m} mark{"s" if m>1 else ""})</em>' if m else '')+'</div>'
    return f'<div class="parts c{cols}">{o}</div>'
def mcq(l): return '<div class="parts mc">'+''.join(f'<div><b>{"ABCD"[i]}</b><span>{x}</span></div>' for i,x in enumerate(l))+'</div>'
def challenge(h): add(f'<div class="chal"><span class="pill">Challenge</span><div>{h}</div></div>')

# ---------- figures
def f_open():
    import random; random.seed(7)
    o='<svg viewBox="0 0 794 642" class="full"><defs><radialGradient id="g" cx="50%" cy="55%"><stop offset="0" stop-color="#2b5f73"/><stop offset="1" stop-color="#0a1c2b"/></radialGradient></defs><rect width="794" height="642" fill="url(#g)"/>'
    cx,cy=215,225
    for i in range(26):
        a=random.uniform(-3.1,3.1); r=random.uniform(150,165)
        x,y=cx+r*math.cos(a),cy+r*math.sin(a)
        o+=f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}" stroke="#e8f6f7" stroke-width="{random.uniform(2,4.5):.1f}" stroke-linecap="round" opacity="{random.uniform(.35,.85):.2f}"/>'
    for i in range(9):
        x,y=random.uniform(0,794),random.uniform(0,642);pt=f'M{x:.0f} {y:.0f}';a=random.uniform(0,6)
        for j in range(14):
            a+=random.uniform(-.5,.5);x+=22*math.cos(a);y+=22*math.sin(a);pt+=f' L{x:.0f} {y:.0f}'
        o+=f'<path d="{pt}" stroke="#bfe3e8" fill="none" stroke-width="1.1" opacity=".45"/>'
    return o+f'<circle cx="{cx}" cy="{cy}" r="7" fill="#f4c95d"/></svg>'
def f_atom():
    o='<svg viewBox="0 0 330 190" width="330"><circle cx="105" cy="95" r="52" class="dash"/><circle cx="105" cy="95" r="84" class="dash"/>'
    pos=[(98,88,'p'),(112,90,'n'),(105,102,'p'),(92,100,'n'),(118,103,'n'),(104,80,'n'),(108,94,'p')]
    for x,y,k in pos: o+=f'<circle cx="{x}" cy="{y}" r="8.5" fill="{"#d9534f" if k=="p" else "#8d99a6"}" stroke="#fff"/>'
    for x,y in [(105,43),(105,147),(178,53)]: o+=f'<circle cx="{x}" cy="{y}" r="5" fill="#2a6fbb"/>'
    for (x,y,tx,ty,t) in [(184,51,222,44,'electron'),(126,100,222,96,'nucleus')]: o+=f'<line x1="{x}" y1="{y}" x2="{tx-5}" y2="{ty-4}" stroke="#333" stroke-width=".9"/><text x="{tx}" y="{ty}">{t}</text>'
    o+='<circle cx="229" cy="122" r="6" fill="#d9534f"/><text x="242" y="126">proton</text><circle cx="229" cy="142" r="6" fill="#8d99a6"/><text x="242" y="146">neutron</text>'
    return o+'</svg>'
def st(r): 
    b=1.9; return math.exp(-2*b*(r-.5))-math.exp(-b*(r-.5))
def f_force(labels=True,el=True,pts=None):
    X=lambda r:60+r*92; Y=lambda f:112-f*300
    P=[(r/100) for r in range(41,401,3)]
    path='M'+' L'.join(f'{X(r):.1f} {Y(st(r)):.1f}' for r in P if Y(st(r))>12)
    o=f'<svg viewBox="0 0 470 228" width="405"><line x1="60" y1="8" x2="60" y2="220" class="ax"/><line x1="60" y1="112" x2="440" y2="112" class="ax"/>'
    if pts is None:
        for r in (1,2,3,4): o+=f'<line x1="{X(r)}" y1="109" x2="{X(r)}" y2="115" class="ax"/><text x="{X(r)}" y="129" text-anchor="middle">{r}</text>'
        o+=f'<line x1="{X(.5)}" y1="109" x2="{X(.5)}" y2="115" class="ax"/><text x="{X(.5)-4}" y="127" text-anchor="end">0.5</text>'
    o+=f'<path d="{path}" fill="none" stroke="{C}" stroke-width="2.6"/>'
    if el:
        pe='M'+' L'.join(f'{X(r):.1f} {112-9/r**1.1:.1f}' for r in [.2+.05*i for i in range(77)])
        o+=f'<path d="{pe}" fill="none" stroke="#d9534f" stroke-width="1.8" stroke-dasharray="6 4"/><text x="250" y="84" fill="#b3322e">electrostatic force (two protons)</text>'
        o+=f'<text x="190" y="176" fill="{C}">strong nuclear force</text>'
    if pts:
        for r,n in pts: o+=f'<line x1="{X(r)}" y1="106" x2="{X(r)}" y2="118" class="ax"/><text x="{X(r)+(-4 if r==.5 else 0)+ (14 if r==.5 else 0)}" y="{102}" text-anchor="middle" font-weight="600">{n}</text>'
    o+='<text x="54" y="16" text-anchor="end">force</text><text x="66" y="24" class="sm">repulsive</text><text x="66" y="216" class="sm">attractive</text><text x="54" y="116" text-anchor="end">0</text>'
    o+=f'<text x="440" y="{146}" text-anchor="end">separation{" / fm" if pts is None else ""}</text></svg>'
    return o
def f_beta():
    X=lambda e:50+e*170; Y=lambda n:150-n
    N=lambda e: 185*math.sqrt(max(e,0)*(e+1.02))*(1.7-e)**2*(e+.51)/1.55 if e<=1.7 else 0
    es=[i*1.7/80 for i in range(81)]; mx=max(map(N,es))
    path='M'+' L'.join(f'{X(e):.1f} {Y(N(e)/mx*115):.1f}' for e in es)
    o=f'<svg viewBox="0 0 390 195" width="390"><line x1="50" y1="20" x2="50" y2="150" class="ax"/><line x1="50" y1="150" x2="375" y2="150" class="ax"/><path d="{path}" fill="none" stroke="{C}" stroke-width="2.4"/>'
    for e in (0,.5,1,1.5): o+=f'<line x1="{X(e)}" y1="150" x2="{X(e)}" y2="154" class="ax"/><text x="{X(e)}" y="167" text-anchor="middle">{e:g}</text>'
    o+=f'<line x1="{X(1.7)}" y1="148" x2="{X(1.7)}" y2="126" stroke="#555"/><text x="{X(1.7)}" y="120" text-anchor="middle">1.7 MeV</text>'
    return o+'<text x="375" y="186" text-anchor="end">kinetic energy of β⁻ particle / MeV</text><text x="56" y="18">number of β⁻ particles</text></svg>'

# ================= symbols
def ab(x): return f'<span class="bar">{x}</span>'
EM='e<sup>−</sup>';EP='e<sup>+</sup>';NE='ν<sub>e</sub>';NM='ν<sub>μ</sub>';NEB=NUBAR;NMB='<span class="bar">ν</span><sub>μ</sub>'
WM='W<sup>−</sup>';WP='W<sup>+</sup>';PIP='π<sup>+</sup>';PIM='π<sup>−</sup>';PI0='π<sup>0</sup>';KP='K<sup>+</sup>';KM='K<sup>−</sup>';K0='K<sup>0</sup>';L0='Λ<sup>0</sup>';MUM='μ<sup>−</sup>';MUP='μ<sup>+</sup>';BM='β<sup>−</sup>';BP='β<sup>+</sup>'
UB,DB,SB,PB=ab('u'),ab('d'),ab('s'),ab('p');K0B='<span class="bar">K</span><sup>0</sup>'
EK='<i>E</i><sub>k(max)</sub>';HF='<i>hf</i>';PH='<i>φ</i>';LAM='<i>λ</i>';VS='<i>V</i><sub>s</sub>'
kgm=' kg&nbsp;m&nbsp;s<sup>−1</sup>';ms=' m&nbsp;s<sup>−1</sup>'
def eq(h): return f'<div class="eq">{h}</div>'
def sk(m): return f' <span class="mk in" style="white-space:nowrap">({m} mark{"s" if m>1 else ""})</span>'
def tb(head,rows,cls='t'): return f'<table class="{cls}"><tr>'+''.join(f'<th>{x}</th>' for x in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in rows)+'</table>'
# ================= figures
def sv(x,y,t,a='middle',cl='',f=None): return f'<text x="{x}" y="{y}" text-anchor="{a}" class="{cl}"{f" fill={chr(34)}{f}{chr(34)}" if f else ""}>{t}</text>'
def up(b,s): return f'{b}<tspan dy="-5" font-size=".72em">{s}</tspan>'
def nu(bar,s): return ('<tspan text-decoration="overline">ν</tspan>' if bar else 'ν')+f'<tspan dy="3" font-size=".7em">{s}</tspan>'
def feyn(li,lo,x,right,kind,w=220,cap=''):
    def ln(x1,y1,x2,y2):
        mx,my=(x1+x2)/2,(y1+y2)/2;a=math.degrees(math.atan2(y2-y1,x2-x1))
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#222" stroke-width="1.7"/><path d="M-6 -4.5 L4 0 L-6 4.5" transform="translate({mx} {my}) rotate({a:.0f})" fill="none" stroke="#222" stroke-width="1.7"/>'
    o=f'<svg class="fy" viewBox="0 0 250 200" width="{w}">'+ln(35,170,78,110)+ln(78,110,35,38)+sv(28,186,li)+sv(28,30,lo)
    pts=' '.join(f'{78+i*.9:.1f},{110-(i*.9)*.27+5*math.sin(i*.9/84.6*math.pi*10):.1f}' for i in range(95))
    o+=f'<polyline points="{pts}" fill="none" stroke="{C}" stroke-width="2"/>'+sv(118,80,x,f=C)
    if kind=='decay': o+=ln(163,87,196,32)+ln(163,87,226,68)+sv(200,24,right[0])+sv(238,66,right[1])
    else: o+=ln(210,170,163,87)+ln(163,87,205,32)+sv(217,186,right[0])+sv(212,24,right[1])
    return o+'</svg>'
def row(*f): return '<div class="frow">'+''.join(f'<div>{a}<span>{b}</span></div>' for a,b in f)+'</div>'
E1,E2=up('e','−'),up('e','+')
fbm=lambda w=150:feyn('n','p',up('W','−'),[E1,nu(1,'e')],'decay',w)
fbp=lambda w=150:feyn('p','n',up('W','+'),[E2,nu(0,'e')],'decay',w)
fec=lambda w=150:feyn('p','n',up('W','+'),[E1,nu(0,'e')],'sc',w)
def fep(w=150):
    # W- goes from the electron (right, lower vertex) to the proton (left, upper vertex)
    o=feyn('p','n',up('W','−'),[E1,nu(0,'e')],'sc',w)
    ln=lambda x1,y1,x2,y2:f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#222" stroke-width="1.7"/><path d="M-6 -4.5 L4 0 L-6 4.5" transform="translate({(x1+x2)/2} {(y1+y2)/2}) rotate({math.degrees(math.atan2(y2-y1,x2-x1)):.0f})" fill="none" stroke="#222" stroke-width="1.7"/>'
    pts=' '.join(f'{78+i*.9:.1f},{87+(i*.9)*.27+5*math.sin(i*.9/84.6*math.pi*10):.1f}' for i in range(95))
    return f'<svg class="fy" viewBox="0 0 250 200" width="{w}">'+ln(35,170,78,87)+ln(78,87,35,38)+ln(210,170,163,110)+ln(163,110,205,32)+sv(28,186,'p')+sv(28,30,'n')+sv(217,186,E1)+sv(212,24,nu(0,'e'))+f'<polyline points="{pts}" fill="none" stroke="{C}" stroke-width="2"/>'+sv(128,78,up('W','−'),f=C)+'</svg>'
fqm=lambda w=150:feyn('d','u',up('W','−'),[E1,nu(1,'e')],'decay',w)
fqp=lambda w=150:feyn('u','d',up('W','+'),[E2,nu(0,'e')],'decay',w)
fem=lambda w=150:feyn(E1,E1,'γ',[E1,E1],'sc',w)
def f_tree():
    def bx(x,y,w,t,s,f=L): return f'<rect x="{x}" y="{y}" width="{w}" height="42" rx="6" fill="{f}" stroke="{C}"/>'+sv(x+w/2,y+17,t)+sv(x+w/2,y+33,s,cl='sm')
    o='<svg viewBox="0 0 640 205" width="640">'
    for a in ['M320 47 V62 H170 V78','M320 47 V62 H510 V78','M170 120 V136 H80 V152','M170 120 V136 H265 V152']: o+=f'<path d="{a}" fill="none" stroke="#555"/>'
    return o+bx(230,5,180,'Particles of matter','and their antiparticles')+bx(40,78,260,'Hadrons','feel the strong interaction; made of quarks')+bx(380,78,258,'Leptons','no strong interaction; not made of quarks')+bx(2,152,160,'Baryons','three quarks: p, n')+bx(178,152,190,'Mesons','quark and antiquark: π, K')+sv(510,145,'electron, muon, neutrinos')+'</svg>'
def f_ek(q=False):
    X=lambda f:60+f*24;Y=lambda k:205-(k+4.5)*17
    o='<svg viewBox="0 0 440 235" width="430">'
    if q:
        o='<svg viewBox="0 0 440 235" width="430">';Y=lambda k:195-k*28
        for i in range(0,31): o+=f'<line x1="{X(i/2)}" y1="{Y(6)}" x2="{X(i/2)}" y2="{Y(0)}" stroke="#ccd8d8" stroke-width="{1 if i%2==0 else .5}"/>'
        for i in range(0,25): o+=f'<line x1="{X(0)}" y1="{Y(i/4)}" x2="{X(15)}" y2="{Y(i/4)}" stroke="#ccd8d8" stroke-width="{1 if i%4==0 else .5}"/>'
        for i in range(0,15,2): o+=sv(X(i),Y(0)+15,i)
        for i in range(0,7): o+=sv(X(0)-8,Y(i)+4,i,'end')
        o+=f'<line x1="{X(6)}" y1="{Y(0)}" x2="{X(14)}" y2="{Y(5.304)}" stroke="{C}" stroke-width="2.4"/>'
        o+=f'<path d="M{X(0)} {Y(6)} V{Y(0)} H{X(15)}" class="ax" fill="none"/>'
        return o+sv(X(15),Y(0)+32,'frequency / 10¹⁴ Hz','end')+sv(X(0)-2,Y(6)-8,'maximum kinetic energy / 10⁻¹⁹ J','start')+'</svg>'
    o+=f'<line x1="{X(0)}" y1="15" x2="{X(0)}" y2="215" class="ax"/><line x1="{X(0)}" y1="{Y(0)}" x2="{X(15)}" y2="{Y(0)}" class="ax"/>'
    o+=f'<line x1="{X(0)}" y1="{Y(-4)}" x2="{X(6)}" y2="{Y(0)}" stroke="{C}" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="{X(6)}" y1="{Y(0)}" x2="{X(14)}" y2="{Y(5.33)}" stroke="{C}" stroke-width="2.6"/>'
    o+=sv(X(0)-8,Y(-4)+4,'−φ','end')+sv(X(6)+6,Y(0)+18,'threshold frequency','start')+sv(X(10.7),Y(2.2),'gradient = h','start',f=C)
    return o+sv(X(0)+8,24,'maximum kinetic energy','start')+sv(X(15),Y(0)-8,'f','end')+'</svg>'
def f_iv():
    o='<svg viewBox="0 0 330 185" width="330"><line x1="130" y1="12" x2="130" y2="158" class="ax"/><line x1="15" y1="150" x2="315" y2="150" class="ax"/>'
    o+=f'<path d="M60 150 C95 146 105 95 130 78 C160 58 190 52 315 52" fill="none" stroke="{C}" stroke-width="2.4"/><path d="M60 150 C98 148 108 124 130 114 C160 103 190 101 315 101" fill="none" stroke="#d9534f" stroke-width="1.8" stroke-dasharray="6 4"/>'
    return o+sv(60,168,'−V')+f'<text x="68" y="172" font-size="9">s</text>'+sv(312,44,'higher intensity','end',f=C)+sv(312,93,'lower intensity','end',f='#b3322e')+sv(137,20,'current','start')+sv(315,168,'pd','end')+'</svg>'
def f_levels(ls,w=300,arrows=(),title='energy / eV'):
    o=f'<svg viewBox="0 0 300 {ls[-1][2]+22}" width="{w}">'+sv(286,12,title,'end','sm')
    for n,e,y in ls: o+=f'<line x1="62" y1="{y}" x2="238" y2="{y}" stroke="{C}" stroke-width="2"/>'+sv(54,y+4,n,'end')+sv(246,y+4,e,'start')
    for x,y1,y2,t in arrows: o+=f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2-7}" stroke="#b3322e" stroke-width="1.5"/><path d="M{x-4} {y2-8} L{x} {y2-1} L{x+4} {y2-8} Z" fill="#b3322e"/>'+sv(x+6,(y1+y2)/2+4,t,'start',f='#b3322e')
    return o+'</svg>'
HL=[('ionised','0',26),('n = 5','−0.54',44),('n = 4','−0.85',62),('n = 3','−1.51',86),('n = 2','−3.40',122),('n = 1','−13.6',200)]
def f_rings(a,w=130):
    o=f'<svg viewBox="0 0 150 150" width="{w}"><circle cx="75" cy="75" r="73" fill="#0d1f1c"/><circle cx="75" cy="75" r="6" fill="#c9f7dc"/>'
    for r in a: o+=f'<circle cx="75" cy="75" r="{r}" fill="none" stroke="#7fe3ae" stroke-width="5" opacity=".9"/>'
    return o+'</svg>'

ANS={}
M='<b class="m">(1)</b>'
def q(h,ans,star=False,m=None): 
    Q(h,'A*' if star else 'E',m=m); ANS.setdefault(cur,[]).append(ans)
def rep(h): return note('Examiner report',h)
def f_bar(rows):
    o='<svg viewBox="0 0 270 190" width="250"><line x1="45" y1="15" x2="45" y2="150" class="ax"/><line x1="45" y1="150" x2="260" y2="150" class="ax"/>'
    for v in range(0,81,20): o+=sv(38,154-v*1.45,v,'end')+f'<line x1="42" y1="{150-v*1.45}" x2="45" y2="{150-v*1.45}" class="ax"/>'
    for i,(a,v) in enumerate(rows): o+=f'<rect x="{75+i*62}" y="{150-v*1.45}" width="28" height="{v*1.45}" fill="{C}"/>'+sv(89+i*62,145-v*1.45,f'{v}%')+sv(89+i*62,166,a)
    return o+sv(150,184,'nucleon number')+sv(50,10,'abundance / %','start')+'</svg>'
def f_ringq(w=150):
    return f'<svg viewBox="0 0 150 150" width="{w}"><circle cx="75" cy="75" r="73" fill="#0d1f1c"/><circle cx="75" cy="75" r="6" fill="#c9f7dc"/><circle cx="75" cy="75" r="30" fill="none" stroke="#7fe3ae" stroke-width="6"/><circle cx="75" cy="75" r="54" fill="none" stroke="#7fe3ae" stroke-width="6"/>'+''.join(f'<circle cx="{x}" cy="75" r="3" fill="#fff" stroke="#000"/><text x="{x+14 if t=='R' else x}" y="{79 if t=='R' else 66}" fill="#fff" text-anchor="middle" font-weight="600">{t}</text>' for x,t in ((45,'R'),(117,'S')))+'</svg>'
def feynq(li,lo,x,right,kind='decay',w=170,arrow=0):
    # a label of None is an empty box for the student to fill in; arrow=1 or -1 draws the exchange particle level, with an arrow beside it pointing right or left
    yl,yr=(100,100) if arrow else (110,87)
    def ln(x1,y1,x2,y2):
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#222" stroke-width="1.7"/><path d="M-6 -4.5 L4 0 L-6 4.5" transform="translate({(x1+x2)/2} {(y1+y2)/2}) rotate({math.degrees(math.atan2(y2-y1,x2-x1)):.0f})" fill="none" stroke="#222" stroke-width="1.7"/>'
    def lb(x,y,t,f=None): return sv(x,y,t,f=f) if t else f'<rect x="{min(x,223)-25}" y="{y-21}" width="50" height="30" rx="3" fill="#fff" stroke="#777" stroke-dasharray="4 3"/>'
    pts=' '.join(f'{78+i*.9:.1f},{yl+(yr-yl)*i/94+5*math.sin(i*.9/84.6*math.pi*10):.1f}' for i in range(95))
    o=f'<svg class="fy" viewBox="0 0 250 200" width="{w}">'+ln(35,170,78,yl)+ln(78,yl,35,38)+f'<polyline points="{pts}" fill="none" stroke="{C}" stroke-width="2"/>'
    if arrow:
        a,b=(100,141) if arrow>0 else (141,100)
        o+=f'<line x1="{a}" y1="120" x2="{b}" y2="120" stroke="{C}" stroke-width="1.6"/><path d="M{b-7*arrow} 115 L{b} 120 L{b-7*arrow} 125" fill="none" stroke="{C}" stroke-width="1.6"/>'
    if kind=='decay': o+=ln(163,yr,196,32)+ln(163,yr,226,68)+lb(200,24,right[0])+lb(238,66,right[1])
    else: o+=ln(210,170,163,yr)+ln(163,yr,205,32)+lb(217,186,right[0])+lb(212,24,right[1])
    return o+lb(28,186,li)+lb(28,30,lo)+lb(120,78 if arrow else 80 if x else 74,x,C)+'</svg>'
def ff_grid(X,Y,xr,yr,xt,yt):
    (x0,x1,dx,xf),(y0,y1,dy,yf)=xr,yr
    lab=lambda v,f:f'{round(v,6)+0:{f}}'.replace('-','−')
    o=''
    for i in range(round((x1-x0)/dx*5)+1):
        v=x0+i*dx/5; o+=f'<line x1="{X(v):.1f}" y1="{Y(y0):.1f}" x2="{X(v):.1f}" y2="{Y(y1):.1f}" stroke="{'#c3d2d2' if i%5 else '#93abab'}" stroke-width="{.6 if i%5 else 1.1}"/>'
        if i%5==0: o+=sv(f'{X(v):.1f}',f'{Y(y0)+17:.1f}',lab(v,xf))
    for i in range(round((y1-y0)/dy*5)+1):
        v=y0+i*dy/5; o+=f'<line x1="{X(x0):.1f}" y1="{Y(v):.1f}" x2="{X(x1):.1f}" y2="{Y(v):.1f}" stroke="{'#c3d2d2' if i%5 else '#93abab'}" stroke-width="{.6 if i%5 else 1.1}"/>'
        if i%5==0: o+=sv(f'{X(x0)-7:.1f}',f'{Y(v)+4:.1f}',lab(v,yf),'end')
    o+=f'<line x1="{X(0):.1f}" y1="{Y(y0):.1f}" x2="{X(0):.1f}" y2="{Y(y1):.1f}" class="ax"/><line x1="{X(x0):.1f}" y1="{Y(0):.1f}" x2="{X(x1):.1f}" y2="{Y(0):.1f}" class="ax"/>'
    return o+sv(f'{X(x1):.1f}',f'{Y(y0)+33:.1f}',xt,'end')+sv(f'{X(x0)-28:.1f}',f'{Y(y1)-9:.1f}',yt,'start')
def ff_iv(done=False,w=460):
    X=lambda v:240+v*100; Y=lambda i:235-i*4.2
    def curve(vs,name,col,extra,at):
        # the slope at the pd axis is not zero, so the stopping potential can be read
        s=lambda u:.6*u+1.8*u*u-1.4*u**3
        P=[(v,38*s((v+vs)/(1+vs))) for v in [-vs+i*(1+vs)/40 for i in range(41)]]+[(2,38)]
        d='M'+' L'.join(f'{X(v):.2f} {Y(i):.2f}' for v,i in P)
        return f'<path id="iv{name}" d="{d}" fill="none" stroke="{col}" {extra}/>'+sv(X(at[0]),Y(at[1]),f'metal {name}',at[2],f=col)
    o=f'<svg viewBox="0 0 460 274" width="{w}">'+ff_grid(X,Y,(-2,2,.5,'.1f'),(0,50,10,'g'),'pd / V','current / nA')
    o+=curve(.7,'P',C,'stroke-width="2.4"',(-.12,22,'end'))
    if done: o+=curve(.38,'Q','#b3322e','stroke-width="2" stroke-dasharray="6 3"',(.5,20,'start'))
    return o+'</svg>'
def ff_ek(done=False,w=390):
    X=lambda f:48+f*27; Y=lambda k:137-k*22
    def line(f0,a,b,name,col,extra): return f'<line id="ek{name}" x1="{X(a):.2f}" y1="{Y((a-f0)*.663):.2f}" x2="{X(b):.2f}" y2="{Y((b-f0)*.663):.2f}" stroke="{col}" {extra}/>'
    o=f'<svg viewBox="0 0 390 286" width="{w}">'+ff_grid(X,Y,(0,12,1,'g'),(-5,5,1,'g'),'frequency / 10¹⁴ Hz','maximum kinetic energy / 10⁻¹⁹ J')
    o+=line(4.8,4.8,12,'R',C,'stroke-width="2.4"')+sv(X(12)+5,Y(4.77)+4,'R','start',f=C)
    if done:
        o+=line(4.8,0,4.8,'Rback',C,'stroke-width="1.6" stroke-dasharray="5 4"')
        o+=line(6.76,6.76,12,'S','#b3322e','stroke-width="2.2"')+sv(X(12)+5,Y(3.47)+4,'S','start',f='#b3322e')
    return o+'</svg>'
def ff_screen(kv,rings=True,w=150):
    o=f'<svg viewBox="-8 0 166 150" width="{w}"><circle cx="75" cy="75" r="73" fill="#fff" stroke="#222" stroke-width="1.4"/><circle cx="75" cy="75" r="5" fill="{C}"/>'
    if rings:
        for r in (26,45,64): o+=f'<circle cx="75" cy="75" r="{r*math.sqrt(2/kv):.2f}" fill="none" stroke="{C}" stroke-width="3"/>'
    return o+'</svg>'
def ff_pl(done=False,w=300):
    X=lambda l:44+l*80; Y=lambda p:172-p*60
    z=lambda n,s:f'{n}<tspan font-style="italic">{s}</tspan><tspan dy="3" font-size=".72em">0</tspan>'
    o=f'<svg viewBox="0 0 300 208" width="{w}">'
    for i in range(1,7): o+=f'<line x1="{X(i/2)}" y1="{Y(0)}" x2="{X(i/2)}" y2="{Y(2.5)}" stroke="#c3d2d2"/>'
    for i in range(1,6): o+=f'<line x1="{X(0)}" y1="{Y(i/2)}" x2="{X(3)}" y2="{Y(i/2)}" stroke="#c3d2d2"/>'
    o+=f'<path d="M{X(0)} {Y(2.5)} V{Y(0)} H{X(3)}" class="ax" fill="none"/>'
    for n,t in ((1,''),(2,'2'),(3,'3')): o+=sv(X(n),Y(0)+16,z(t,'λ'))
    for n,t in ((1,''),(2,'2')): o+=sv(X(0)-7,Y(n)+4,z(t,'p'),'end')
    if done: o+='<path id="pl" d="M'+' L'.join(f'{X(l):.2f} {Y(1/l):.2f}' for l in [.41+i*.05 for i in range(52)])+f'" fill="none" stroke="{C}" stroke-width="2.4"/>'
    return o+f'<circle cx="{X(1)}" cy="{Y(1)}" r="4" fill="#222"/>'+sv(X(3),Y(0)+32,'wavelength','end')+sv(X(0)-30,Y(2.5)-8,'photon momentum','start')+'</svg>'
def fg_levels(w=275,done=False):
    o=f'<svg viewBox="0 0 310 212" width="{w}">'+sv(302,14,'energy / eV','end','sm')
    for n,e,y in [('level 4','−0.96',40),('level 3','−1.72',86),('level 2','−3.94',132),('ground','−7.64',192)]:
        gap=n in ('level 2','ground')
        o+=f'<line x1="62" y1="{y}" x2="230" y2="{y}" stroke="{C}" stroke-width="2"/>'+sv(54,y+4,n,'end')
        o+=sv(246,y+4,e,'start',f='#b3322e' if gap else None) if done or not gap else f'<rect x="240" y="{y-13}" width="62" height="26" fill="none" stroke="#666" stroke-dasharray="4 3"/>'
    if done:
        for x,y1,y2,t in [(110,132,192,'X'),(170,132,40,'Y')]:
            s=1 if y2>y1 else -1
            o+=f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2-7*s}" stroke="#b3322e" stroke-width="1.5"/><path d="M{x-4} {y2-8*s} L{x} {y2-s} L{x+4} {y2-8*s} Z" fill="#b3322e"/>'+sv(x+7,y1+27*s+4,t,'start',f='#b3322e')
    return o+'</svg>'
def fg_lamp():
    X=lambda l:58+(l-300)*1.4;Y=lambda i:144-i*1.15
    pk=[(323,24,'P'),(460,16,'Q'),(610,52,'R'),(671,96,'S')]
    o='<svg viewBox="0 0 640 188" width="640">'
    for l in range(300,701,10):
        n=l%50==0
        o+=f'<line x1="{X(l):.1f}" y1="{Y(100)}" x2="{X(l):.1f}" y2="{Y(0)}" stroke="#ccd8d8" stroke-width="{1.2 if n else .5}"/><line x1="{X(l):.1f}" y1="{Y(0)}" x2="{X(l):.1f}" y2="{Y(0)+(8 if n else 4)}" class="ax"/>'
        if n: o+=sv(f'{X(l):.1f}',Y(0)+22,l)
    for i in range(0,101,20): o+=f'<line x1="{X(300)}" y1="{Y(i)}" x2="{X(700)}" y2="{Y(i)}" stroke="#ccd8d8"/>'+sv(X(300)-8,Y(i)+4,i,'end')
    pts=' '.join(f'{X(l/2):.1f},{Y(sum(h*math.exp(-((l/2-c)/1.5)**2) for c,h,_ in pk)):.1f}' for l in range(600,1401))
    o+=f'<path d="M{X(300)} {Y(100)} V{Y(0)} H{X(700)}" class="ax" fill="none"/><polyline points="{pts}" fill="none" stroke="{C}" stroke-width="1.8" stroke-linejoin="round"/>'
    for c,h,t in pk: o+=f'<text x="{X(c)-9:.1f}" y="{Y(h)+8:.1f}" text-anchor="end" font-weight="600">{t}</text>'
    return o+sv(8,14,'intensity / arbitrary units','start')+sv(X(700),Y(0)+38,'wavelength / nm','end')+'</svg>'
def fg_strips(w=640,done=False):
    X=lambda l:20+(l-400)*2
    o=f'<svg viewBox="0 0 640 162" width="{w}">'+sv(20,14,'emission spectrum of the element','start')+f'<rect x="20" y="21" width="600" height="36" fill="#1d2b2b"/><rect x="20" y="103" width="600" height="36" fill="#e6eded" stroke="#222"/>'
    for l in range(400,701,10):
        t=9 if l%50==0 else 5
        o+=f'<path d="M{X(l)} 57 v{t} M{X(l)} 103 v-{t}" class="ax"/>'
        if t==9: o+=sv(X(l),84,l)
    for l in (423,478,553,642):
        o+=f'<line x1="{X(l)}" y1="21" x2="{X(l)}" y2="57" stroke="#fff" stroke-width="2.4"/>'
        if done: o+=f'<line x1="{X(l)}" y1="103" x2="{X(l)}" y2="139" stroke="#111" stroke-width="2.4"/>'
    return o+sv(20,156,'white light after passing through the vapour','start')+sv(620,156,'scale: wavelength / nm','end')+'</svg>'

def x2A():
    exercise('2A')
    add(f'<p class="it">Use the AQA data sheet: <i>m</i><sub>p</sub> = 1.673{x10(-27)} kg and <i>m</i><sub>n</sub> = 1.675{x10(-27)} kg.</p>','kwn')
    q('Which ion has the specific charge of greatest magnitude?'+mcq([nuc(16,8,'O')+'<sup>2−</sup>',nuc(7,3,'Li')+'<sup>+</sup>',nuc(24,12,'Mg')+'<sup>2+</sup>',nuc(9,4,'Be')+'<sup>2+</sup>']),f'<b>D</b> {M} The magnitudes are 1.19, 1.37, 0.80 and 2.12 (all × 10<sup>7</sup>{CK}).',m=1)
    q(f'A nucleus has a specific charge of 4.0{x10(7)}{CK}. What is the ratio of neutrons to protons in this nucleus?'+mcq(['0.42','0.72','1.4','2.4']),f'<b>C</b> {M} Mass per proton in the nucleus = 1.60{x10(-19)} ÷ 4.0{x10(7)} = 4.00{x10(-27)} kg. Neutrons per proton = (4.00 − 1.673) ÷ 1.675 = 1.4.',True,1)
    q(f'A nucleus X has a mass of 6.19{x10(-26)} kg and a specific charge of 4.39{x10(7)}{CK}.'+parts([('Determine the number of neutrons in X.',3),(f'An atom containing nucleus X forms an ion with a specific charge of −2.58{x10(6)}{CK}. Determine the number of electrons in the ion.',3),('Another isotope of the same element has two fewer neutrons than X. Calculate the ratio '+fr('specific charge of its nucleus','specific charge of X')+'.',2)]),
      f'<b>a</b> <i>Q</i> = 6.19{x10(-26)} × 4.39{x10(7)} = 2.72{x10(-18)} C {M}; ÷ 1.60{x10(-19)} = 17 protons {M}; mass of neutrons = 6.19{x10(-26)} − (17 × 1.673{x10(-27)}) = 3.35{x10(-26)} kg, and ÷ 1.675{x10(-27)} = 20 neutrons {M}<br><b>b</b> Ion charge = −2.58{x10(6)} × 6.19{x10(-26)} {M} = −1.60{x10(-19)} C, so one extra electron {M}; 17 + 1 = 18 {M}<br><b>c</b> Charge is the same, so the ratio is the inverse ratio of the masses: 6.19{x10(-26)} ÷ (17<i>m</i><sub>p</sub> + 18<i>m</i><sub>n</sub>) = 6.19 ÷ 5.86 {M} = 1.06 {M}',True)
    q(f'A particle detector records a particle with a kinetic energy of 3.0 MeV and a speed of 1.2{x10(7)}{ms}. Its specific charge is measured as +4.8{x10(7)}{CK}. Identify the particle. Support your answer with calculations.',
      f'<i>E</i><sub>k</sub> = 3.0 × 1.60{x10(-13)} = 4.8{x10(-13)} J {M}; <i>m</i> = 2<i>E</i><sub>k</sub>/<i>v</i>² = 6.7{x10(-27)} kg, which is the mass of 4 nucleons {M}; <i>Q</i> = 4.8{x10(7)} × 6.7{x10(-27)} = 3.2{x10(-19)} C, which is +2<i>e</i> {M}; two protons and two neutrons: an alpha particle {M}',True,4)
    q(f'An atom of {nuc(39,19,"K")} loses one electron.'+parts([('Calculate the specific charge of the ion.',2),(f'A student calculates 4.66{x10(7)}{CK} for the ion. Suggest the mistake that the student made.',1),('Show that ignoring the electrons changes the calculated mass of the ion by less than 0.1%.',2)]),
      f'<b>a</b> <i>m</i> = 19<i>m</i><sub>p</sub> + 20<i>m</i><sub>n</sub> = 6.53{x10(-26)} kg {M}; 1.60{x10(-19)} ÷ 6.53{x10(-26)} = 2.45{x10(6)}{CK} {M}<br><b>b</b> They used the charge of the nucleus, 19<i>e</i>, instead of the charge of the ion {M}.<br><b>c</b> 18 × 9.11{x10(-31)} = 1.64{x10(-29)} kg {M}; ÷ 6.53{x10(-26)} = 0.025%, which is less than 0.1% {M}')
    q(f'{nuc(12,6,"C")} is stable, but {nuc(14,6,"C")} is unstable. In living wood, the ratio of {nuc(14,6,"C")} atoms to {nuc(12,6,"C")} atoms is constant at 1.3{x10(-12)}. A sample from an old wooden tool contains 4.0{x10(22)} atoms of {nuc(12,6,"C")} and 6.5{x10(9)} atoms of {nuc(14,6,"C")}.'+parts([('State what is meant by isotopes.',1),(f'Calculate the number of {nuc(14,6,"C")} atoms in the sample that have decayed since the wood died.',2),(f'In a second tool, the ratio of {nuc(14,6,"C")} atoms to {nuc(12,6,"C")} atoms is 3.9{x10(-13)}. Deduce which tool is older.',2),(f'Explain why the ratio is used, and not just the number of {nuc(14,6,"C")} atoms in the sample.',2)]),
      f'<b>a</b> Atoms with the same number of protons but different numbers of neutrons {M}<br><b>b</b> At the start: 1.3{x10(-12)} × 4.0{x10(22)} = 5.2{x10(10)} atoms {M}; decayed: 5.2{x10(10)} − 6.5{x10(9)} = 4.55{x10(10)} {M}<br><b>c</b> The ratio in the first tool is 6.5{x10(9)} ÷ 4.0{x10(22)} = 1.6{x10(-13)} {M}. This is smaller, so a greater fraction of its {nuc(14,6,"C")} has decayed and the first tool is older {M}.<br><b>d</b> The number of {nuc(14,6,"C")} atoms also depends on the size of the sample {M}. The number of {nuc(12,6,"C")} atoms does not change with time, so it shows how much {nuc(14,6,"C")} there was at the start {M}.')
    q(f'A student makes two claims.<br>&emsp;1&ensp;“The nuclei of two different elements can never have the same specific charge.”<br>&emsp;2&ensp;“Two ions with the same charge, formed from isotopes of one element, must have different specific charges.”<br>Discuss whether each claim is correct. Support your answer with calculations, using nuclides from this list: {nuc(4,2,"He")}, {nuc(16,8,"O")}, {nuc(35,17,"Cl")}, {nuc(37,17,"Cl")}.',
      f'Claim 1 is incorrect {M}: {nuc(4,2,"He")} and {nuc(16,8,"O")} have equal numbers of protons and neutrons, so both nuclei have a specific charge of <i>e</i> ÷ (<i>m</i><sub>p</sub> + <i>m</i><sub>n</sub>) = 4.78{x10(7)}{CK} {M}. Claim 2 is correct {M}: the charge is the same but the isotopes have different numbers of neutrons, so different masses. For example, {nuc(35,17,"Cl")}<sup>−</sup> and {nuc(37,17,"Cl")}<sup>−</sup> have −2.73{x10(6)} and −2.58{x10(6)}{CK} {M}.',True,4)
def x2B():
    exercise('2B')
    q('In a cloud chamber, every track from source X is 3.6 cm long. Source Y produces tracks of two lengths, 3.6 cm and 5.0 cm. All the tracks are made by alpha particles. Which statement is correct?'+mcq(['All the alpha particles from Y have more energy than those from X.','A spark counter 4.5 cm from Y does not spark.','A spark counter 4.5 cm from X sparks, but less often than one 3.0 cm from X.','Y emits alpha particles with two different energies.']),f'<b>D</b> {M} The range depends on the energy. Some particles from Y have the same range as those from X, so A is wrong. The 5.0 cm particles from Y reach 4.5 cm, but none from X do.',True,1)
    q('Which decay produces the nucleus with the greatest specific charge?'+mcq([f'α decay of {nuc(232,90,"Th")}',f'β<sup>−</sup> decay of {nuc(90,38,"Sr")}',f'β<sup>−</sup> decay of {nuc(14,6,"C")}',f'α decay of {nuc(210,84,"Po")}']),f'<b>C</b> {M} The nuclei produced have 3.69, 4.14, 4.78 and 3.80 (all × 10<sup>7</sup>{CK}).',m=1)
    q('<div class="figr s">'+f_force(el=False,pts=[(.3,'P'),(.5,'Q'),(1.6,'R'),(3.7,'S')])+'</div>The graph shows how the strong nuclear force between two <b>neutrons</b> varies with their separation.'+parts([('State approximate separations, in m, at Q and at the point where the force first becomes negligible.',2),('Two neutrons are held at R and then released. Describe and explain their motion until their separation is less than that at Q.',3),('Two <b>protons</b> replace the neutrons. Explain how a graph of the resultant force between the protons would differ from the one shown.',3)]),
      f'<b>a</b> About 0.5{x10(-15)} m {M} and about 3{x10(-15)} m {M}<br><b>b</b> The force is attractive, so they accelerate towards each other {M}. At Q the resultant force is zero, but they are still moving towards each other {M}. Closer than Q the force is repulsive, so they decelerate {M}.<br><b>c</b> There is also an electrostatic repulsion between protons {M}, so the attraction is smaller at every separation and the repulsion greater {M}. The electrostatic force has a long range, so there is still a repulsive force beyond 3 fm {M}.',True)
    q(f'{nuc(208,82,"Pb")} is one of the heaviest stable nuclides. Discuss how the forces between nucleons make this nucleus stable. In your answer you should:<ul class="ul"><li>compare the strong nuclear force with the electrostatic force, including their ranges and the particles they affect</li><li>explain why the nucleus has many more neutrons than protons</li><li>explain why nuclei with many more protons than this are unstable.</li></ul>',
      f'Marked by levels: 5–6 marks for all three bullet points explained clearly with ranges, 3–4 for two explained or three in outline, 1–2 for a few correct facts. Points to include:<br>• Strong nuclear force: acts between all nucleons; attractive to about 3 fm; repulsive below about 0.5 fm, which stops the nucleus collapsing.<br>• Electrostatic force: acts only between protons; always repulsive; long range, so it acts across the whole nucleus.<br>• The attraction between neighbouring nucleons is greater than the repulsion between protons, so the nucleus is held together.<br>• Neutrons add attraction without adding electrostatic repulsion, so a heavy nucleus needs more neutrons than protons.<br>• In a larger nucleus each nucleon is still attracted only by its near neighbours, but each proton is repelled by all the others, so eventually the repulsion wins and the nucleus is unstable, for example to α decay.',True,6)
    q(f'{nuc(232,90,"Th")} decays in several stages to {nuc(224,88,"Ra")}. Only α and β<sup>−</sup> particles are emitted.'+parts([('Determine the number of each type of particle emitted.',3),('Explain why another isotope of thorium must be formed in one of these stages if the first particle emitted is an α particle and the next two are β<sup>−</sup> particles.',2),(f'Write the equation for the β<sup>−</sup> decay of {nuc(228,88,"Ra")} to actinium (Ac).',2)]),
      f'<b>a</b> <i>A</i> falls by 8, so 2 α particles {M}; these alone would give <i>Z</i> = 90 − 4 = 86 {M}; 88 − 86 = 2 β<sup>−</sup> particles {M}<br><b>b</b> <i>Z</i> changes by −2 + 1 + 1 = 0, so the proton number is 90 again, which is thorium {M}. The nucleon number has fallen by 4, so it is a different isotope {M}.<br><b>c</b> {nuc(228,88,"Ra")} → {nuc(228,89,"Ac")} + {nuc(0,"−1","e")} {M} + {NUBAR} {M}',True)
    q(f'<div class="figr s">{f_beta()}</div>The graph shows the distribution of kinetic energies of the β<sup>−</sup> particles from a nuclide.'+parts([('Explain how the graph supports the existence of the antineutrino.',2),('Estimate the energy of the antineutrino emitted with a β<sup>−</sup> particle of the most common kinetic energy.',2),('In 1930 some physicists suggested that energy is not conserved in beta decay. Explain how the antineutrino makes this idea unnecessary, and state one property that made it hard to detect.',2)]),
      f'<b>a</b> The β<sup>−</sup> particles have a range of kinetic energies {M}. Each decay releases the same total energy, so another particle must carry away the rest {M}.<br><b>b</b> Most common kinetic energy is about 0.65 MeV {M}; 1.7 − 0.65 = 1.05 MeV (accept 1.0 to 1.1 MeV) {M}<br><b>c</b> The energies of the β<sup>−</sup> particle and the antineutrino always add up to the same total, so energy is conserved {M}. It has no charge, or almost no mass, or interacts only through the weak interaction {M}.')
    q('A student uses a Geiger counter to investigate a sealed source that emits only alpha particles. The count rates in the table have been corrected for background radiation.'+tb(['distance / cm','1.0','2.0','3.0','3.5','4.0','4.5','5.0'],[['corrected counts per minute','1208','1158','1073','588','30','1','0']])+parts([('Determine the range of the alpha particles in air. Explain how you used the data.',2),('Suggest what the sharp fall between 3.0 cm and 4.0 cm shows about the energies of the alpha particles. Explain your answer.',2),('Suggest how the student could find a more precise value for the range.',1),('Describe how the student could use a spark counter to check the result.',2)]),
      f'<b>a</b> Between about 4.0 and 4.5 cm {M}, because the count rate falls sharply and reaches about zero there {M}.<br><b>b</b> The alpha particles all have nearly the same energy {M}, because they nearly all stop within a small range of distances {M}.<br><b>c</b> Take readings at smaller intervals between 3.0 and 4.5 cm, or count for longer {M}.<br><b>d</b> Start with the source close enough for the counter to spark, then move it away slowly {M}. The range is the distance at which the sparks stop {M}.')
    q(f'{nuc(238,92,"U")} emits an α particle to form a nucleus of thorium (Th), which then emits a β<sup>−</sup> particle.'+parts([(f'Calculate the specific charge of the {nuc(238,92,"U")} nucleus and of the thorium nucleus.',3),('State and explain, without further calculation, whether the β<sup>−</sup> emission increases or decreases the specific charge of the nucleus.',2)]),
      f'<b>a</b> U: 92<i>e</i> ÷ (92<i>m</i><sub>p</sub> + 146<i>m</i><sub>n</sub>) = 3.69{x10(7)}{CK} {M}; the thorium nucleus is {nuc(234,90,"Th")} {M}; 90<i>e</i> ÷ (90<i>m</i><sub>p</sub> + 144<i>m</i><sub>n</sub>) = 3.68{x10(7)}{CK} {M}<br><b>b</b> It increases {M}, because the nucleus gains a proton’s worth of charge while its nucleon number, and so its mass, is almost unchanged {M}.')
    q(f'Radon (Rn) is a radioactive gas that seeps out of rocks. The most common isotope is {nuc(222,86,"Rn")}.'+parts([(f'{nuc(222,86,"Rn")} emits an α particle to form a nucleus of polonium (Po). Write an equation for the decay.',3),(f'At a later stage, {nuc(214,82,"Pb")} decays to {nuc(214,83,"Bi")}. Name the type of decay. Justify your answer using the nucleon numbers and the proton numbers.',2),(f'Rocks also release {nuc(220,86,"Rn")}. Compare the numbers of protons and neutrons in the nuclei of the two isotopes of radon.',2),(f'{nuc(220,86,"Rn")} is also an α emitter. Explain why its decay produces a different isotope of polonium from the one in part <b>a</b>.',1)]),
      f'<b>a</b> {nuc(222,86,"Rn")} → {nuc(218,84,"Po")} + {nuc(4,2,"α")}: α particle with 4 and 2 {M}; polonium with nucleon number 218 {M} and proton number 84 {M}<br><b>b</b> β<sup>−</sup> decay {M}. The nucleon number stays the same (214) and the proton number increases by 1 (82 to 83) {M}.<br><b>c</b> Both nuclei have 86 protons {M}. {nuc(222,86,"Rn")} has 136 neutrons and {nuc(220,86,"Rn")} has 134, so {nuc(222,86,"Rn")} has 2 more neutrons {M}.<br><b>d</b> Both nuclei lose 2 protons, so both form polonium, but the nucleon number is now 220 − 4 = 216, not 218 {M}.')
    q('This question is about changes to nuclei.'+parts([(f'In a reactor, a nucleus absorbs a neutron. The nucleus formed emits a β<sup>−</sup> particle, and the product of that decay then emits an α particle. This leaves a nucleus of {nuc(206,82,"Pb")}. Determine the proton number and the nucleon number of the original nucleus.',2),(f'When α particles hit sodium, this reaction can take place:<br>{nuc(23,11,"Na")} + {nuc(4,2,"He")} → {nuc(26,12,"Mg")} + X<br>Identify particle X. Show your reasoning.',2),('State the change in the number of neutrons, <i>N</i>, and the change in the number of protons, <i>Z</i>, in a nucleus that undergoes (i) α decay and (ii) β<sup>−</sup> decay.',2),(f'{nuc(23,11,"Na")} is the only stable isotope of sodium. {nuc(25,11,"Na")} decays by one of the two types of decay in part <b>c</b>. Deduce which one. Use the ratio of neutrons to protons in your answer.',3)]),
      f'<b>a</b> Work backwards. Before the α decay the nucleus had <i>A</i> = 206 + 4 = 210 and <i>Z</i> = 82 + 2 = 84. Before the β<sup>−</sup> decay it had <i>A</i> = 210 and <i>Z</i> = 84 − 1 = 83 {M}. Absorbing a neutron adds 1 to <i>A</i> only, so the original nucleus had <i>Z</i> = 83 and <i>A</i> = 210 − 1 = 209 {M}<br><b>b</b> Nucleon number: 23 + 4 − 26 = 1; proton number: 11 + 2 − 12 = 1 {M}. X is a proton (a {nuc(1,1,"H")} nucleus) {M}.<br><b>c</b> (i) <i>N</i> decreases by 2 and <i>Z</i> decreases by 2 {M}. (ii) <i>N</i> decreases by 1 and <i>Z</i> increases by 1 {M}.<br><b>d</b> {nuc(25,11,"Na")} is neutron-rich: its ratio of neutrons to protons is 14 ÷ 11 = 1.27, which is higher than 12 ÷ 11 = 1.09 for the stable isotope {M}. It undergoes β<sup>−</sup> decay {M}, because a neutron changes into a proton, which lowers the ratio (to 13 ÷ 12 = 1.08) {M}. Paper 2 June 2022 Q6.4 gave no mark for “too many neutrons”: write “neutron-rich” or “a high ratio of neutrons to protons”.',True)
def x2C():
    exercise('2C')
    add('<p class="it">Use the rest energies on the AQA data sheet.</p>','kwn')
    q('A proton and an antiproton, both effectively at rest, annihilate to produce two photons. What is the minimum frequency of each photon?'+mcq([f'1.13{x10(23)} Hz',f'2.26{x10(23)} Hz',f'4.53{x10(23)} Hz',f'1.42{x10(36)} Hz']),f'<b>B</b> {M} Each photon has the rest energy of one proton: 938.257 × 1.60{x10(-13)} ÷ 6.63{x10(-34)}.',True,1)
    q('What is the maximum wavelength of a photon that can produce a proton–antiproton pair?'+mcq([f'3.3{x10(-16)} m',f'6.6{x10(-16)} m',f'1.3{x10(-15)} m',f'2.6{x10(-15)} m']),f'<b>B</b> {M} The photon needs the rest energy of both particles: {LAM} = <i>hc</i> ÷ (2 × 1.50{x10(-10)} J).',True,1)
    q('Four gamma photons are detected near a source of positrons. Assume that the two photons from an annihilation have equal energies.'+tb(['Photon','P','Q','R','S'],[['Energy',f'7.1{x10(-14)} J',f'8.0{x10(-14)} J','0.43 MeV','0.60 MeV']])+parts([('Deduce which of the photons could have been produced directly by the annihilation of a positron and an electron.',3),('Explain why the energy you used in part <b>a</b> is a minimum value.',1),('Explain why two photons are produced when a slow positron is annihilated, and why they travel in opposite directions.',3)]),
      f'<b>a</b> Rest energy of an electron = 0.510999 MeV = 8.2{x10(-14)} J {M}; two photons share the rest energy of two particles, so each has at least this energy {M}; only S (0.60 MeV) does {M}<br><b>b</b> The particles may also have kinetic energy, which adds to the energy of the photons {M}.<br><b>c</b> Momentum is conserved {M} and the total momentum before is about zero {M}. One photon would have momentum, so there must be two with equal and opposite momentum {M}.',True)
    q('A photon of energy 5.00 MeV passes close to a nucleus and produces an electron–positron pair.'+parts([('Calculate the wavelength of the photon.',2),('Calculate the total kinetic energy of the pair. Assume that the nucleus gains no kinetic energy.',2),('A few moments later, two gamma photons, each of energy 0.51 MeV, are detected nearby. Explain where they came from.',2),('Explain why a photon of energy 0.90 MeV could not have caused this event.',1)]),
      f'<b>a</b> <i>E</i> = 8.0{x10(-13)} J {M}; {LAM} = <i>hc</i>/<i>E</i> = 2.49{x10(-13)} m {M}<br><b>b</b> 5.00 − (2 × 0.510999) {M} = 3.98 MeV {M}<br><b>c</b> The positron slows down and meets an electron {M}. They annihilate and produce two photons, each with the rest energy of one particle {M}.<br><b>d</b> At least 2 × 0.510999 = 1.02 MeV is needed to provide the rest energy of both particles {M}.')
    q('A laser emits light of wavelength 650 nm with a power of 2.5 mW.'+parts([('Calculate the number of photons emitted per second.',3),('The laser is replaced by one that emits light of wavelength 450 nm with the same power. State and explain the effect on the number of photons emitted per second.',2)]),
      f'<b>a</b> Photon energy = <i>hc</i>/{LAM} {M} = 3.06{x10(-19)} J {M}; 2.5{x10(-3)} ÷ 3.06{x10(-19)} = 8.2{x10(15)} {M}<br><b>b</b> Each photon has more energy, because its wavelength is shorter {M}. The energy per second is the same, so fewer photons are emitted per second (0.69 times as many) {M}.',True)
    q(f'A neutral pion at rest decays into two photons: {PI0} → γ + γ.'+parts([('Calculate the wavelength of each photon.',3),('Explain why the two photons must have the same energy.',2)]),
      f'<b>a</b> Energy of each photon = 134.972 ÷ 2 = 67.5 MeV {M} = 1.08{x10(-11)} J {M}; {LAM} = 1.84{x10(-14)} m {M}<br><b>b</b> The pion has no momentum, so the photons must have momenta of equal size in opposite directions {M}. Photons with the same momentum have the same wavelength ({LAM} = <i>h</i>/<i>p</i>), and so the same energy {M}.',True)
    q(f'In a PET scan, a patient is given a tracer that emits positrons. Detectors on opposite sides of the patient record pairs of gamma photons.'+parts([('Explain how the pairs of photons are produced.',2),('One detector records a photon 0.40 ns before the opposite detector records the other. Calculate how far the annihilation took place from the midpoint between the detectors.',3),('Detectors ignore single photons that do not arrive as part of a pair. Suggest why.',1)]),
      f'<b>a</b> Each positron meets an electron in the body {M} and they annihilate, producing two gamma photons {M}.<br><b>b</b> Difference in distance travelled = 3.00{x10(8)} × 0.40{x10(-9)} {M} = 0.12 m {M}; the point is half of this from the midpoint: 0.060 m {M}<br><b>c</b> A single photon may not have come from an annihilation, or its position cannot be found from one detection {M}.',True)
    q(f'A neutral pion at rest can also decay by {PI0} → {EM} + {EP} + γ. In one decay the photon has an energy of 60.0 MeV.'+parts([(f'Calculate the total kinetic energy of the {EM} and {EP}.',2),('The energy of this decay later appears as further gamma photons. Explain how.',2)]),
      f'<b>a</b> 134.972 − 60.0 − (2 × 0.510999) {M} = 74.0 MeV {M}<br><b>b</b> The positron is annihilated {M} when it meets an electron, producing two gamma photons {M}.')
    q(f'A neutral kaon at rest decays into three neutral pions: {K0} → {PI0} + {PI0} + {PI0}. Each pion then decays into two photons: {PI0} → γ + γ.'+parts([('Determine the total rest energy of the particles present before the kaon decays, after the kaon has decayed, and after all three pions have decayed.',2),('Calculate the difference between the first two totals in part <b>a</b>. State what becomes of this energy.',2),('A student says: “The total energy of the six photons is equal to the total rest energy of the three pions.” Explain why the student is wrong, and state the correct total.',2),(f'The rest energy of a particle is proportional to its mass. List these particles in order of increasing mass: {K0}, {MUM}, p, {PIP}, {PI0}. Then calculate the ratio '+fr(f'mass of {K0}','mass of an electron')+'.',2)]),
      f'<b>a</b> Before: 497.762 MeV; after the kaon decays: 3 × 134.972 = 404.916 MeV {M}. After the pions decay: 0, because the rest energy of a photon is 0 {M}.<br><b>b</b> 497.762 − 404.916 = 92.8 MeV {M}. It becomes the kinetic energy of the three pions {M}.<br><b>c</b> The pions also have kinetic energy when they decay, and this is transferred to the photons as well {M}. Energy is conserved, so the total is the rest energy of the kaon, 498 MeV {M}.<br><b>d</b> {MUM}, {PI0}, {PIP}, {K0}, p {M}; 497.762 ÷ 0.510999 = 974 {M}',True)
def x2D():
    exercise('2D')
    q('Which event does <b>not</b> involve a W boson as the exchange particle?'+mcq(['the decay of a free neutron','a proton capturing an orbiting electron','two muons repelling each other',f'the decay of {nuc(3,1,"H")} to {nuc(3,2,"He")}']),f'<b>C</b> {M} Muons are charged, so they repel through the electromagnetic interaction, by exchange of virtual photons.',m=1)
    q(f'An antineutrino interacts with a proton: {NEB} + p → n + {EP}. Which exchange particle travels from the proton to the antineutrino?'+mcq([WM,WP,'virtual photon','pion']),f'<b>B</b> {M} The proton loses a charge of +1 and the antineutrino becomes a positron.',True,1)
    q(f'An atom of {nuc(55,26,"Fe")} decays to manganese (Mn) by electron capture.'+parts([('Write an equation for the decay.',2),('Describe this decay in terms of the particles and the interaction involved. Include the change to the baryon, the change to the lepton, and the exchange particle.',4),(f'Nuclei of {nuc(55,26,"Fe")} with no orbiting electrons do not decay. Explain why.',1)]),
      f'<b>a</b> {nuc(55,26,"Fe")} + {nuc(0,"−1","e")} → {nuc(55,25,"Mn")} {M} + {NE} {M}<br><b>b</b> It is a weak interaction {M}. A proton changes into a neutron {M}. An electron changes into an electron neutrino {M}. The exchange particle is a {WP}, which carries a charge of +1 from the proton to the electron {M}. (A {WM} from the electron to the proton is also correct.)<br><b>c</b> There is no electron for a proton to interact with, and this is the only way it decays {M}.',True)
    q(f'An antineutrino interacts with a proton: {NEB} + p → n + {EP}.'+parts([('Draw a diagram to represent this interaction. Label all the particles.',3),('Use conservation of charge at <b>each</b> junction of your diagram to justify your choice of exchange particle.',2)]),
      f'<b>a</b> p → n on one side {M}; {NEB} → {EP} on the other {M}; a W boson joining them, with the charge correct for its direction {M}<br><b>b</b> For a {WP} from the proton: +1 = 0 + 1 where p changes to n {M}; 0 + 1 = +1 where {NEB} changes to {EP} {M}')
    q('A proton moves past an electron and the paths of both particles change.'+parts([('Explain, using the concept of exchange particles, why the paths change.',3),('A teacher models exchange particles using two people on ice who throw a heavy ball to each other. Explain why this is not a good model for a proton and an electron.',1)]),
      f'<b>a</b> The exchange particle is a virtual photon {M}. Virtual photons carry momentum between the particles {M}. Momentum is conserved, so the momentum of each particle changes, which changes its path {M}.<br><b>b</b> The model shows repulsion only, but a proton and an electron attract each other {M}.',True)
    q(f'{nuc(40,19,"K")} can decay by β<sup>−</sup> emission to calcium (Ca) or by electron capture to argon (Ar).'+parts([('Write an equation for each decay.',3),('Explain how you know that the same fundamental interaction is responsible for both.',2),('Suggest how the particles emitted by a decaying nucleus could be used to show which of the two decays has taken place.',3)]),
      f'<b>a</b> {nuc(40,19,"K")} → {nuc(40,20,"Ca")} + {nuc(0,"−1","e")} + {NEB} {M}; {nuc(40,19,"K")} + {nuc(0,"−1","e")} → {nuc(40,18,"Ar")} + {NE} (numbers {M}, neutrino {M})<br><b>b</b> Both are weak {M}, because in both a quark changes type, or both hadrons and leptons are involved {M}.<br><b>c</b> β<sup>−</sup> decay emits β<sup>−</sup> particles, but electron capture does not {M}. The β<sup>−</sup> particles can be detected, for example by their tracks in a cloud chamber {M}. β<sup>−</sup> decay also emits an antineutrino, but electron capture emits a neutrino {M}.',True)
    q(f'A negative muon can replace an electron in an atom. The muon may then be captured by a proton: {MUM} + p → n + X.'+parts([('Use conservation laws to identify X.',2),('State which fundamental interaction is responsible. Give a reason.',2),('State one similarity and one difference between muon capture and electron capture.',2)]),
      f'<b>a</b> X has no charge, since −1 + 1 = 0 + 0 {M}. Muon lepton number is 1 before, so X is a muon neutrino, {NM} {M}.<br><b>b</b> Weak {M}; hadrons and leptons are both involved, or an up quark changes to a down quark {M}<br><b>c</b> Similarity: a proton changes to a neutron, or both involve a W boson {M}. Difference: a muon neutrino is produced, not an electron neutrino {M}.',True)
    q('The three diagrams are incomplete. Write the correct symbol in each empty box.'+row((feynq('d',None,None,[E1,None]),f'<b>a</b>&ensp;{BM} decay, for the quark that changes'),(feynq('p','n',None,[None,nu(0,'e')]),f'<b>b</b>&ensp;{BP} decay'),(feynq(E1,E1,None,[E1,E1],'sc'),'<b>c</b>&ensp;two electrons repel')),
      f'<b>a</b> u {M}; {WM} {M}; {NEB}, an antineutrino, so that the electron lepton number stays 0 {M}<br><b>b</b> {WP} {M}; {EP} {M} (β<sup>+</sup> is the same particle; {EP} is the safer label)<br><b>c</b> virtual photon, γ {M}'+row((feynq('d','u',up('W','−'),[E1,nu(1,'e')],w=120),'a'),(feynq('p','n',up('W','+'),[E2,nu(0,'e')],w=120),'b'),(feynq(E1,E1,'γ',[E1,E1],'sc',w=120),'c')),m=6)
    q(f'An electron collides with a proton: p + {EM} → n + {NE}. Diagrams X and Y both show this interaction for the quark that changes. In each one, the arrow beside the exchange particle shows the direction in which it travels. Diagram Z is a student’s attempt to show {BP} decay, in which the exchange particle travels from left to right.'+row((feynq('u','d',None,[E1,nu(0,'e')],'sc',arrow=-1),'X'),(feynq('u','d',None,[E1,nu(0,'e')],'sc',arrow=1),'Y'),(feynq('u','d',up('W','−'),[E2,nu(1,'e')]),'Z'))+parts([('Identify the exchange particle in diagram X. Justify your answer using the charge at each junction.',3),('Identify the exchange particle in diagram Y. Explain why X and Y can both be correct.',2),('Diagram Z contains two mistakes. Identify each mistake, correct it and give a reason for the correction.',4)]),
      f'<b>a</b> {WM} {M}. It leaves the lepton junction, where the charge changes from −1 ({EM}) to 0 ({NE}), so it carries −1 away {M}. At the quark junction +{fr(2,3)} + (−1) = −{fr(1,3)}, so u becomes d {M}.<br><b>b</b> {WP} {M}. A {WP} taking +1 from the quark to the electron changes both charges in the same way as a {WM} taking −1 from the electron to the quark {M}.<br><b>c</b> The exchange particle should be a {WP} {M}, because at the quark junction +{fr(2,3)} = −{fr(1,3)} + 1 {M}. The antineutrino should be an electron neutrino, {NE} {M}, because the electron lepton number must be 0 = −1 + 1 for {EP} and {NE} {M}.'+row((feynq('u','d',up('W','−'),[E1,nu(0,'e')],'sc',120,-1),'X'),(feynq('u','d',up('W','+'),[E1,nu(0,'e')],'sc',120,1),'Y'),(feynq('u','d',up('W','+'),[E2,nu(0,'e')],w=120),'Z, corrected')),True)
    q('This question is about the fundamental interactions.'+parts([('A student lists the fundamental interactions as gravity, electrostatic, magnetic, weak nuclear and strong nuclear. Explain what is wrong with the list, and write the correct list.',2),(f'A {PIM} passes a proton. The separation of the two particles is never less than 2.0{x10(-12)}&nbsp;m. Name the interaction that is mainly responsible for the force between them. Explain why it is not the strong nuclear interaction, even though both particles are hadrons.',2),('Copy and complete the table. Put a tick in each box where the particle can experience the interaction. Take the electromagnetic interaction to act only on charged particles.'+tb(['Particle','Strong nuclear','Weak nuclear','Electromagnetic'],[[x,'','',''] for x in (EM,NM,'n',PIP)],'t w'),2),(f'A neutron outside a nucleus is unstable. A student writes: “n → p + {EM} + {NE}. This is the strong interaction, because a neutron is a hadron.” Correct the equation and the statement, and give a reason for each correction.',4)]),
      f'<b>a</b> Electrostatic and magnetic forces are both part of one interaction, the electromagnetic interaction {M}. The four are gravity, electromagnetic, weak nuclear and strong nuclear {M}.<br><b>b</b> Electromagnetic (not “electrostatic”, which is not one of the four) {M}. The strong nuclear interaction is negligible beyond about 3 fm, and 2.0{x10(-12)} m is 2000 fm {M}.<br><b>c</b> {EM}: weak and electromagnetic; {NM}: weak only {M}. n: strong and weak; {PIP}: all three {M}.<br><b>d</b> The neutrino should be an electron antineutrino, {NEB} {M}, so that the electron lepton number is conserved: 0 = +1 + (−1) {M}. The interaction is the weak nuclear interaction {M}, because a down quark changes to an up quark, or because both hadrons and leptons are involved {M}.',True)
def x2E():
    exercise('2E')
    add(f'<p class="it">In this exercise, {L0}, Σ<sup>+</sup> and Σ<sup>−</sup> are baryons, each with a strangeness of −1.</p>','kwn')
    q(f'This is a strong interaction: {PIM} + p → n + X. What could the quark structure of X be?'+mcq([f'u{DB}',f'u{UB}',f'd{SB}','udd']),f'<b>B</b> {M} <i>Q</i> = 0, <i>B</i> = 0 and <i>S</i> = 0, so X is a {PI0}.',m=1)
    q('Which reaction can take place through the strong interaction?'+mcq([f'{PIM} + p → {KM} + Σ<sup>+</sup>',f'{PIP} + n → {KP} + {L0}',f'{PIM} + p → {PI0} + {L0}',f'p + p → p + {PIP}']),f'<b>B</b> {M} <i>Q</i>, <i>B</i> and <i>S</i> all balance. A and C do not conserve strangeness and D does not conserve baryon number.',True,1)
    q(f'A negative pion collides with a proton and this strong interaction takes place: {PIM} + p → {K0} + {L0}.'+parts([(f'State which of the words hadron, baryon, meson and lepton apply to each of the four particles.',2),(f'Deduce the quark structure of the {L0}.',2),(f'The interaction {PIM} + p → {PI0} + {L0} is never seen. State the conservation law that prevents it, and explain your answer.',3),(f'The {L0} later decays: {L0} → p + {PIM}. State and explain which interaction is responsible.',2)]),
      f'<b>a</b> {PIM} and {K0}: hadron and meson; p and {L0}: hadron and baryon (2 marks for all four, 1 mark for two or three)<br><b>b</b> Strangeness −1 means one s quark {M}; the charge is 0, so the other two are u and d: uds {M}<br><b>c</b> Conservation of strangeness, because this would be a strong interaction {M}. Total strangeness before is 0 + 0 = 0 {M}. After, it is 0 + (−1) = −1, so it is not conserved {M}.<br><b>d</b> Weak {M}; strangeness changes from −1 to 0, which is possible only in the weak interaction {M}')
    q(f'In a strong interaction, {KM} + p → {KP} + X.'+parts([('Deduce the charge, baryon number, strangeness and quark structure of X.',4),(f'X decays in stages until no strange particles are left: X → {L0} + {PIM}, and then {L0} → p + {PIM}. Explain why at least two decays are needed.',2),('State why the final baryon does not decay.',1)]),
      f'<b>a</b> <i>Q</i>: −1 + 1 = 1 + <i>Q</i>, so −1 {M}. <i>B</i>: 0 + 1 = 0 + <i>B</i>, so +1 {M}. <i>S</i>: −1 + 0 = 1 + <i>S</i>, so −2 {M}. Quark structure dss {M}<br><b>b</b> X has a strangeness of −2 {M}, and strangeness can change by only 1 in each weak decay {M}.<br><b>c</b> The proton is the only stable baryon {M}.',True)
    q(f'Three ways in which a {KP} can decay are:<br>&emsp;1&ensp;{KP} → {MUP} + {NM}&emsp;&emsp;2&ensp;{KP} → {PIP} + {PI0}&emsp;&emsp;3&ensp;{KP} → {PI0} + {EP} + {NE}'+parts([('Show that lepton number is conserved in decays 1 and 3.',2),('Explain how strangeness applies to all three decays.',2),(f'The {KP} is at rest when it decays by decay 2. Calculate the total kinetic energy of the pions.',2),('Describe and explain how the directions of the two pions compare.',2)]),
      f'<b>a</b> Decay 1, <i>L</i><sub>μ</sub>: 0 = −1 + 1 {M}. Decay 3, <i>L</i><sub>e</sub>: 0 = 0 − 1 + 1 {M}<br><b>b</b> The {KP} has strangeness +1 and the products have 0, so strangeness changes by 1 {M}. This is possible because the decays are weak interactions {M}.<br><b>c</b> 493.821 − (139.576 + 134.972) {M} = 219.3 MeV {M}<br><b>d</b> They move in opposite directions {M}, because the total momentum before the decay is zero and momentum is conserved {M}.',True)
    q(f'A student says: “A neutral particle has no charge to reverse, so it must be its own antiparticle.” Discuss this statement with reference to the quark structures of the {PI0}, the {K0} and the neutron.',
      f'The {PI0} is u{UB} or d{DB} {M}. Its antiparticle has the same structure, so the statement is true for the {PI0} {M}. The {K0} is d{SB} and its antiparticle is {DB}s, which is different (strangeness +1 and −1) {M}. The neutron is udd and the antineutron is {UB}{DB}{DB}, which is different (baryon number +1 and −1), so the statement is incorrect in general {M}.',True,4)
    q('Muons are produced high in the atmosphere.'+parts([(f'Complete the equation for the decay of a muon: {MUM} → {EM} + ____ + ____',2),(f'Show that the decay {MUM} → {EM} + γ is not possible.',2),('State why the strong interaction cannot be responsible for the decay of a muon.',1)]),
      f'<b>a</b> {NEB} {M} and {NM} {M}<br><b>b</b> <i>L</i><sub>μ</sub>: 1 before, 0 after, or <i>L</i><sub>e</sub>: 0 before, 1 after {M}; lepton number is not conserved {M}<br><b>c</b> A muon is a lepton, and leptons do not feel the strong interaction {M}.')
    q(f'The Σ<sup>−</sup> decays by Σ<sup>−</sup> → n + {PIM}.'+parts([('Deduce the quark structure of the Σ<sup>−</sup>.',2),('State the change in quark character in this decay.',1),('State and explain which interaction is responsible.',2),('Particles that decay by the strong interaction exist for about 10<sup>−23</sup> s. Suggest why a Σ<sup>−</sup> can leave a track that is several centimetres long.',1)]),
      f'<b>a</b> Strangeness −1 means one s quark {M}; charge −1 means the other two are both d: dds {M}<br><b>b</b> A strange quark changes to an up quark {M} (dds → udd + {UB}d)<br><b>c</b> Weak {M}; strangeness changes from −1 to 0 {M}<br><b>d</b> It decays by the weak interaction, so it exists for much longer {M}.',True)
    q('Explain the difference between the roles of <b>collaboration</b> and <b>peer review</b> in particle physics.',
      f'Collaboration: large international teams share the cost, the different specialist skills and the processing of large amounts of data {M}. Peer review: independent scientists who were not involved check the work before it is accepted {M}.',m=2)
    q(f'A {K0} at rest decays by the weak interaction. A student suggests five possible sets of products.<br>&emsp;1&ensp;{PIP} + {PIM}&emsp;&emsp;2&ensp;{KP} + {PIM}&emsp;&emsp;3&ensp;{PIM} + {EP} + {NE}&emsp;&emsp;4&ensp;{MUP} + {EM}&emsp;&emsp;5&ensp;p + {PIM}'+parts([('Deduce whether the conservation laws allow each set of products. Use the data sheet, and give a reason for each decision.',5),(f'Deduce the greatest number of pions that could be produced when a {K0} at rest decays.',2)]),
      f'<b>a</b> The total rest energy of the products cannot be greater than 497.762 MeV, and <i>Q</i>, <i>B</i>, <i>L</i><sub>e</sub> and <i>L</i><sub>μ</sub> must all be 0 in total.<br>1: possible. The rest energy is 2 × 139.576 = 279.152 MeV, and <i>Q</i>, <i>B</i> and both lepton numbers are conserved {M}.<br>2: not possible. The rest energy is 493.821 + 139.576 = 633.397 MeV, which is greater than that of the {K0} {M}.<br>3: possible. The rest energy is 139.576 + 0.510999 + 0 = 140.087 MeV; <i>Q</i>: 0 = −1 + 1 + 0; <i>B</i> = 0; <i>L</i><sub>e</sub>: 0 = 0 − 1 + 1 {M}.<br>4: not possible. <i>L</i><sub>μ</sub>: 0 ≠ −1 + 0, and <i>L</i><sub>e</sub>: 0 ≠ 0 + 1. Each lepton number must be conserved separately {M}.<br>5: not possible. <i>B</i>: 0 ≠ 1 + 0, or the rest energy is 938.257 + 139.576 = 1077.833 MeV, which is too great {M}.<br>Strangeness changes from +1 to 0 in 1 and 3. This is allowed, because the decay is a weak interaction. In 2 strangeness is conserved, but there is not enough energy.<br><b>b</b> The {PI0} has the smallest rest energy of the pions. Four would need at least 4 × 134.972 = 539.888 MeV, which is more than 497.762 MeV {M}. Three need 3 × 134.972 = 404.916 MeV, so the greatest number is three {M}.',True)
    q('This question is about the decays of two particles.'+parts([(f'An antineutron decays: {ab("n")} → X + {EP} + {NE}. Use conservation laws to identify particle X.',2),(f'State the quark structures of the antineutron and of X. Hence state the change in quark character in this decay.',2),('The Σ<sup>+</sup> has the quark structure uus. It can decay into two hadrons that are both on the data sheet. Neither of them is strange, and one is a charged meson. Write an equation for this decay.',1),('Show that your equation obeys the conservation laws for charge and baryon number. Then give the total strangeness before and after the decay, and explain why this change is allowed.',3)]),
      f'<b>a</b> <i>Q</i>: 0 = <i>Q</i> + 1 + 0, so X has charge −1; <i>B</i>: −1 = <i>B</i> + 0 + 0, so X has baryon number −1 {M}. X is an antiproton {M}. Give the name or the symbol {PB}: Paper 1 June 2023 Q1.3 did not accept an answer given only as quarks.<br><b>b</b> Antineutron {UB}{DB}{DB} and antiproton {UB}{UB}{DB} {M}. An antidown quark changes to an antiup quark ({DB} → {UB}) {M}.<br><b>c</b> Σ<sup>+</sup> → n + {PIP} {M}<br><b>d</b> <i>Q</i>: +1 = 0 + 1 and <i>B</i>: +1 = +1 + 0 {M}. Strangeness is −1 before (one s quark) and 0 + 0 = 0 after {M}. The decay is a weak interaction, in which strangeness can change by 1 {M}.',True)
def x2F():
    exercise('2F')
    q('Monochromatic light releases photoelectrons from a metal. The frequency is increased, and the <b>number of photons</b> arriving per second is kept constant. The same fraction of the photons releases electrons. What happens to the maximum kinetic energy of the photoelectrons and to the photoelectric current?'+mcq(['the kinetic energy increases and the current decreases','the kinetic energy increases and the current does not change','neither changes','the kinetic energy does not change and the current increases']),f'<b>B</b> {M} Each photon has more energy, but the number of photons is unchanged. At constant <i>power</i> the current would decrease.',True,1)
    q('Light of frequency <i>f</i> and power <i>P</i> gives a photoelectric current <i>I</i>. The light is replaced by light of frequency 2<i>f</i> and power '+fr('<i>P</i>',2)+'. The same fraction of the photons releases electrons. What is the new current?'+mcq([fr('<i>I</i>',4),fr('<i>I</i>',2),'<i>I</i>','2<i>I</i>']),f'<b>A</b> {M} Half the power and twice the energy per photon gives one quarter of the photons per second.',True,1)
    q('A graph is plotted of stopping potential (<i>y</i>-axis) against frequency (<i>x</i>-axis) for a metal. What is the gradient of the graph?'+mcq(['<i>h</i>',fr('<i>h</i>','<i>e</i>'),fr(PH,'<i>e</i>'),fr('<i>e</i>','<i>h</i>')]),f'<b>B</b> {M} <i>eV</i><sub>s</sub> = <i>hf</i> − {PH}, so {VS} = (<i>h</i>/<i>e</i>)<i>f</i> − {PH}/<i>e</i>.',True,1)
    q(f'<div class="figr s3">{f_ek(True)}</div>The graph shows results for metal X.'+parts([('Use the graph to determine a value for the Planck constant.',2),('Determine the work function of X in eV.',2),(f'Calculate the stopping potential for X with radiation of frequency 1.2{x10(15)} Hz.',2),('Metal Y has a work function of 3.0 eV. Describe the line for Y on the same axes. Include a calculated value.',3)]),
      f'<b>a</b> Gradient from a large triangle, for example 5.3{x10(-19)} ÷ (8.0{x10(14)}) {M} = 6.6{x10(-34)} J&nbsp;s {M}<br><b>b</b> {PH} = <i>hf</i><sub>0</sub> = 6.63{x10(-34)} × 6.0{x10(14)} = 4.0{x10(-19)} J {M} = 2.5 eV {M}<br><b>c</b> {EK} = 4.0{x10(-19)} J, from the graph or the equation {M}; {VS} = 2.5 V {M}<br><b>d</b> A straight line with the same gradient {M}, further to the right {M}, meeting the frequency axis at 3.0 × 1.60{x10(-19)} ÷ 6.63{x10(-34)} = 7.2{x10(14)} Hz {M}')
    q(f'<div class="figr">{f_iv()}</div>Light of photon energy 5.0{x10(-19)} J and power 9.0 mW shines on the metal surface in a photocell. The solid line shows how the current varies with the pd between the electrodes. The maximum current is 24 μA.'+parts([('Calculate the number of photoelectrons released per second.',2),('Calculate the percentage of the photons that release an electron.',3),('Explain why the current reaches a constant value.',2),('Explain the shape of the graph for negative values of pd.',3),('The light is replaced by light of higher frequency and the same power. The same fraction of the photons releases electrons. State and explain two ways in which the graph changes.',4)]),
      f'<b>a</b> 24{x10(-6)} ÷ 1.60{x10(-19)} {M} = 1.5{x10(14)} {M}<br><b>b</b> Photons per second = 9.0{x10(-3)} ÷ 5.0{x10(-19)} {M} = 1.8{x10(16)} {M}; 1.5{x10(14)} ÷ 1.8{x10(16)} = 0.83% {M}<br><b>c</b> The number of photoelectrons released per second depends on the number of photons arriving per second {M}. The current is constant when all of them reach the other electrode {M}.<br><b>d</b> Photoelectrons are released with a range of kinetic energies {M}. They lose kinetic energy crossing against the pd {M}. As the pd becomes more negative, fewer have enough kinetic energy to cross, until none do at −{VS} {M}.<br><b>e</b> The stopping potential is greater {M}, because each photon has more energy so {EK} is greater {M}. The maximum current is smaller {M}, because fewer photons arrive per second at the same power {M}.',True)
    q('Radiation of wavelength 250 nm is incident on a metal of work function 3.7 eV.'+parts([('Calculate the maximum speed of the photoelectrons.',4),('Calculate the longest wavelength that releases photoelectrons from this metal.',2),('Explain why most of the photoelectrons have speeds lower than the maximum.',2)]),
      f'<b>a</b> <i>hc</i>/{LAM} = 7.96{x10(-19)} J {M}; {PH} = 5.92{x10(-19)} J {M}; {EK} = 2.04{x10(-19)} J {M}; <i>v</i> = 6.7{x10(5)}{ms} {M}<br><b>b</b> {LAM} = <i>hc</i>/{PH} {M} = 3.36{x10(-7)} m {M}<br><b>c</b> The work function is the minimum energy needed to leave, for an electron at the surface {M}. Electrons from deeper in the metal use more of the photon’s energy to escape, so they have less kinetic energy {M}.')
    q('A zinc plate connected to a gold-leaf electroscope is charged negatively, so that the leaf rises. A weak ultraviolet lamp makes the leaf fall quickly. A bright white light does not make it fall.'+parts([('Explain both observations.',4),('State and explain the effect of moving the ultraviolet lamp further from the plate.',2),('The plate is charged positively and the experiment is repeated with the ultraviolet lamp. Suggest why the leaf does not fall.',1)]),
      f'<b>a</b> One photon interacts with one electron {M}. Ultraviolet photons have more energy than the work function of zinc, so electrons are released {M} and the plate loses its negative charge {M}. Visible photons have less energy than the work function, so none are released, however many photons arrive {M}.<br><b>b</b> The leaf falls more slowly {M}, because fewer photons reach the plate per second, so fewer electrons are released per second {M}.<br><b>c</b> Electrons that are released are attracted straight back to the positive plate {M}.')
    q('Discuss how experiments on the photoelectric effect provide evidence for the particle nature of light. In your answer you should:<ul class="ul"><li>describe the effects of changing the frequency and the intensity of the light</li><li>explain what the wave model predicts</li><li>explain how the photon model accounts for the observations.</li></ul>',
      f'Marked by levels: 5–6 marks for all three bullet points explained clearly, 3–4 for two explained or three in outline, 1–2 for a few correct facts. Points to include:<br>• No electrons are released below the threshold frequency, whatever the intensity. Above it, they are released immediately.<br>• {EK} increases with frequency and does not depend on intensity. Greater intensity releases more electrons per second.<br>• Waves would deliver energy continuously, so any frequency would work after a delay, and greater intensity would give greater {EK}.<br>• A photon has energy <i>hf</i> and gives it all to one electron.<br>• <i>hf</i> must be at least the work function, the minimum energy to leave the surface. The rest is kinetic energy, so {EK} = <i>hf</i> − {PH}.<br>• Greater intensity means more photons per second, not more energy per photon.<br>Do not confuse threshold frequency (Hz) with work function (J), and do not say that the electrons are “ionised”.',True,6)
    q(f'An engineer tests metals for the photocell of a flame detector, which must respond to ultraviolet radiation. Radiation of wavelength 260 nm shines on metal P. The graph shows how the current varies with the pd between the electrodes.<div class="figc" style="margin:8px 0 4px">{ff_iv()}</div>'+parts([('Use the graph to determine the stopping potential and the maximum current.',2),('Determine the work function of P in eV.',3),('Calculate the number of photoelectrons released from P per second.',1),('P is replaced by metal Q, which has a work function of 4.4 eV. The radiation is unchanged, and the same number of photoelectrons is released per second. Draw the graph for Q on the same axes.',3),('A student says: “More energy is needed to release electrons from Q, so a larger pd is needed to stop them.” Explain why the student’s conclusion is wrong.',3)]),
      f'<div class="figr">{ff_iv(True,330)}</div><b>a</b> 0.70 V (accept 0.65 to 0.75, with or without a minus sign) {M}; 38 nA (accept 37 to 39) {M}<br><b>b</b> <i>hc</i>/{LAM} = 7.65{x10(-19)} J = 4.78 eV {M}; {EK} = <i>eV</i><sub>s</sub> = 0.70 eV (1.12{x10(-19)} J) {M}; {PH} = 4.78 − 0.70 = 4.1 eV (accept 4.0 to 4.1) {M}<br><b>c</b> 38{x10(-9)} ÷ 1.60{x10(-19)} = 2.4{x10(11)} (accept 2.3{x10(11)} to 2.4{x10(11)}) {M}<br><b>d</b> {EK} = 4.78 − 4.4 = 0.38 eV, so {VS} = 0.38 V {M}. The curve starts from the pd axis at about −0.4 V (between −0.3 V and −0.5 V) {M} and rises to the same maximum current as P, 38 nA {M}.<br><b>e</b> The photon energy is unchanged and more of it is needed to escape, since {EK} = <i>hf</i> − {PH} {M}. The <b>maximum</b> kinetic energy of the photoelectrons is therefore smaller {M}. <i>eV</i><sub>s</sub> = {EK}, so the stopping potential is smaller, not larger {M}.',True)
    q(f'The graph shows how the maximum kinetic energy of the photoelectrons from metal R varies with the frequency of the radiation.<div class="figc" style="margin:8px 0 4px">{ff_ek()}</div>'+parts([('Continue the line for R back to the energy axis. State the value of the intercept on each axis.',2),('Use only these two intercepts to determine a value for the Planck constant, and the work function of R in eV.',3),('Metal S has a work function of 2.8 eV. Draw the line for S on the same axes.',2),(f'An unlabelled sample is made of either R or S. Photons of energy 6.2{x10(-19)} J release photoelectrons from it with a maximum speed of 6.1{x10(5)}{ms}. Determine the work function of the sample and deduce which metal it is.',3)]),
      f'<div class="figr">{ff_ek(True,300)}</div><b>a</b> Energy axis: −3.2{x10(-19)} J (accept −3.1 to −3.3) {M}; frequency axis: 4.8{x10(14)} Hz (accept 4.7 to 4.9) {M}<br><b>b</b> The intercepts are −{PH} and <i>f</i><sub>0</sub>, and {PH} = <i>hf</i><sub>0</sub>, so <i>h</i> = 3.2{x10(-19)} ÷ (4.8{x10(14)}) {M} = 6.7{x10(-34)} J&nbsp;s (accept 6.3 to 7.0) {M}; {PH} = 3.2{x10(-19)} ÷ 1.60{x10(-19)} = 2.0 eV (accept 1.9 to 2.1) {M}<br><b>c</b> The line meets the frequency axis at 2.8 × 1.60{x10(-19)} ÷ 6.63{x10(-34)} = 6.8{x10(14)} Hz, or would meet the energy axis at −4.5{x10(-19)} J {M}. It is parallel to the line for R {M}.<br><b>d</b> {EK} = ½ × 9.11{x10(-31)} × (6.1{x10(5)})² = 1.7{x10(-19)} J {M}; {PH} = 6.2{x10(-19)} − 1.7{x10(-19)} = 4.5{x10(-19)} J {M} = 2.8 eV, so the sample is S {M}',True)
def x2G():
    exercise('2G')
    add('<p class="it">Use the hydrogen energy levels in Section 2.7 where needed.</p>','kwn')
    q('Electrons with kinetic energy 12.9 eV collide with hydrogen atoms in the ground state. How many different wavelengths could be emitted?'+mcq(['3','5','6','10']),f'<b>C</b> {M} 12.9 eV is enough to reach <i>n</i> = 4 (12.75 eV) but not <i>n</i> = 5 (13.06 eV).',True,1)
    q('In an atom, transition P releases three times as much energy as transition Q. What is '+fr(f'{LAM}<sub>P</sub>',f'{LAM}<sub>Q</sub>')+'?'+mcq([fr(1,9),fr(1,3),'3','9']),f'<b>B</b> {M} Photon energy is inversely proportional to wavelength.',m=1)
    HG=[('level 4','−1.6',30),('level 3','−3.7',62),('level 2','−5.5',94),('ground','−10.4',150)]
    q(f'<div class="figr s2">{f_levels(HG,230)}</div>The diagram shows the four lowest energy levels of an atom.'+parts([('Calculate the wavelength of the photon emitted in the transition from level 2 to the ground state.',3),('Visible photons have energies from about 1.7 eV to 3.1 eV. Deduce which transitions between these levels produce visible light.',2),('Free electrons with kinetic energy 8.0 eV collide with these atoms in the ground state. Deduce the possible kinetic energies of a free electron after one collision that excites an atom.',3),('Explain why <b>photons</b> of energy 8.0 eV pass through these atoms without being absorbed.',2)]),
      f'<b>a</b> Δ<i>E</i> = 4.9 eV {M} = 7.84{x10(-19)} J {M}; {LAM} = 2.5{x10(-7)} m {M}<br><b>b</b> Level 4 to level 3 (2.1 eV) {M}; level 3 to level 2 (1.8 eV) {M}<br><b>c</b> 8.0 eV can excite an atom to level 2 (4.9 eV) or level 3 (6.7 eV) but not level 4 (8.8 eV) {M}; 3.1 eV {M} or 1.3 eV {M}<br><b>d</b> A photon gives up all of its energy, so it must exactly equal the difference between two levels {M}. No level is 8.0 eV above the ground state {M}.',True)
    q('Hydrogen atoms in the ground state absorb photons of energy 12.09 eV. The gas then emits visible light. Explain how. Include a calculation of the wavelength of the visible light.',
      f'Electrons move from <i>n</i> = 1 to <i>n</i> = 3, because 12.09 eV is exactly the difference {M}. They can return in stages, first from <i>n</i> = 3 to <i>n</i> = 2 {M}, emitting a photon of 1.89 eV = 3.02{x10(-19)} J {M}. {LAM} = <i>hc</i>/<i>E</i> = 6.6{x10(-7)} m, which is visible (red) {M}.',True,4)
    q('The table shows some of the lines in the emission spectra of two elements, and the dark lines in the spectrum of a star.'+tb(['Source','Wavelengths / nm'],[['hydrogen','434, 486, 656'],['helium','447, 588, 668'],['star','434, 486, 588, 656']])+parts([('Discuss the evidence that the star contains hydrogen and helium.',3),('Explain, with reference to processes within atoms, how the dark lines are formed and why they have the same wavelengths as the bright lines in an emission spectrum.',4)]),
      f'<b>a</b> All three hydrogen lines are present, which is strong evidence for hydrogen {M}. One helium line, 588 nm, is present {M}, but 447 nm and 668 nm are missing, so the evidence for helium is not conclusive {M}.<br><b>b</b> Atoms in the cooler gas around the star absorb photons {M}. An electron moves to a higher energy level, which happens only if the photon’s energy equals the difference between two levels {M}. These photons are removed, so there are dark lines at their wavelengths {M}. In emission, electrons move down between the same levels, so the photons have the same energies and wavelengths {M}.')
    q('Electrons in a fluorescent tube are accelerated from rest by a pd of 150 V. The tube contains mercury vapour.'+parts([('Calculate the maximum speed of an electron.',2),('Explain why the average speed of the electrons in the tube is much lower than this.',1),('Explain how the mercury vapour and the coating produce visible light.',4),('A mercury atom emits a photon of wavelength 254 nm. The coating absorbs it and emits one photon of wavelength 610 nm. Calculate, in eV, how much of the energy of the ultraviolet photon is not emitted as visible light.',2)]),
      f'<b>a</b> ½<i>mv</i>² = 150 × 1.60{x10(-19)} = 2.4{x10(-17)} J {M}; <i>v</i> = 7.3{x10(6)}{ms} {M}<br><b>b</b> Their kinetic energy is reduced by inelastic collisions with mercury atoms {M}.<br><b>c</b> Mercury atoms are excited (or ionised) by collisions with electrons {M}; they de-excite and emit ultraviolet photons {M}; the coating absorbs these photons and is excited {M}; it de-excites in smaller steps, emitting photons of longer wavelength, which are visible light {M}<br><b>d</b> <i>E</i> = <i>hc</i>/{LAM} gives 7.83{x10(-19)} J and 3.26{x10(-19)} J {M}; difference = 4.57{x10(-19)} J = 2.9 eV {M}')
    q('A free electron collides with a hydrogen atom in its ground state and ionises it.'+parts([('Calculate the minimum speed of the free electron.',3),('State the particles that are present after the collision.',1),('A different free electron, with a kinetic energy of 20.0 eV, ionises another atom in the ground state. Calculate the total kinetic energy, in eV, of the two electrons afterwards. State one assumption.',2)]),
      f'<b>a</b> 13.6 eV = 2.18{x10(-18)} J {M}; ½<i>mv</i>² = 2.18{x10(-18)} {M}; <i>v</i> = 2.2{x10(6)}{ms} {M}<br><b>b</b> Two electrons and a positive (hydrogen) ion {M}<br><b>c</b> 20.0 − 13.6 = 6.4 eV {M}; assumes that the ion gains no kinetic energy {M}')
    q('Explain how the line spectrum of an element provides evidence that its atoms have discrete energy levels.',
      f'Each line has a single wavelength, so it is made of photons of one energy {M}. A photon is emitted when an electron moves between two levels, and its energy equals the difference {M}. Only certain photon energies are seen, so only certain differences, and so only certain levels, exist {M}.',m=3)
    q(f'{nuc(55,26,"Fe")} decays by electron capture to manganese (Mn). The nucleus captures an electron from the lowest energy level of the atom.'+parts([('Explain why the manganese atom then emits a photon.',2),('The photon has an energy of 5.9 keV. Calculate its wavelength.',2)]),
      f'<b>a</b> The captured electron leaves a vacancy in the lowest energy level {M}. An orbiting electron falls from a higher level to fill it, and releases its energy as a photon {M}.<br><b>b</b> <i>E</i> = 5.9{x10(3)} × 1.60{x10(-19)} = 9.44{x10(-16)} J {M}; {LAM} = <i>hc</i>/<i>E</i> = 2.1{x10(-10)} m {M}',True)
    q(f'<div class="figr">{fg_levels()}</div>The diagram shows four energy levels of an atom. It is not to scale, and two of the energies are missing. When these atoms are excited to level 3 but no higher, the gas emits photons of only three wavelengths: 210 nm, 336 nm and 560 nm. Level 2 is closer in energy to level 3 than to the ground state.'+parts([('Determine the two missing energies and write them in the boxes.',3),('Explain, in terms of energy levels, why the greatest of the three photon energies is equal to the sum of the other two.',1),('Draw two arrows on the diagram: X for the transition that emits the 336 nm photon, and Y for the transition when an atom in level 2 absorbs a 2.98 eV photon.',2),('Other atoms in the gas are excited to level 4. Deduce, with a reason, which transition between the four levels emits the photon of longest wavelength. Calculate this wavelength.',3),('State what is meant by ionisation.',1),('Electrons accelerated from rest through a pd collide with these atoms in the ground state. State the ionisation energy of the atom, in eV, and the smallest pd that makes ionisation possible. Assume that an electron can transfer all of its kinetic energy to an atom.',2)]),
      f'<div class="figr">{fg_levels(235,True)}</div><b>a</b> <i>E</i> = <i>hc</i>/{LAM} gives 9.47{x10(-19)} J, 5.92{x10(-19)} J and 3.55{x10(-19)} J, which are 5.92 eV, 3.70 eV and 2.22 eV {M}. The greatest is for level 3 to the ground state, so the ground state is at −1.72 − 5.92 = −7.64 eV {M}. The smallest is for level 3 to level 2, because these two levels are closer, so level 2 is at −1.72 − 2.22 = −3.94 eV {M}.<br><b>b</b> Each photon energy is the difference between two levels, and the difference between level 3 and the ground state is the difference between levels 3 and 2 plus the difference between level 2 and the ground state {M}.<br><b>c</b> X: 336 nm is 3.70 eV, so the arrow points down from level 2 to the ground state {M}. Y: −3.94 + 2.98 = −0.96 eV, so the arrow points up from level 2 to level 4 {M}.<br><b>d</b> Level 4 to level 3: the longest wavelength comes from the smallest energy difference {M}. Δ<i>E</i> = −0.96 − (−1.72) = 0.76 eV = 1.22{x10(-19)} J {M}; {LAM} = <i>hc</i>/Δ<i>E</i> = 1.6{x10(-6)} m {M}. (560 nm is only the longest wavelength from atoms that do not reach level 4.)<br><b>e</b> Electrons are removed from (or added to) an atom or molecule {M}.<br><b>f</b> Ionisation energy = 0 − (−7.64) = 7.64 eV {M}. The electron needs at least this kinetic energy, so the smallest pd is 7.64 V, the ionisation potential {M}.',True)
    q(f'The graph shows four of the peaks in the emission spectrum of a lamp containing lithium vapour.<div class="figc">{fg_lamp()}</div>P and S are produced by transitions that end on the ground state. For S, the transition starts from the first excited level. Q and R are produced by transitions from two higher levels, and both of these end on the first excited level.'+parts([(f'To find the energy difference between the two higher levels, a student subtracts the wavelength of Q from the wavelength of R and uses the result as {LAM} in <i>E</i> = <i>hc</i>/{LAM}. Explain why this method is wrong, and calculate the correct energy difference in eV.',3),('Deduce whether a photon emitted in a transition directly between these two higher levels would give a peak within the range of this graph.',1),('Calculate, in eV, how far the first excited level is above the ground state.',3),('The light from the lamp then passes through cool lithium vapour, in which every atom is in the ground state. Deduce which of the four peaks become smaller.',2)]),
      f'<b>a</b> Photon energy is inversely proportional to wavelength, so the difference between two wavelengths is not the wavelength that matches the difference between two energies. The photon energies must be subtracted {M}. Q is at 460 nm (accept 455 to 465) and R is at 610 nm (accept 605 to 615), so the photon energies are 2.70 eV and 2.04 eV {M}. Difference = 0.66 eV (accept 0.62 to 0.71) {M}<br><b>b</b> {LAM} = <i>hc</i>/Δ<i>E</i> = 1.9{x10(-6)} m (accept 1.7 to 2.0), which is much longer than 700 nm, so there would be no peak on this graph {M}.<br><b>c</b> S is at 671 nm (accept 665 to 675) {M}; <i>E</i> = <i>hc</i>/{LAM} = 2.96{x10(-19)} J {M} = 1.85 eV (accept 1.84 to 1.87) {M}. One line already gives one energy difference, so there is nothing to subtract.<br><b>d</b> P and S {M}. An atom in the ground state can absorb only photons that take it from the ground state to a higher level. The photons of Q and R could be absorbed only by atoms already in the first excited level {M}.',True)
    q(f'The upper strip shows all the bright lines between 400 nm and 700 nm in the emission spectrum of an element. White light with every wavelength from 400 nm to 700 nm is passed through a cooler vapour of the same element. The lower strip is for the spectrum of the light that comes straight through the vapour. Both strips use the scale between them.<div class="figc">{fg_strips()}</div>Some atoms of the vapour are in each of the energy levels on which the bright-line transitions end.'+parts([('Complete the lower strip by drawing the dark lines.',1),('Explain, in terms of energy levels, why the dark lines are at the same wavelengths as the bright lines.',2),('The atoms that absorb light soon emit photons of the same wavelengths. Explain why the lines are still dark.',1),('Read from the strip the wavelength of the line whose photons have the least energy. Calculate the difference, in eV, between the two energy levels that produce it.',2),('Argon is mixed with the vapour. All the argon atoms are in the ground state, and the next energy level of argon is 11.5 eV higher. Explain, with a calculation, why the argon adds no dark lines to the strip.',2)]),
      f'<b>a</b> Four dark lines, each directly below a bright line, and no others {M}:<div class="figc">{fg_strips(500,True)}</div><b>b</b> A photon is absorbed only if its energy equals the difference between two levels, and it moves an electron in an atom from the lower level to the higher one {M}. A bright line is emitted when an electron moves down between the same two levels, so the photon has the same energy and the same wavelength {M}.<br><b>c</b> The photons are emitted in all directions, so very few of them travel on in the direction of the original light {M}.<br><b>d</b> The least energy is the longest wavelength, 642 nm (accept 637 to 647) {M}. <i>E</i> = <i>hc</i>/{LAM} = 3.10{x10(-19)} J = 1.94 eV (accept 1.92 to 1.95) {M}<br><b>e</b> The most energetic photons in the light have {LAM} = 400 nm, so <i>E</i> = 4.97{x10(-19)} J = 3.1 eV {M}. This is less than 11.5 eV, the smallest energy that an argon atom in the ground state can absorb to reach a higher level, so no photon in the light is absorbed {M}.')
def x2H():
    exercise('2H')
    q('Electrons are accelerated from rest through a pd <i>V</i> and have a de Broglie wavelength '+LAM+'. What is their wavelength when the pd is 4<i>V</i>?'+mcq([fr(LAM,4),fr(LAM,2),'2'+LAM,'4'+LAM]),f'<b>B</b> {M} Four times the kinetic energy is twice the momentum.',m=1)
    q('A proton and an alpha particle have the same kinetic energy. What is '+fr('de Broglie wavelength of proton','de Broglie wavelength of alpha particle')+'?'+mcq([fr(1,2),'1','2','4']),f'<b>C</b> {M} <i>p</i> = √(2<i>mE</i><sub>k</sub>). The alpha particle has 4 times the mass, so twice the momentum.',True,1)
    q('Electrons pass through a thin crystal and form rings on a fluorescent screen. Each of these changes is made separately. State and explain the effect of each one on the diameter of the rings.'+parts([('The accelerating pd is increased.',3),('The crystal is replaced by one with a greater spacing between its atoms.',2),('The electrons are replaced by protons with the same <b>kinetic energy</b>.',3)]),
      f'<b>a</b> The electrons have greater momentum {M}, so a shorter wavelength, since {LAM} = <i>h</i>/<i>mv</i> {M}. They diffract less, so the rings are smaller {M}.<br><b>b</b> The wavelength is smaller compared with the spacing, so there is less diffraction {M} and the rings are smaller {M}.<br><b>c</b> Protons have a greater mass, so at the same kinetic energy they have greater momentum {M} and a shorter wavelength {M}. The rings are smaller {M}.',True)
    q('The table shows how the de Broglie wavelength of electrons varies with their speed.'+tb([f'<i>v</i> / 10<sup>6</sup>{ms}','2.0','3.0','4.5'],[[f'{LAM} / 10<sup>−10</sup> m','3.64','2.43','1.62']])+parts([(f'Show that the data are consistent with {LAM} ∝ '+fr(1,'<i>v</i>')+'.',2),('Use the data to calculate a value for the Planck constant.',2),(f'A graph of {LAM} against '+fr(1,'<i>v</i>')+' is plotted. State what the gradient represents, and describe how the graph would differ for protons.',2),('Calculate the de Broglie wavelength of an electron with a kinetic energy of 500 eV.',3)]),
      f'<b>a</b> <i>v</i>{LAM} = 7.28{x10(-4)}, 7.29{x10(-4)} and 7.29{x10(-4)} (at least two products {M}, all three with a conclusion that they are constant {M})<br><b>b</b> <i>h</i> = <i>mv</i>{LAM} = 9.11{x10(-31)} × 7.29{x10(-4)} {M} = 6.6{x10(-34)} J&nbsp;s {M}<br><b>c</b> Gradient = <i>h</i>/<i>m</i> {M}; for protons the line would be much less steep, because their mass is greater {M}<br><b>d</b> <i>E</i><sub>k</sub> = 8.0{x10(-17)} J {M}; <i>p</i> = √(2<i>mE</i><sub>k</sub>) = 1.21{x10(-23)}{kgm} {M}; {LAM} = 5.5{x10(-11)} m {M}')
    q(f'<div class="figr">{f_ringq()}</div>The diagram shows the pattern on the screen of an electron diffraction tube. R is on a bright ring and S is in a dark region between two rings.'+parts([('Explain how the bright and dark rings show that the electrons behave as waves.',3),('Light is emitted at R when electrons hit the screen. Explain how this shows that electrons behave as particles.',3)]),
      f'<b>a</b> Particles would form a single patch or a random pattern {M}. The electrons diffract as they pass through the spaces between atoms, which is a wave property {M}. At R the waves arrive in phase and interfere constructively, and at S they interfere destructively {M}.<br><b>b</b> Each electron transfers energy to an atom in a single one-to-one interaction, in one amount and at one point, not gradually as a wave would {M}. The atom is excited {M}. It de-excites and emits a photon {M}.',True)
    q('The spacing between atoms in a crystal is about 0.10 nm.'+parts([('Calculate the pd needed to accelerate electrons from rest so that their de Broglie wavelength is 0.10 nm.',4),('Calculate the speed of a neutron with the same wavelength.',2),('Explain why a cricket ball travelling at the same speed as the neutron is never seen to diffract.',2)]),
      f'<b>a</b> <i>p</i> = <i>h</i>/{LAM} = 6.63{x10(-24)}{kgm} {M}; <i>E</i><sub>k</sub> = <i>p</i>²/2<i>m</i> {M} = 2.41{x10(-17)} J {M}; <i>V</i> = <i>E</i><sub>k</sub>/<i>e</i> = 150 V {M}<br><b>b</b> <i>v</i> = 6.63{x10(-24)} ÷ 1.675{x10(-27)} {M} = 4.0{x10(3)}{ms} {M}<br><b>c</b> Its mass is far greater, so its momentum is far greater and its wavelength is extremely small {M}. No gap is close to this size, so there is no noticeable diffraction {M}.',True)
    q('De Broglie suggested in 1924 that particles have a wavelength. Electron diffraction was first observed in 1927. Explain why the idea was not fully accepted until after 1927, and describe how the scientific community checks a result like this.',
      f'A new theory needs experimental evidence that supports its predictions, and there was none before 1927 {M}. The results are checked by independent scientists through peer review before publication {M}. Other groups repeat the experiment to confirm the result {M}.',m=3)

    q('Ultraviolet radiation has a wavelength of 250 nm.'+parts([('Calculate the momentum of one photon.',2),('Calculate the speed of an electron that has the same momentum as the photon.',1),('A student says that this electron must have the same energy as the photon. Use calculations to show that the student is wrong.',3)]),
      f'<b>a</b> <i>p</i> = <i>h</i>/{LAM} = 6.63{x10(-34)} ÷ (250{x10(-9)}) {M} = 2.65{x10(-27)}{kgm} {M}<br><b>b</b> <i>v</i> = <i>p</i>/<i>m</i> = 2.65{x10(-27)} ÷ 9.11{x10(-31)} = 2.9{x10(3)}{ms} {M}<br><b>c</b> Photon: <i>E</i> = <i>hc</i>/{LAM} = 7.96{x10(-19)} J {M}. Electron: ½<i>mv</i>² = 3.9{x10(-24)} J {M}. The photon has about 2{x10(5)} times more energy, so the student is wrong {M}.',True)
    q(f'<div class="figr">{row((ff_screen(2),"2.0 kV"),(ff_screen(5,False),"5.0 kV"))}</div>In an evacuated tube, electrons are accelerated from rest through a pd of 2.0 kV. They pass through a thin crystal to a fluorescent screen. The first diagram shows the pattern, with the bright rings drawn as dark lines. The pd is then increased to 5.0 kV. Only the central spot of the new pattern is shown.'+parts([('Calculate the ratio of the new de Broglie wavelength to the original one. Use your answer to help you complete the second diagram.',4),('The pd is returned to 2.0 kV, and the screen is moved further from the crystal. State and explain the effect on the rings, and explain why the wavelength of the electrons does not change.',3),(f'Photons also have momentum. One point is marked on the axes below. Sketch the graph of photon momentum against wavelength, and explain why it does not meet either axis.<div class="figc" style="margin:6px 0 2px">{ff_pl()}</div>',3),('State one observation that shows that light behaves as a wave.',1)]),
      f'<div class="figr">{row((ff_screen(5,True,112),"<b>a</b> 5.0 kV"),(ff_pl(True,235),"<b>c</b>"))}</div><b>a</b> <i>mv</i> = √(2<i>mE</i><sub>k</sub>) and <i>E</i><sub>k</sub> = <i>eV</i>, so the momentum is proportional to √<i>V</i> {M}. {LAM} = <i>h</i>/<i>mv</i>, so ratio = √(2.0 ÷ 5.0) = 0.63 {M}. The wavelength is shorter, so there is less diffraction: all three rings are smaller {M} and closer together {M}.<br><b>b</b> The rings are larger {M}. The electrons are diffracted through the same angles but travel further before they reach the screen, so they spread out more {M}. {LAM} = <i>h</i>/<i>mv</i>, and the momentum depends on the accelerating pd, which is unchanged, not on the distance to the screen {M}.<br><b>c</b> A smooth curve that gets less steep, through the marked point, (½{LAM}<sub>0</sub>, 2<i>p</i><sub>0</sub>) and (2{LAM}<sub>0</sub>, ½<i>p</i><sub>0</sub>) {M}. <i>p</i> = <i>h</i>/{LAM}, so however long the wavelength is, the momentum is never zero {M}. As the wavelength gets closer to zero, the momentum increases without limit, so the curve never reaches the momentum axis {M}.<br><b>d</b> Light diffracts when it passes through a narrow gap, or light from two slits forms interference fringes {M}. (The photoelectric effect shows particle behaviour.)',True)
# ---------- opener
B.append(f'''<div class="opener"><div class="ot"><span>Particles and radiation</span><b>2</b></div>
<div class="obj"><span class="pill">Objectives</span><p>After completing this chapter you should be able to:</p><ul>
<li>Describe atoms and nuclei and calculate specific charge <i data-ref="r21"></i></li>
<li>Explain nuclear stability and write decay equations <i data-ref="r22"></i></li>
<li>Calculate energies in annihilation and pair production <i data-ref="r23"></i></li>
<li>Describe interactions using exchange particles <i data-ref="r24"></i></li>
<li>Classify particles and apply conservation laws <i data-ref="r25"></i></li>
<li>Explain and use the photoelectric effect <i data-ref="r26"></i></li>
<li>Explain excitation, ionisation and line spectra <i data-ref="r27"></i></li>
<li>Use the de Broglie wavelength to explain diffraction <i data-ref="r28"></i></li></ul></div>
<div class="pic">{f_open()}<div class="cap">In a cloud chamber, alpha particles leave short, straight, thick tracks. Tracks from one source are often nearly the same length, because the alpha particles have the same energy. <i data-ref="rcc"></i></div>
<div class="pk"><span class="pill">Prior knowledge check</span>
<div class="k"><b>1</b><div>Write in standard form:{parts(['0.000&nbsp;000&nbsp;001','0.000&nbsp;000&nbsp;000&nbsp;000&nbsp;003'],1)}<i>← GCSE Mathematics</i></div></div>
<div class="k"><b>2</b><div>Without a calculator, work out {fr('6 × 10<sup>−19</sup>','2 × 10<sup>−26</sup>')}<br><i>← GCSE Mathematics</i></div></div>
<div class="k"><b>3</b><div>Name the two types of particle found in the nucleus of an atom. <i>← GCSE Physics</i></div></div>
<div class="k"><b>4</b><div>State what is emitted from the nucleus in:{parts(['alpha decay','beta-minus decay'],2)}<i>← GCSE Physics</i></div></div></div></div></div>''')

# ---------- 2.1
sec('2.1','Constituents of the atom <span style="font-size:13px;color:#456;margin-left:10px">AQA 3.2.1.1</span>')
add('<span id="r21"></span><div class="figr">'+f_atom()+'</div><p>An atom has a tiny, dense, positively charged <b>nucleus</b> surrounded by electrons. The nucleus contains protons and neutrons, which are both called <b>nucleons</b>.</p><p>The diagram shows a lithium atom. It isn\'t to scale: an atom is roughly 10&nbsp;000 times wider than its nucleus.</p><p>A neutral atom has equal numbers of protons and electrons.</p>')
add(f'''<table class="t"><tr><th>Particle</th><th>Charge / C</th><th>Relative charge</th><th>Mass / kg</th><th>Relative mass</th></tr>
<tr><td>proton</td><td>+1.60{x10(-19)}</td><td>+1</td><td>1.673{x10(-27)}</td><td>1</td></tr>
<tr><td>neutron</td><td>0</td><td>0</td><td>1.675{x10(-27)}</td><td>1</td></tr>
<tr><td>electron</td><td>−1.60{x10(-19)}</td><td>−1</td><td>9.11{x10(-31)}</td><td>about {fr(1,1800)}</td></tr></table><p style="margin-top:6px">The charge <i>e</i> and the three masses in kg are on the data sheet. Learn the relative values.</p>''')
key('<span id="r21n"></span>The proton number, <i>Z</i>, is the number of protons in the nucleus.<br>The nucleon number, <i>A</i>, is the number of protons plus the number of neutrons.',note('Notation','A nuclide of element X is written '+nuc('<i>A</i>','<i>Z</i>','X')+'. Its number of neutrons is <i>A</i> − <i>Z</i>.'))
p('An <b>ion</b> is an atom that has gained or lost electrons. The nucleus doesn\'t change. Losing electrons makes a positive ion and gaining electrons makes a negative ion.')
ex('Determine the number of protons, neutrons and electrons in the ion '+nuc(27,13,'Al')+'<sup>3+</sup>.',[
 ('Protons: <i>Z</i> = 13','The bottom number is the proton number.'),
 ('Neutrons: <i>A</i> − <i>Z</i> = 27 − 13 = 14','Subtract to find the neutrons. Don\'t give the nucleon number, 27.'),
 ('Electrons: 13 − 3 = 10','A 3+ ion has lost three electrons.')])
add('<h3 id="rsc">Specific charge</h3>','kwn')
key(f'Specific charge = {fr("charge","mass")}. Its unit is C&nbsp;kg<sup>−1</sup>.',note('Watch out','Use the <b>total</b> charge and the <b>total</b> mass of the particle, nucleus or ion in the question.'))
p(f'For a nucleus, the charge is <i>Ze</i> and the mass is <i>Zm</i><sub>p</sub> + (<i>A</i> − <i>Z</i>)<i>m</i><sub>n</sub>, using the proton and neutron masses on the data sheet. For an ion, use the overall charge of the ion. Electrons add so little mass that you can ignore them. The definition of specific charge isn\'t on the data sheet, so learn it. The data sheet does give the values for the proton and the electron.')
ex(f'Calculate the specific charge of:{parts(["an electron","a nucleus of "+nuc(56,26,"Fe")],2)}',[
 (f'<b>a</b>&ensp;{fr("−1.60 × 10<sup>−19</sup>","9.11 × 10<sup>−31</sup>")} = −1.76{x10(11)}{CK}','The electron is negative, so its specific charge is negative. Its magnitude is on the data sheet.'),
 (f'<b>b</b>&ensp;<i>Q</i> = 26 × 1.60{x10(-19)}<br>&emsp;&ensp;= 4.16{x10(-18)} C','Only the protons are charged, so use <i>Z</i> = 26.'),
 (f'&emsp;<i>m</i> = (26 × 1.673{x10(-27)})<br>&emsp;&emsp;&ensp;+ (30 × 1.675{x10(-27)})<br>&emsp;&ensp;= 9.37{x10(-26)} kg','All the nucleons have mass: 26 protons and 56 − 26 = 30 neutrons.'),
 (f'&emsp;{fr("4.16 × 10<sup>−18</sup>","9.37 × 10<sup>−26</sup>")} = 4.44{x10(7)}{CK}','Check the size: the answer for a nucleus is always less than the value for a proton, 9.58 × 10<sup>7</sup>, unless it is the proton itself.')])
ex(f'Calculate the specific charge of the ion {nuc(24,12,"Mg")}<sup>2+</sup>.',[
 (f'<i>Q</i> = 2 × 1.60{x10(-19)} = 3.20{x10(-19)} C','Use the charge on the <b>ion</b>, not the charge on the nucleus. This is the most likely mistake here.'),
 (f'<i>m</i> = (12 × 1.673{x10(-27)})<br>&emsp;&emsp;+ (12 × 1.675{x10(-27)})<br>&emsp;= 4.02{x10(-26)} kg','Ignore the mass of the electrons.'),
 (f'{fr("3.20 × 10<sup>−19</sup>","4.02 × 10<sup>−26</sup>")} = 7.96{x10(6)}{CK}',None)])
ex(f'A nucleus contains 17 protons and has a specific charge of 4.64{x10(7)}{CK}. Determine the number of neutrons in the nucleus.',[
 (f'<i>Q</i> = 17 × 1.60{x10(-19)} = 2.72{x10(-18)} C','Start with the charge, because you know <i>Z</i>.'),
 (f'<i>m</i> = {fr("2.72 × 10<sup>−18</sup>","4.64 × 10<sup>7</sup>")} = 5.86{x10(-26)} kg','Rearrange specific charge = charge ÷ mass.'),
 (f'Mass of protons = 17 × 1.673{x10(-27)}<br>&emsp;= 2.84{x10(-26)} kg','You know the number of protons, so find their mass.'),
 (f'Mass of neutrons = (5.86 − 2.84){x10(-26)}<br>&emsp;= 3.02{x10(-26)} kg','The rest of the mass is neutrons.'),
 (f'Neutrons = {fr("3.02 × 10<sup>−26</sup>","1.675 × 10<sup>−27</sup>")} = 18','Divide by the mass of one neutron. The answer must be a whole number.')],side=note('Mark scheme',f'Paper 1 June 2021 Q1.1 and June 2025 Q1.3 also accept mass ÷ 1.67{x10(-27)} kg for the number of nucleons. Here that gives 35, and 35 − 17 = 18.'))
add('<h3 id="riso">Isotopes</h3>','kwn')
key('Isotopes are atoms with the same number of protons but different numbers of neutrons.',note('Notation','“Same proton number, different nucleon number” means the same thing.'))
p(f'For example, {nuc(12,6,"C")} and {nuc(14,6,"C")} are isotopes of carbon. They have the same electron arrangement, so they have the same chemical properties. They have different masses, so their nuclei have different specific charges.')
ex(f'State and explain which nucleus has the greater specific charge: {nuc(12,6,"C")} or {nuc(14,6,"C")}. <span class="mk in">(3 marks)</span>',[
 ('Both nuclei have 6 protons, so they have the same charge.','1 mark: compare the charges.'),
 (f'{nuc(14,6,"C")} has two more neutrons, so it has a greater mass.','1 mark: compare the masses and say why they differ.'),
 (f'Specific charge = charge ÷ mass, so {nuc(12,6,"C")} has the greater specific charge.','1 mark: use the definition to reach a conclusion.')])
p(f'<b>Isotopic data</b> gives the relative amounts of each isotope in a sample. You can use the ratio of two isotopes to compare samples. For example, {nuc(14,6,"C")} is unstable but {nuc(12,6,"C")} is stable, so the ratio of {nuc(14,6,"C")} to {nuc(12,6,"C")} in once-living material falls with time after it dies.')

add('<p style="background:#f4f4f4;padding:8px 12px"><b>Every question in these exercises is at exam standard or above.</b> <span class="tag r" style="position:static">E</span> is typical exam standard. <span class="tag star" style="position:static">A*</span> is at the hardest end of the exam: multi-step, unfamiliar, or a type that examiners report many students get wrong.</p>','kwn')
x2A()
challenge(f'A positive ion has lost one electron and has a specific charge of 5.03{x10(6)}{CK}. The nucleus of the same atom has a specific charge of 4.53{x10(7)}{CK}. Determine <i>Z</i> and <i>A</i> for this atom.')

# ---------- 2.2
sec('2.2','Stable and unstable nuclei <span style="font-size:13px;color:#456;margin-left:10px">AQA 3.2.1.2</span>')
p('<span id="r22"></span>Protons in a nucleus repel each other because they are all positively charged. The gravitational attraction between them is far too weak to hold them together. Another force must act: the <b>strong nuclear force</b>.')
key('The strong nuclear force acts between nucleons. It is:<br>• repulsive at separations below about 0.5&nbsp;fm<br>• attractive from about 0.5&nbsp;fm to about 3&nbsp;fm<br>• negligible beyond about 3&nbsp;fm.',note('Notation','1&nbsp;fm (femtometre) = 1&nbsp;×&nbsp;10<sup>−15</sup>&nbsp;m'))
add('<div class="figc">'+f_force()+'<div class="fc">Force between two nucleons against separation. The curves show the shapes and aren\'t to scale.</div></div>')
add('<p>The strong nuclear force has the same effect between two protons, two neutrons, or a proton and a neutron. This explains four facts about nuclei:</p><ul class="ul"><li><b>Nuclei hold together.</b> At typical nucleon separations, the attraction is greater than the electrostatic repulsion between protons.</li><li><b>Nuclei don\'t collapse.</b> The force becomes repulsive at very short range.</li><li><b>Very large nuclei are unstable.</b> The strong nuclear force only acts between close neighbours, but the electrostatic repulsion acts between every pair of protons in the nucleus.</li><li><b>Heavy nuclei have more neutrons than protons.</b> Extra neutrons add strong nuclear force attraction to help hold the nucleus together, but they don\'t add any electrostatic repulsion.</li></ul>')
ex('Describe how the strong nuclear force between two nucleons varies with their separation. <span class="mk in">(3 marks)</span>',[
 ('It is repulsive for separations less than about 0.5 fm.','1 mark: the repulsive region, with a value.'),
 ('It is attractive from about 0.5 fm up to about 3 fm.','1 mark: the attractive region, with a value.'),
 ('It is negligible at separations greater than about 3 fm.','1 mark: the limit of its range. Always give numbers with this answer.')])
add('<h3 id="rdec">Alpha and beta-minus decay</h3>','kwn')
p('An unstable nucleus can become more stable by emitting radiation. Very large nuclei often decay by emitting an <b>alpha particle</b>, which is two protons and two neutrons. Nuclei with a high ratio of neutrons to protons (<b>neutron-rich</b> nuclei) decay by <b>beta-minus</b> emission.')
key(f'In alpha decay, <i>A</i> decreases by 4 and <i>Z</i> decreases by 2:<div class="eq">{nuc("<i>A</i>","<i>Z</i>","X")} → {nuc("<i>A</i> − 4","<i>Z</i> − 2","Y")} + {nuc(4,2,"α")}</div>')
key(f'In β<sup>−</sup> decay, a neutron changes into a proton. An electron and an antineutrino are emitted. <i>A</i> stays the same and <i>Z</i> increases by 1:<div class="eq">{nuc("<i>A</i>","<i>Z</i>","X")} → {nuc("<i>A</i>","<i>Z</i> + 1","Y")} + {nuc(0,"−1","e")} + {NUBAR}</div>',note('Watch out',f'You must include the antineutrino, {NUBAR}, in a β<sup>−</sup> equation. Its charge and nucleon number are both 0.'))
p('Neither decay equation is on the data sheet, and nor are the ranges of the strong nuclear force. You must recall them.')
ex(f'Complete the equation for each decay.{parts([nuc(210,84,"Po")+" decays to lead (Pb) by alpha emission.",nuc(60,27,"Co")+" decays to nickel (Ni) by β<sup>−</sup> emission."])}',[
 (f'<b>a</b>&ensp;{nuc(210,84,"Po")} → {nuc(206,82,"Pb")} + {nuc(4,2,"α")}','Check both rows balance: 210 = 206 + 4 and 84 = 82 + 2.'),
 (f'<b>b</b>&ensp;{nuc(60,27,"Co")} → {nuc(60,28,"Ni")} + {nuc(0,"−1","e")} + {NUBAR}','The electron counts as −1 on the bottom row, so 27 = 28 − 1.')])
ex(f'{nuc(235,92,"U")} decays through a series of α and β<sup>−</sup> emissions to the stable nuclide {nuc(207,82,"Pb")}. Determine the number of α particles and β<sup>−</sup> particles emitted.',[
 ('Change in <i>A</i> = 235 − 207 = 28<br>28 ÷ 4 = 7 α particles','Start with <i>A</i>, because only alpha decay changes it.'),
 ('After 7 α: <i>Z</i> = 92 − (7 × 2) = 78','Find <i>Z</i> after the alpha decays alone.'),
 ('82 − 78 = 4 β<sup>−</sup> particles','Each β<sup>−</sup> emission raises <i>Z</i> by 1.')])
add('<div class="prac" id="rcc"><span class="pill">Practical skills</span><p><b>Showing the range of alpha particles.</b> Alpha particles travel only a few centimetres in air.</p><ul class="ul"><li>In a <b>cloud chamber</b>, each alpha particle leaves a visible track. The track length shows its range.</li><li>With a <b>Geiger counter</b>, place the detector close to the source, then move it away in small steps. The range is the distance at which the count rate falls sharply to the background level.</li><li>A <b>spark counter</b> sparks only when alpha particles reach it, so the sparks stop when the source is beyond the range.</li></ul></div>')
add('<h3 id="rneu">Why the neutrino was needed</h3>','kwn')
add('<div class="figr">'+f_beta()+'</div><p>When a particular nuclide decays by β<sup>−</sup> emission, a fixed amount of energy is released. If only an electron were emitted, every β<sup>−</sup> particle would have almost the same kinetic energy.</p><p>Experiments show a continuous <b>range</b> of kinetic energies up to a maximum, as in the graph. Energy seemed to be missing from most decays.</p>')
key('The neutrino was hypothesised to account for conservation of energy in beta decay. It carries away the rest of the energy.')
ex('The graph above shows the kinetic energies of β<sup>−</sup> particles from one nuclide. Explain how it supports the existence of the antineutrino. <span class="mk in">(2 marks)</span>',[
 ('The β<sup>−</sup> particles are emitted with a range of kinetic energies.','1 mark: say what the graph shows.'),
 ('Each decay releases the same total energy, so another particle must carry away the difference in energy.','1 mark: link the fixed total energy to a second particle.')],
 note('Watch out','Writing only “energy must be conserved” doesn\'t earn the second mark. The mark scheme for Paper 1 June 2022 Q2.2 said this was not enough.'))

x2B()
challenge(f'A nucleus of nuclide {nuc("<i>A</i>","<i>Z</i>","X")} emits one α particle and then two β<sup>−</sup> particles.{parts(["Show that the final nuclide is an isotope of X.","Determine the change in the number of neutrons.","State, with a reason, whether the final nucleus has a greater or smaller specific charge than the original nucleus."])}')

# ================= 2.3
sec('2.3','Particles, antiparticles and photons <span style="font-size:13px;color:#456;margin-left:10px">AQA 3.2.1.3</span>')
key('<span id="r23"></span>Every type of particle has an antiparticle with the same mass and the same rest energy, but the opposite charge.',note('Notation','A bar over a symbol usually shows an antiparticle, for example '+PB+' for the antiproton.'))
add(tb(['Particle','Antiparticle','Charge of particle','Charge of antiparticle','Rest energy of each / MeV'],[[f'electron, {EM}',f'positron, {EP}','−1','+1','0.510999'],['proton, p',f'antiproton, {PB}','+1','−1','938.257'],['neutron, n',f'antineutron, {ab("n")}','0','0','939.551'],[f'neutrino, {NE}',f'antineutrino, {NEB}','0','0','0']]))
p(f'<b>Rest energy</b> is the energy equivalent of a particle\'s mass when it is at rest. The values are on the data sheet in MeV. To convert, use 1 MeV = 1.60{x10(-13)} J. This conversion isn\'t on the data sheet. It comes from <i>e</i> = 1.60{x10(-19)} C, which is. A photon has no rest energy: the data sheet gives 0.')
add('<h3 id="rph">Photons</h3>','kwn')
key(f'Electromagnetic radiation is emitted and absorbed as photons. The energy of one photon is:{eq("<i>E</i> = <i>hf</i> = "+fr("<i>hc</i>",LAM))}',note('Notation',f'<i>h</i> is the Planck constant, 6.63{x10(-34)} J&nbsp;s, and <i>c</i> is 3.00{x10(8)}{ms}. The equation and both constants are on the data sheet.'))
ex('Calculate the energy, in J and in eV, of a photon of wavelength 450 nm.',[
 (f'<i>E</i> = {fr("6.63 × 10<sup>−34</sup> × 3.00 × 10<sup>8</sup>","450 × 10<sup>−9</sup>")}<br>&emsp;= 4.42{x10(-19)} J','Convert nm to m before substituting.'),
 (f'{fr("4.42 × 10<sup>−19</sup>","1.60 × 10<sup>−19</sup>")} = 2.76 eV',f'Divide by 1.60 × 10<sup>−19</sup> to go from J to eV. Visible photons have energies of about 2 to 3 eV, so this is sensible.')])
add('<h3 id="ran">Annihilation and pair production</h3>','kwn')
key(f'<b>Annihilation:</b> a particle and its antiparticle meet, and their mass is converted into the energy of two photons.<br>Minimum energy of each photon = rest energy of <u>one</u> particle.')
key(f'<b>Pair production:</b> a photon\'s energy is converted into a particle and its antiparticle.<br>Minimum energy of the photon = rest energy of <u>both</u> particles.',note('Watch out','Decide whether you need one rest energy or two. The data sheet gives the value for one particle. Neither rule is on the data sheet.'))
add(note('Mark scheme','A positron produced in a decay soon meets an electron. Paper 1 June 2024 Q2.4 gave its mark for the annihilation of the positron with an electron, and did not allow words such as “elimination”.')+'<p>Any kinetic energy the particles have before annihilation is added to the energy of the photons. In pair production, photon energy above the minimum becomes kinetic energy of the new particles. A <b>PET scanner</b> uses annihilation: positrons from a tracer meet electrons in the body, and detectors pick up the pairs of gamma photons.</p>')
ex('A slow-moving positron annihilates with a slow-moving electron. Calculate the frequency and wavelength of each photon produced.',[
 (f'<i>E</i> = 0.510999 × 1.60{x10(-13)} = 8.18{x10(-14)} J','Two particles make two photons, so each photon has the rest energy of one particle.'),
 (f'<i>f</i> = {fr("<i>E</i>","<i>h</i>")} = {fr("8.18 × 10<sup>−14</sup>","6.63 × 10<sup>−34</sup>")} = 1.23{x10(20)} Hz','The energy must be in J.'),
 (f'{LAM} = {fr("<i>c</i>","<i>f</i>")} = 2.43{x10(-12)} m','This is in the gamma region, as expected.')])
ex('A gamma photon of energy 3.20 MeV produces an electron and a positron. Calculate the total kinetic energy of the two particles.',[
 ('Rest energy of the pair<br>&emsp;= 2 × 0.510999 = 1.022 MeV','Pair production needs the rest energy of both particles.'),
 ('Total kinetic energy = 3.20 − 1.022 = 2.18 MeV','The rest of the photon\'s energy becomes kinetic energy.')])
ex(f'Explain why the annihilation of a slow electron and positron produces two photons, not one.{sk(2)}',[
 ('Momentum must be conserved, and the total momentum before is about zero.','1 mark: use conservation of momentum, not energy.'),
 ('One photon would have momentum, so two photons are emitted in opposite directions to give zero total momentum.','1 mark: explain how two photons solve the problem.')])
x2C()
challenge('An electron and a positron, each with a kinetic energy of 0.25 MeV, collide head-on and annihilate. Calculate the wavelength of each photon produced.')

# ================= 2.4
sec('2.4','Particle interactions <span style="font-size:13px;color:#456;margin-left:10px">AQA 3.2.1.4</span>')
key('<span id="r24"></span>There are four fundamental interactions: gravity, electromagnetic, weak nuclear and strong nuclear.',note('Watch out','When you name a fundamental interaction, write “electromagnetic”, not “electrostatic” or “EM”. The mark scheme for Paper 1 June 2024 Q1.1 rejects both, and Paper 2 June 2020 Q5.1 rejects “electrostatic”.'))
p('When particles exert a force on each other, an <b>exchange particle</b> passes between them. It can transfer energy, momentum and sometimes charge. The exchange particles are <b>virtual</b>: they exist only for a very short time and aren\'t detected directly.')
add(note('Mark scheme','Paper 1 June 2024 Q1.4 gave separate marks for the virtual photon, for saying that it has momentum, and for using <b>conservation of momentum</b> to explain the change of path.')+'<p>As a model, imagine two people on ice throwing a heavy ball to each other. Each throw and each catch transfers momentum, so the people move apart. The model doesn\'t explain attraction.</p>')
add(tb(['Interaction','Exchange particle','Acts on'],[['strong nuclear','pion (between nucleons)','hadrons only'],['electromagnetic','virtual photon, γ','charged particles'],['weak nuclear',f'{WP} or {WM}','hadrons and leptons'],['gravity','not examined','everything with mass']])+'<p style="margin-top:6px">This table isn\'t on the data sheet, so learn it.</p>')
add('<h3 id="rwk">The weak interaction</h3>','kwn')
add(f'<p>You need to know four examples of the weak interaction. In each one, a proton changes into a neutron, or a neutron into a proton.</p>'+tb(['Process','Equation','Exchange particle'],[[f'{BM} decay',f'n → p + {EM} + {NEB}',WM],[f'{BP} decay',f'p → n + {EP} + {NE}',WP],['electron capture',f'p + {EM} → n + {NE}',f'{WP}, from the proton to the electron'],['electron–proton collision',f'p + {EM} → n + {NE}',f'{WM}, from the electron to the proton']]),'kwn')
add(row((fbm(),f'{BM} decay'),(fbp(),f'{BP} decay'),(fec(),'electron capture'),(fem(),'electron repulsion'))+row((fep(),'electron–proton collision'),(fqm(),f'{BM} decay: quarks'),(fqp(),f'{BP} decay: quarks'))+'<div class="fc" style="text-align:center">Read each diagram from bottom to top. Straight lines are particles and wavy lines are exchange particles. Quark diagrams show only the quark that changes.</div>')
key('Charge must balance at each junction of the diagram. Use this to choose between W<sup>+</sup> and W<sup>−</sup>.')
add(note('Mark scheme','In Paper 1 June 2025 Q1.1 the charge of the W had to fit both junctions for the arrow printed on the diagram, and changing the arrow was not accepted. A capital D for a down quark and β<sup>−</sup> for an electron were not accepted either.')+'<p>Some diagrams print an arrow on or beside the exchange particle to show which way it travels. Read the arrow first, then choose the sign. A W<sup>+</sup> travelling one way carries the same charge across as a W<sup>−</sup> travelling the other way, so either can be correct: it depends on the arrow. The table shows the usual choice for each process.</p><p>Write quarks in lower case: u, d and s.</p>')
ex(f'Potassium-40 can decay by electron capture. Explain which fundamental interaction is responsible.{sk(2)}',[
 ('The weak nuclear interaction.','1 mark: name the interaction.'),
 ('It involves both hadrons and leptons, and a quark changes type (up to down).','1 mark: give a reason. Leptons don\'t feel the strong interaction, so it can\'t be that.')],
 rep('In Paper 1 June 2017 Q1.2, over 80% named the weak interaction but fewer gave a reason, mainly because their answers mentioned only leptons. Paper 1 June 2024 Q1.3 did accept “it involves leptons”. The change of quark, or “both hadrons and leptons are involved”, is safe in both.'))
ex(f'Draw a diagram to represent {BP} decay. Label all the particles.{sk(3)}',[
 (fbp(170),None),('p → n on one side.','1 mark: hadrons in the right order.'),
 (f'{EP} and {NE} both leaving on the other side.',f'1 mark: a neutrino, not an antineutrino, goes with a positron.'),
 (f'{WP} joining the two sides.','1 mark: p (+1) becomes n (0), so the W must carry +1.')])
ex(f'Two protons pass close to each other and their paths change. Explain this using exchange particles.{sk(3)}',[
 ('The exchange particle is a virtual photon.','1 mark: identify it. Protons are charged, so the interaction is electromagnetic.'),
 ('The virtual photon carries momentum from one proton to the other.','1 mark: say what it transfers.'),
 ('Momentum is conserved, so each proton\'s momentum changes and its path changes.','1 mark: link momentum change to the change in path.')])
x2D()
challenge(f'An electron collides with a stationary proton: p + {EM} → n + {NE}. The rest energies are proton 938.257 MeV, neutron 939.551 MeV and electron 0.510999 MeV.{parts(["Explain why a slow-moving electron cannot cause this reaction.","Estimate the minimum kinetic energy the electron needs. Ignore the kinetic energy of the neutron and the energy of the neutrino."])}')

# ================= 2.5
sec('2.5','Classifying particles, quarks and conservation laws <span style="font-size:13px;color:#456;margin-left:10px">AQA 3.2.1.5 to 3.2.1.7</span>')
p('<span id="r25"></span>Particles are classified by whether they feel the strong interaction and by the quarks they contain. The data sheet lists each particle you need with its class and its rest energy.')
add('<div class="figc">'+f_tree()+'</div>')
key('Hadrons feel the strong interaction. Leptons don\'t.<br>The proton is the only stable baryon. All other baryons eventually decay into protons.',note('Notation','Antibaryons, such as <span style="white-space:nowrap">'+PB+',</span> contain three antiquarks.'))
add('<h3 id="rqk">Quarks</h3>','kwn')
add(tb(['Quark','Charge','Baryon number','Strangeness'],[['up, u',f'+{fr(2,3)}',f'+{fr(1,3)}','0'],['down, d',f'−{fr(1,3)}',f'+{fr(1,3)}','0'],['strange, s',f'−{fr(1,3)}',f'+{fr(1,3)}','−1']])+'<p style="margin-top:6px">This table is on the data sheet. Antiquarks have the opposite sign for every value, so '+SB+' has strangeness <b>+1</b>.</p>')
add(tb(['Baryons','Antibaryons','Pions','Kaons'],[['p = uud<br>n = udd',f'{PB} = {UB}{UB}{DB}<br>{ab("n")} = {UB}{DB}{DB}',f'{PIP} = u{DB}<br>{PIM} = {UB}d<br>{PI0} = u{UB} or d{DB}',f'{KP} = u{SB}&emsp;{KM} = {UB}s<br>{K0} = d{SB}&emsp;{K0B} = {DB}s']])+f'<p style="margin-top:6px">You don\'t need to memorise all of these. Learn p and n, then build the mesons from their charge and strangeness. None of these structures is on the data sheet.</p>')
key(f'In {BM} decay a down quark changes to an up quark. In {BP} decay an up quark changes to a down quark.')
add('<h3 id="rlep">Leptons and lepton number</h3>','kwn')
p(f'The leptons are the electron, the muon and their neutrinos. There are two separate lepton numbers, and each one is conserved.')
add(tb(['','Lepton number +1','Lepton number −1'],[['electron lepton number, <i>L</i><sub>e</sub>',f'{EM}, {NE}',f'{EP}, {NEB}'],['muon lepton number, <i>L</i><sub>μ</sub>',f'{MUM}, {NM}',f'{MUP}, {NMB}']])+f'<p style="margin-top:6px">A muon decays into an electron: {MUM} → {EM} + {NEB} + {NM}. Hadrons have lepton number 0 and leptons have baryon number 0. The lepton numbers are on the data sheet.</p>')
add('<h3 id="rstr">Strange particles</h3>','kwn')
key('Strange particles are produced in pairs by the strong interaction and decay by the weak interaction.<br>Kaons are strange particles that can decay into pions.')
p('Strangeness is conserved in the strong interaction. That\'s why strange particles are made in pairs: if one has strangeness +1, another must have −1. In the weak interaction, strangeness can stay the same or change by +1 or −1.')
add('<h3 id="rcon">Conservation laws</h3>','kwn')
add(tb(['Quantity','Strong interaction','Weak interaction'],[['charge, <i>Q</i>','conserved','conserved'],['baryon number, <i>B</i>','conserved','conserved'],['<i>L</i><sub>e</sub> and <i>L</i><sub>μ</sub>','conserved','conserved'],['strangeness, <i>S</i>','<b>conserved</b>','can change by 0, +1 or −1'],['energy and momentum','conserved','conserved']])+'<p style="margin-top:6px">This table isn\'t on the data sheet.</p>')
add(note('Watch out','“Strangeness is conserved” isn\'t a complete reason. Give the values before and after.')+'<p><b>To identify the interaction:</b> if a neutrino or antineutrino is involved, or strangeness changes, or a quark changes type, it is the weak interaction. Charged leptons alone don\'t prove this: annihilation and pair production are electromagnetic. If only hadrons are involved and strangeness is conserved, it can be the strong interaction.</p><p>New results in particle physics need very large, expensive experiments. Big international teams build them, collect the data and check each other\'s conclusions before a result is accepted.</p>')
ex(f'Determine whether this decay is possible: n → p + {EM} + {NE}.{sk(2)}',[
 ('<i>Q</i>: 0 = 1 − 1 + 0, conserved<br><i>B</i>: 1 = 1 + 0 + 0, conserved','Check charge and baryon number first.'),
 ('<i>L</i><sub>e</sub>: 0 ≠ 0 + 1 + 1','1 mark: correct lepton numbers. An electron and a neutrino are both +1.'),
 ('Electron lepton number is not conserved, so the decay is not possible.','1 mark: name the law that is broken. An antineutrino would make it work.')])
ex(f'{PIM} + p → {K0} + {L0} is a strong interaction. The {L0} is a baryon with strangeness −1. Show that the interaction obeys the conservation laws for charge, baryon number and strangeness.{sk(3)}',[
 ('<i>Q</i>: −1 + 1 = 0 + 0','1 mark: charge.'),('<i>B</i>: 0 + 1 = 0 + 1','1 mark: baryon number. Mesons have baryon number 0.'),
 (f'<i>S</i>: 0 + 0 = +1 + (−1)',f'1 mark: strangeness. {K0} is d{SB}, so its strangeness is +1.')])
ex(f'In the strong interaction p + p → p + {KP} + X, only X is unknown. Deduce the quark structure of X.{sk(3)}',[
 ('<i>Q</i>: 2 = 1 + 1 + 0, so X has charge 0','Use each conservation law in turn.'),
 ('<i>B</i>: 2 = 1 + 0 + 1, so X is a baryon','1 mark: baryon number 1 means three quarks.'),
 ('<i>S</i>: 0 = 0 + 1 − 1, so X has strangeness −1','1 mark: one strange quark.'),
 (f'X = uds','1 mark: with s (−⅓), the other two must add to +⅓: u and d.')])
x2E()
challenge(f'The Ω<sup>−</sup> particle was discovered in the strong interaction {KM} + p → {K0} + {KP} + Ω<sup>−</sup>.{parts(["Deduce the quark structure of the Ω<sup>−</sup>.","Determine the smallest number of weak decays needed before the Ω<sup>−</sup> and its decay products include no strange particles. Explain your answer."])}')

# ================= 2.6
sec('2.6','The photoelectric effect <span style="font-size:13px;color:#456;margin-left:10px">AQA 3.2.2.1</span>')
p('<span id="r26"></span>When electromagnetic radiation of high enough frequency shines on a metal, electrons are emitted from its surface. These are called <b>photoelectrons</b>. You can show this with a charged zinc plate on an electroscope: ultraviolet light makes a negatively charged plate discharge, but visible light doesn\'t.')
key(f'The threshold frequency, <i>f</i><sub>0</sub>, is the minimum frequency of radiation that will release photoelectrons from a metal.<br>The work function, {PH}, is the minimum energy needed to remove an electron from the surface of a metal.')
key(f'Photoelectric equation:{eq(HF+" = "+PH+" + "+EK)}At the threshold frequency, {EK} = 0, so <i>hf</i><sub>0</sub> = {PH}. The photoelectric equation is on the data sheet, but <i>hf</i><sub>0</sub> = {PH} isn\'t.',note('Watch out','Work functions are often given in eV. Convert to J before you use '+HF+'.'))
p(f'<b>Why there is a threshold.</b> Each photon gives all its energy to one electron. If {HF} is less than {PH}, no electron can escape, however many photons arrive. The wave model predicts that any frequency would work eventually, because energy would build up. It doesn\'t, so this is evidence that light behaves as particles.')
add(note('Watch out','At constant <b>power</b>, a higher frequency means fewer photons per second, so a smaller current, if the same fraction of the photons releases electrons.')+f'<p><b>Why there is a maximum kinetic energy.</b> An electron at the surface needs only {PH} to escape. Electrons deeper in the metal need more energy to reach the surface, so they leave with less kinetic energy.</p>')
add('<div class="figc">'+f_ek()+f'<div class="fc">{EK} against frequency. The gradient is <i>h</i> for every metal; only the intercepts change.</div></div>')
key(f'The stopping potential, {VS}, is the potential difference needed to stop the photoelectrons with the maximum kinetic energy:{eq("<i>eV</i><sub>s</sub> = "+EK)}This isn\'t on the data sheet.')
add('<div class="figr">'+f_iv()+f'</div><p><b>Current and intensity.</b> At a fixed frequency, a higher intensity means more photons arrive each second, so more electrons are released each second and the current is larger. {EK} and {VS} don\'t change.</p><p>The current levels off when every photoelectron released reaches the other electrode. It falls when the pd is reversed, because fewer electrons have enough kinetic energy to cross.</p>')
ex(f'Light of wavelength 320 nm is incident on a metal of work function 2.9 eV. Calculate the maximum speed of the photoelectrons.',[
 (f'{HF} = {fr("6.63 × 10<sup>−34</sup> × 3.00 × 10<sup>8</sup>","320 × 10<sup>−9</sup>")}<br>&emsp;&ensp;= 6.22{x10(-19)} J','Find the photon energy first.'),
 (f'{PH} = 2.9 × 1.60{x10(-19)} = 4.64{x10(-19)} J','Put both energies in J.'),
 (f'{EK} = 6.22{x10(-19)} − 4.64{x10(-19)}<br>&emsp;&emsp;= 1.58{x10(-19)} J','Rearrange the photoelectric equation.'),
 (f'<i>v</i> = √{fr("2 × 1.58 × 10<sup>−19</sup>","9.11 × 10<sup>−31</sup>")} = 5.9{x10(5)}{ms}',f'Use {EK} = ½<i>mv</i>², with the mass of an electron.')])
ex(f'Explain why no photoelectrons are released from a metal when the frequency of the light is below a certain value.{sk(3)}',[
 (f'Light consists of photons, each with energy {HF}.','1 mark: mention photons and link their energy to frequency.'),
 ('One photon interacts with one electron.','1 mark: the one-to-one interaction.'),
 ('An electron is released only if the photon energy is at least the work function, the minimum energy needed to leave the surface.','1 mark: say what the work function is, not just its name.')])
ex(f'Light above the threshold frequency shines on a metal. The frequency is increased but the power of the light reaching the metal is kept constant. The same fraction of the photons releases electrons. State and explain what happens to {EK} and to the number of photoelectrons released per second.{sk(4)}',[
 (f'{EK} increases, because each photon has more energy and the work function is unchanged.','2 marks: the change and the reason.'),
 ('Fewer photoelectrons are released per second, because the same power is carried by fewer photons, each with more energy.','2 marks. “Constant power” is the key phrase. If the <i>number of photons</i> were constant, this answer would change.')])
x2F()
challenge(f'Radiation of frequency 8.0{x10(14)} Hz gives a stopping potential of 1.10 V for a metal. For the same metal, a frequency of 1.10{x10(15)} Hz gives 2.34 V. Use these results to determine a value for the Planck constant and the work function of the metal in eV.')

# ================= 2.7
sec('2.7','Electron collisions and energy levels <span style="font-size:13px;color:#456;margin-left:10px">AQA 3.2.2.2 and 3.2.2.3</span>')
key('<span id="r27"></span>One electron volt is the energy transferred when an electron moves through a potential difference of one volt:<br>1 eV = 1.60 × 10<sup>−19</sup> J. The data sheet gives <i>e</i>, not this conversion.')
p('Electrons in an atom can have only certain energies, called <b>energy levels</b>. The lowest level is the <b>ground state</b>. The values are negative because an electron must <i>gain</i> energy to escape from the atom.')
add(f'<div class="figr">{f_levels(HL,290,[(100,86,122,"1.89"),(170,122,200,"10.2")])}<div class="fc">Energy levels of hydrogen (not to scale)</div></div>'+f'<div class="key"><span class="sq"></span><div><b>Excitation:</b> an electron in an atom moves to a higher energy level.<br><b>Ionisation:</b> electrons are removed from (or added to) an atom or molecule.</div></div><p style="margin-top:8px">An atom can gain this energy in two ways:</p><ul class="ul"><li><b>Collision with a free electron.</b> The free electron transfers exactly the energy needed and keeps the rest as kinetic energy.</li><li><b>Absorbing a photon.</b> The photon is absorbed completely, so for excitation its energy must <i>exactly</i> equal the difference between two levels.</li></ul>')
p('The <b>ionisation energy</b> is the energy needed to remove an electron from an atom in its ground state: 13.6 eV for hydrogen. An electron gains this much kinetic energy when it is accelerated from rest through 13.6 V. This pd is called the ionisation potential.')
key(f'When an atom de-excites, an electron moves to a lower level and a photon is emitted:{eq(HF+" = <i>E</i><sub>1</sub> − <i>E</i><sub>2</sub>")}This is on the data sheet.')
add('<h3 id="rls">Line spectra</h3>','kwn')
add(f'<p>A hot, low-pressure gas gives an <b>emission line spectrum</b>: a few bright lines at particular wavelengths. White light that passes through a cool gas gives an <b>absorption spectrum</b>: a continuous spectrum with dark lines at the same wavelengths. Each element has its own set of lines. You can see them through a diffraction grating.</p><p>An atom can absorb a photon only if it is already in the lower of the two levels, so a gas does not always absorb every wavelength that it can emit.</p>')
ex(f'Explain how a line spectrum is evidence for discrete energy levels in atoms.{sk(3)}',[
 ('Each line has one wavelength, so its photons all have one particular energy.','1 mark: link a line to a photon energy.'),
 ('A photon is emitted when an electron moves from a higher level to a lower one, and its energy equals the difference between the levels.','1 mark: link photons to transitions.'),
 ('Only certain energies are seen, so only certain differences, and so only certain levels, exist.','1 mark: the conclusion.')])
ex('Calculate the wavelength of the photon emitted when a hydrogen atom moves from <i>n</i> = 3 to <i>n</i> = 2.',[
 ('Δ<i>E</i> = −1.51 − (−3.40) = 1.89 eV','Subtract the levels. Take care with the negative signs.'),
 (f'&emsp;&ensp;= 1.89 × 1.60{x10(-19)} = 3.02{x10(-19)} J','Convert to J.'),
 (f'{LAM} = {fr("<i>hc</i>","Δ<i>E</i>")} = {fr("6.63 × 10<sup>−34</sup> × 3.00 × 10<sup>8</sup>","3.02 × 10<sup>−19</sup>")}<br>&emsp;= 6.58{x10(-7)} m','658 nm is red light, a line in the visible spectrum of hydrogen.')])
ex('Electrons with kinetic energy 12.5 eV collide with hydrogen atoms in the ground state. Determine the number of different wavelengths that could be emitted.',[
 ('To <i>n</i> = 2: 10.2 eV. To <i>n</i> = 3: 12.09 eV.<br>To <i>n</i> = 4: 12.75 eV, which is too much.','Find the highest level the atoms can reach.'),
 ('From <i>n</i> = 3: 3→2, 3→1 and 2→1','List every possible downward step, including those in stages.'),
 ('3 wavelengths','From <i>n</i> = 4 there would be 6, and from <i>n</i> = 5 there would be 10.')])
add('<h3 id="rft">The fluorescent tube</h3>','kwn')
ex(f'Explain how a fluorescent tube containing mercury vapour produces visible light.{sk(4)}',[
 ('A high pd accelerates free electrons through the tube.','Set the scene. This is often given in the question.'),
 ('The electrons collide with mercury atoms and excite or ionise them.','1 mark: collisions with <b>atoms</b>.'),
 ('The mercury atoms de-excite and emit photons of ultraviolet radiation.','1 mark: ultraviolet, not visible.'),
 ('The coating on the inside of the glass absorbs these photons and its atoms are excited.','1 mark: the coating absorbs ultraviolet.'),
 ('The coating de-excites in smaller steps, so it emits lower-energy photons of visible light.','1 mark: smaller steps mean visible photons.')])
x2G()
challenge(f'A hydrogen atom in the <i>n</i> = 4 level returns to the ground state in three steps.{parts(["Calculate the energy, in eV, of each photon emitted.","One of these photons is absorbed by another hydrogen atom that is in the <i>n</i> = 2 level. Deduce which photon could ionise this atom, and calculate the kinetic energy of the electron released."])}')

# ================= 2.8
sec('2.8','Wave–particle duality <span style="font-size:13px;color:#456;margin-left:10px">AQA 3.2.2.4</span>')
key('<span id="r28"></span>The photoelectric effect shows that electromagnetic waves can behave as particles.<br>Electron diffraction shows that particles can behave as waves.')
key(f'A particle with momentum <i>mv</i> has a de Broglie wavelength:{eq(LAM+" = "+fr("<i>h</i>","<i>mv</i>"))}This is on the data sheet.',note('Notation',f'A photon also has momentum: <i>p</i> = <i>h</i>/{LAM}. Photons have no mass, so <i>mv</i> doesn\'t work for them.'))
add('<div class="figr">'+row((f_rings([28,48,66],120),'lower speed'),(f_rings([18,31,43],120),'higher speed'))+'</div><p>When a beam of electrons passes through thin graphite, a pattern of bright rings appears on a fluorescent screen. The spacing between the carbon atoms is similar to the wavelength of the electrons, so the electrons <b>diffract</b> and then interfere.</p><p>If electrons behaved only as particles, you would see a single patch of light.</p><p>Light diffracts and interferes too, for example at a diffraction grating. That is the evidence that light behaves as a wave.</p>')
key('Greater momentum → shorter wavelength → less diffraction → smaller rings, closer together.')
add(rep('Paper 1 June 2023 Q13, on a change to a ring pattern, was one of the five most demanding multiple-choice questions: fewer than 40% of students got these right.')+'<p>Ideas about matter have changed over time as new evidence appeared. De Broglie\'s idea was accepted only after experiments showed electron diffraction. New claims are checked by other scientists through <b>peer review</b> and by repeating the experiments.</p>')
ex(f'Electrons are accelerated from rest through a pd of 2.5 kV. Calculate their de Broglie wavelength.',[
 (f'<i>E</i><sub>k</sub> = <i>eV</i> = 1.60{x10(-19)} × 2500<br>&emsp;&ensp;= 4.0{x10(-16)} J','The work done by the pd becomes kinetic energy.'),
 (f'<i>mv</i> = √(2<i>mE</i><sub>k</sub>) = 2.70{x10(-23)}{kgm}','This comes from <i>E</i><sub>k</sub> = ½<i>mv</i>². You can find <i>v</i> first instead.'),
 (f'{LAM} = {fr("6.63 × 10<sup>−34</sup>","2.70 × 10<sup>−23</sup>")} = 2.5{x10(-11)} m','Compare with the spacing of atoms, about 10<sup>−10</sup> m, to see whether diffraction is noticeable.')])
ex(f'The accelerating pd in an electron diffraction tube is increased. Explain what happens to the diameter of the rings.{sk(3)}',[
 ('The electrons have a greater speed, so a greater momentum.','1 mark: link pd to momentum.'),
 (f'Since {LAM} = <i>h</i>/<i>mv</i>, their wavelength is shorter.','1 mark: link momentum to wavelength.'),
 ('There is less diffraction, so the rings have smaller diameters.','1 mark: link wavelength to the pattern.')])
x2H()
challenge('A photon and an electron each have a wavelength of 0.20 nm. Calculate the ratio of the energy of the photon to the kinetic energy of the electron.')

# ================= mixed
add(pill('Mixed exercise','2'),'kwn'); qn=0; cur='Mixed'
add('<p class="it">These questions combine sections from the whole chapter. Use the data sheet.</p>','kwn')
Q(f'{nuc(22,11,"Na")} decays to a nuclide of neon (Ne) by {BP} emission.'+parts([(f'Calculate the specific charge of the {nuc(22,11,"Na")} nucleus.',2),('Write an equation for the decay.',2),('State the change in quark character and the exchange particle involved.',2),('The positron slows almost to rest and annihilates with a stationary electron. Calculate the wavelength of each photon produced.',3),('The positrons are emitted with a range of kinetic energies. Explain what this suggests.',2)]),'A*')
Q(f'A beam of kaons strikes a target containing neutrons and this strong interaction takes place: {KM} + n → {PIM} + {L0}. The {L0} has strangeness −1.'+parts([(f'State whether each of the four particles is a baryon or a meson.',2),('Show that the interaction obeys the conservation laws for charge, baryon number and strangeness.',3),(f'The {L0} decays: {L0} → n + {PI0}. Explain which interaction is responsible.',2),(f'Deduce the quark structure of the {L0}.',1)]),'A*')
Q(f'A cosmic ray collision produces a {PIP}, which decays at rest: {PIP} → {MUP} + {NM}.'+parts([('Show that charge, baryon number and muon lepton number are conserved.',2),('Calculate the energy released in the decay. Use the rest energies on the data sheet.',1),(f'Complete the equation for the decay of the muon: {MUP} → {EP} + ____ + ____',2),('Explain why the strong interaction cannot be responsible for either decay.',1)]),'A*')
Q('Mercury atoms in a lamp emit photons of energy 4.9 eV. The photons are incident on a zinc surface of work function 4.3 eV.'+parts([('Explain, in terms of energy levels, how the mercury atoms emit these photons.',2),('State the stopping potential for the photoelectrons.',1),('Calculate the de Broglie wavelength of the fastest photoelectrons.',3),('A sheet of glass that absorbs ultraviolet is placed in front of the zinc. State and explain the effect on the emission of photoelectrons.',2)]),'A*')
Q('Electrons are accelerated from rest through a pd of 100 V.'+parts([('Calculate their de Broglie wavelength.',3),('The electrons pass through a thin crystal and form rings on a screen. Explain the effect on the rings if protons with the same kinetic energy are used instead.',3),('Some of the electrons enter hydrogen gas. Explain whether one electron could ionise more than one hydrogen atom.',2)]),'A*')
Q('Discuss how the photoelectric effect and electron diffraction changed the way that scientists describe light and matter. In your answer, describe the key observations and explain why each one could not be explained by the earlier model.',m=6,tag='E')
q(f'An atom of {nuc(16,8,"O")} loses two electrons. The ion that forms is accelerated from rest through a pd of 1.5 kV. How much kinetic energy does the ion gain?'+mcq(['1.5 keV','3.0 keV','12 keV','24 keV']),f'<b>B</b> {M} The ion has a charge of 2<i>e</i>, so it gains 2 × 1.5 keV. A is for a charge of <i>e</i>, C uses the charge of the nucleus (8<i>e</i>) and D uses the nucleon number.',m=1)
q(f'A photon and an electron have the same wavelength. The speed of the electron is <i>v</i>, which is much less than the speed of light <i>c</i>. What is '+fr('energy of the photon','kinetic energy of the electron')+'?'+mcq([fr('<i>v</i>','2<i>c</i>'),fr('<i>c</i>','<i>v</i>'),fr('2<i>c</i>','<i>v</i>'),fr('2<i>c</i>²','<i>v</i>²')]),f'<b>C</b> {M} The same wavelength means the same momentum, <i>h</i>/{LAM} = <i>mv</i>. The photon has energy <i>hc</i>/{LAM} = <i>mvc</i>, and <i>mvc</i> ÷ ½<i>mv</i>² = 2<i>c</i>/<i>v</i>. B leaves out the ½.',True,1)
q('A particle with a larger rest energy has a larger mass. Which of these particles is the <b>hadron</b> with the specific charge of greatest magnitude?'+mcq(['antiproton',f'{KM}',f'{MUM}',f'{PIP}']),f'<b>D</b> {M} All four have a charge of magnitude <i>e</i>, so the smallest mass gives the greatest specific charge. The muon has the smallest rest energy (105.659 MeV), but it is a lepton. The charged pion (139.576 MeV) has the smallest rest energy of the three hadrons.',m=1)
q(f'A light-emitting diode (LED) starts to emit light when the pd across it reaches a threshold value <i>V</i>. A student increases the pd across each of four LEDs slowly and records the pd at which light is first seen. The table also gives {LAM}, the wavelength at which the light from each LED is most intense.'+tb([f'{LAM} / nm','630','590','525','470'],[['<i>V</i> / V','1.84','2.03','2.28','2.49']])+parts([(f'By considering one electron that crosses an LED at the threshold pd, derive an equation for the Planck constant <i>h</i> in terms of <i>V</i>, {LAM}, <i>c</i> and <i>e</i>. State the assumption that you make about energy.',2),('Use <b>all</b> the data to determine a mean value for <i>h</i>. Give your answer to 3 significant figures.',3),('Calculate the percentage difference between this value and the value on the data sheet.',1),('The student says, “My value is too low because some of the energy lost by each electron heats the LED instead of becoming the energy of a photon.” Evaluate this explanation.',3),('Suggest why it is difficult to judge the threshold pd in this experiment, and suggest one improvement to the method.',2),('Another student suggests using only the LED that gives the value of <i>h</i> closest to the data sheet value. Explain why it is better to use all four LEDs.',2)]),
  f'<b>a</b> Assume that all the energy lost by one electron, <i>eV</i>, becomes the energy of one photon {M}. <i>eV</i> = <i>hc</i>/{LAM}, so <i>h</i> = <i>eV</i>{LAM}/<i>c</i> {M}<br><b>b</b> Correct substitution for one LED, for example 1.60{x10(-19)} × 1.84 × 630{x10(-9)} ÷ 3.00{x10(8)} {M}; a value for every LED: 6.18, 6.39, 6.38 and 6.24 (all × 10<sup>−34</sup> J&nbsp;s) {M}; mean = 6.30{x10(-34)} J&nbsp;s {M}. Do not change your answer to match the data sheet.<br><b>c</b> (6.63 − 6.30) ÷ 6.63 = 5.0% {M}<br><b>d</b> If some of the energy heats the LED, the photon energy <i>hc</i>/{LAM} is less than <i>eV</i> {M}. Then <i>eV</i>{LAM}/<i>c</i> is greater than <i>h</i>, so the calculated value would be too high {M}. The student’s value is too low, so this cannot be the explanation {M}.<br><b>e</b> The light is very dim at first, so there is no clear pd at which it starts {M}. Work in a darkened room, or view the LED through a dark tube, or use a light sensor {M}.<br><b>f</b> The values are scattered, and a mean of all four reduces the effect of random errors {M}. The LED should not be chosen because it gives the expected answer: that is biased, and its closeness could be chance {M}.',True)
q(f'A thin nickel foil in a vacuum contains some atoms of {nuc(63,28,"Ni")}, which decay to copper (Cu) by {BM} emission. Ultraviolet radiation is directed at the foil, so it also releases photoelectrons.'+parts([('State how the two processes differ in each of these ways. Refer to <b>both</b> processes each time.<ul class="ul"><li>where the emitted electron comes from</li><li>the interaction or particle that causes the electron to be emitted</li><li>the effect on nuclei in the foil</li></ul>',3),('In both processes, electrons are emitted with a range of kinetic energies up to a maximum. Explain why, for each process.',4),(f'The maximum kinetic energy of the {BM} particles is 67 keV. The ultraviolet radiation has a wavelength of 180 nm and the work function of nickel is 5.0 eV. Calculate the pd needed to stop the fastest electrons from each process.',3)]),
  f'<b>a</b> In {BM} decay the electron is created in the nucleus when a neutron changes to a proton, but a photoelectron was already in the metal {M}. {BM} decay is caused by the weak interaction, with a {WM} as the exchange particle, but a photoelectron is released when an electron absorbs a photon {M}. In {BM} decay a nucleus gains a proton and loses a neutron, so it becomes copper, but in the photoelectric effect no nucleus changes and the foil only loses negative charge {M}.<br><b>b</b> {BM} decay: each decay releases the same total energy {M}, which is shared in different proportions between the {BM} particle and an antineutrino {M}. Photoelectric effect: each photon gives the same energy <i>hf</i> to one electron {M}. The work function is the minimum energy needed to leave the metal, and electrons from deeper in the metal need more, so they have less kinetic energy {M}.<br><b>c</b> Photon energy = <i>hc</i>/{LAM} = 1.105{x10(-18)} J = 6.9 eV {M}; photoelectrons: 6.9 − 5.0 = 1.9 eV, so 1.9 V {M}; {BM} particles: 6.7{x10(4)} V {M}',True)
q(f'In an electron diffraction tube, electrons are accelerated from rest through a pd <i>V</i> and then pass through a thin crystal. The table shows the diameter <i>D</i> of one bright ring on the screen. The rings are broad, so the uncertainty in each diameter is ±1 mm.'+tb(['<i>V</i> / kV','2.0','3.0','4.0','5.0'],[['<i>D</i> / mm','35','28','25','22']])+parts([('Test whether the data support the relationship <i>D</i> ∝ '+fr(1,'√<i>V</i>')+'.',3),('The diameter of a ring is directly proportional to the wavelength of the electrons. Explain why the relationship in part <b>a</b> is expected.',3),('Use the data to predict the pd that would give a ring of diameter 30 mm.',2),('A student says, “Doubling the pd doubles the kinetic energy of the electrons, so it halves the diameter of the ring.” Discuss this statement. Refer to the data in your answer.',3)]),
  f'<b>a</b> <i>D</i>√<i>V</i> (with <i>D</i> in mm and <i>V</i> in kV) calculated for two rows {M} and for all four: 49.5, 48.5, 50.0 and 49.2 {M}. The values are all within 2% of their mean. This is less than the uncertainty in each diameter (3% to 5%), so <i>D</i>√<i>V</i> is constant and the data support the relationship {M}.<br><b>b</b> The kinetic energy of an electron is <i>eV</i> = ½<i>mv</i>² {M}, so its momentum <i>mv</i> = √(2<i>meV</i>) is proportional to √<i>V</i> {M}. {LAM} = <i>h</i>/<i>mv</i>, so {LAM}, and therefore <i>D</i>, is proportional to 1/√<i>V</i> {M}.<br><b>c</b> √<i>V</i> = 49.3 ÷ 30 {M}, so <i>V</i> = 2.7 kV (accept 2.6 to 2.8 kV) {M}<br><b>d</b> The first part is correct: the kinetic energy is <i>eV</i>, so it doubles {M}. The momentum increases by a factor of only √2, so the wavelength and the diameter are divided by √2, not by 2 {M}. In the data, <i>D</i> falls from 35 mm at 2.0 kV to 25 mm at 4.0 kV, which is 0.71 times and not half {M}.',True)
q(f'A slow positron can join with an electron, and the two particles orbit each other for a very short time before they annihilate. This “atom” is called positronium. It has energy levels, like a hydrogen atom. The ground state is at −6.8 eV and the first excited state is at −1.7 eV.'+parts([('State why positronium is not a hadron, and name the fundamental interaction that holds it together.',2),('Positronium in the first excited state moves to the ground state and emits a photon. Calculate the wavelength of the photon, and state the part of the electromagnetic spectrum that it belongs to.',3),('A photon of wavelength 150 nm ionises positronium in the ground state, so that the electron and the positron separate. Assume that they share the kinetic energy equally. Calculate the de Broglie wavelength of the electron.',4),('When positronium at rest annihilates, it usually produces two photons. Show that the energy of each of these photons is about 10<sup>5</sup> times the energy of the photon in part <b>b</b>.',2),('Positronium at rest sometimes annihilates to produce three photons. In one of these events, two of the photons have energies of 0.42 MeV and 0.35 MeV. Calculate the energy of the third photon.',1),('Explain why positronium at rest can never annihilate to produce only one photon.',2)]),
  f'<b>a</b> The electron and the positron are leptons, so positronium is not made of quarks (or does not feel the strong interaction) {M}. Electromagnetic {M}<br><b>b</b> Δ<i>E</i> = −1.7 − (−6.8) = 5.1 eV = 8.16{x10(-19)} J {M}; {LAM} = <i>hc</i>/Δ<i>E</i> = 2.4{x10(-7)} m {M}; ultraviolet {M}<br><b>c</b> Photon energy = <i>hc</i>/{LAM} = 1.326{x10(-18)} J (8.29 eV) {M}; energy left after ionisation = 8.29 − 6.8 = 1.49 eV, so each particle has 0.744 eV = 1.19{x10(-19)} J {M}; <i>p</i> = √(2<i>mE</i><sub>k</sub>) = 4.66{x10(-25)}{kgm} {M}; {LAM} = <i>h</i>/<i>p</i> = 1.4{x10(-9)} m {M}<br><b>d</b> The two photons share the rest energy of two particles, so each has 0.510999 MeV (a few eV can be ignored) {M}; 0.510999{x10(6)} ÷ 5.1 = 1.0{x10(5)} {M}<br><b>e</b> (2 × 0.510999) − 0.42 − 0.35 = 0.25 MeV {M}<br><b>f</b> The total momentum before is zero, and momentum is conserved {M}. A single photon always has momentum, so the total after could not be zero {M}.',True)
q(f'Aluminium parts inside a machine are struck by fast neutrons. A nucleus of {nuc(27,13,"Al")} absorbs a neutron, and a nucleus of {nuc(24,11,"Na")} and one other particle X are formed. The {nuc(24,11,"Na")} later decays to magnesium (Mg) by {BM} emission.'+parts([('Identify particle X. Show how you used the nucleon numbers and proton numbers.',2),(f'Write an equation for the decay of {nuc(24,11,"Na")}.',2),('State the change in quark character in this decay, and name the exchange particle.',2),(f'Calculate the specific charges of the {nuc(27,13,"Al")} nucleus and the {nuc(24,11,"Na")} nucleus. Give the percentage decrease from the first to the second.',3),(f'The maximum kinetic energy of the {BM} particles is 1.39 MeV. In one decay, the {BM} particle has a kinetic energy of 0.55 MeV. Explain why this is possible, and calculate the energy of the other particle that carries away energy in this decay. Ignore the kinetic energy of the magnesium nucleus.',3)]),
  f'<b>a</b> <i>A</i>: 27 + 1 − 24 = 4 and <i>Z</i>: 13 + 0 − 11 = 2 {M}, so X is an alpha particle (a helium nucleus) {M}<br><b>b</b> {nuc(24,11,"Na")} → {nuc(24,12,"Mg")} + {nuc(0,"−1","e")} {M} + {NUBAR} {M}<br><b>c</b> A down quark changes to an up quark {M}; {WM} {M}<br><b>d</b> Al: 13<i>e</i> ÷ (13<i>m</i><sub>p</sub> + 14<i>m</i><sub>n</sub>) = 4.60{x10(7)}{CK} {M}; Na: 11<i>e</i> ÷ (11<i>m</i><sub>p</sub> + 13<i>m</i><sub>n</sub>) = 4.38{x10(7)}{CK} {M}; decrease = 4.8% {M}<br><b>e</b> Each decay releases the same total energy {M}, which is shared between the {BM} particle and an antineutrino {M}. Energy of the antineutrino = 1.39 − 0.55 = 0.84 MeV {M}')
add('''<div class="sum"><span class="pill">Summary of key points: particles</span><p style="margin:2px 0">The data sheet gives <i>e</i>, the masses of the proton, neutron and electron, the rest energies, the quark properties and the lepton numbers. Everything else here must be recalled.</p><ol><li>Specific charge = charge ÷ mass, in C&nbsp;kg<sup>−1</sup>. For a nucleus use charge <i>Ze</i>; for an ion use its overall charge.</li><li>Isotopes are atoms with the same number of protons but different numbers of neutrons.</li><li>The strong nuclear force is repulsive below about 0.5&nbsp;fm, attractive to about 3&nbsp;fm and negligible beyond that.</li><li>In α decay, <i>A</i> falls by 4 and <i>Z</i> by 2. In β<sup>−</sup> decay, <i>A</i> is unchanged and <i>Z</i> rises by 1, and an electron and an antineutrino are emitted.</li><li>The neutrino was hypothesised to account for conservation of energy in beta decay.</li><li>A particle and its antiparticle have the same mass and rest energy but opposite charge.</li><li>Annihilation: minimum energy of each photon = rest energy of one particle. Pair production: minimum photon energy = rest energy of both particles.</li><li>Exchange particles: virtual photon (electromagnetic), pion (strong, between nucleons), W<sup>+</sup> and W<sup>−</sup> (weak).</li><li>Hadrons feel the strong interaction and are made of quarks. Baryons have three quarks; mesons have a quark and an antiquark. Leptons do not feel the strong interaction.</li><li>Charge, baryon number, lepton numbers, energy and momentum are always conserved. Strangeness is conserved in the strong interaction but can change by 0, +1 or −1 in the weak interaction.</li><li>In β<sup>−</sup> decay a down quark changes to an up quark. In β<sup>+</sup> decay an up quark changes to a down quark.</li></ol></div>''')
add('''<div class="sum"><span class="pill">Summary of key points: quantum phenomena</span><p style="margin:2px 0">On the data sheet: <i>E</i> = <i>hf</i> = <i>hc</i>/<i>λ</i>, <i>hf</i> = <i>φ</i> + <i>E</i><sub>k(max)</sub>, <i>hf</i> = <i>E</i><sub>1</sub> − <i>E</i><sub>2</sub> and <i>λ</i> = <i>h</i>/<i>mv</i>. Not on it: <i>eV</i><sub>s</sub> = <i>E</i><sub>k(max)</sub>, <i>f</i><sub>0</sub> = <i>φ</i>/<i>h</i> and 1 eV = 1.60 × 10<sup>−19</sup> J.</p><ol><li>Photon energy: <i>E</i> = <i>hf</i> = <i>hc</i>/<i>λ</i>.</li><li>Photoelectric equation: <i>hf</i> = <i>φ</i> + <i>E</i><sub>k(max)</sub>, with <i>eV</i><sub>s</sub> = <i>E</i><sub>k(max)</sub>. The threshold frequency is <i>φ</i>/<i>h</i>.</li><li>One photon interacts with one electron. Intensity affects the number of photoelectrons per second, not their maximum kinetic energy.</li><li>1 eV = 1.60 × 10<sup>−19</sup> J.</li><li>Excitation moves an electron in an atom to a higher level. Ionisation removes electrons from (or adds them to) an atom or molecule.</li><li>When an atom de-excites, <i>hf</i> = <i>E</i><sub>1</sub> − <i>E</i><sub>2</sub>. Line spectra are evidence for discrete energy levels.</li><li>de Broglie wavelength: <i>λ</i> = <i>h</i>/<i>mv</i>. Greater momentum means a shorter wavelength and less diffraction.</li><li>The photoelectric effect shows that light can behave as particles. Electron diffraction shows that particles can behave as waves.</li></ol></div>''')
B.append('<div class="blk brk"></div>')
add('<div class="sec"><span class="st np">Coverage checklist</span></div>','kwn')
p('Tick each row when you can answer its questions without looking back.')
def tab(head,rows): add('<table class="t cl"><tr>'+''.join(f'<th>{h}</th>' for h in head)+'<th>✓</th></tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'<td class="tk"><span></span></td></tr>' for r in rows)+'</table>')
def ck(rows):
    import re as _r
    for x in rows:
        for e,ns in _r.findall(r'(2[A-H]): ([0-9, ]+)',x[-1]):
            for n in ns.split(','):
                assert int(n)<=CNT[e],(x,e,n)
    return rows
tab(['AQA specification requirement','Learn it','Practise it'],ck([
['<b>3.2.1.1</b> Charge and mass of the proton, neutron and electron; nuclide notation', 'Section 2.1 table, Example 1', '2A: 3, 5; 2B: 9'],
['Specific charge of nuclei, ions and particles', 'Examples 2, 3, 4', '2A: 1, 2, 3, 4, 5, 7; 2B: 2, 8; Mixed: 9, 14'],
['Isotopes and isotopic data', 'Example 5, isotopic data paragraph', '2A: 6, 7; 2B: 9'],
['<b>3.2.1.2</b> Strong nuclear force and nuclear stability', 'Example 6', '2B: 3, 4'],
['Alpha and beta-minus decay equations', 'Examples 7, 8', '2B: 5, 8, 9, 10; Mixed: 14'],
['Neutrino and conservation of energy', 'Example 9', '2B: 6; Mixed: 11, 14'],
['Range of alpha particles; prefixes for small distances', 'Practical skills box', '2B: 1, 3, 7'],
['<b>3.2.1.3</b> Particles and antiparticles: mass, charge and rest energy', 'Section 2.3 table', '2C: 3, 8, 9; 2E: 6, 11'],
['Photon model: E = hf = hc/λ', 'Example 10', '2C: 4, 5, 6; Mixed: 8, 10'],
['Annihilation and pair production', 'Examples 11, 12, 13', '2C: 1, 2, 3, 4, 7, 8; Mixed: 13'],
['<b>3.2.1.4</b> Fundamental interactions and exchange particles', 'Example 16', '2D: 1, 5, 10; Mixed: 13'],
['Weak interaction: beta decays, electron capture, electron–proton collisions', 'Example 14', '2D: 1, 3, 6, 7, 9, 10; Mixed: 11, 14'],
['Interaction diagrams', 'Example 15', '2D: 2, 4, 8, 9'],
['<b>3.2.1.5</b> Hadrons, baryons, mesons and leptons; stability of the proton', 'Section 2.5 diagram', '2E: 3, 4, 10; 2D: 10; Mixed: 9'],
['Lepton numbers; muon decay', 'Example 17', '2E: 5, 7, 10; 2D: 7'],
['Strangeness: production in pairs and weak decay', 'Examples 18, 19', '2E: 2, 3, 4, 5, 8, 11'],
['Collaboration in particle physics', 'Section 2.5', '2E: 9'],
['<b>3.2.1.6</b> Quark properties and quark structures', 'Example 19', '2E: 1, 3, 4, 6, 8, 11'],
['<b>3.2.1.7</b> Quark change in beta decay; conservation laws, energy and momentum', 'Examples 17, 18', '2D: 6, 7, 8, 9; 2E: 2, 5, 8, 10, 11; Mixed: 14'],
['<b>3.2.2.1</b> Threshold frequency and the photon explanation', 'Example 21', '2F: 4, 7, 8, 10'],
['Work function, stopping potential and the photoelectric equation', 'Example 20', '2F: 3, 4, 5, 6, 9, 10; Mixed: 11'],
['Effect of intensity and frequency; photocell current', 'Example 22', '2F: 1, 2, 5, 7, 9'],
['<b>3.2.2.2</b> Electron volt; ionisation and excitation', 'Section 2.7', '2G: 1, 3, 7, 10; Mixed: 7'],
['Fluorescent tube', 'Example 26', '2G: 6'],
['<b>3.2.2.3</b> Line spectra and energy levels', 'Examples 23, 24, 25', '2G: 1, 2, 3, 4, 5, 8, 9, 10, 11, 12; Mixed: 13'],
['<b>3.2.2.4</b> Evidence for wave and particle behaviour', 'Section 2.8', '2H: 5, 9; 2F: 8'],
['de Broglie wavelength; photon momentum', 'Example 27', '2H: 1, 2, 4, 6, 8, 9; Mixed: 8, 12, 13'],
['Effect of momentum on diffraction', 'Example 28', '2H: 3, 6, 9; Mixed: 12'],
['How ideas change; peer review', 'Section 2.8', '2H: 7; 2E: 9']]))
B.append('<div class="blk brk"></div>')
add('<div class="sec"><span class="st np">Past paper questions: particles</span></div>','kwn')
add('<p>Save these for timed practice. All are from Paper 1 unless another paper is named. Numbers like 2.1 are Section A questions and numbers like Q10 are multiple choice.</p>','kwn')
tab(['Question','Skill','Practise it first'],ck([
['Specimen 1.1–1.3; June 2019 1.1, 1.2; June 2022 1.1', 'Nuclides and decay equations', '2B: 5, 8, 9'],
['Specimen Q7; June 2020 Q9; Paper 2 June 2019 Q30', 'Balancing nuclear equations', '2B: 10; Mixed: 14'],
['June 2017 Q8; June 2018 Q9; June 2022 Q10; June 2023 Q9; June 2024 Q8', 'Specific charge', '2A: 1, 2, 5; 2B: 2, 8'],
['June 2021 1.1; June 2025 1.3', 'Neutrons from specific charge', '2A: 3'],
['June 2020 Q10; June 2021 Q10; Paper 2 Specimen Q27; Paper 2 June 2024 Q31', 'Decay series', '2B: 5, 10'],
['June 2022 Q11; Paper 2 June 2018 7.2', 'Forces in the nucleus', '2B: 3, 4'],
['June 2018 Q12; June 2022 2.2', 'Antineutrino in beta-minus decay', '2B: 6; 2D: 8; Mixed: 11'],
['Specimen 1.5', 'Range of alpha particles', '2B: 1, 7'],
['June 2019 Q22; June 2020 Q8; June 2021 1.2', 'Kinetic energy; eV, MeV and J', '2A: 4; 2G: 7; Mixed: 7'],
['June 2017 1.3; June 2023 1.4', 'Photon energy; MeV and J', '2C: 4, 6; 2G: 6'],
['June 2018 Q10; June 2022 2.4; June 2024 2.3, 2.4', 'Annihilation and rest energies', '2C: 1, 3, 8, 9'],
['June 2024 1.1, 1.4; Paper 2 June 2020 5.1', 'Interactions and exchange particles', '2D: 1, 5, 10'],
['June 2017 1.1, 1.2; June 2022 1.2; June 2024 1.2, 1.3; Paper 2 June 2018 7.3', 'Weak decays', '2D: 3, 4, 6, 9, 10'],
['Paper 2 June 2018 7.4 (source 1); Paper 2 June 2025 Q27', 'Excited atoms after a nuclear decay', '2G: 9'],
['June 2017 Q9; June 2019 Q8; June 2021 Q11; June 2023 Q11; June 2025 1.1', 'Interaction diagrams', '2D: 2, 4, 8, 9'],
['June 2017 1.4; June 2019 1.3, 1.4; June 2025 1.2', 'Comparing decays', '2D: 3, 6, 7; Mixed: 11'],
['June 2021 Q9; June 2023 Q10; June 2024 2.1', 'Classifying particles', '2E: 3, 7; 2D: 10'],
['June 2020 1.2, 1.3; June 2021 Q12; June 2022 Q13; June 2023 1.1', 'Quark structures', '2E: 1, 3, 6, 8'],
['June 2020 1.1; June 2021 1.3, 1.5', 'Conservation laws in decays', '2E: 5, 7, 10, 11; Mixed: 3'],
['June 2021 1.4; June 2022 Q12; June 2023 1.2; June 2024 2.2', 'Strangeness', '2E: 2, 3, 5'],
['June 2018 Q11; June 2022 2.3; June 2023 1.3; June 2025 Q9', 'Identifying a particle', '2E: 1, 4, 11; 2D: 7'],
['June 2020 1.4', 'Properties of particles', '2D: 10; 2E: 10; Mixed: 9'],
['June 2022 2.1; June 2025 Q10', 'Beta-minus decay and quarks', '2B: 6; 2D: 6, 8; 2E: 8; Mixed: 14'],
['June 2023 1.5; June 2024 2.5', 'Progress in particle physics', '2E: 9']]))
B.append('<div class="blk brk"></div>')
add('<div class="sec"><span class="st np">Past paper questions: quantum phenomena</span></div>','kwn')
tab(['Question','Skill','Practise it first'],ck([
['Specimen Q14; June 2017 Q10; June 2024 Q10', 'Intensity, power and number of photoelectrons', '2F: 1, 2, 5, 7'],
['Specimen Q9; June 2020 2.1', 'Threshold frequency', '2F: 7, 8'],
['June 2018 Q14; June 2019 Q10; June 2021 Q13; June 2023 Q12; June 2025 Q22', 'Photoelectric equation', '2F: 6, 10'],
['Specimen Q8; June 2024 Q9; June 2025 Q12, Q30', 'Graphs; changing the radiation', '2F: 3, 4, 5, 9, 10'],
['June 2020 2.2–2.5; June 2022 Q14', 'Photocell and stopping potential', '2F: 4, 5, 9'],
['Paper 3A June 2021 2.4', 'Planck constant from measurements', '2G: 11; Mixed: 10'],
['Specimen 1.4, Q18; June 2019 Q9; June 2020 Q12; Paper 2 June 2019 Q17', 'Ionisation and excitation by collision', '2G: 3, 7, 10'],
['June 2017 Q12; June 2018 Q13; June 2025 Q33', 'Number of wavelengths', '2G: 1, 4'],
['June 2021 Q15; June 2022 1.4; June 2024 Q11; June 2025 8.4', 'Photon energy from levels', '2G: 2, 3, 10, 11, 12'],
['June 2022 1.3, 1.5; June 2025 8.3', 'Interpreting spectra', '2G: 5, 6, 8, 11, 12'],
['June 2021 Q14; June 2022 Q15; June 2025 8.1, 8.2', 'Fluorescent tube', '2G: 6'],
['Specimen Q11; June 2017 Q11; June 2021 Q16; June 2022 Q17; June 2024 Q12; June 2025 Q27', 'de Broglie wavelength', '2H: 1, 2, 6'],
['June 2018 2.1, 2.2', 'Wavelength and speed data', '2H: 4; Mixed: 12'],
['June 2019 Q11; June 2020 Q13', 'Momentum of a photon', '2H: 8, 9'],
['June 2018 2.3, 2.4; June 2022 Q16; June 2025 Q13', 'Evidence for duality', '2H: 5, 9; 2F: 8; Mixed: 6'],
['June 2023 Q13', 'Changing a diffraction pattern', '2H: 3, 9; Mixed: 12'],
['Specimen 6.7', 'How a result is accepted', '2H: 7; 2E: 9']]))

# ---------- answers
B.append('<div class="blk brk"></div>')
add('<div class="sec"><span class="st np">Answers</span></div><p class="it">(1) shows where each mark is earned. Points in written answers can be in any sensible order. For a specific charge, AQA also accepts 1.67 × 10<sup>−27</sup> kg for every nucleon (see Example 4). The last figure can then differ by 1 or 2 from the answers here.</p>','kwn')
def A(title,l):
    if title[:2]=='Ex': assert len(l)-1==CNT[title[-2:]],(title,len(l)-1,CNT)
    for i,h in enumerate(l):
        t=f'<h4>{title}</h4>' if i==0 else ''
        k,h=(h if isinstance(h,tuple) else (i+1,h))
        add(f'{t}<div class="ans"><b>{k}</b><div>{h}</div></div>','an')
M='<b class="m">(1)</b>'
A('Prior knowledge check',['<b>a</b> 1 × 10<sup>−9</sup>&emsp;<b>b</b> 3 × 10<sup>−15</sup>','3 × 10<sup>7</sup>','Protons and neutrons','<b>a</b> alpha particle (2 protons and 2 neutrons)&emsp;<b>b</b> fast-moving electron'])
A('Exercise 2A',ANS['2A']+[('Challenge',f'The masses are almost equal, so <i>Z</i> = 4.53{x10(7)} ÷ 5.03{x10(6)} = 9. Mass = 1.60{x10(-19)} ÷ 5.03{x10(6)} = 3.18{x10(-26)} kg. Mass of neutrons = 3.18{x10(-26)} − (9 × 1.673{x10(-27)}) = 1.68{x10(-26)} kg, which is 10 neutrons, so <i>A</i> = 19.')])
A('Exercise 2B',ANS['2B']+[('Challenge','<b>a</b> <i>Z</i> − 2 + 1 + 1 = <i>Z</i>, so the proton number is unchanged and it is the same element. <i>A</i> has decreased by 4, so it is a different isotope.<br><b>b</b> The nucleon number falls by 4 with <i>Z</i> unchanged, so there are 4 fewer neutrons.<br><b>c</b> Greater: the charge is the same and the mass is smaller.')])

A('Exercise 2C',ANS['2C']+[('Challenge',f'The energy is shared equally, so each photon has 0.510999 + 0.25 = 0.761 MeV = 1.22{x10(-13)} J. {LAM} = <i>hc</i>/<i>E</i> = 1.6{x10(-12)} m')])
A('Exercise 2D',ANS['2D']+[('Challenge','<b>a</b> The neutron\'s rest energy is greater than the total rest energy of the proton and electron, so the electron must bring extra kinetic energy.<br><b>b</b> 939.551 − (938.257 + 0.510999) = 0.783 MeV')])
A('Exercise 2E',ANS['2E']+[('Challenge',f'<b>a</b> <i>Q</i>: 0 = 0 + 1 + <i>Q</i>, so −1. <i>B</i>: 1. <i>S</i>: −1 = 1 + 1 + <i>S</i>, so −3. The quark structure is sss.<br><b>b</b> Three, because each weak decay can change strangeness by only 1.')])
A('Exercise 2F',ANS['2F']+[('Challenge',f'<i>e</i>Δ{VS} = <i>h</i>Δ<i>f</i>, so <i>h</i> = 1.60{x10(-19)} × (2.34 − 1.10) ÷ (3.0{x10(14)}) = 6.6{x10(-34)} J&nbsp;s. {PH} = {HF} − <i>eV</i><sub>s</sub> = 5.29{x10(-19)} − 1.76{x10(-19)} = 3.5{x10(-19)} J = 2.2 eV')])
A('Exercise 2G',ANS['2G']+[('Challenge','<b>a</b> 0.66 eV, 1.89 eV and 10.2 eV<br><b>b</b> Ionising from <i>n</i> = 2 needs at least 3.40 eV, so only the 10.2 eV photon can. Kinetic energy = 10.2 − 3.40 = 6.8 eV')])
A('Exercise 2H',ANS['2H']+[('Challenge',f'Photon: <i>hc</i>/{LAM} = 9.95{x10(-16)} J. Electron: <i>p</i> = 3.32{x10(-24)}{kgm}, so <i>E</i><sub>k</sub> = 6.03{x10(-18)} J. Ratio = 165')])
NM_=5
A('Mixed exercise',[
f'<b>a</b> (11 × 1.60{x10(-19)}) ÷ (11<i>m</i><sub>p</sub> + 11<i>m</i><sub>n</sub>) {M} = 4.78{x10(7)}{CK} {M}<br><b>b</b> {nuc(22,11,"Na")} → {nuc(22,10,"Ne")} {M} + {nuc(0,"+1","e")} + {NE} {M}<br><b>c</b> An up quark changes to a down quark {M}; {WP} {M}<br><b>d</b> <i>E</i> = 0.510999 MeV {M} = 8.18{x10(-14)} J {M}; {LAM} = <i>hc</i>/<i>E</i> = 2.4{x10(-12)} m {M}<br><b>e</b> Each decay releases the same total energy {M}, so another particle, the neutrino, must carry away the rest {M}.',
f'<b>a</b> Mesons: {KM}, {PIM}; baryons: n, {L0} (2 marks for all four, 1 mark for two or three)<br><b>b</b> <i>Q</i>: −1 + 0 = −1 + 0 {M}; <i>B</i>: 0 + 1 = 0 + 1 {M}; <i>S</i>: −1 + 0 = 0 − 1 {M}<br><b>c</b> Weak {M}; strangeness changes from −1 to 0 {M}<br><b>d</b> uds {M}',
f'<b>a</b> <i>Q</i>: 1 = 1 + 0 and <i>B</i>: 0 = 0 + 0 {M}; <i>L</i><sub>μ</sub>: 0 = −1 + 1 {M}<br><b>b</b> 139.576 − 105.659 = 33.9 MeV {M}<br><b>c</b> {NE} {M}; {NMB} {M}<br><b>d</b> Leptons are involved, and leptons do not feel the strong interaction {M}.',
f'<b>a</b> Electrons in excited atoms move to a lower energy level {M}; the difference between the levels is 4.9 eV, which is the energy of the photon {M}<br><b>b</b> 4.9 − 4.3 = 0.6 eV, so 0.6 V {M}<br><b>c</b> <i>E</i><sub>k</sub> = 9.6{x10(-20)} J {M}; <i>p</i> = √(2<i>mE</i><sub>k</sub>) = 4.2{x10(-25)}{kgm} {M}; {LAM} = 1.6{x10(-9)} m {M}<br><b>d</b> No photoelectrons are released {M}. The photons that get through have less energy than the work function {M}.',
f'<b>a</b> <i>E</i><sub>k</sub> = 1.6{x10(-17)} J {M}; <i>p</i> = 5.4{x10(-24)}{kgm} {M}; {LAM} = 1.2{x10(-10)} m {M}<br><b>b</b> Protons have a greater mass, so a greater momentum at the same kinetic energy {M}; their wavelength is shorter {M}; there is less diffraction, so the rings are smaller {M}.<br><b>c</b> Yes: ionising an atom takes 13.6 eV {M}, and the electron keeps the rest of its 100 eV, so it has enough energy to ionise more atoms {M}.',
f'''This is marked by levels: 5–6 marks for a clear answer that covers both experiments fully, 3–4 for both in less detail or one in full, 1–2 for a few correct points. Points to include:<br>
• <b>Photoelectric effect, observations:</b> there is a threshold frequency; emission is immediate; intensity changes the number of electrons but not {EK}.<br>
• <b>Why waves fail:</b> wave energy would arrive continuously, so any frequency would work eventually and greater intensity would give more kinetic energy.<br>
• <b>New model:</b> light is made of photons of energy {HF}, and one photon interacts with one electron.<br>
• <b>Electron diffraction, observations:</b> a beam of electrons through graphite gives rings, and the rings shrink as the speed increases.<br>
• <b>Why particles fail:</b> particles would give a single patch, and only waves diffract and interfere.<br>
• <b>New model:</b> particles have a wavelength {LAM} = <i>h</i>/<i>mv</i>, so both light and matter show wave and particle behaviour.''']+ANS.get('Mixed',[]))

CSS=f'''
@font-face{{font-family:Hand;src:url(node_modules/@fontsource/kalam/files/kalam-latin-300-normal.woff2)}}
@font-face{{font-family:Hand;font-weight:700;src:url(node_modules/@fontsource/kalam/files/kalam-latin-400-normal.woff2)}}
@page{{size:210mm 297mm;margin:0}} *{{box-sizing:border-box}}
body{{margin:0;font:14.3px/1.42 "Fira Sans";color:#1c1c1c}}
.page{{width:794px;height:1122px;position:relative;overflow:hidden;break-after:page;background:#fff}}
.bar0{{position:absolute;left:0;right:0;top:0;height:54px;background:{C}}}
.tab{{position:absolute;top:18px;background:#fff;color:{C};font-size:13px;padding:4px 22px;height:26px}}
.even .tab{{left:0;padding-left:62px;border-radius:0 13px 13px 0}} .odd .tab{{right:0;padding-right:62px;border-radius:13px 0 0 13px}}
.pn{{position:absolute;bottom:26px;font-weight:600;font-size:13px}} .even .pn{{left:62px}} .odd .pn{{right:62px}}
.ct{{position:absolute;top:80px;left:62px;right:62px;height:976px}}
.blk{{display:flow-root;padding-bottom:9px}} p{{margin:0 0 7px}} sup,sub{{line-height:0;font-size:.72em}}
.pill{{background:{C};color:#fff;font-weight:600;border-radius:13px;padding:3px 13px;font-size:14.5px;display:inline-block}}
.sec{{background:{L};border-radius:15px;height:29px;margin:8px 0 4px -8px;display:flex;align-items:center}} .sec .pill{{font-size:16px}} .st{{font-size:17px;margin-left:12px;font-weight:500}} .st.np{{margin-left:16px}}
h3{{margin:6px 0 0;font-size:16.5px;color:{C}}}
.key{{display:flex;font-weight:600;line-height:1.5}} .key>.sq{{flex:none;width:7px;height:7px;background:{C};margin:7px 11px 0 4px}}
.eq{{font-size:18px;padding:12px 0 6px 30px;font-weight:500}}
.note{{float:right;width:212px;margin:2px 0 8px 18px;background:#f8d9de;padding:9px 11px;font-size:12.6px;line-height:1.4;clear:right}} .nl{{background:#cf3f63;color:#fff;font-weight:600;border-radius:10px;padding:1px 10px;margin:-2px 4px 0 -18px;display:inline-block}}
.exh{{margin:5px 0 7px -8px;display:flex;align-items:center}} .circ{{border:2.5px solid {C};border-radius:50%;min-width:33px;height:33px;margin-left:-9px;background:#fff;display:flex;align-items:center;justify-content:center;font-size:14px}} .exh .pill{{padding-right:18px}}
.q,.ques,.it{{font-family:"Liberation Serif";font-size:15.3px;line-height:1.4}} 
.ex{{display:flex;position:relative;gap:46px;align-items:flex-start}} .work{{width:352px;flex:none;border:5px solid #e9f3f6;outline:1px solid #b7dbe6;outline-offset:-5px;padding:11px 13px;font:15.4px/1.5 Hand,"Fira Sans";color:#1d4f91}} .s{{padding:3px 0}} .work i{{font-family:"Fira Sans";font-size:.93em}} .work b{{font-weight:700}}
.anns{{flex:1;display:flex;flex-direction:column;gap:9px;padding-top:4px}} .ann{{background:#fdf1b2;padding:7px 11px;font-size:12.9px;line-height:1.4}} .anns .note{{float:none;width:auto;margin:6px 0 0}}
.ex svg.ln{{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none}}
.ques{{display:flex;position:relative}} .qn{{width:27px;flex:none;font-family:"Fira Sans";font-size:14px}} .qb{{flex:1}} .tag{{position:absolute;left:-41px;top:-1px;border:1.6px solid #444;border-radius:12px;font:600 11px "Fira Sans";padding:2px 5px;min-width:22px;text-align:center}} .tag.star{{background:#7a1f5c;border-color:#7a1f5c;color:#fff}} .nl.x{{background:#5b4a9c}} .note.x{{background:#e6e1f4}} .tag.r{{border-color:#d0342c;color:#d0342c}}
.mk{{float:right;font-weight:700;margin-left:12px}} .mk.in{{float:none;margin-left:4px}}
.parts{{margin-top:4px}} .parts>div{{display:flex;padding:2.5px 0;align-items:baseline}} .parts>div>b{{width:21px;flex:none}} .parts>div>span{{flex:1}} .parts em{{font-style:normal;font-weight:700;margin-left:14px;white-space:nowrap}}
.c2,.mc{{display:grid;grid-template-columns:1fr 1fr}} .mc{{column-gap:18px}} .c3{{display:grid;grid-template-columns:repeat(3,1fr)}} .frow{{display:flex;justify-content:space-around;align-items:flex-end}} .frow>div{{text-align:center;font-size:12.6px}} .frow span{{display:block}} .figr.s2 svg{{width:215px}} .figr.s3 svg{{width:335px}} svg.fy text{{font-size:15px}} .frow svg.fy text{{font-size:21px}} .c4{{display:grid;grid-template-columns:repeat(4,1fr)}} 
.nuc{{display:inline-flex;align-items:center;white-space:nowrap;margin:0 1px;vertical-align:middle}} .az{{display:inline-flex;flex-direction:column;align-items:flex-end;font-size:.68em;line-height:1.12;margin-right:1px}} .az b{{font-weight:inherit}} .az i{{font-size:1em!important}}
.fr{{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.25;margin:0 3px}} .fr>span:first-child{{border-bottom:1.1px solid;padding:0 3px 1px}} .fr>span:last-child{{padding:2px 3px 0}}
.bar{{display:inline-block;border-top:1.2px solid;line-height:.95;padding-top:1px}}
.t{{border-collapse:collapse;width:100%;font-size:13.3px;margin:3px 0}} .t th{{background:{C};color:#fff;font-weight:600;padding:5px 9px}} .t td{{border:1px solid #a9cdcd;padding:5px 9px;text-align:center}} .t.w td{{height:27px}} .t.cl{{font-size:12px;line-height:1.28}} .t.cl td{{text-align:left;padding:1.8px 8px}} .t.cl th{{text-align:left}} .tk{{width:30px}} .tk span{{display:block;width:13px;height:13px;border:1.4px solid #555}} .ques .t{{font-family:"Fira Sans";margin-top:7px}}
.chal,.prac,.sum{{position:relative;background:{L};padding:20px 16px 11px;margin:14px 0 4px;font-size:13.7px}} .chal>.pill,.prac>.pill,.sum>.pill{{position:absolute;top:-12px;left:-8px}} .sum{{background:#dbe5f3}} .sum>.pill{{background:#4a86c8}} .sum ol{{margin:2px 0;padding-left:20px}} .sum li{{padding:3px 0 3px 5px}} .sum li::marker{{font-weight:700}} .prac{{background:#f1f5e6}} .prac>.pill{{background:#6d8b2c}}
.ul{{margin:3px 0 6px;padding-left:20px}} .ul li{{padding:2px 0}}
.figr{{float:right;margin:0 0 4px 16px}} .figr.s svg{{width:300px}} .figc{{text-align:center}} .fc{{font-size:12px;color:#444}} svg text{{font:12.5px "Fira Sans"}} svg .sm{{font-size:11.5px;fill:#555}} .ax{{stroke:#222;stroke-width:1.2}} .dash{{fill:none;stroke:#8aa;stroke-dasharray:4 4}}
h4{{margin:9px 0 5px;color:{C};font-size:15px}} .an{{padding-bottom:3.6px;font-size:12.5px;line-height:1.38}} .ans{{display:flex}} .ans>b{{min-width:25px;padding-right:8px;flex:none}} .m{{color:{C};font-weight:600}}
.opener .ot{{position:absolute;top:44px;left:62px;right:62px;display:flex;justify-content:space-between;color:{C};font-size:41px;font-weight:500;align-items:flex-start}} .ot b{{font-size:104px;line-height:.8;font-weight:700}}
.obj{{position:absolute;top:176px;left:62px;width:540px;background:{L};padding:22px 18px 12px}} .obj>.pill,.pk>.pill{{position:absolute;top:-13px;left:-8px}} .obj ul{{margin:0;padding-left:18px}} .obj li{{padding:4px 0}} .obj li i{{float:right;font-style:normal;font-weight:600;color:#667}}
.pic{{position:absolute;left:0;right:0;top:480px;height:642px;background:#0a1c2b}} .pic>svg{{width:100%;height:100%}} .full{{object-fit:cover}} .cap{{position:absolute;left:62px;bottom:60px;width:290px;background:#fffffff0;padding:12px 14px;font-size:13.3px}} .cap i{{display:block;text-align:right;font-style:normal;font-weight:600;color:#667}} .pk{{position:absolute;right:62px;bottom:60px;width:330px;background:{L};padding:22px 16px 12px;font-family:"Liberation Serif";font-size:14.6px}} .pk .pill{{font-family:"Fira Sans"}} .k{{display:flex;padding:5px 0}} .k>b{{width:22px;flex:none}} .k i{{font-family:"Fira Sans";font-style:normal;font-size:11.5px;font-weight:600;color:#667;float:right}} .k>div{{flex:1}}
'''
JS='''()=>{const src=[...document.querySelectorAll('#src>*')];const out=document.getElementById('out');let pg=0,ct;
const np=()=>{pg++;const d=document.createElement('div');d.className='page '+(pg%2?'odd':'even');if(pg>1)d.innerHTML=`<div class=bar0></div><div class=tab>${pg%2?'Particles and radiation':'Chapter 2'}</div>`;d.innerHTML+=`<div class=ct></div><div class=pn>${pg>1?pg:''}</div>`;out.append(d);ct=d.querySelector('.ct');return d};
const o=np();o.append(src[0]);np();const H=976;let i=1;
while(i<src.length){const b=src[i];if(b.classList.contains('brk')){np();i++;continue}
 let g=[b];while(g[g.length-1].classList.contains('kwn')&&i+g.length<src.length)g.push(src[i+g.length]);
 g.forEach(x=>ct.append(x));const top=ct.getBoundingClientRect().top;const bot=g[g.length-1].getBoundingClientRect().bottom-9;
 if(bot-top>H&&ct.children.length>g.length){np();g.forEach(x=>ct.append(x))}
 if(ct.lastChild.getBoundingClientRect().bottom-ct.getBoundingClientRect().top>H+10)console.log('OVER '+pg+' '+ct.innerText.slice(0,60));
 i+=g.length}
document.querySelectorAll('[data-ref]').forEach(r=>{const t=document.getElementById(r.dataset.ref);const n=[...out.children].indexOf(t.closest('.page'))+1;r.textContent='→ page '+n});
document.querySelectorAll('.ex').forEach(ex=>{const R=ex.getBoundingClientRect();let s='';const wr=ex.querySelector('.work').getBoundingClientRect().right-R.left;const al=[...ex.querySelectorAll('.ann')];al.forEach((a,j)=>{const w=ex.querySelector(`.s[data-k="${a.dataset.k}"]>span`);const rs=[...w.getClientRects()];const l=w.getBoundingClientRect();const x1=Math.min(l.right-R.left+7,wr-14),y1=(l.top+l.bottom)/2-R.top;const A=a.getBoundingClientRect(),x2=A.left-R.left,y2=(A.top+A.bottom)/2-R.top;const mx=wr+12+j*6;s+=`<path d="M${x1} ${y1} H${mx} V${y2} H${x2}" fill="none" stroke="#e08c92" stroke-width="1.3"/><circle cx="${x1}" cy="${y1}" r="2.3" fill="#cf3f63"/>`});ex.insertAdjacentHTML('beforeend',`<svg class=ln>${s}</svg>`)});
document.getElementById('src').remove();
return [...out.children].map((p,k)=>{const c=p.querySelector('.ct');const l=c.lastChild;return [k+1,l?Math.round(l.getBoundingClientRect().bottom-c.getBoundingClientRect().top):0]})}'''
open('book.html','w',encoding='utf-8').write(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>AQA A-level Physics: Chapter 2 Particles and radiation</title><style>{CSS}</style><body><div id="src" style="width:670px">{"".join(B)}</div><div id="out"></div></body></html>')
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROME'),channel=None if os.environ.get('CHROME') else 'chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':794,'height':1122})
    g.on('console',lambda m:print(m.text)); g.goto((ROOT/'book.html').as_uri()); g.evaluate('document.fonts.ready'); print(g.evaluate(JS))
    g.pdf(path='chapters/ch2/AQA Physics Chapter 2 Particles and radiation v4.pdf',prefer_css_page_size=True,print_background=True); b.close()
