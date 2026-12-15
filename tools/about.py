from lib import *
import math
W,H=1000,520; LOOP=16; N=4
def seg_vals(i,n,vin,vmid,vout,fade=.035):
    """keyTimes/values for a slide slot i of n inside one LOOP (begin 0s)."""
    a,b=i/n,(i+1)/n
    kt=[0]; vs=[]
    if i==0: vs=[vmid]; kt=[0]; kt+=[b-fade]; vs+=[vmid]; kt+=[b]; vs+=[vout]; kt+=[1-fade]; vs+=[vout]; kt+=[1]; vs+=[vin]
    else:
        vs=[vin]; kt=[0]; kt+=[a]; vs+=[vin]; kt+=[a+fade]; vs+=[vmid]
        if i<n-1: kt+=[b-fade]; vs+=[vmid]; kt+=[b]; vs+=[vout]; kt+=[1]; vs+=[vout]
        else: kt+=[1-fade]; vs+=[vmid]; kt+=[1]; vs+=[vout]
    return ';'.join(f'{k:.4f}' for k in kt),';'.join(vs)
def slide(i,inner,title,sub,col):
    kt,vo=seg_vals(i,N,'0','1','0'); kt2,vx=seg_vals(i,N,'34 0','0 0','-34 0')
    op='1' if i==0 else '0'
    return (f'<g opacity="{op}"><g>{inner}'
            f'<rect x="0" y="162" width="432" height="70" fill="#090a11"/><path d="M0 162H432" stroke="#fff" stroke-opacity=".07"/>'
            f'<rect x="22" y="182" width="4" height="34" rx="2" fill="{col}"/>'
            +tx(38,196,title,17,TXT,'md')+tx(38,216,sub,11.5,MUT,'m')+
            f'<animateTransform attributeName="transform" type="translate" values="{vx}" keyTimes="{kt2}" dur="{LOOP}s" begin="0s" repeatCount="indefinite"/></g>'
            f'<animate attributeName="opacity" values="{vo}" keyTimes="{kt}" dur="{LOOP}s" begin="0s" repeatCount="indefinite"/></g>')
def bars(n,x0,base,w,gap,col,loop,hmin=4,hmax=60,ph=0,center=True):
    off=(lambda h:h/2) if center else (lambda h:h)
    r=[]
    for k in range(n):
        hs=[hmin+(hmax-hmin)*abs(math.sin(k*.55+ph+j*1.7))*(.35+.65*abs(math.sin(k*.21+j))) for j in range(4)]
        hs.append(hs[0])
        r.append(f'<rect x="{x0+k*(w+gap)}" y="{base-off(hs[0]):.1f}" width="{w}" height="{hs[0]:.1f}" rx="{w/2}" fill="{col}"><animate attributeName="height" values="{";".join(f"{h:.1f}" for h in hs)}" dur="{loop}s" begin="0s" repeatCount="indefinite"/>'
                 f'<animate attributeName="y" values="{";".join(f"{base-off(h):.1f}" for h in hs)}" dur="{loop}s" begin="0s" repeatCount="indefinite"/></rect>')
    return ''.join(r)
