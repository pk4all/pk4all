import base64, json, math
import os
D=os.path.dirname(os.path.abspath(__file__))
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
ICONS={k.lower():v for k,v in json.load(open(f'{D}/icons.json')).items()}
CY,VI,PK='#22d3ee','#a78bfa','#f472b6'
BG='#0d0e16'; TXT='#e7e9f3'; MUT='#8b90a8'; DIM='#565b75'
P=dict(name='Pradeep Kumar Maurya',first='Pradeep Kumar',last='Maurya',role='Principal Software Engineer',
       user='pk4all',email='mauryapradeep2025@gmail.com',city='Delhi NCR, India',company='PropertyXpo',
       linkedin='linkedin.com/in/pkm4u')

def font_css():
    f=lambda fam,w,fn:f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:normal;src:url(data:font/woff2;base64,{b64(D+'/fonts/'+fn)}) format('woff2')}}"
    return (f('PKDisplay',500,'display500.woff2')+f('PKDisplay',700,'display700.woff2')+
            f('PKMono',400,'mono400.woff2')+f('PKMono',600,'mono600.woff2'))

BASE_CSS=("text{font-family:'PKDisplay',system-ui,-apple-system,'Segoe UI',sans-serif}"
 ".m{font-family:'PKMono',ui-monospace,SFMono-Regular,Menlo,monospace}.b{font-weight:700}.md{font-weight:500}"
 ".up{animation:up .8s cubic-bezier(.2,.7,.2,1) both}@keyframes up{from{opacity:0;transform:translateY(14px)}}"
 ".fade{animation:fade .9s ease both}@keyframes fade{from{opacity:0}}"
 ".pop{animation:pop .7s cubic-bezier(.3,1.5,.5,1) both;transform-box:fill-box;transform-origin:center}@keyframes pop{from{opacity:0;transform:scale(.6)}}"
 ".rise{animation:rise 1s cubic-bezier(.2,.8,.2,1) both}@keyframes rise{from{transform:translateY(74px)}}"
 ".grow{transform-box:fill-box;transform-origin:left center;animation:grow 1s cubic-bezier(.2,.8,.2,1) both}@keyframes grow{from{transform:scaleX(0)}}"
 ".draw{stroke-dasharray:64;animation:draw 1.1s ease both}@keyframes draw{from{stroke-dashoffset:64}to{stroke-dashoffset:0}}")

def svg_open(w,h,title,desc,css=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">'
      f'<title>{title}</title><desc>{desc}</desc><defs><style>{font_css()}{BASE_CSS}{css}</style>'
      f'<linearGradient id="aur" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CY}"/><stop offset=".5" stop-color="{VI}"/><stop offset="1" stop-color="{PK}"/></linearGradient>'
      f'<linearGradient id="aurV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CY}"/><stop offset=".5" stop-color="{VI}"/><stop offset="1" stop-color="{PK}"/></linearGradient>'
      f'<linearGradient id="bdr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{CY}" stop-opacity=".7"/><stop offset=".45" stop-color="{VI}" stop-opacity=".22"/><stop offset="1" stop-color="{PK}" stop-opacity=".7"/></linearGradient>'
      f'<pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".9" fill="#fff" opacity=".07"/></pattern>'
      f'<radialGradient id="bC"><stop offset="0" stop-color="{CY}" stop-opacity=".2"/><stop offset="1" stop-color="{CY}" stop-opacity="0"/></radialGradient>'
      f'<radialGradient id="bV"><stop offset="0" stop-color="{VI}" stop-opacity=".2"/><stop offset="1" stop-color="{VI}" stop-opacity="0"/></radialGradient>'
      f'<radialGradient id="bP"><stop offset="0" stop-color="{PK}" stop-opacity=".18"/><stop offset="1" stop-color="{PK}" stop-opacity="0"/></radialGradient>'
      '</defs>')

def card(id,x,y,w,h,r=22,blobs=True,fill='#10111b'):
    b=''
    if blobs:
        b=(f'<ellipse cx="{w*.12}" cy="{h*.1}" rx="{w*.42}" ry="{h*.5}" fill="url(#bC)"/>'
           f'<ellipse cx="{w*.95}" cy="{h*.95}" rx="{w*.45}" ry="{h*.55}" fill="url(#bP)"/>'
           f'<ellipse cx="{w*.6}" cy="{h*.3}" rx="{w*.3}" ry="{h*.4}" fill="url(#bV)"/>')
    return (f'<clipPath id="{id}k"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>'
            f'<g transform="translate({x} {y})"><rect width="{w}" height="{h}" rx="{r}" fill="{fill}"/>'
            f'<g clip-path="url(#{id}k)">{b}<rect width="{w}" height="{h}" fill="url(#dots)"/></g>'
            f'<rect x=".6" y=".6" width="{w-1.2}" height="{h-1.2}" rx="{r}" fill="none" stroke="url(#bdr)" stroke-width="1.2"/>')
