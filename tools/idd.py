from lib import *
import math, random
W,H=1000,620
def odometer(x,y,val,suffix,size=40,color=TXT,delay_loop=7):
    ds=[int(c) for c in val]; out=[]; colw=size*.62; rowh=size*1.25
    for k,d in enumerate(ds):
        cx=x+k*colw
        kt='0;.23;.999;1'; vals=f'0 0;0 {-d*rowh:.1f};0 {-d*rowh:.1f};0 0'
        strip=''.join(tx(colw/2,j*rowh+size,str(j),size,color,'b',anchor='middle') for j in range(10))
        out.append(f'<clipPath id="od{x:.0f}{k}"><rect x="{cx:.1f}" y="{y}" width="{colw:.1f}" height="{rowh:.1f}"/></clipPath>'
                   f'<g clip-path="url(#od{x:.0f}{k})"><g transform="translate({cx:.1f} {y-0}) ">'
                   f'<g transform="translate(0 {-d*rowh:.1f})">{strip}<animateTransform attributeName="transform" type="translate" values="{vals}" keyTimes="{kt}" calcMode="spline" keySplines=".2 .8 .2 1;0 0 1 1;0 0 1 1" dur="{delay_loop}s" begin="0s" repeatCount="indefinite"/></g></g></g>')
    if suffix: out.append(tx(x+len(ds)*colw+2,y+size,suffix,size*.72,CY,'b'))
    return ''.join(out)
