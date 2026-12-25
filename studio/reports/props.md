# Props: paused

All 36 images are final renders and pushed, with `art/props.json`. Nothing is rendering. The lead's review of the first draft set was read after these finals were made, so it is only partly met.

Measured on the current finals:

| Review point | Now | State |
|---|---|---|
| Year card, want #F6E8D3 | #F7E8D4 | done |
| `frame-product`, want #C6F21B | #BFDC1E, core #E6EF9E | green now, a little dull |
| `frame-pop`, want #B57BFF | #B972E1, core #E7CBEE | violet now, blue is low |
| Chip enamel (rose, ice, butter, jade, pearl, denim) | #DC97A2 #93BCC9 #DCB669 #5BBA95 #C5BAB0 #7F9CD3 | lighter than the drafts, still short of target |
| Chrome key has a dark horizon band | yes; ink 12.4:1 | done |
| Main key: ribs, brighter core | ribs yes; no sharp top highlight | partly |
| `key-chrome-down` and `key-dark-down` darker than up | #D9D5D4 against #D4D2D1; #302426 both | not done |
| Frame tubes: hot core, darker glass edge | yes; light on the channel walls not checked | partly |
| Chip suits brighter and about 15% larger | brighter; size not changed for this | partly |
| Riff groove edges on the wide cards | not looked at again | open |

## Next steps, in order
1. Chips: lift the enamel to the target colours, enlarge the suits about 15%, smooth the moon's lower edge (`p_chips.py`).
2. Keys: darken the chrome and dark down faces, add a sharp top highlight to main (`p_frames.py`).
3. Frames: more blue in pop, more green in product, check the light on the channel walls.
4. Wide cards: check the riff edges, re-render only if quick.
5. House emblem: remove the pale lamp reflection on the right-hand card.

`p_frames.py <names> post` exports the last renders again without rendering, but needs the PNGs in `studio/renders/`, which are not in git.
