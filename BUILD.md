# Building The Time Table at Half Past Always
Read `studio/DESIGN.md` first: the world, colours, type, and how the scene is layered. The mood board that won is at `/home/user/cosmic-casino/teams/a/board/index.html` (picture: `board.png` beside it); its phone screen is the bar to beat, not a layout to copy. Its CSS and script are in `studio/ref/`.

The owner loves how the game **works** and asked for the whole game to be retooled in this style. Keep every rule, control and safeguard; change everything you see, hear and feel.

Plain HTML, CSS and JS. No build step, no framework, no new outside scripts. `index.html` loads, in order: `house.js` (shared words, colours, suits), `cards.js` (data, do not edit), `riff.js`, `sound.js`, `stage.js`, `moments.js`, `game.js` (state, rules, screens, drag, clips, phones).

## Who owns what
| Agent | Files |
|---|---|
| **Stage**: the room, table, Sterling, camera | `js/stage.js`, `css/stage.css` |
| **Interface**: every screen, card, button, word | `index.html`, `css/ui.css`, `js/game.js`, `js/house.js` |
| **Moments**: sound, music, the reveal, flying things | `js/sound.js`, `js/moments.js`, `js/riff.js`, `css/moments.css` |
Edit only your own files. Need a change elsewhere? Message that agent (names: `stage`, `interface`, `moments`) with the exact change. **Do not commit, push or publish**; the lead commits. Never touch `/home/user/the-time-table`.
Three render machines are replacing the pictures in `art/` with better ones **under the same names**, so code to names, sizes and json, and cope politely with a file that is not there yet (no broken image, no page error). What they will deliver is in `studio/tickets/*.md`. The lead copies files in as they land.

## The screen
`#stage` is a fixed, full-window layer behind everything: the room is always there, in every phase. The interface sits on top. `#scene` is a transparent box in the game layout that marks the part of the window the interface leaves free; the stage frames Sterling and the table inside that box and lets the room run on behind everything else.

## How the parts talk (plain globals)
**Stage**
- `update(view)` on every render. `view`: `{phase, hush, cat, teams, turn, spin, target, res, year, pad}`; phase is `lobby pick deal steal reveal over`; `cat` is `f p e`; in the lobby only `phase, teams, pad`. Idempotent, called often, must be cheap. It picks default mood, pose, visor and camera from the state. While `hush` is true the answer is not out: mood, pose and visor belong to Moments.
- `mood(name)`: house dim film product pop win. `pose(name)`: idle pick offer clip think reveal win burn. `visor(opts)`: `{mode:'meter'|'text'|'eyes'|'off', text, colour}`.
- `spinTo(year, ms)` returns a Promise: the year ring spins through the decades and stops with that year at the front of the table.
- `camera(name)`: wide, table, close. `beat(step, level)`: a light neon pulse, called on each sixteenth note by Sound.
- `visorRect()` window rectangle of the visor (clips grow out of it). `clip(on)`. `seat(i)` gives `{x,y,s}` where team i sits on the table, in window pixels. `hand()` gives `{x,y}` of the card in Sterling's hand.
**Sound**: `play(name)`: tap lift slide deal lock chip start visor roll land right wrong steal win. `scene(name)`: lobby pick think tension hush win (changes the music). `duck(on)` while a clip plays: music fully out. `mute(on)`, `muted`. `on('step', fn)`: fn(step 0-15, level 0-4, time).
**Moments**: `enter(phase, ctx)`, `reveal(ctx)` returns a Promise that resolves when the year has landed and the interface may show the result, `outcome(ctx)`. `ctx`: `{S, pad, card, line, el}`; `el` is the mystery card's element. `REVEAL_LIMIT` ms is a safety net: the game shows the answer then no matter what.
**Riff**: `path(levels, sw, lh, r0, off, x0, y0)` and `mount(el, opts)`: draws a run of neon grooves into an element and lets light walk along it in time with the music.

## The signature moment
Lock it in. Chips down. "Reveal the year." The room drops to one lamp. Music stops on a held breath. The table is the clock: the ring of years spins through the decades and slows. Digits roll in Sterling's visor. The ring stops with the year at the front, the band comes back in, the card flips. About 3 seconds; a tap skips it. Phones used as controllers stay quiet for the same length so they never spoil it.

## Must hold
- **Sizes**: 390x844 and 360x640 phone, 844x390 phone on its side, 768x1024 tablet, 1280x800 laptop, 1920x1080 TV from the sofa. Six teams. Ten cards plus a mystery card on one timeline. Long card names ("The Good, the Bad and the Ugly", "“Golden” from KPop Demon Hunters") and 18-letter team names.
- **Never spoil**: no year, name or changed score on screen, in the page title, or in an accessible label before the reveal lands.
- **Reads instantly**: body text 4.5:1 or better, measured on what is really behind it. Touch targets 44px. Visible focus. Keyboard play works. `prefers-reduced-motion`: no spinning, flying or pulsing; the reveal becomes a short fade.
- **Light on phones**: animate transform and opacity; at most two full-size room plates in memory at once; load the first screen's pictures first and the rest when idle; pause what is not visible. First screen under about 1 MB of pictures. Nothing may stutter a mid-range phone.
- **Two homes**: on the website (`HOSTED`) clips play in the page and phones can join. Inside Claude (`INCLAUDE`) clips open in a new tab, phones are hidden, and outside pictures or scripts are blocked. Both must work.
- Saved games (`localStorage.timeTable`) from today's version must still load.
- Element ids and the `.hot`, `.play`, `.pc.cur`, `.slot`, `.warn`, `.note` classes that `tests/regress.js` uses keep working.

## Check your work
`node tests/regress.js` (15 seconds) must pass whenever you stop. `tests/lib.js` serves the folder at both addresses and `force(page, S=>{...})` jumps to any state; use it for screenshots, saved to `tests/out/`. Look at your screenshots at phone and TV size and be a hard judge: would this look at home in a finished, award-winning game? If a part looks like a web page, it is not done. Playwright and Chromium are preinstalled; do not install them. Machine has 4 cores shared by three agents: close browsers, no long loops.
Finish with a report under 200 words: what is done, what is weakest, what you did not check.
