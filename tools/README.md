# tools

Regenerates the five SVGs in `../assets` (fonts, icons and portrait are embedded as base64 — nothing is loaded from the network).

    python3 build_all.py

Edit your details in the `P` dict at the top of `lib.py`; copy lives in each module (`hero.py`, `about.py`, `stack.py`, `idd.py`, `connect.py`).
Requires Python 3 only. `icons.json` holds Simple Icons paths; `fonts/` holds subsetted Space Grotesk and JetBrains Mono (woff2).
