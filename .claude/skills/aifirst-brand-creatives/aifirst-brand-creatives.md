---
name: aifirst-brand-creatives
description: Design and export on-brand social creatives and infographics for AI First Academy — Instagram/LinkedIn posts, carousels, stories, quote cards, stat cards, OG link images, cohort announcements. Use whenever someone asks for a social post, carousel, poster, share graphic, infographic, or any branded image. Produces PNGs from the academy's own design system rather than generic templates.
---

# AI First Academy — social creatives

Build the graphic as HTML against the academy's design system, then screenshot it
with headless Chrome. Same tokens, same faces, same mark as the website and the
certificates — so a feed post reads as the same brand as the landing page.

Do not generate images with an image model, and do not hand-roll CSS from
scratch. `assets/creative.css` already holds every value you are allowed to use.

## Workflow

**1. Set up a working directory.** Copy the system next to where the HTML will
live, so the stylesheet resolves relatively:

```bash
mkdir -p ~/creatives/<campaign> && cp .claude/skills/aifirst-brand-creatives/assets/creative.css ~/creatives/<campaign>/
```

Put finished PNGs somewhere the user asked for. Working HTML belongs in the
scratchpad unless they want the source.

**2. Pick the format.** One `.stage--*` class per file:

| Class | Pixels | Use |
|---|---|---|
| `stage--portrait` | 1080 × 1350 | **Default.** Instagram/LinkedIn feed — most real estate per post |
| `stage--square` | 1080 × 1080 | Square feed post, carousel slides |
| `stage--story` | 1080 × 1920 | Stories, Reels covers |
| `stage--wide` | 1200 × 630 | OG image, link preview on LinkedIn/X/Facebook |
| `stage--li` | 1200 × 1500 | LinkedIn native portrait |

**3. Write the HTML.** Start from `assets/template.html`. Read
`references/recipes.md` for the eight layouts that cover almost every ask —
statement, stat, carousel slide, quote, steps, compare, cohort announcement,
link card — each with working markup.

**4. Render.**

```bash
.claude/skills/aifirst-brand-creatives/scripts/render.sh post.html post.png 1080x1350
```

The size argument must match the `.stage--*` class. Output is 2x by default
(1080×1350 → 2160×2700), which is what every platform wants.

**5. Look at the PNG before showing it.** Read the file back as an image and
check it against the "Before you ship" list below. Nearly every defect — a
clipped headline, a line of eight words set at 7.4em, a lime node invisible on
paper — is obvious in the render and invisible in the markup.

## The rules that make it on-brand

**Everything inside `.canvas` is sized in `em`.** 1em = 1% of the canvas width.
Never write `px` inside a canvas; the layout has to survive being re-rendered at
another size. Padding, gaps, radii, type — all em.

**One ground per creative.** Paper (default) for most things. Ink
(`canvas--ink`) for the one post in a set that has to stop the scroll — it is
landing in a light feed. Electric (`canvas--electric`) only for a single number
or a single line, never for paragraphs.

**Electric carries, lime punctuates — roughly 2:1.** That proportion is the
accent rule (`canvas__accent`) and it is the whole colour strategy. Amber is a
third series colour in charts and nothing else.

**Lime and electric swap by ground.** On paper the accent is electric; on ink
electric all but disappears and lime takes over. `creative.css` already does
this for the mark, kickers, arrows and mono text — do not override it.

**Space Grotesk heads, Inter copy, Instrument Serif accents.** The serif is one
clause per creative — a subordinate phrase inside a headline, or a pull quote.
Never a whole headline, never a paragraph, never a label.

**No gradients, no drop shadows, no glows, no emoji.** The only gradient in the
system is the two-tone accent rule and the highlight bands. Surfaces are flat;
depth comes from the 1px `--rule` hairline and the tone step between
`--paper` / `--paper-2` / `--paper-3`.

**Sign it once.** Lockup at the top *or* the foot line at the bottom, not both
in a way that repeats the name. Carousels: full lockup on slide 1 and the last
slide, slide number on the rest.

**Three items, not five.** Arrow lists, cells, stats — the brand stops at three.
If you have six points, that is two slides.

## Before you ship

Check the rendered PNG for each of these:

- Headline fits without a widow or an orphaned last word. If it wraps badly,
  step down a size (`head--xl` → `head--lg`) rather than tightening tracking.
- Nothing within ~4% of any edge except `canvas__accent` and `canvas__grid`.
  On stories, nothing in the top 11% or bottom 13% — platform UI sits there.
- Body copy is legible at thumbnail size. Open the PNG and imagine it 200px
  wide: if the `.copy` can't be read, it is doing nothing but texture — cut it.
- Fonts actually loaded. Space Grotesk has a distinctive single-storey `a` in
  the headline weight; if the headline looks like Helvetica, the Google Fonts
  request didn't land and the render is wrong. Re-run.
- The accent node in the mark is lime on ink, electric on paper.
- Copy obeys `references/voice.md` — no "Learn More", no "Unlock", no "game
  changer", no exclamation marks.

## Sources of truth

- `assets/creative.css` — the system. Tokens at the top are copied verbatim from
  `src/styles/brand.css`; if the site's brand file changes, update them here.
- `assets/mark.svg` — the mark, as inline SVG with `currentColor`. Paste it
  inline, never as `<img>`, or `currentColor` and `.logo__node` stop working.
- `src/data/brand.ts` — the philosophy line, "Learn it. Try it. Build with it."
- `src/data/links.ts` — every off-site URL. Do not retype a URL from memory.
- `src/styles/certificate.css` — the artboard this system is modelled on, if you
  need to see the pattern applied at length.

## References

- `references/recipes.md` — the eight layouts, with markup, and the full
  component index.
- `references/voice.md` — copy rules, the words the brand uses and the ones it
  refuses, plus caption patterns per platform.
