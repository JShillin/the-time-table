# The Time Table at Half Past Always

A party game about when things came out, played on a TV with phones, or by passing one phone round. The owner loves how it plays and chose this look from three mood boards. We are rebuilding the whole game in it.

**The place.** A private lounge at the centre of the universe where it is always 3 a.m., built by a chrome polisher who won the site at cards. The table is the clock: years sit where hours would. Sterling, the dealer, stands in the middle as its only hand. One sixteen-step bassline, the riff, draws every groove of neon.
**It is** touchable, low-lit, sure of itself, a little funny. **It is never** a neon outline, a sunset on a grid, glow on everything, or in a hurry.
**Real and fantastical:** believable lacquer, brass, velvet and chrome in a room that cannot exist. Frames are built objects with depth.

**Two rules for everything you make**
1. Neon names a category. Metal is a move. Category colours never appear on a button or a team.
2. Years and card names must read instantly on a 390px phone and on a TV from the sofa.

## Colour
Black lacquer `#120811` ground. Smoked mirror `#33212A` panels. Midnight velvet `#5A1440`. Champagne brass `#E0B071` edges, main button. Shell `#F6E8D3` year cards, body text.
Persimmon `#FF5A1F` films, circle/reel. Absinthe `#C6F21B` products, hexagon/crate. Orchid `#B57BFF` pop culture, four-point star.
Teams get enamel colours that are none of the above, plus a suit so colour is never the only cue:
| # | enamel | suit | | # | enamel | suit |
|---|---|---|---|---|---|---|
| 0 | rose `#FF9DB8` | heart | | 3 | jade `#4CC9A0` | club |
| 1 | ice `#8FDCF7` | spade | | 4 | pearl `#EFE3D6` | moon |
| 2 | butter `#F6D26B` | bell | | 5 | denim `#7C9DF2` | bolt |

## Type
Shrikhand: wordmark, years, names, big questions. League Spartan 500 to 800: everything else, and anything under 18px. Both on Google Fonts; TTFs in `studio/fonts/`.

## How the scene is layered (back to front)
1. `galaxy.jpg` behind the windows, drifting slowly.
2. `room-<mood>.webp`, the room and table through the master camera, windows cut to alpha. Moods crossfade.
3. `table-ring.webp`, a flat top-down image of the year ring and its neon, mapped onto the table with a homography and spun by the game. On the reveal it spins through the decades and stops with the real year at the front.
4. Team seats: chips and cards as upright sprites placed on the table plane.
5. `sterling-<pose>.webp`, the dealer on alpha. His visor is dark glass; the game draws light in it (meters, digits, the clip).
6. Foreground.
The master camera is locked in `studio/src/master.py`. Plate space is 2880x1440 pixels, origin top left. `art/stage.json` and `art/sterling.json` hold positions in plate space.
