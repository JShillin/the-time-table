# Sterling: how he is made

**On the branch.** Approved by the owner. The source has their later choice of fuller lips in neutral satin chrome; the pictures in `art/` show the earlier bronze lips until the new set lands. Eight poses at 2000x1920 (173 to 203 KB), `sterling-face.webp` at 640, and `art/sterling.json` with crop, visor, halo, ticks and card positions. All nine pass `d_verify.py` and `d_squint.py`.

**How it works.** `d_sdf.py` sculpting kit, `d_head.py` head and `FACES` (mouth and brows per expression), `d_hand.py` hands, `d_body.py` jacket and cloth sleeves, `d_poses.py` poses, `d_light.py` materials, painted studio dome, rims. Needs `scikit-image scipy` in the Blender venv.
1. Fast look, no room: `d_draft.py outdir .7 6 <poses>`; head only: `d_look.py out.png smirk 1.6 10`
2. In the room: `layer_dealer.py 1 12 outdir <poses>` (about 25 s a pose), finals `2 40` (about 3 min a pose). Give `face` as a pose for the bust.
3. `d_export.py outdir <poses>` writes `art/`, `d_check.py out.png <poses>` shows them in place, `d_verify.py` tests the set. Drafts fail it on size by design.

When a sculpt function changes, bump its cache name (`'head32'`, `'hand6'`, `'sleeve5'`) or the old mesh is reused. Changing a `FACES` entry is enough on its own.

**Decisions worth knowing**
- The mouth is painted, not only sculpted: full lips in neutral satin chrome (`LIPS`, the owner's choice from `lip-options.jpg`; ask before changing the tint), a black line between them, soft shade from moustache to chin (`paint` in `sculpt_head`, colours in `lipstick`). Run `PLATES=<folder> d_squint.py renderdir out.png <poses>` after any change to it: it shrinks the head to 90 and 45 px and fails if anything there comes within 10 % of the cheeks.
- Chrome shows only a painted dome, his own head and his shirt front. The table, neon, jacket and halo are hidden from reflections (`flag` in `layer_dealer.py`): they made rings and pink noise on his cheeks. His brows are hidden too, because their mirror image looked like a second pair of eyes.
- The halo tube is champagne, never a category colour, because neon names a category.
- The visor is darkened at export (`glass` in `d_export.py`), so a render straight from Blender looks lighter than the art.
- `d_check.py` takes `PLATES=<folder>` and `MOOD=house|pop|dim|...` to test him on other room plates.

**Using him in another shot.** `build_dealer(dealer_root(),pose='idle')` builds him; his look also needs `studio_dome()`, `dealer_lights()` and `flag(objects)` (the last from `layer_dealer.py`). Without them the chrome mirrors the table and the neon, and the mouth has not been checked in that light.
