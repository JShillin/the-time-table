# The Time Table

A party game about when things came out. The dealer plays a clip; you place the card on your timeline.

The whole game is `index.html`, with no build step. GitHub Pages serves it from the root of `main`.

- Cards are listed in `RAW`, with their Internet Archive clips in `ARC` and `FILE`, near the top of the script. Cards without an Archive clip play from YouTube.
- Phones join by QR or room code through the public PeerJS service. The game runs in the big screen's browser.
