from lib import *
SK='#CC9368';LN='#22222A';SL='#33446A';SO='#1E2437'
def _eye(cx):
    return (f'<ellipse cx="{cx}" cy="90" rx="7.5" ry="6" fill="#fff"/><circle cx="{cx+.5}" cy="90" r="4.4" fill="#3A2418"/>'
            f'<circle cx="{cx+.5}" cy="90" r="2.1" fill="#111"/><circle cx="{cx+2.2}" cy="88" r="1.4" fill="#fff"/>'
            f'<path d="M{cx-8} 89Q{cx} 82 {cx+9} 89" fill="none" stroke="#111" stroke-width="2.2" stroke-linecap="round"/>')
def _wink(cx): return f'<path d="M{cx-8} 92Q{cx+1} 84 {cx+10} 92" fill="none" stroke="#111" stroke-width="2.8" stroke-linecap="round"/>'

def char(pose='point', eyes='wink', loop=4.4):
    """Native box ~ x60..232, y28..392. pose: point|wave. eyes: wink|anim|open"""
    s=[]
    s.append(f'<path d="M74 238L108 238L106 370L80 370Z" fill="#2B2F3A" stroke="#1A1D26" stroke-width="2"/>'
             f'<path d="M112 238L146 238L140 370L114 370Z" fill="#2B2F3A" stroke="#1A1D26" stroke-width="2"/>'
             f'<path d="M78 368L107 368L110 382Q94 389 74 384Z" fill="#1E1A1A"/><path d="M113 368L142 368L146 384Q126 389 110 382Z" fill="#1E1A1A"/>'
             f'<path d="M74 384Q94 389 110 382M110 382Q126 389 146 384" fill="none" stroke="#F2F2F2" stroke-width="2.5" stroke-linecap="round"/>')
    # left arm hanging
    s.append(f'<path d="M74 158Q56 190 60 232" fill="none" stroke="{SO}" stroke-width="21" stroke-linecap="round"/><path d="M74 158Q56 190 60 232" fill="none" stroke="{SL}" stroke-width="18" stroke-linecap="round"/>'
             f'<ellipse cx="60" cy="242" rx="7" ry="9" fill="{SK}" stroke="{LN}" stroke-width="1.5"/>')
    s.append(f'<path d="M68 160Q68 148 90 146L130 146Q152 148 152 160L150 246Q110 256 70 246Z" fill="{SL}" stroke="{SO}" stroke-width="2"/>'
             f'<path d="M98 148L122 148L124 200L120 250L100 250L96 200Z" fill="#A9CBE8"/>'
             f'<path d="M92 147L106 170L100 230L80 226L76 168Z" fill="#3D4F78" stroke="{SO}" stroke-width="1.5"/>'
             f'<path d="M128 147L114 170L120 230L140 226L144 168Z" fill="#3D4F78" stroke="{SO}" stroke-width="1.5"/>'
             f'<rect x="100" y="130" width="20" height="22" fill="#B8805A"/><ellipse cx="110" cy="152" rx="16" ry="5" fill="#8FB6DB" stroke="{SO}" stroke-width="1.5"/>'
             f'<ellipse cx="110" cy="141" rx="14" ry="5" fill="#8F5C3C" opacity=".5"/>'
             f'<ellipse cx="76" cy="96" rx="5" ry="8" fill="#C58B61" stroke="{LN}" stroke-width="1.5"/><ellipse cx="144" cy="96" rx="5" ry="8" fill="#C58B61" stroke="{LN}" stroke-width="1.5"/>'
             f'<path d="M77 82Q77 128 110 136Q143 128 143 82Q143 50 110 50Q77 50 77 82Z" fill="{SK}" stroke="{LN}" stroke-width="2"/>'
             f'<path d="M79 106Q83 132 110 136Q137 132 141 106Q134 118 126 120Q110 114 94 120Q86 118 79 106Z" fill="#4A4038" opacity=".6"/>'
             f'<path d="M98 117Q110 111 122 117Q116 123 110 120Q104 123 98 117Z" fill="#3A322C" opacity=".8"/>'
             f'<circle cx="90" cy="124" r="1" fill="#C9C4BC"/><circle cx="130" cy="124" r="1" fill="#C9C4BC"/><circle cx="100" cy="132" r="1" fill="#C9C4BC"/><circle cx="120" cy="132" r="1" fill="#C9C4BC"/>'
             f'<ellipse cx="87" cy="104" rx="6" ry="3.5" fill="#E08A72" opacity=".4"/><ellipse cx="133" cy="104" rx="6" ry="3.5" fill="#E08A72" opacity=".4"/>'
             f'<path d="M75 88Q66 46 100 34Q116 28 132 36Q150 50 145 88Q142 66 130 60Q110 54 92 60Q80 68 75 88Z" fill="#1A1A20" stroke="{LN}" stroke-width="2"/>'
             f'<path d="M92 58Q100 34 124 36Q108 44 108 58Z" fill="#1A1A20" stroke="{LN}" stroke-width="1.5"/><path d="M98 42Q110 36 122 40" fill="none" stroke="#4A4A5A" stroke-width="2" stroke-linecap="round"/>')
    brR='M115 74Q124 69 132 75' if eyes=='wink' else 'M115 77Q123 73 131 78'
    s.append(f'<path d="M89 78Q98 73 106 77" fill="none" stroke="#1A1A20" stroke-width="2.6" stroke-linecap="round"/><path d="{brR}" fill="none" stroke="#1A1A20" stroke-width="2.6" stroke-linecap="round"/>')
    s.append(_eye(98))
    if eyes=='wink': s.append(_wink(123))
    elif eyes=='open': s.append(_eye(122))
    else:
        kt=f'0;{.43:.3f};{.45:.3f};{.52:.3f};{.54:.3f};1'
        s.append(f'<g>{_eye(122)}<animate attributeName="opacity" values="1;1;0;0;1;1" keyTimes="{kt}" dur="{loop}s" begin="0s" repeatCount="indefinite"/></g>'
                 f'<g opacity="0">{_wink(123)}<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="{kt}" dur="{loop}s" begin="0s" repeatCount="indefinite"/></g>')
    s.append(f'<path d="M110 97Q107 107 110 108Q114 108 113 105" fill="none" stroke="#8B5A3C" stroke-width="1.8" stroke-linecap="round"/>'
             f'<path d="M99 122Q110 135 121 122Z" fill="#7A2E2E" stroke="#4A2020" stroke-width="1.5" stroke-linejoin="round"/><path d="M101 123Q110 127 119 123L118 126Q110 129 102 126Z" fill="#fff"/>')
    if pose=='point':
        arm=(f'<path d="M146 158Q168 162 178 176L204 164" fill="none" stroke="{SO}" stroke-width="21" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path d="M146 158Q168 162 178 176L204 164" fill="none" stroke="{SL}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path d="M211 160L227 156" stroke="{LN}" stroke-width="8" stroke-linecap="round"/><path d="M211 160L227 156" stroke="{SK}" stroke-width="5" stroke-linecap="round"/>'
             f'<ellipse cx="208" cy="162" rx="8" ry="7" fill="{SK}" stroke="{LN}" stroke-width="1.5"/><ellipse cx="206" cy="155" rx="4" ry="3" fill="{SK}" stroke="{LN}" stroke-width="1.2"/>')
        s.append(f'<g>{arm}<animateTransform attributeName="transform" type="translate" values="0 0;7 0;0 0;7 0;0 0;0 0" keyTimes="0;.15;.3;.45;.6;1" dur="2.4s" begin="0s" repeatCount="indefinite"/></g>')
    else:
        ts=[0,.5,.7,.95,1.2,1.45,1.7,1.95,2.2,2.6,loop]; an=[0,0,-18,16,-18,16,-16,14,-8,0,0]
        kt=';'.join(f'{t/loop:.4f}' for t in ts); vals=';'.join(f'{a} 172 184' for a in an)
        s.append(f'<path d="M146 158Q166 164 172 184" fill="none" stroke="{SO}" stroke-width="21" stroke-linecap="round"/><path d="M146 158Q166 164 172 184" fill="none" stroke="{SL}" stroke-width="18" stroke-linecap="round"/>'
                 f'<g><path d="M172 184L186 130" fill="none" stroke="{SO}" stroke-width="21" stroke-linecap="round"/><path d="M172 184L186 130" fill="none" stroke="{SL}" stroke-width="18" stroke-linecap="round"/>'
                 f'<g stroke="{LN}" stroke-width="1.2"><path d="M181 116L180 103M185 114L185 101M189 114L190 102M193 117L195 107" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M181 116L180 103M185 114L185 101M189 114L190 102M193 117L195 107" stroke="{SK}" stroke-width="3.6" stroke-linecap="round"/></g>'
                 f'<ellipse cx="187" cy="123" rx="9" ry="8" fill="{SK}" stroke="{LN}" stroke-width="1.5"/>'
                 f'<animateTransform attributeName="transform" type="rotate" values="{vals}" keyTimes="{kt}" dur="{loop}s" begin="0s" repeatCount="indefinite"/></g>')
    return ''.join(s)
