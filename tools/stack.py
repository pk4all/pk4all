from lib import *
import math
W=1000; CX,CY_=500,300
def rot(rx,ry,th,t):
    c,s=math.cos(math.radians(th)),math.sin(math.radians(th))
    return (rx*math.cos(t)*c-ry*math.sin(t)*s, rx*math.cos(t)*s+ry*math.sin(t)*c)
def orbit_path(rx,ry,th,t0):
    p0=rot(rx,ry,th,t0); p1=rot(rx,ry,th,t0+math.pi)
    # relative path starting at (0,0)
    r=lambda p:(p[0]-p0[0],p[1]-p0[1])
    q=r(p1)
    return f'M0 0A{rx} {ry} {th} 0 1 {q[0]:.2f} {q[1]:.2f}A{rx} {ry} {th} 0 1 0 0Z',p0
def glyph(n,r=19):
    return (f'<circle r="{r}" fill="#11121c" stroke="#fff" stroke-opacity=".14"/>'+icon(n,-r*.58,-r*.58,r*1.16))
def rider(n,rx,ry,th,t0,dur,inner='',r=19):
    d,p0=orbit_path(rx,ry,th,t0)
    return (f'<g transform="translate({CX+p0[0]:.2f} {CY_+p0[1]:.2f})"><animateMotion dur="{dur}s" begin="0s" repeatCount="indefinite" path="{d}"/>{glyph(n,r)}{inner}</g>')
def moon(n,R,dur,t0,r=11):
    p=(R*math.cos(t0),R*math.sin(t0))
    q=(-R*math.cos(t0),-R*math.sin(t0))
    d=f'M0 0A{R} {R} 0 1 1 {q[0]-p[0]:.2f} {q[1]-p[1]:.2f}A{R} {R} 0 1 1 0 0Z'
    return (f'<path d="M{R:.1f} 0A{R} {R} 0 1 1 {-R:.1f} 0A{R} {R} 0 1 1 {R:.1f} 0" fill="none" stroke="#fff" stroke-opacity=".12" stroke-dasharray="2 4"/>'
            f'<g transform="translate({p[0]:.2f} {p[1]:.2f})"><animateMotion dur="{dur}s" begin="0s" repeatCount="indefinite" path="{d}"/>{glyph(n,r)}</g>')
