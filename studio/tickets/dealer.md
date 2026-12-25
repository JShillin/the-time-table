# Ticket: Sterling (branch `render/dealer`)
You own `dealer.py`, `layer_dealer.py`, new `d_*.py` files, `art/sterling*`.
Sterling is the face of the game: suave, amused, knows the year, will not say. On the board he was handsome but the least expressive of three dealers, with plain tube sleeves and a smirk that vanished at small size. Fix that first.

1. **Better Sterling.** Cloth with weight: shoulder seams, elbow folds, a sleeve that breaks at the cuff, brass cufflinks. A bolder smirk and pencil moustache that read when his head is 90px tall. Mouth, brow bar and head tilt carry the acting, because his eyes are a visor. Keep the chrome pompadour, plum tuxedo, absinthe bow tie, halo with twelve ticks and no hands. Lift the light on his face and separate him from the room with rims.
2. **Eight poses** through the master camera, on alpha, crop `(940,220,1940,1180)` in plate pixels at 2x (2000x1920). Every pose uses the same crop and the same body position at the table so they can swap:
   `idle` (at ease, one hand on the rail) · `pick` (both hands open, offering) · `offer` (holds a card toward us; face of the card blank dark lacquer, the game draws on it) · `clip` (leans in, chin down, a finger on the side of his visor, tuning it) · `think` (hand at chin, head tilted, doubting you) · `reveal` (arm raised, about to turn the year over) · `win` (arms wide, head back, delighted) · `burn` (palms-up shrug, sympathetic, a little smug).
   Silhouettes must differ at phone size. Hands need care: check for broken fingers and hands through the table.
3. **Visor is dark glass** in every pose: black emission, clean reflections, no LED image. The game lays its own light over it with `mix-blend-mode: screen`.
4. **Contact shadow**: hands resting on the table should have a soft shadow in the alpha layer.
5. `art/sterling.json`: per pose, `crop`, `visor.outline` (polygon) and `visor.quad` (TL, TR, BR, BL of the flat middle), `halo` (centre and two radii with angle, or a polygon), and for `offer` and `reveal` the card's four corners as `card`. All in plate pixels. `layer_dealer.py` shows how.
6. `sterling-face.webp`: 640x640 bust on alpha for phones and the lobby, visor dark, with its own entry in the json (pixel space of that image).
Budget: 230 KB or less a pose.
Order of hand-in: improved `idle` with json, then `offer`, `clip`, `reveal`, `win`, `burn`, `pick`, `think`, face.
