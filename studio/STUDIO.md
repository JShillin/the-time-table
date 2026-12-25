# Studio: how the render machines work
Read `DESIGN.md` first, then your ticket in `tickets/`. Three machines render at once; each has its own ticket, branch and files.

**Set up (about 2 minutes)**
```
uv venv -q --python 3.11 /opt/blender-venv && uv pip install -q --python /opt/blender-venv/bin/python bpy==4.5.14 pillow
```
(`pip install uv` first if it is missing.) Run scripts as `/opt/blender-venv/bin/python studio/src/<script>.py`. PNGs go in `studio/renders/` (not committed); finished WebP goes in `art/`.

**What is there.** `lib.py` materials, geometry, lights, render. `dealer.py` Sterling. `room.py` the room, table, chips, cards. `master.py` the locked camera, plate-space projection, `hide_from_camera`, `holdout`, `shoot` (crop, scale, alpha). `layer_room.py`, `layer_dealer.py`, `layer_inlay.py` are working drafts of three layers: start from them. `shot_cards.py`, `shot_kit.py` are from the mood board. `assets.py` has `bloom()` and `grain()`.

**Never change** `CAM`, `MW`, `MH`, `TOP`, or the dealer root's place: every machine's layers must line up.

**Method**
- Draft small and look at every draft (read the PNG). Fix the thing that is most wrong. Then one final per image, plus one redo for a visible defect. Do not polish forever.
- Finals: 40 to 64 samples, `adaptive_threshold` about .03, OIDN on. One Blender process at a time; it uses all cores. Load the scene once and render several images from it. Run long renders in the background and do other work meanwhile.
- Judge each image composited in place (room, galaxy, ring, dealer) at game size: a 390px-wide phone crop and a 1920x1080 TV frame. An image that is lovely alone and muddy at size has failed.
- Bloom: alpha layers must stay clean at the edge. Apply only tight bloom inside the alpha, no halo baked past it. No grain on alpha layers.
- Export WebP, quality 80 to 86, `alpha_quality` 90, method 6. Keep to the size budget in your ticket: people load this on phones.
- All imagery is original. No found photos, logos, or real products.

**Hand in.** Commit early and often to your own branch and push: `git push origin HEAD:<your branch>`. Touch only the files your ticket names. No pull request, never push to `main` or `half-past-always`. The repository is public: no personal details, no model names in commits. End commit messages with the `Co-Authored-By` line your session gives you.
Hand in the first usable set of WebPs as soon as you have it, even at draft quality, so the game team can build with real files, then replace them with finals under the same names.
Say when you push something useful: send a short message to the lead session named in your first message, with `send_message` (what is in, what is next, anything odd). Finish with a message under 200 words: files, what is strongest, what is weakest, what you did not check. If messaging is refused, put the same in `studio/reports/<ticket>.md` on your branch and carry on. Do not wait for replies; make sensible calls and note them.