def build():
    o=[]
    groups=[('Frontend',CY,['React.js','Next.js','Angular','TypeScript','JavaScript ES6+','HTML','CSS']),
            ('Backend',VI,['Node.js','Nest.js','Express.js','Adonis.js','Laravel (PHP)','REST APIs','System design']),
            ('Data & search',PK,['PostgreSQL','MySQL','MongoDB','Redis','Memcached','Elasticsearch','Algolia','Typesense']),
            ('AI · cloud · realtime',CY,['LLM features','Voice AI · STT/VAD','WebRTC','Zoom SDK','AWS','GCP · BigQuery','Firebase','Docker','CI/CD','Git'])]
    cw=(W-2*28-3*20)/4; cs=7.0; CH=26
    layout=[]; maxh=0
    for gi,(g,c,items) in enumerate(groups):
        x0=28+gi*(cw+20); x=0;y=0; ch=[]
        for it in items:
            w=20+len(it)*cs
            if x+w>cw: x=0; y+=CH+8
            ch.append((x0+x,y,w,it)); x+=w+8
        layout.append((g,c,ch,x0)); maxh=max(maxh,y+CH)
    top=600; chh=64+maxh+28; H=top+chh
    o.append(svg_open(W,H,'Tech stack','Tech icons orbiting a glowing core, with React carrying two moons, and a grouped chip grid.',
      '.tw{animation:tw 3s ease-in-out infinite alternate}@keyframes tw{from{opacity:.15}to{opacity:.8}}'))
    o.append(f'<defs><radialGradient id="core"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".25" stop-color="{CY}"/><stop offset=".65" stop-color="{VI}"/><stop offset="1" stop-color="{PK}"/></radialGradient>'
             f'<radialGradient id="halo"><stop offset="0" stop-color="{VI}" stop-opacity=".55"/><stop offset=".5" stop-color="{CY}" stop-opacity=".14"/><stop offset="1" stop-color="{CY}" stop-opacity="0"/></radialGradient></defs>')
    o.append(card('o',0,0,W,560,28))
    o.append(f'<g class="up" style="animation-delay:.1s">{tx(32,46,"// tech stack",12,VI,"m md")}{tx(32,72,"Tools I reach for",20,TXT,"md")}</g>')
    # twinkles
    import random; random.seed(7)
    for i in range(34):
        x,y=random.uniform(30,970),random.uniform(30,530)
        if abs(x-CX)<60 and abs(y-CY_)<60: continue
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.choice([.8,1.1,1.5])}" fill="#fff" class="tw" style="animation-delay:-{random.uniform(0,3):.1f}s;animation-duration:{random.uniform(2,5):.1f}s"/>')
    # orbits
    O=[(170,78,-18,'#22d3ee'),(290,150,22,'#a78bfa'),(380,190,-12,'#f472b6')]
    # transform translate(CX CY_) then rotate → ellipse
    for rx,ry,th,c in O:
        o.append(f'<g class="fade" style="animation-delay:.3s"><ellipse cx="{CX}" cy="{CY_}" rx="{rx}" ry="{ry}" transform="rotate({th} {CX} {CY_})" fill="none" stroke="#fff" stroke-opacity=".09"/>'
                 f'<ellipse cx="{CX}" cy="{CY_}" rx="{rx}" ry="{ry}" transform="rotate({th} {CX} {CY_})" fill="none" stroke="{c}" stroke-opacity=".5" stroke-width="1.4" stroke-dasharray="40 300" stroke-linecap="round">'
                 f'<animate attributeName="stroke-dashoffset" values="0;-680" dur="9s" begin="0s" repeatCount="indefinite"/></ellipse></g>')
    # core
    o.append(f'<circle cx="{CX}" cy="{CY_}" r="86" fill="url(#halo)">{smil("r","78;94;78","0;.5;1",4)}</circle>'
             f'<circle cx="{CX}" cy="{CY_}" r="40" fill="url(#core)">{smil("r","38;42;38","0;.5;1",4)}</circle>'
             +tx(CX,CY_+7,'PKM',20,BG,'b',anchor='middle'))
    # riders: inner, mid, outer
    o.append('<g class="fade" style="animation-delay:.6s">')
    for i,n in enumerate(['nodedotjs','redis','docker']): o.append(rider(n,*O[0][:3],t0=i*2*math.pi/3+.4,dur=22))
    react_moons=(moon('typescript',34,7,0.3,10)+moon('nextdotjs',54,11,2.4,10))
    for i,n in enumerate(['react','laravel','postgresql','elasticsearch']):
        o.append(rider(n,*O[1][:3],t0=i*math.pi/2+1.0,dur=38,inner=react_moons if n=='react' else '',r=21 if n=='react' else 19))
    for i,n in enumerate(['nestjs','mysql','mongodb','googlecloud','algolia','git']): o.append(rider(n,*O[2][:3],t0=i*2*math.pi/6+.2,dur=54))
    o.append('</g>')
    o.append(card_end())
    # ---------------- chip grid
    o.append(card('g',0,top,W,chh,28))
    o.append(f'<g class="up" style="animation-delay:.2s">{tx(32,40,"// grouped skills",12,CY,"m md")}</g>')
    tot=sum(len(c) for _,_,c,_ in layout); LOOPC=12; slot=LOOPC/ (tot+4); idx=0
    for g,c,ch,x0 in layout:
        o.append(f'<g class="up" style="animation-delay:.3s"><circle cx="{x0+4}" cy="{66}" r="4" fill="{c}"/>{tx(x0+16,71,g,14,TXT,"md")}</g>')
        for (x,y,w,it) in ch:
            a=idx*slot/LOOPC; b=min(a+1.8*slot/LOOPC,.999); mid=(a+b)/2; idx+=1
            kt=f'0;{a:.4f};{mid:.4f};{b:.4f};1'
            yy=top and 0
            cy=y+84
            o.append(f'<g class="up" style="animation-delay:{.4+idx*.03:.2f}s"><rect x="{x}" y="{cy-top+top}" width="{w:.1f}" height="{CH}" rx="13" fill="{c}" fill-opacity="0" stroke="{c}" stroke-width="5" stroke-opacity="0">'
                     f'<animate attributeName="stroke-opacity" values="0;0;.28;0;0" keyTimes="{kt}" dur="{LOOPC}s" begin="0s" repeatCount="indefinite"/></rect>'
                     f'<rect x="{x}" y="{cy}" width="{w:.1f}" height="{CH}" rx="13" fill="#fff" fill-opacity=".03" stroke="{c}" stroke-opacity=".28">'
                     f'<animate attributeName="stroke-opacity" values=".28;.28;1;.28;.28" keyTimes="{kt}" dur="{LOOPC}s" begin="0s" repeatCount="indefinite"/></rect>'
                     +tx(x+w/2,cy+17.5,it,11.5,TXT,'m',anchor='middle')+'</g>')
    o.append(card_end()+'</svg>')
    return ''.join(o)
if __name__=='__main__':
    open(D+'/out/stack.svg','w').write(build())
