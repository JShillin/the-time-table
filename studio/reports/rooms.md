# Rooms: where it stands

**All final:** six table rings with the 75 year ticks (`table-ring-win` is gold), six room plates, `galaxy.jpg`, `lobby.webp`, `lobby-tall.webp`, `stage.json`.
**Not used:** `fore.webp`. The lead tried it in the game and left it out.

## Remaking the lobby
1. Put `dealer.py`, `layer_dealer.py` and `d_*.py` in one folder and set `DEALER_SRC` to it, or leave it unset once the branches are merged. These finals used dealer commit a64844c.
2. `r_lobby.py wide|tall 1 36 name .035` (about 12 minutes each), then `r_lobby_mix.py wide|tall name final`.
3. `r_lobby_teeth.py art/lobby.webp wide art/lobby-tall.webp tall` must pass. The lip tint is the owner's choice: ask before changing it.

## Remaking the rest
- Room: `layer_room.py 1 40 room_f .035` (about 12 minutes), then `r_room_mix.py room_f final`. Moods are dimmers in `MOODS`; no new render needed to change one.
- Ring: `r_ring.py 1800 24`, then `r_ring_mix.py 1800 final extra`.
- Foreground: `r_fore.py .5 40`, then `r_fore_mix.py`.
- Look at it all together: `r_comp.py room ring 1 angle out`.

## Not checked
The lobby finals and `table-ring-win` inside the running game page.
