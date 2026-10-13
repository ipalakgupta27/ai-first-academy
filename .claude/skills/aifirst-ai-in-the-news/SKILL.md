---
name: aifirst-ai-in-the-news
description: Create the "AI in the news" LinkedIn creative (1080x1350, 4:5 PNG) for AI First Academy, the news-reaction post where a company's AI move (investment, launch, layoffs, policy, study) becomes the hook for AI SuperPractitioner. Company logo plus headline figure, a pull-quote bubble, "AI will be everywhere" tiles, a "more than prompting" staircase and the cohort CTA. Use whenever someone shares a LinkedIn post or caption reacting to an AI news story, a news link, or asks for an "AI in the news" creative.
---

# AI First Academy: "AI in the news" (LinkedIn)

A fixed layout, filled from a JSON brief and rendered to a 4:5 PNG. It uses the
tokens, fonts, mark and `render.sh` from `aifirst-brand-creatives`. Read that
skill's rules before going off-template. Do not generate the image with an image
model.

The reference build is `examples/verizon-70m.json` (Verizon's $70M AI-readiness
investment). Its output is the look to match.

## Layout (top to bottom)

1. AI First Academy lockup on the left, "AI in the news" tag on the right.
2. Headline: **[company logo] + kicker** ("is investing"), a huge **figure** on a
   lime band ("$70 MILLION"), then a plain line plus one electric serif clause
   ("to make Americans *AI-ready.*").
3. A tilted speech bubble with 2–3 short serif lines from the post. One of them
   is highlighted.
4. "Where it's heading": 3–5 pastel tiles with icons ("AI will be *everywhere*").
5. "The part most people miss": a heading, two short paragraphs on the left, and
   a 3–5 step staircase on the right. The first step is dashed with a
   "most people stop here" note, and the last step is electric.
6. A dark CTA card: "That's what we build in *AI SuperPractitioner.*", one line
   of body copy, the cohort date in lime, and a lime 'Comment "AI" for details'
   button.
7. Foot line: the source on the left, the byline on the right.

## Workflow

1. **Read the post and the source.** The user gives the LinkedIn caption and
   usually a source link. Open the source (WebFetch or the built-in browser) and
   check every fact that will go on the image: company, amount, what it is for,
   and who it is for. The figure comes from the source, never from memory. If the
   source can't be read, say so and ask before using the caption's number. If the
   caption and the source disagree, flag it to the user.

2. **Get the logo.**

   ```bash
   .claude/skills/aifirst-ai-in-the-news/scripts/fetch_logo.py search "<Company>"
   .claude/skills/aifirst-ai-in-the-news/scripts/fetch_logo.py get "File:<name>.svg" <scratchpad>/logo.svg
   ```

   Pick the **current full wordmark**: the newest year in the file name, not a
   "(symbol)", sub-brand or historical version. If Commons has nothing usable,
   ask the user for a logo file, or drop `company.logo` so the name is set in
   bold type. Check the render to confirm the logo is the right one. Never
   redraw a logo by hand.

3. **Write the brief.** Copy `examples/verizon-70m.json` to the scratchpad and
   edit it. `company.logo` is resolved relative to the brief file. Pull the copy
   from the caption, trimmed. Don't add claims the post doesn't make.

   | Field | What goes in it |
   |---|---|
   | `kicker` | Verb phrase after the logo: "is investing", "just launched", "is cutting". Up to about 3 words. |
   | `figure` / `figure_unit` | The one number: "$70" / "MILLION", "40%" / "OF ROLES", "10,000" / "JOBS". It can also be a short name ("GPT-5" with an empty unit). Keep it to about 5 characters, or lower `figure_size` (default 116). |
   | `after_plain` / `after_serif` | Finishes the sentence. The serif clause is the brand's one editorial phrase, so keep it to 1–3 words ("AI-ready."). |
   | `quote` | 2–3 lines from the caption that frame the stakes. `quote_highlight` is the index of the line to underline. |
   | `tiles` | 3–5 `{icon, label}`, using the post's own list when it has one. Icons: jobs, education, government, home, business, health, finance, security, media, chat, code, factory, retail, people, globe. |
   | `ladder_*`, `steps` | The teaching point. The default is "more than prompting" with Prompting → Context → Building → Workflows → Agents. Reword it to fit the story (for example adoption stages, or what a role keeps versus hands off), but keep it a progression with the reader starting at step 1. Each step is a title of 1–2 words plus a description of up to about 26 characters. |
   | `cta_date` | The next cohort date, from the caption ("Next cohort starts October 31"). If the caption doesn't give one, ask. Never guess a date. |
   | `comment_word` | The comment keyword the caption asks for (default "AI"). |
   | `source` | "<what happened>, via <publication>", in plain words. No URL, because it's an image. |

   The CTA title, body and byline have defaults that match the series. Override
   them only when the post does. Copy follows
   `aifirst-brand-creatives/references/voice.md`: no hype words, no exclamation
   marks, no emoji, no fear framing ("don't get left behind").

4. **Build.**

   ```bash
   .claude/skills/aifirst-ai-in-the-news/scripts/build.py <scratchpad>/brief.json
   ```

   Output goes to `creatives/<slug>/` in the repo: `creative.html`, `logo.svg`
   and `<slug>.png` at 2160x2700. Pass a second argument to write to another
   folder. The script fails on unfilled placeholders, a missing logo, a logo SVG
   that contains script, or a count outside 3–5.

5. **Look at the PNG** (Read it as an image) before showing it. Check that:
   - the staircase ends above the CTA card, with no overlap and no big empty gap
     (long tile labels or a three-line quote push it down; shorten the copy);
   - no step's text is clipped (shorten the `desc`);
   - the logo sits on the headline baseline and reads at a size similar to the
     kicker (adjust `company.logo_height`, default 50);
   - the figure fits on one line beside its unit;
   - the fonts loaded (the headline is Space Grotesk, not Helvetica).

   Shorten copy rather than shrinking type, then re-run.

6. **Report** the PNG path, the aspect ratio (4:5, 1080x1350 at 2x), and any fact
   you couldn't confirm from the source.

## Notes

- The layout lives in `assets/template.html` (`{{placeholders}}`). Change the
  design there, not in generated HTML. It is sized in px for the one fixed
  canvas, unlike the em-based recipes in `aifirst-brand-creatives`.
- This series runs five tiles and five steps, which is above the brand's usual
  "stop at three". That is deliberate, because the format mirrors the post's own
  list. Use fewer when the post has fewer.
- The speech bubble's hard offset edge is a drawn outline, not a soft drop
  shadow. Keep it flat.
- On logos: showing a company's logo to comment on its public news is normal
  editorial use. The creative must not imply partnership or endorsement, which
  the "AI in the news" tag and the source line handle. Don't put a company logo
  near the CTA.
- The LinkedIn caption is the user's. Don't rewrite it unless asked.
