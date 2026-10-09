---
name: aifirst-session-announcement
description: Create the LinkedIn announcement creative (1200x1500 PNG) for an upcoming AI First Academy live session, webinar, or free workshop — the "Claude for Dummies" style post with headline, hook, three-part flow diagram, three bullets, date/time/duration row, host line and a "Save your seat" banner. Use whenever someone asks for a session, webinar, workshop, or event promo post for LinkedIn from a brief or caption.
---

# AI First Academy — session announcement (LinkedIn)

A fixed layout, filled from a JSON brief and rendered to PNG. It sits on top of
the `aifirst-brand-creatives` design system (tokens, fonts, mark, `render.sh`),
so read that skill's rules if you need to go off-template. Do not generate the
image with an image model.

## Layout (top to bottom)

1. Lockup left, Claude starburst + "Hands-on with **Claude**" tag right
2. Pill: `<series> · <price>` (e.g. "Claude for Dummies · Free")
3. Headline: plain line + one electric-blue serif line (`headline_plain` / `headline_serif`)
4. Hook (bold) + one-line subline
5. Flow diagram: **Your material → Your second brain → Ask it anything**, with the middle card holding big text (default) or an icon, plus a small label. Relabel all three columns for the topic.
6. Three arrow bullets
7. Date / time / duration row with calendar, clock and video icons
8. Host line
9. Dark banner: CTA title + link note on the left, "can't make it live" note on the right

## Workflow

1. **Pull the session from Maven first.** Every session has a lesson page on
   Keyuri Anand's Maven profile, which is the source of truth for the copy:

   ```bash
   .claude/skills/aifirst-session-announcement/scripts/fetch_maven.py skills top 1
   ```

   Arguments are keywords matched against the lesson links on maven.com/keyuri-anand
   (or pass the full lesson URL). It prints the exact title, `day`/`date` (Pacific),
   the **"What you'll learn"** points (title + detail) and the "Why this topic
   matters" paragraph. If it finds no lesson (not published yet, or the page
   changed), say so and ask the user for the details instead of guessing.

   Map it into the brief:
   - `arrows` = the three "What you'll learn" titles, shortened to fit (about 52
     characters) and set in sentence case, with fixed words kept as they are
     (AI, Claude). Do not paraphrase their meaning.
   - `headline_*` = the lesson title after "Claude for Dummies:", split into two lines.
   - `hook` / `subline` = lines taken or trimmed from "Why this topic matters".
   - `material_*`, `core_label`, `ask_label`, `proof` = the nouns from the learn
     details (e.g. "context, repeatable workflows, and agents"), plus what the "why"
     text says you leave with (e.g. "a clear skill map and one visible project").
   - `day` / `date` from the script. Check `time_pacific` equals the 9:00 AM default;
     if not, set `time`.
   - The lesson `url` is the registration link for the caption and for the email image link.

   Required from the user if Maven has no page: topic, day, date, price. Never invent
   a date or number. These default to the standing format and only need setting when
   different: `time` 9:00 AM PST, `timezone` Pacific Time, `duration` 45 minutes,
   `venue` Free on Zoom, host Keyuri Anand with the standard bio (`host_name` /
   `host_bio`).
2. **Write the brief.** Copy `examples/second-brain.json` to the scratchpad and edit
   it. Field limits and voice rules:
   - `headline_plain` + `headline_serif`: 2 short lines, about 4 words each (7em type). The serif line is the one editorial clause.
   - `hook`: one sentence, ideally a recognisable truth ("Saved isn't the same as usable.").
   - `subline`: one line, under about 65 characters at this size.
   - `material`: exactly 3 `{icon, label}`, labels 1–3 words. Icons: notes, doc, chat, mail, folder, link, table, image, code.
   - `core_label`: the small caps line under the middle illustration, 2 short words (e.g. "Your skill map", "Your second brain"). Text mode only: `core_big` is the large text (`\n` between lines) and `core_label` the line under it.
   - `core_icon`: an illustration for the middle card, with `core_label` as the small caps line under it (e.g. `"Your skill map"`). Pick the one that fits the topic: `"skills"` (layered cards with a bolt: skills, templates, prompts), `"workflow"` (three linked nodes: workflows, automations, agents), `"network"` (hub and spokes: second brain, connected tools), `"badge"` (rosette with a tick: certification, results), `"slides"` (stacked slides with a chart: decks, presentations). Others: `"claude"` (starburst), `"mark"` (AI First node mark; avoid in the middle card) or `"text"` (big text, then set `core_big`). The Claude starburst always appears beside the top-right tag.
   - `arrows`: exactly 3, under about 52 characters each. Take them from Maven's "What you'll learn" (step 1); only write your own when there is no Maven page.
   - Obey `aifirst-brand-creatives/references/voice.md`: no hype words, no exclamation marks, no emoji.
   - Banner defaults: "Save your seat" / "Registration link in the post" / "Can't make it live? Register to get the recording." Override `cta_title`, `cta_sub`, `cta_note` only when the brief says so (e.g. paid cohort, no recording).
3. **Build.**

   ```bash
   .claude/skills/aifirst-session-announcement/scripts/build.py brief.json
   ```

   Output goes to `creatives/<slug>/` in the repo (post.html, creative.css, `<slug>.png` at 2400x3000). Pass a second argument to choose another folder.
4. **Look at the PNG** (Read it as an image) before showing it: headline not
   wrapping badly, every bullet on one line, date row not clipped, no dead space
   above the banner, fonts loaded (Space Grotesk headline, not Helvetica). Shorten
   copy rather than shrinking type; re-run.
5. **Email banner (same brief).** When an email creative is wanted, run the same brief with `--email`:

   ```bash
   .claude/skills/aifirst-session-announcement/scripts/build.py brief.json --email
   ```

   It writes `<slug>-email.png` (1200x630 at 2x = 2400x1260) beside the LinkedIn PNG, in the wide layout: lockup + Claude tag on top, headline, hook, subline, a one-line date/time/duration row, the "Save your seat" button with host name, and the three diagram cards tilted on the right. Date, time and duration are shortened automatically ("Sat, Oct 17", "45 min, free on Zoom"). Optional extras: `email_cta_sub` (default "Register free") and `host_role` (default "Founder, AI First Academy"). The three bullets are not used in this format. Place it in the email at 600px wide (the image is 2x for retina) and link the whole image to the registration URL, since the button is part of the image. Check it the same way as the LinkedIn PNG.
6. **Report the file path.** Offer the Canva upload only if asked: upload the PNG
   to Canva, create a blank design, insert it full-width; the page comes out 1080x1440,
   so the 1080x1350 image leaves a white strip at the bottom.

## Notes

- Layout lives in `assets/template.html` (placeholders `{{like_this}}`); the build script fills it and fails on any unfilled placeholder. Change the layout there, not in generated HTML.
- The Claude starburst is drawn inline in `build.py` (colour #D97757, the only off-token colour in the layout); swap in an official asset if you have one. The Claude wordmark isn't in the brand kit, so the top-right tag is text. If a logo asset gets added, swap it into the template.
- Keep the sample answer card abstract (skeleton lines); don't write fake quotes into it.
- `fetch_maven.py` reads the public lesson page (server-rendered HTML, no login). If Maven changes its markup it will error; fall back to the built-in browser or ask the user.
- The LinkedIn caption is separate: write it per `voice.md` (3–5 short paragraphs, link last, up to 3 hashtags) with the registration URL given by the user.
