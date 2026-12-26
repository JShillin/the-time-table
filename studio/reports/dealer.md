# Sterling: where this stands (work in progress)

**On the branch.** Eight poses at draft size (1000x960), `sterling-face.webp` at 640, and `art/sterling.json` with crop, visor, halo, ticks and card positions. The new look (closed crooked smirk, no teeth in any pose, dark aubergine velvet, champagne tie, warm rims) is in the source for every pose. No full-size finals yet: they wait for the owner to see the `idle` and `win` drafts.

**How it works.** `d_sdf.py` sculpting kit, `d_head.py` head and `FACES` (mouth and brows per expression), `d_hand.py` hands, `d_body.py` jacket and cloth sleeves, `d_poses.py` poses, `d_light.py` materials, painted studio dome, rims. Needs `scikit-image scipy` in the Blender venv.
1. Fast look, no room: `d_draft.py outdir .7 6 <poses>`; head only: `d_look.py out.png smirk 1.6 10`
2. In the room: `layer_dealer.py 1 12 outdir <poses>` (about 25 s a pose), finals `2 40` (about 3 min a pose). Give `face` as a pose for the bust.
3. `d_export.py outdir <poses>` writes `art/`, `d_check.py out.png <poses>` shows them in place, `d_verify.py` tests the set. Drafts fail it on size by design.

When a sculpt function changes, bump its cache name (`'head21'`, `'hand6'`, `'sleeve5'`) or the old mesh is reused. Changing a `FACES` entry is enough on its own.

**Decisions worth knowing**
- Chrome shows only a painted dome, his own head and his shirt front. The table, neon, jacket and halo are hidden from reflections (`flag` in `layer_dealer.py`): they made rings and pink noise on his cheeks. His brows are hidden too, because their mirror image looked like a second pair of eyes.
- The halo tube is champagne, never a category colour, because neon names a category.
- The visor is darkened at export (`glass` in `d_export.py`), so a render straight from Blender looks lighter than the art.
- `d_check.py` takes `PLATES=<folder>` and `MOOD=house|pop|dim|...` to test him on other room plates.

**Next**
1. The owner's word on `idle` and `win`.
2. Finals: `layer_dealer.py 2 40 outdir <poses>`, `d_export.py`, then `d_verify.py` must pass for all nine.