def build():
    o=[svg_open(W,H,'About and life','Left: what I do inside a browser mock. Right: hobbies carousel with daily rings.')]
    # ---------- LEFT CARD
    o.append(card('l',0,0,488,H,26))
    o.append(f'<g class="up" style="animation-delay:.1s">{tx(28,40,"// what i do",12,CY,"m md")}</g>')
    o.append(f'<g class="fade" style="animation-delay:.2s"><rect x="28" y="56" width="432" height="232" rx="12" fill="#0a0b12" stroke="#fff" stroke-opacity=".12"/>'
      f'<path d="M28 90H460" stroke="#fff" stroke-opacity=".08"/><circle cx="48" cy="73" r="4.5" fill="{PK}"/><circle cx="64" cy="73" r="4.5" fill="{VI}"/><circle cx="80" cy="73" r="4.5" fill="{CY}"/>'
      f'<rect x="100" y="62" width="344" height="22" rx="11" fill="#fff" fill-opacity=".06"/>'+tx(116,77,'indexmyself.com/pradeep',11.5,MUT,'m')+
      f'<rect x="{116+23*6.9+3:.0f}" y="66" width="1.6" height="14" fill="{CY}">{smil("opacity","1;1;0;0","0;.5;.5;1",1,"calcMode=\"discrete\"")}</rect>'
      f'<circle cx="74" cy="132" r="24" fill="url(#aur)"/>'+tx(74,141,'P',26,BG,'b',anchor='middle')+
      f'<rect x="112" y="112" width="150" height="11" rx="5.5" fill="#fff" fill-opacity=".78"/><rect x="112" y="132" width="104" height="7" rx="3.5" fill="#fff" fill-opacity=".25"/>'
      f'<rect x="112" y="150" width="44" height="16" rx="8" fill="none" stroke="{CY}" stroke-opacity=".7"/><rect x="162" y="150" width="44" height="16" rx="8" fill="none" stroke="{VI}" stroke-opacity=".7"/><rect x="212" y="150" width="44" height="16" rx="8" fill="none" stroke="{PK}" stroke-opacity=".7"/>'
      f'<rect x="300" y="104" width="144" height="70" rx="8" fill="#fff" fill-opacity=".04" stroke="#fff" stroke-opacity=".08"/>')
    for k,(w,c) in enumerate([(70,CY),(96,VI),(54,PK),(84,'#fff')]):
        o.append(f'<rect x="312" y="{114+k*14}" width="{w}" height="6" rx="3" fill="{c}" fill-opacity="{.8 if c!="#fff" else .3}">{smil("opacity","1;.45;1",f"0;.5;1",2.4+k*.4)}</rect>')
    # three mini tiles
    for k in range(3):
        x=44+k*138; o.append(f'<rect x="{x}" y="190" width="124" height="84" rx="9" fill="#fff" fill-opacity=".035" stroke="#fff" stroke-opacity=".09"/>')
    o.append(bars(3,66,262,16,12,CY,3.2,14,58,0,False))
    o.append(f'<path d="M182 252L196 238L210 244L226 218L242 226L260 206" fill="none" stroke="{VI}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="120" stroke-dashoffset="0">'
             f'<animate attributeName="stroke-dashoffset" values="120;0;0;120" keyTimes="0;.45;.9;1" dur="4s" begin="0s" repeatCount="indefinite"/></path>')
    cr=2*math.pi*20
    o.append(f'<circle cx="382" cy="232" r="20" fill="none" stroke="#fff" stroke-opacity=".1" stroke-width="6"/><circle cx="382" cy="232" r="20" fill="none" stroke="{PK}" stroke-width="6" stroke-linecap="round" stroke-dasharray="{cr:.1f}" stroke-dashoffset="{cr*.25:.1f}" transform="rotate(-90 382 232)">'
             f'<animate attributeName="stroke-dashoffset" values="{cr:.1f};{cr*.25:.1f};{cr*.25:.1f};{cr:.1f}" keyTimes="0;.45;.9;1" dur="4s" begin="0s" repeatCount="indefinite"/></circle></g>')
    rows=[('bolt',CY,'Scalable backends','Node.js · Nest.js · Adonis · Laravel'),('brain',VI,'AI integration','LLM features · voice AI · automation'),('users',PK,'Team leadership','Estimation · code reviews · mentoring')]
    for k,(ic,c,t,sub) in enumerate(rows):
        y=312+k*68
        o.append(f'<g class="up" style="animation-delay:{.5+k*.15}s"><rect x="28" y="{y}" width="432" height="58" rx="14" fill="#fff" fill-opacity=".03" stroke="#fff" stroke-opacity=".08"/>'
                 f'<rect x="40" y="{y+8}" width="42" height="42" rx="12" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-opacity=".5"/>{sicon(ic,49,y+17,24,c,1.8)}'
                 +tx(98,y+27,t,16,TXT,'md')+tx(98,y+45,sub,11.5,MUT,'m')+'</g>')
    o.append(card_end())
    # ---------- RIGHT CARD
    o.append(card('r',512,0,488,H,26)); 
    o.append(f'<g class="up" style="animation-delay:.1s">{tx(28,40,"// beyond the sprint",12,PK,"m md")}</g>')
    sw=(432-3*8)/4
    for i in range(N):
        x=28+i*(sw+8); kt,vs=None,None
        a,b=i/N,(i+1)/N
        kts=f'0;{a:.4f};{b:.4f};1'; vals=f'0;0;{sw:.1f};{sw:.1f}'
        if i==0: kts=f'0;{b:.4f};1'; vals=f'0;{sw:.1f};{sw:.1f}'
        o.append(f'<rect x="{x}" y="56" width="{sw}" height="4" rx="2" fill="#fff" fill-opacity=".14"/><rect x="{x}" y="56" width="{sw:.1f}" height="4" rx="2" fill="url(#aur)">'
                 f'<animate attributeName="width" values="{vals}" keyTimes="{kts}" dur="{LOOP}s" begin="0s" repeatCount="indefinite"/></rect>')
    o.append(f'<clipPath id="vp"><rect x="0" y="0" width="432" height="232" rx="14"/></clipPath><g transform="translate(28 72)"><rect width="432" height="232" rx="14" fill="#0a0b12" stroke="#fff" stroke-opacity=".1"/><g clip-path="url(#vp)">')
    pulse='M3 12h4l2.5-7 4 14 2.5-7H21'
    s1=(f'<g><rect x="42" y="30" width="170" height="112" rx="14" fill="{CY}" fill-opacity=".07" stroke="{CY}" stroke-opacity=".55"/>{sicon("globe",58,46,26,CY)}'+tx(58,102,'IndexMyself',15,TXT,'m md')+tx(58,120,'portfolio platform',11,MUT,'m')+
        f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="3s" begin="0s" repeatCount="indefinite"/></g>'
        f'<g><rect x="232" y="30" width="170" height="112" rx="14" fill="{PK}" fill-opacity=".07" stroke="{PK}" stroke-opacity=".55"/>'
        f'<path d="{pulse}" transform="translate(246 46) scale(1.08)" fill="none" stroke="{PK}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="40" stroke-dashoffset="0"><animate attributeName="stroke-dashoffset" values="40;0;0" keyTimes="0;.5;1" dur="2s" begin="0s" repeatCount="indefinite"/></path>'
        +tx(248,102,'EMAS',15,TXT,'m md')+tx(248,120,'medical alert · pre-launch',11,MUT,'m')+
        f'<animateTransform attributeName="transform" type="translate" values="0 0;0 4;0 0" dur="3s" begin="0s" repeatCount="indefinite"/></g>')
    s2=(bars(32,44,86,6,5.2,CY,2.4,6,86)+bars(32,44,86,6,5.2,PK,2.4,3,34,1.3).replace('fill="'+PK+'"','fill="'+PK+'" fill-opacity=".55"')+
        f'<rect x="42" y="132" width="112" height="20" rx="10" fill="none" stroke="{CY}" stroke-opacity=".5"/>'+tx(98,146,'speech-to-text',10.5,CY,'m',anchor='middle')+
        f'<rect x="164" y="132" width="52" height="20" rx="10" fill="none" stroke="{VI}" stroke-opacity=".5"/>'+tx(190,146,'VAD',10.5,VI,'m',anchor='middle'))
    ln=[(' ',' 12  async function load(id) {',MUT,None),('-','-13    return db.query(sql + id)',PK,PK),('+','+13    return db.query(sql, [id])',CY,CY),(' ',' 14  }',MUT,None)]
    s3='<rect x="34" y="14" width="364" height="112" rx="10" fill="#07080d" stroke="#fff" stroke-opacity=".08"/>'
    for k,(sg,t,c,bg) in enumerate(ln):
        if bg: s3+=f'<rect x="35" y="{22+k*24}" width="362" height="22" fill="{bg}" fill-opacity=".1"/>'
        s3+=tx(46,37+k*24,t,12,c if bg else MUT,'m')
    s3+=(f'<g><rect x="232" y="116" width="150" height="30" rx="15" fill="#0d0e16" stroke="{CY}" stroke-opacity=".7"/>'+tx(307,135,'LGTM — ship it',11.5,CY,'m md',anchor='middle')+
         f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.2;.3;.9;1" dur="4s" begin="0s" repeatCount="indefinite"/></g>')
    def bx(x,y,t,c): return f'<rect x="{x}" y="{y}" width="92" height="40" rx="10" fill="{c}" fill-opacity=".08" stroke="{c}" stroke-opacity=".6"/>'+tx(x+46,y+25,t,12.5,TXT,'m md',anchor='middle')
    def ar(x1,y1,x2,y2,c): return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width="1.6" stroke-dasharray="5 5" fill="none" stroke-linecap="round"><animate attributeName="stroke-dashoffset" values="20;0" dur="1.2s" begin="0s" repeatCount="indefinite"/></path>'
    s4=(bx(26,64,'client',CY)+bx(170,64,'api',VI)+bx(314,24,'cache',PK)+bx(314,104,'db',CY)+ar(118,84,170,84,CY)+ar(262,76,314,46,VI)+ar(262,92,314,122,VI))
    for i,(inn,t,sub,c) in enumerate([(s1,'Building side products','IndexMyself · EMAS',CY),(s2,'Voice AI experiments','speech-to-text · voice activity detection',PK),(s3,'Mentoring & code reviews','clean, well-tested, maintainable',VI),(s4,'System design deep-dives','caching · search · scale',CY)]):
        o.append(slide(i,inn,t,sub,c))
    o.append('</g></g>')
    # rings
    for k,(ic,lab,c,p) in enumerate([('code','Build',CY,.86),('repo','Learn',VI,.6),('users','Mentor',PK,.72)]):
        cx=28+432*(2*k+1)/6; cy=402; r=36; C=2*math.pi*r
        o.append(f'<g class="pop" style="animation-delay:{.4+k*.15}s"><circle cx="{cx:.1f}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-opacity=".08" stroke-width="8"/>'
                 f'<circle cx="{cx:.1f}" cy="{cy}" r="{r}" fill="none" stroke="{c}" stroke-width="8" stroke-linecap="round" stroke-dasharray="{C:.1f}" stroke-dashoffset="{C*(1-p):.1f}" transform="rotate(-90 {cx:.1f} {cy})">'
                 f'<animate attributeName="stroke-dashoffset" values="{C:.1f};{C*(1-p):.1f};{C*(1-p):.1f};{C:.1f}" keyTimes="0;.4;.9;1" dur="5s" begin="0s" repeatCount="indefinite"/></circle>'
                 f'{sicon(ic,cx-10,cy-10,20,c,1.8)}</g>'+tx(cx,cy+r+26,lab,12,MUT,'m',anchor='middle'))
    o.append(tx(28,H-24,'daily rings',11,DIM,'m'))
    o.append(card_end()+'</svg>')
    return ''.join(o)
if __name__=='__main__':
    open(D+'/out/about-life.svg','w').write(build())
