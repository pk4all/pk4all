"""Regenerates every SVG in ../assets. Edit the P dict in lib.py (name, email, ...) then run:  python3 build_all.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hero, about, stack, idd, connect
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
os.makedirs(out, exist_ok=True)
for name, mod in [('hero', hero), ('about-life', about), ('stack', stack), ('id-dashboard', idd), ('connect', connect)]:
    svg = mod.build()
    open(os.path.join(out, name + '.svg'), 'w', encoding='utf-8').write(svg)
    print(f'{name}.svg  {len(svg)/1024:.0f} KB')
