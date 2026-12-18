# Case Study Template (modelled on BUCK)

Based on BUCK's 2D work pages (buck.co/work/tag/2d), including Oscar AI Agent, WhatsApp Stickers, LinkedIn Celebrations and Coinbase: System Update.

---

## Part 1: How BUCK structures a case study

### The page skeleton (same on every project)

| # | Block | What it does | Layout (desktop) |
|---|-------|--------------|------------------|
| 0 | **Index card** (on the grid page) | Project name plus a one-line hook. Every grid card has a looping thumbnail. | Thumbnail, title, 1 line |
| 1 | **Title + intro** | The client's problem and BUCK's role, then a second paragraph introducing the result | Title in the left column, 2 short paragraphs in the right column. No hero copy over the image. |
| 2 | **Hero media** | The finished piece: the film, the system or the character | Full-bleed video or image |
| 3–N | **Chapters** (2–5) | Each chapter is a short heading with one paragraph, followed by a run of media | Heading on the left, paragraph on the right, then media |
| — | **Media runs** between chapters | They show the work instead of describing it | Mix of full-width, 2-up, 4-up grids and swipeable carousels ("1 / 8") |
| N+1 | **Credits** | Every person, grouped by role | Two columns of role → names |
| N+2 | **Next project** | Keeps the visitor browsing | Full-width thumbnail and "Next Project →" |

### The storytelling patterns

1. **Intro = client context + "we" + deliverable.** BUCK's openings follow one shape: *Client believes/needed X → they came to BUCK to do Y → meet the result.* Oscar, for example, believes healthcare should be simpler and asked BUCK to develop a name, appearance and personality, which became Oswell.
2. **The chapters follow the process: Why → How → What.**
   - Oscar: character studies (exploration) → expression traits (refinement) → final deliverables (delivery)
   - Coinbase: *The Creative* (idea) → *The Code* (craft/technique)
   - LinkedIn: goal → strategy foundation → system rules → launch
   - WhatsApp: principles → pack type A → pack type B, each with its own sub-items
3. **Chapter headings are short and playful.** Puns ("O-K Go", "O-MG", "O Yeah!"), plain labels ("The Creative", "The Code"), or arrow-prefixed lists ("-> Emotion", "-> Dimensionality").
4. **Copy is short.** Each chapter is usually one paragraph of 3–5 sentences, and the media carries most of the story. The whole page is roughly 250–600 words, not counting credits.
5. **The voice is warm and a bit cheeky,** with an occasional aside ("Gen Z-ers (yes, them again)", "Green is good."), but it stays clear about decisions.
6. **Craft details give the page credibility.** Pages name their tools (Houdini, C4D, Cavalry, AE, Rive) and their techniques (cel animation, hand-painted brushstrokes), and they explain deliverables such as hi-res and in-app versions.
7. **Systems projects show their rules.** Principles, attributes and an "expression spectrum" are each presented as a named list with an example.
8. **The page closes on impact or what comes next.** A metric ("over 4 million viewers"), a client quote ("a big glow-up"), or a forward look ("expanding its emotional range").
9. **The page has no "Challenge / Solution / Results" boxes.** The structure is there, but it reads as one story.

---

## Part 2: The template (fill this in per project)

Copy everything below this line into `docs/portfolio/<project-slug>.md`.

```md
# [Project Name]

## 0 · Index card
- Hook (≤ 12 words):
- Thumbnail (looping, 3–6s, no text):
- Tags (pick): 2D · 3D · Branding · Character · Event · Experience · Live Action · Social Good · Systems · Titles · Web/UI

## Meta (sidebar / small print)
- Client:
- Year:
- My role(s):
- Collaborators / agency (if any):
- Link (live site / film) ↗:

## 1 · Intro (2 short paragraphs, ~80–120 words total)
P1, context: [Client] believes / needed … They came to me/us to …
P2, the result: Meet / Introducing … It was built to …

## 2 · Hero media
- Type: film / loop / still / interactive
- File:
- Caption (optional):

## 3 · Chapter 1: Exploration (the "why" and early direction)
- Heading (short, can be playful):
- Paragraph (3–5 sentences): the insight or research, what directions you explored
- Media run: [layout: full / 2-up / 4-up / carousel] + files
  - sketches, moodboards, style frames, rejected routes

## 4 · Chapter 2: Development (the "how")
- Heading:
- Paragraph: the key decisions, the rules or principles, and the technique or tools
- (Optional) Named list of principles:
  - -> [Principle]: one line + example
  - -> [Principle]: one line + example
- Media run: [layout] + files
  - system breakdowns, process GIFs, before/after, tool screenshots

## 5 · Chapter 3: Delivery (the "what")
- Heading:
- Paragraph: what shipped, in which formats and where it lives
- Media run: [layout] + files
  - final frames, in-context mockups (app, OOH, social), full set grid

## (Optional) Chapter 4: extra set / sub-series
- Heading:
- Paragraph:
- Media run:

## 6 · Closing line (1–2 sentences)
Pick one: a metric · a client quote · what's next

## 7 · Credits
- Role: Name(s)
- Role: Name(s)

## 8 · Next project
- → [Next project name]
```

---

## Part 3: Checklist before publishing

- [ ] The hook is one line and makes someone want to click
- [ ] The intro says who the client is, what they needed and what I made, in that order
- [ ] There are 2–5 chapters, each ≤ 5 sentences
- [ ] The media outweighs the copy, with at least one full-bleed piece and at least one grid
- [ ] At least one process/behind-the-scenes asset is included
- [ ] Tools and techniques are named somewhere
- [ ] The page ends on impact, a quote or what's next
- [ ] Credits list everyone, with my role clear
- [ ] A next project is linked

## What to send me per project

1. Project name, client, year, your role, and any collaborators
2. A rough brain-dump of the story: the problem, what you tried, what you decided, what shipped and any result. Messy is fine, and I'll shape it into the voice above.
3. Media files (or links), loosely sorted into **exploration / development / final**
4. Credits list
5. Any numbers, client quotes or a live link
