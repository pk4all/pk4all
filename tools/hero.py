from lib import *
from char import char
W,H=1000,460; LOOP=4.4
def build():
    o=[svg_open(W,H,'Pradeep Kumar Maurya — hero','Animated profile hero: viewfinder with a waving illustrated character, typed greeting, gradient name, cycling roles.')]
    o.append(card('h',0,0,W,H,28)); 
    # --- gradients / masks
    o.append(f'<defs><radialGradient id="vig" cx=".5" cy=".5" r=".56"><stop offset="0" stop-color="#fff"/><stop offset=".6" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>'
      f'<mask id="vm" maskUnits="userSpaceOnUse" x="592" y="44" width="352" height="372"><rect x="592" y="44" width="352" height="372" fill="url(#vig)"/></mask>'
      f'<linearGradient id="ng" gradientUnits="userSpaceOnUse" x1="52" y1="0" x2="552" y2="0" spreadMethod="repeat"><stop offset="0" stop-color="{CY}"/><stop offset=".33" stop-color="{VI}"/><stop offset=".66" stop-color="{PK}"/><stop offset="1" stop-color="{CY}"/>'
      f'<animateTransform attributeName="gradientTransform" type="translate" values="0 0;500 0" dur="7s" begin="0s" repeatCount="indefinite"/></linearGradient>'
      f'<clipPath id="n1"><rect x="40" y="136" width="540" height="80"/></clipPath><clipPath id="n2"><rect x="40" y="200" width="540" height="82"/></clipPath>'
      f'<radialGradient id="stage" cx=".5" cy=".42" r=".6"><stop offset="0" stop-color="#2a2550"/><stop offset=".6" stop-color="#171830"/><stop offset="1" stop-color="#0e0f1a"/></radialGradient></defs>')
    # --- LEFT
    o.append(f'<g class="up" style="animation-delay:.1s"><rect x="52" y="30" width="166" height="32" rx="16" fill="{CY}" fill-opacity=".1" stroke="{CY}" stroke-opacity=".55"/>'
             f'<circle cx="72" cy="46" r="4" fill="{CY}"/><circle cx="72" cy="46" r="4" fill="none" stroke="{CY}" stroke-width="1.5">'
             f'<animate attributeName="r" values="4;11;4" keyTimes="0;.7;1" dur="2s" begin="0s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values=".8;0;0" keyTimes="0;.7;1" dur="2s" begin="0s" repeatCount="indefinite"/></circle>'
             +tx(88,50.5,'open to collabs',12.5,TXT,'m md')+'</g>')
    n=13; cw=10.8; t0=.5; st=.08; dur=2.0
    kt=['0']+[f'{(t0+k*st)/dur:.4f}' for k in range(1,n+1)]+['1']; ws=[0]+[round(k*cw,1) for k in range(1,n+1)]+[round(n*cw,1)]
    o.append(f'<clipPath id="ty"><rect x="52" y="98" width="{n*cw}" height="34"><animate attributeName="width" calcMode="discrete" values="{";".join(map(str,ws))}" keyTimes="{";".join(kt)}" dur="{dur}s" begin="0s" fill="freeze"/></rect></clipPath>')
    o.append(f'<g clip-path="url(#ty)">{tx(52,122,"Hi there, I\'m",18,MUT,"m")}</g>')
    o.append(f'<rect x="{52+n*cw+2}" y="107" width="8" height="18" fill="{CY}"><animate attributeName="x" calcMode="discrete" values="{";".join(str(52+w+2) for w in ws)}" keyTimes="{";".join(kt)}" dur="{dur}s" begin="0s" fill="freeze"/>'
             f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" begin="0s" repeatCount="indefinite" calcMode="discrete"/></rect>')
    o.append(f'<g clip-path="url(#n1)"><g class="rise" style="animation-delay:.9s">{tx(50,196,P["first"],62,"url(#ng)","b")}</g></g>')
    o.append(f'<g clip-path="url(#n2)"><g class="rise" style="animation-delay:1.05s">{tx(50,258,P["last"],62,"url(#ng)","b")}</g></g>')
    roles=[('Principal Software Engineer',CY),('Node.js · TypeScript · React',VI),('AI Integration · System Design',PK)]
    ks=[("0;.30;.34;.96;1","1;1;0;0;1"),("0;.30;.36;.63;.67;1","0;0;1;1;0;0"),("0;.63;.69;.96;1","0;0;1;1;0")]
    o.append('<g class="fade" style="animation-delay:1.5s">')
    for (t,c),(k,v) in zip(roles,ks):
        op=1 if t==roles[0][0] else 0
        o.append(f'<g opacity="{op}">{tx(52,304,"› "+t,21,c,"md")}<animate attributeName="opacity" values="{v}" keyTimes="{k}" dur="9s" begin="0s" repeatCount="indefinite"/></g>')
    o.append('</g>')
    o.append(f'<g class="up" style="animation-delay:1.7s">{tx(52,342,"15+ years building scalable, AI-powered products.",15,MUT)}</g>')
    meta=[('pin',P['city']),('building',P['company']),('clock','15+ yrs experience')]
    x=52; mg=['<g class="up" style="animation-delay:1.9s">']
    for ic,t in meta:
        mg.append(sicon(ic,x,380,17,CY,1.8)+tx(x+24,393.5,t,12.5,TXT,'m')); x+=24+len(t)*7.5+26
    mg.append('</g>'); o.append(''.join(mg))
    o.append(f'<g class="up" style="animation-delay:2.1s">{tx(52,424,"github.com/"+P["user"],11.5,DIM,"m")}</g>')
    # --- VIEWFINDER (stand-in animation: illustrated character waving)
    s=.88; tx_,ty_=664,45.4
    o.append('<g class="fade" style="animation-delay:.3s">')
    o.append(f'<g mask="url(#vm)"><rect x="592" y="44" width="352" height="372" fill="url(#stage)"/>'
      f'<ellipse cx="768" cy="392" rx="120" ry="12" fill="{CY}" opacity=".12"/>'
      f'<g>{smil("opacity","0;1;1;0","0;.05;.91;1",LOOP)}<g transform="translate({tx_} {ty_}) scale({s})">'
      f'<g>{char("wave","anim",LOOP)}<animateTransform attributeName="transform" type="translate" values="0 0;0 -1.8;0 0" dur="1.4s" begin="0s" repeatCount="indefinite"/></g></g></g></g>')
    # thirds
    o.append(f'<g stroke="#fff" stroke-opacity=".06">'+''.join(f'<path d="M{592+352*i/3:.1f} 44V416"/>' for i in (1,2))+''.join(f'<path d="M592 {44+372*i/3:.1f}H944"/>' for i in (1,2))+'</g>')
    # focus box on face
    o.append(f'<g fill="none" stroke="{CY}" stroke-width="1.5" stroke-linecap="round"><path d="M726 90V80H736M786 80H796V90M796 150V160H786M736 160H726V150"/>'
             f'<animate attributeName="stroke-opacity" values=".9;.25;.9" dur="1.6s" begin="0s" repeatCount="indefinite"/></g>')
    # brackets
    for i,(d,c) in enumerate([("M592 76V44H624",CY),("M912 44H944V76",VI),("M944 384V416H912",PK),("M624 416H592V384",VI)]):
        o.append(f'<path class="draw" d="{d}" fill="none" stroke="{c}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="animation-delay:{.6+i*.12}s"/>')
    o.append(f'<circle cx="618" cy="68" r="4.5" fill="{PK}">{smil("opacity","1;1;0;0","0;.5;.5;1",1.1,"calcMode=\"discrete\"")}</circle>'+tx(630,72,'REC',11,PK,'m md'))
    o.append(tx(920,72,'wave_take_01.mp4',11,MUT,'m',anchor='end'))
    o.append(f'<rect x="616" y="394" width="304" height="4" rx="2" fill="#fff" fill-opacity=".12"/>'
             f'<rect x="616" y="394" width="304" height="4" rx="2" fill="url(#aur)">{smil("width","0;304;304","0;.909;1",LOOP)}</rect>'
             f'<circle cx="920" cy="396" r="5" fill="#fff">{smil("cx","616;920;920","0;.909;1",LOOP)}</circle>')
    o.append('</g>')
    o.append(card_end()+'</svg>')
    return ''.join(o)
if __name__=='__main__':
    import os; os.makedirs(D+'/out',exist_ok=True); open(D+'/out/hero.svg','w').write(build())
