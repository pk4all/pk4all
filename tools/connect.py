from lib import *
W,H=1000,440
def build():
    o=[svg_open(W,H,'Connect','Pointing illustrated character beside link cards for email, LinkedIn, GitHub and IndexMyself.',
        '.tw{animation:tw 2.4s ease-in-out infinite alternate}@keyframes tw{from{opacity:.2;transform:scale(.7)}to{opacity:1;transform:scale(1)}}.tw{transform-box:fill-box;transform-origin:center}')]
    o.append(card('c',0,0,W,H,28))
    o.append(f'<defs><radialGradient id="spot"><stop offset="0" stop-color="{VI}" stop-opacity=".35"/><stop offset="1" stop-color="{VI}" stop-opacity="0"/></radialGradient></defs>')
    o.append(f'<circle cx="196" cy="216" r="190" fill="url(#spot)" class="fade"/><ellipse cx="196" cy="414" rx="112" ry="10" fill="{CY}" opacity=".14"/>')
    o.append(f'<g class="up" style="animation-delay:.2s"><g><image x="72" y="20" width="248" height="396" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/png;base64,{b64(D+"/connect.png")}"/><animateTransform attributeName="transform" type="translate" values="0 0;0 -2;0 0" dur="2.4s" begin="0s" repeatCount="indefinite"/></g></g>')
    # bubble
    o.append(f'<g class="pop" style="animation-delay:1.1s"><rect x="236" y="34" width="92" height="34" rx="17" fill="#0d0e16" stroke="{PK}" stroke-opacity=".8"/><path d="M252 68L240 82L266 68Z" fill="#0d0e16" stroke="{PK}" stroke-opacity=".8" stroke-linejoin="round"/>'
             f'<rect x="248" y="66" width="22" height="3" fill="#0d0e16"/>'+tx(282,56,'say hi!',13,PK,'m md',anchor='middle')+'</g>')
    # sparkles
    def sp(x,y,r,c,d):
        return f'<path class="tw" style="animation-delay:{d}s" d="M{x} {y-r}Q{x} {y} {x+r} {y}Q{x} {y} {x} {y+r}Q{x} {y} {x-r} {y}Q{x} {y} {x} {y-r}Z" fill="{c}" stroke="{c}" stroke-width="2" stroke-linejoin="round"/>'
    o.append(sp(46,70,9,CY,0)+sp(346,300,8,PK,.8)+sp(34,300,6,VI,1.5)+sp(346,145,7,CY,.4))
    # headline
    o.append(f'<g class="up" style="animation-delay:.3s">{tx(404,56,"// let’s connect",12,CY,"m md")}</g>')
    o.append(f'<g class="up" style="animation-delay:.4s">{tx(402,100,"Let’s build something",34,TXT,"b")}<text x="402" y="140" font-size="34" fill="url(#aur2)" class="b">worth shipping.</text></g>')
    o.append(f'<linearGradient id="aur2" gradientUnits="userSpaceOnUse" x1="402" y1="0" x2="640" y2="0"><stop offset="0" stop-color="{CY}"/><stop offset=".5" stop-color="{VI}"/><stop offset="1" stop-color="{PK}"/></linearGradient>')
    cards=[('gmail','Email',P['email'],'#EA4335'),('in','LinkedIn',P['linkedin'],'#5aa9ff'),('github','GitHub','github.com/'+P['user'],'#e7e9f3'),('globe','IndexMyself','indexmyself.com',VI)]
    cw,ch=282,84
    for i,(ic,t,sub,c) in enumerate(cards):
        x=402+(i%2)*(cw+14); y=170+(i//2)*(ch+14)
        if ic=='in': g=linkedin_glyph(x+22,y+22,22,'#e7e9f3')
        elif ic=='globe': g=sicon('globe',x+22,y+22,22,VI,1.7)
        else: g=icon(ic,x+22,y+22,22,'#EA4335' if ic=='gmail' else '#e7e9f3')
        o.append(f'<g class="up" style="animation-delay:{.6+i*.12}s"><rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="18" fill="#fff" fill-opacity=".04" stroke="#fff" stroke-opacity=".1"/>'
                 f'<rect x="{x+14}" y="{y+16}" width="52" height="52" rx="14" fill="{c}" fill-opacity=".1" stroke="{c}" stroke-opacity=".45"/>{g}'
                 +tx(x+80,y+38,t,16,TXT,'md')+tx(x+80,y+58,sub,10.5,MUT,'m')+
                 f'<g><path d="{SI["arrow"]}" transform="translate({x+cw-34} {y+30}) scale(.75)" fill="none" stroke="{CY}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<animateTransform attributeName="transform" type="translate" values="0 0;6 0;0 0" keyTimes="0;.5;1" dur="1.6s" begin="{i*.25}s" repeatCount="indefinite"/></g></g>')
    o.append(f'<g class="up" style="animation-delay:1.3s"><rect x="402" y="372" width="166" height="32" rx="16" fill="{CY}" fill-opacity=".1" stroke="{CY}" stroke-opacity=".5"/><circle cx="422" cy="388" r="4" fill="{CY}"/>'
             f'<circle cx="422" cy="388" r="4" fill="none" stroke="{CY}"><animate attributeName="r" values="4;11;4" keyTimes="0;.7;1" dur="2s" begin="0s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values=".8;0;0" keyTimes="0;.7;1" dur="2s" begin="0s" repeatCount="indefinite"/></circle>'
             +tx(438,392.5,'open to collabs',12.5,TXT,'m md')+tx(584,392.5,'based in '+P['city'],11.5,MUT,'m')+'</g>')
    o.append(card_end()+'</svg>')
    return ''.join(o)
if __name__=='__main__':
    open(D+'/out/connect.svg','w').write(build())
