# Rooms: paused, next steps
**Done:** galaxy; table ring lit, dim, film, product, pop (without year ticks).
**Usable, not final:** six room plates (16 samples), `lobby.webp`, `lobby-tall.webp` (old Sterling). **Not made:** `fore.webp`; `r_fore.py` has never been run.

When resumed, in this order:
1. **Ring: 75 brass year ticks**, not in yet, so keep the stage's stand-ins on. Radius about 1.115 m, 4.8 degrees apart, 1955 at the front, clockwise from above, longer at each five and centred on its label. Bold enough for a 390px phone. The inner end must clear the numerals, which nearly fill the band (hairlines at .952 and 1.138). Add to `build_inlay` in `room.py`, then `r_ring.py 1800 24`, then `r_ring_mix.py 1800 final extra`.
2. **Room plates:** `layer_room.py 1 40 room_f .035` (about 15 minutes, estimated), then `r_room_mix.py room_f final`. House, dim, film, product and pop are approved: raise quality only.
3. **`room-win` must be a jackpot**, told from house in half a second: neon to champagne gold, lamps, shells and bottle ledge right up, warm light over velvet and floor. Only numbers in `MOODS` in `r_room_mix.py`; no new render needed.
4. **Lobby:** compositions are set (`r_lobby.py wide` and `tall`). Wait for the lead to say Sterling's new face is approved, fetch `dealer.py` and `d_*.py` from `render/dealer` again, point `DEALER_SRC` at them, render, then `r_lobby_mix.py <shot> <name> final`.
5. **Foreground:** `r_fore.py .5 24`, then `r_fore_mix.py`.
6. Check everything together with `r_comp.py` at phone and TV size.
