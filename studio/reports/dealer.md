# Sterling: where this stands (paused, work in progress)

**On the branch.** Draft poses at 1000x960 for all eight, `sterling-face.webp` at 640, and `art/sterling.json` with crop, visor, halo, ticks and card positions. `idle`, `win` and `think` are a newer draft than the other five. No full-size finals exist: that batch was stopped because the look is changing.
The source is ahead of the images: `win` and `reveal` arms already moved in, `pick` palms turned up, cuffs and chin cleaned, visor glass darkened and contact shadows added at export. The images do not show these yet.

**How it works.** `d_sdf.py` sculpting kit, `d_head.py` head and `FACES` (mouth, brows, teeth per expression), `d_hand.py` hands, `d_body.py` jacket and cloth sleeves, `d_poses.py` poses, `d_light.py` materials, painted studio dome, rims. Needs `scikit-image scipy` in the Blender venv.
1. Fast look, no room: `d_draft.py outdir .7 6 <poses>`; head only: `d_look.py out.png smirk 1.6 10`
2. In the room: `layer_dealer.py 1 12 outdir <poses>` (about 25 s a pose), finals `2 40` (about 3 min a pose). Give `face` as a pose for the bust.
3. `d_export.py outdir <poses>` writes `art/`, `d_check.py out.png <poses>` shows them in place, `d_verify.py` tests the set. It fails today because the images are drafts.

When a sculpt function changes, bump its cache name (`'head10'`, `'hand6'`, `'sleeve5'`) or the old mesh is reused.

**Next, from the lead's review, in this order**
1. Stop him reading as the Joker.
   - Mouth: no tooth rows. Closed lopsided smirk with a dimple for idle, pick, offer, clip, think, reveal. `win` an open laugh, dark shape, at most one smooth upper band. `burn` a rueful half-smile. All in `FACES`; replace the tooth boxes with one band.
   - Face: fuller cheeks and jaw, streamlined, no pits or dark gaps round the mouth and jaw. In `sculpt_head`.
   - Suit: midnight aubergine around `#5A1440` or darker, velvet sheen at the edges. `velvetjacket` in `d_light.py`.
   - Bow tie and pocket square: champagne satin, not absinthe. `absatin` in `d_light.py`.
2. Sit him in the room: warmer chrome (brass, lamplight, a little persimmon in the dome), exposure down a touch, crisp warm rims on shoulders and sleeves.
3. Nothing but faint shadow at the crop edge: pull `burn` hands in, check `win`.
4. `think`: hand lower or to the side, so the doubtful mouth shows. The current source has it higher, which is wrong for this.
5. Judge against the new room plates on `half-past-always` (`room-house`, `room-pop`, `room-dim`) at phone size; the magenta banquette sits right behind his shoulders. Do not commit those plates here.
6. Push a draft of `idle` and `win` with the new face, tell the lead, then the other poses, then finals.