def build():
    o=[svg_open(W,H,'ID badge and dashboard','Lanyard ID badge swinging with damped pendulum physics, KPI tiles, bar chart of years at each company, and a now panel.',
         '.bl{animation:bl 1.2s steps(1) infinite}@keyframes bl{50%{opacity:.15}}')]
    o.append(f'<defs><linearGradient id="strap" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0e7490"/><stop offset=".5" stop-color="#6d5bd0"/><stop offset="1" stop-color="#be3d86"/></linearGradient>'
             f'<linearGradient id="metal" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3f4f8"/><stop offset=".5" stop-color="#9aa0b4"/><stop offset="1" stop-color="#dfe2ec"/></linearGradient>'
             f'<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f8dc8a"/><stop offset=".55" stop-color="#c99a2e"/><stop offset="1" stop-color="#f1cf72"/></linearGradient>'
             f'<linearGradient id="foil"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".3" stop-color="{CY}" stop-opacity=".38"/><stop offset=".5" stop-color="{VI}" stop-opacity=".5"/><stop offset=".7" stop-color="{PK}" stop-opacity=".38"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
             f'<linearGradient id="cardbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1b1c33"/><stop offset="1" stop-color="#101120"/></linearGradient>'
             f'<clipPath id="cardc"><rect x="45" y="150" width="250" height="430" rx="22"/></clipPath><clipPath id="pic"><rect x="95" y="204" width="150" height="150" rx="20"/></clipPath></defs>')
    o.append(card('m',0,0,W,H,28))
    # ----- lanyard
    L=[]
    L.append(f'<rect x="148" y="-40" width="44" height="170" fill="url(#strap)"/><path d="M152 -40V130M188 -40V130" stroke="#fff" stroke-opacity=".25" stroke-dasharray="4 4"/>')
    L.append(f'<text transform="translate(176 -30) rotate(90)" font-size="10.5" fill="#fff" fill-opacity=".8" class="m md" letter-spacing="1.6">PROPERTYXPO · BUILD · SHIP · REPEAT · PKM ·</text>')
    L.append(f'<rect x="160" y="112" width="20" height="30" rx="5" fill="url(#metal)" stroke="#6b7088" stroke-width=".8"/><circle cx="170" cy="150" r="9" fill="none" stroke="url(#metal)" stroke-width="3.5"/>')
    L.append(f'<rect x="45" y="158" width="250" height="422" rx="22" fill="url(#cardbg)"/><rect x="45.6" y="158.6" width="248.8" height="420.8" rx="22" fill="none" stroke="url(#bdr)" stroke-width="1.4"/>')
    L.append(f'<g clip-path="url(#cardc)"><rect x="45" y="158" width="250" height="422" fill="url(#dots)"/><ellipse cx="260" cy="190" rx="130" ry="90" fill="url(#bV)"/><ellipse cx="80" cy="560" rx="140" ry="90" fill="url(#bC)"/></g>')
    L.append(f'<rect x="150" y="170" width="40" height="8" rx="4" fill="#07080d" stroke="#fff" stroke-opacity=".15"/>')
    L.append(tx(65,200,'ENGINEERING',10,CY,'m md',extra='letter-spacing="2"')+tx(275,200,'ID',10,MUT,'m md',anchor='end',extra='letter-spacing="2"'))
    L.append(f'<g clip-path="url(#pic)"><image x="95" y="204" width="150" height="150" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/png;base64,{b64(D+"/portrait.png")}"/></g>')
    per=4*(150-40)+2*math.pi*20
    L.append(f'<rect x="95" y="204" width="150" height="150" rx="20" fill="none" stroke="url(#aur)" stroke-opacity=".55" stroke-width="2"/>'
             f'<rect x="95" y="204" width="150" height="150" rx="20" fill="none" stroke="#fff" stroke-width="7" stroke-opacity=".22" stroke-linecap="round" stroke-dasharray="70 {per-70:.0f}"><animate attributeName="stroke-dashoffset" values="0;-{per:.0f}" dur="3.6s" begin="0s" repeatCount="indefinite"/></rect>'
             f'<rect x="95" y="204" width="150" height="150" rx="20" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="70 {per-70:.0f}"><animate attributeName="stroke-dashoffset" values="0;-{per:.0f}" dur="3.6s" begin="0s" repeatCount="indefinite"/></rect>')
    L.append(tx(170,388,'PRADEEP KUMAR',21,TXT,'b',anchor='middle')+tx(170,411,'MAURYA',21,TXT,'b',anchor='middle')+
             tx(170,436,'Principal Software Engineer',11,CY,'m md',anchor='middle')+tx(170,454,'Delhi NCR · 15+ yrs',11,MUT,'m',anchor='middle'))
    L.append('<g><rect x="65" y="476" width="46" height="36" rx="7" fill="url(#gold)" stroke="#8a6a1a" stroke-width=".8"/><path d="M65 488H111M65 500H111M80 476V512M96 476V512" stroke="#8a6a1a" stroke-width=".9" fill="none"/><rect x="80" y="488" width="16" height="12" rx="3" fill="url(#gold)" stroke="#8a6a1a" stroke-width=".8"/></g>')
    random.seed(3); x=128; bc=[]
    while x<272:
        w=random.choice([1.4,2.2,3]); bc.append(f'<rect x="{x:.1f}" y="476" width="{w}" height="36" fill="#e7e9f3" fill-opacity=".85"/>'); x+=w+random.choice([1.8,2.6,3.4])
    L.append(''.join(bc)+tx(65,545,'PKM-0015  ·  VALID 2026',10.5,MUT,'m')+f'<circle cx="270" cy="541" r="4" fill="{CY}"><animate attributeName="opacity" values="1;.2;1" dur="2s" begin="0s" repeatCount="indefinite"/></circle>')
    L.append('<g clip-path="url(#cardc)"><polygon points="-40,150 36,150 0,580 -76,580" fill="url(#foil)"><animateTransform attributeName="transform" type="translate" values="0 0;470 0;470 0" keyTimes="0;.45;1" dur="5s" begin="0s" repeatCount="indefinite"/></polygon></g>')
    # swing physics
    tt=[0,.9]+[.9+.25*i for i in range(1,40)]+[11.5,14]
    ang=lambda t:0 if t<.9 else 6.5*math.exp(-.36*(t-.9))*math.cos(2*math.pi*(t-.9)/2.5)
    swing=[(t,ang(t)) for t in tt if t<=11.5]+[(14,0)]
    kts=';'.join(f'{t/14:.4f}' for t,_ in swing); vs=';'.join(f'{a:.2f} 182 -10' for _,a in swing)
    drop_kt='0;.045;.065;.08;1'; drop_v='0 -430;0 14;0 -6;0 0;0 0'
    o.append(f'<g><animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.01;.955;.985;1" dur="14s" begin="0s" repeatCount="indefinite"/>'
             f'<g><animateTransform attributeName="transform" type="translate" values="{drop_v}" keyTimes="{drop_kt}" dur="14s" begin="0s" repeatCount="indefinite"/>'
             f'<g><animateTransform attributeName="transform" type="rotate" values="{vs}" keyTimes="{kts}" dur="14s" begin="0s" repeatCount="indefinite"/><g transform="translate(12 0)">{"".join(L)}</g></g></g></g>')
    # ----- dashboard
    X=360; RW=W-X-28
    o.append(f'<g class="up" style="animation-delay:.2s">{tx(X,44,"// dashboard",12,PK,"m md")}</g>')
    kp=[('15','+','years building',CY),('7','','companies',VI),('7','','projects shipped',PK),('2','','products founded',CY)]
    tw=(RW-3*14)/4
    for i,(v,suf,lab,c) in enumerate(kp):
        x=X+i*(tw+14)
        o.append(f'<g class="up" style="animation-delay:{.3+i*.1}s"><rect x="{x}" y="62" width="{tw}" height="98" rx="16" fill="#fff" fill-opacity=".035" stroke="#fff" stroke-opacity=".09"/>'
                 f'<rect x="{x+16}" y="150" width="{tw-32}" height="3" rx="1.5" fill="{c}" fill-opacity=".8"/>'
                 +odometer(x+16,76,v,suf,36,TXT)+tx(x+16,142,lab,11,MUT,'m')+'</g>')
    # bar chart
    cw=RW-232
    o.append(f'<g class="up" style="animation-delay:.6s"><rect x="{X}" y="176" width="{cw}" height="418" rx="18" fill="#fff" fill-opacity=".03" stroke="#fff" stroke-opacity=".09"/>'
             +tx(X+20,208,'Years at each company',15,TXT,'md')+tx(X+20,228,'career timeline · 2011 → now',11,MUT,'m')+'</g>')
    data=[('Seekex',3.7),('Mavin Mantra',2.6),('Favista',2.5),('Intelligent WS',2.3),('PropertyXpo',1.3),('NXB India',1.3),('Ipraxa',1.3)]
    sc=(cw-40-110-62)/3.7
    for i,(n,v) in enumerate(data):
        y=256+i*48
        o.append(tx(X+20,y+13,n,12.5,TXT,'m')+f'<rect x="{X+130}" y="{y}" width="{3.7*sc:.0f}" height="16" rx="8" fill="#fff" fill-opacity=".05"/>'
                 f'<rect class="grow" x="{X+130}" y="{y}" width="{v*sc:.1f}" height="16" rx="8" fill="{CY}" fill-opacity="{.95 if i==0 else .72}" style="animation-delay:{.8+i*.12}s"/>'
                 +f'<g class="fade" style="animation-delay:{1.2+i*.12}s">{tx(X+130+v*sc+10,y+13,f"{v} yrs",12,TXT,"m md")}</g>')
    # now panel
    nx=X+cw+16; nw=216
    o.append(f'<g class="up" style="animation-delay:.7s"><rect x="{nx}" y="176" width="{nw}" height="418" rx="18" fill="#fff" fill-opacity=".03" stroke="#fff" stroke-opacity=".09"/>'
             f'<circle cx="{nx+24}" cy="205" r="4.5" fill="{PK}"><animate attributeName="opacity" values="1;.2;1" dur="1.4s" begin="0s" repeatCount="indefinite"/></circle>'+tx(nx+38,209.5,'now',15,TXT,'md')+'</g>')
    items=[('building','working at','Sr. Software Engineer','PropertyXpo · Gurugram',CY),('code','building','EMAS · IndexMyself','founder projects',VI),
           ('mic','exploring','Voice AI + LLMs','speech-to-text · VAD',PK),('users','leading','Dev team','milestones · reviews',CY)]
    for i,(ic,lab,v,sub,c) in enumerate(items):
        y=236+i*88
        o.append(f'<g class="up" style="animation-delay:{.9+i*.12}s"><rect x="{nx+16}" y="{y}" width="34" height="34" rx="10" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-opacity=".5"/>{sicon(ic,nx+23,y+7,20,c,1.8)}'
                 +tx(nx+62,y+11,lab,10.5,c,'m md')+tx(nx+62,y+30,v,13.5,TXT,'md')+tx(nx+62,y+48,sub,10.5,MUT,'m')+'</g>')
    o.append(card_end()+'</svg>')
    return ''.join(o)
if __name__=='__main__':
    open(D+'/out/id-dashboard.svg','w').write(build())
