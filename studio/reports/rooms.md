# Rooms: where it stands

**Final:** six table rings (`table-ring-win` is gold) with the 75 year ticks, six room plates, `galaxy.jpg`, `fore.webp`, `stage.json`.
**Waiting:** `lobby.webp` and `lobby-tall.webp` are still drafts with the old Sterling. Finals wait for the lead's approval of his new face.

## Lobby finals
1. Fetch `studio/src/dealer.py` and `studio/src/d_*.py` from `render/dealer` into `studio/renders/dl/src/`, and set `DEALER_SRC` to that folder.
2. `r_lobby.py wide|tall scale samples name [threshold]`, then `r_lobby_mix.py wide|tall name final`. Compositions are settled. Budget 380 KB each.

## Remaking the rest
- Room: `layer_room.py 1 40 room_f .035` (about 12 minutes), then `r_room_mix.py room_f final`. Moods are dimmers in `MOODS`; no new render needed to change one.
- Ring: `r_ring.py 1800 24`, then `r_ring_mix.py 1800 final extra`.
- Foreground: `r_fore.py .5 40`, then `r_fore_mix.py`.
- Look at it all together: `r_comp.py room ring 1 angle out`.

## Not checked
The new files inside the running game page.