def card_end(): return '</g>'

def lum(hexs):
    r,g,b=[int(hexs[i:i+2],16) for i in (0,2,4)]; return (0.299*r+0.587*g+0.114*b)/255
def icol(n):
    h=ICONS[n]['hex']; return '#'+h if lum(h)>0.28 else '#e7e9f3'
def icon(n,x,y,s,fill=None,extra=''):
    return f'<path d="{ICONS[n]["path"]}" transform="translate({x} {y}) scale({s/24:.4f})" fill="{fill or icol(n)}" {extra}/>'

def tx(x,y,t,size=14,fill=TXT,cls='',anchor='start',extra=''):
    t=t.replace('&','&amp;')
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" class="{cls}" text-anchor="{anchor}" {extra}>{t}</text>'

def smil(attr,values,keytimes,dur,extra='',tag='animate'):
    return (f'<{tag} attributeName="{attr}" values="{values}" keyTimes="{keytimes}" dur="{dur}s" begin="0s" repeatCount="indefinite" {extra}/>')

# stroke icons (24 grid) drawn paths
SI={'pin':'M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0113 0c0 5.4-6.5 11-6.5 11zM12 12.2a2.4 2.4 0 100-4.8 2.4 2.4 0 000 4.8z',
 'building':'M5 21V4h9v17M14 9h5v12M8.5 8h2M8.5 12h2M8.5 16h2M3 21h18',
 'clock':'M12 21a9 9 0 100-18 9 9 0 000 18zM12 7v5l3.2 2',
 'bolt':'M13 3L5 13.5h6L10 21l8-10.5h-6z',
 'brain':'M9 4a3 3 0 00-3 3 3 3 0 00-2 5 3 3 0 002 5 3 3 0 006 0V7a3 3 0 00-3-3zM15 4a3 3 0 013 3 3 3 0 012 5 3 3 0 01-2 5 3 3 0 01-6 0',
 'users':'M9 11a3.2 3.2 0 100-6.4A3.2 3.2 0 009 11zM3 20c0-3.3 2.7-5.5 6-5.5s6 2.2 6 5.5M16 5a3 3 0 010 6M18.5 14.7c1.6.8 2.5 2.4 2.5 5.3',
 'globe':'M12 21a9 9 0 100-18 9 9 0 000 18zM3 12h18M12 3c2.6 2.6 3.8 5.6 3.8 9s-1.2 6.4-3.8 9c-2.6-2.6-3.8-5.6-3.8-9S9.4 5.6 12 3z',
 'mail':'M4 6h16v12H4zM4 7l8 6 8-6',
 'arrow':'M5 12h13M13 6l6 6-6 6',
 'star':'M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8 6.8 19.6l1-5.8L3.5 9.7l5.9-.8z',
 'repo':'M6 4h11a1 1 0 011 1v13H7a2 2 0 00-2 2V5a1 1 0 011-1zM5 18a2 2 0 012-2h11',
 'code':'M8 8l-5 4 5 4M16 8l5 4-5 4M14 5l-4 14',
 'chat':'M4 5h16v11H9l-5 4z','mic':'M12 3a3 3 0 00-3 3v6a3 3 0 006 0V6a3 3 0 00-3-3zM6 11a6 6 0 0012 0M12 17v4M9 21h6'}
def sicon(n,x,y,s,stroke=CY,w=1.8,fill='none',extra=''):
    return (f'<path d="{SI[n]}" transform="translate({x} {y}) scale({s/24:.4f})" fill="{fill}" stroke="{stroke}" stroke-width="{w*24/s:.2f}" '
            f'stroke-linecap="round" stroke-linejoin="round" {extra}/>')
def linkedin_glyph(x,y,s,fill='#e7e9f3'):
    # custom 'in' mark (not in Simple Icons set)
    return (f'<g transform="translate({x} {y}) scale({s/24:.4f})" fill="{fill}"><rect x="3" y="9" width="4" height="12" rx=".8"/><circle cx="5" cy="4.9" r="2.3"/>'
            f'<path d="M10 9h3.8v1.7c.7-1.2 2-2 3.9-2 3.5 0 4.3 2.3 4.3 5.4V21h-4v-5.9c0-1.4-.1-2.7-1.7-2.7s-2 1.2-2 2.6V21h-4z"/></g>')
