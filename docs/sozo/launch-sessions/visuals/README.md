# Launch visuals: "Not an Afterthought" sessions

Each visual is an HTML file in `src/`, rendered to `png/` with headless Chrome. To change wording, edit the HTML and render it again (command below).
The style matches sozo.vision: Poppins, paper with the fine grid, ink type, the swirl plate as a round window, and plum and neon only as small accents (dots, pills, placeholders).

| Asset | Source | Output | Size |
| --- | --- | --- | --- |
| Print card, front | `src/card-front.html` | `png/card-front.png`, `card-front@2x.png`, **`card-front.pdf`** | 3.5 × 2 in (1050×600 / 2100×1200) |
| Print card, back (QR → sozo.vision/sessions) | `src/card-back.html` | `png/card-back.png`, `card-back@2x.png`, **`card-back.pdf`** | 3.5 × 2 in |
| IG announcement | `src/ig-announce.html` | `png/ig-announce.png` | 1080×1350 |
| IG carousel, 5 slides | `src/ig-carousel.html?s=1…5` | `png/ig-carousel-1…5.png` | 1080×1350 |
| Before/after story template | `src/ig-story-template.html` | `png/ig-story-template.png` | 1080×1920 |
| Event cover: Luma | `src/event-cover.html?f=luma` | `png/event-cover-luma.png` | 1080×1080 |
| Event cover: Eventbrite | `src/event-cover.html?f=eventbrite` | `png/event-cover-eventbrite.png` | 2160×1080 |
| Event cover: Facebook | `src/event-cover.html?f=facebook` | `png/event-cover-facebook.png` | 1920×1005 |

Shared: `src/base.css` (tokens and components) and `src/assets/` (logos and swirl copied from the site, plus `qr-sessions.svg`).

## Before you use them
- **Plum dashed boxes and [brackets] are placeholders.** Fill them in before posting:
  - the card's **second-language line**, which a native speaker must check
  - the event **date and venue** on the covers
  - the shop name, quote and photos on each story
- **QR code** points to `https://sozo.vision/sessions`. Scan it to test once that page is live.
- **Print:** the PDFs are trim size with no bleed. Most online printers (e.g. Vistaprint, Moo) accept the 2x PNGs and add their own bleed. If your printer asks for bleed, ask me for a 3.75 × 2.25 in version.
- Eventbrite crops the edges on small screens, so the key text sits on the left.

## Re-render
```bash
cd docs/sozo/launch-sessions/visuals/src && CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" && "$CH" --headless=new --hide-scrollbars --force-device-scale-factor=1 --virtual-time-budget=6000 --window-size=1080,1350 --screenshot="$PWD/../png/ig-announce.png" "file://$PWD/ig-announce.html"
```
Change the file, the `?s=` / `?f=` parameter and the window size for each asset (sizes are in the table).
