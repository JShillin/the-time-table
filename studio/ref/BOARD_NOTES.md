# Team A: Half Past Always

**Concept.** A private lounge at the center of the universe where it is always 3 a.m., built in 1984 by a chrome polisher who won the site at cards. The table is the clock: years sit where hours would. Sterling, the dealer, stands in the middle as its only hand. One sixteen-step bassline, the riff, draws every groove: cornice, table, card faces, dividers, pattern.

**Rule for the interface.** Neon names a category. Metal is a move. Category colours never appear on buttons.

## Palette
- Black lacquer `#120811` ground. Smoked mirror `#33212A` panels. Midnight velvet `#5A1440` soft surfaces, headings on paper.
- Champagne brass `#E0B071` edges, Play button. Shell `#F6E8D3` year cards and body text.
- Persimmon `#FF5A1F` films, circle/reel. Absinthe `#C6F21B` products, hexagon/crate. Orchid `#B57BFF` pop culture, four-point star.

## Type
- Shrikhand: wordmark, years, names, Play the clip. League Spartan 500 to 800: everything else. Both on Google Fonts. League Spartan sits high in its box; nudge labels by about .1em.

## How each effect is built
- **Frame**: brass bezel is a gradient on `border-box`; lacquer face is a gradient on `padding-box`; the channel is a thick near-black `::before` border with a light lower lip; the tube is a thin `::after` border with two shadows; the mirror is an inset child.
- **Lacquer reflections**: `reflect.jpg`, a blurred 420px crop of the room render, sits behind every dark surface, with one hard diagonal highlight over it.
- **Neon groove**: one SVG path stroked five times: lip, black cut, wall glow, tube, hot core. `riff()` in `src/build_board.py` makes the path; port it to JS as is.
- **Light walking the groove**: animate `stroke-dashoffset` on a short dash with `pathLength=100`, 2.5 s a bar. Under reduced motion, hold it lit.
- **Keys**: three layers (well, cap side, cap top). Pressing moves top and label down .2em.
- **Mystery cards**: pre-rendered faces, 1080x360 for the phone and 560x795 for the TV, with live HTML text on top.
- **Dealer**: pre-rendered still. For the game, export the visor as a mask so the real clip plays inside it, plus 3 or 4 head turns.
- **Key art**: still image. A cheap parallax is possible by rendering the foreground bar separately.

## Files
- `board/index.html`, `board/board.css`, images beside them. `board.png` is the full board at 1920.
- `src/`: `lib.py` materials and geometry, `dealer.py`, `room.py`, `shot_*.py` cameras, `assets.py` grade and export, `build_board.py` page.

## Unsure about
- The phone is dense at 844px tall; with 7 or more year cards the stack has to compress or scroll.
- Persimmon neon in the room is also the film colour. Decor stays on pictures, but watch it on the TV layout.
- Shrikhand at small sizes: below about 18px switch to League Spartan.
- The dealer is one pose. Sleeves are simple tubes and would need cloth detail for close-ups.
- Named products and films on the year cards are the game's own examples.
