# Layouts and components

Everything here assumes the scaffold from `assets/template.html`: a `.stage--*`
wrapping a `.canvas`, with `.canvas__grid`, an optional `.canvas__seal`, a
`.canvas__accent` edge, and a `.pad` holding the content. The snippets below are
what goes **inside `.pad`**.

`MARK` below stands for the inline SVG from `assets/mark.svg`. Paste the whole
`<svg>`; never use `<img src="mark.svg">`.

---

## The eight layouts

### 1. Statement — one claim, nothing else

The workhorse. A single idea, set large, with one serif clause. Use `canvas--ink`
when it has to interrupt a scroll, paper when it is one of a series.

```html
<header class="head-row">
  <span class="lockup">MARK <span class="lockup__text">AI First <span>Academy</span></span></span>
</header>

<div class="stack stack--lg center-y">
  <p class="kicker kicker--lime">What we are</p>
  <h1 class="head head--lg">
    A place to learn AI,<br />
    <span class="editorial">and actually use it.</span>
  </h1>
  <p class="sub">
    Free lessons, a community, and one flagship program when you're ready to go deep.
  </p>
</div>

<footer class="foot">
  <p class="foot__handle">Learn it. Try it. Build with it.</p>
  <p class="foot__meta">aifirstacademy.com</p>
</footer>
```

Sizing: at most 8 words on `head--xl`, 14 on `head--lg`, 24 on `head--md`. Over
that, step down a size — never tighten the tracking.

---

### 2. The one big number

A single stat, stated and then explained. `canvas--electric` earns its only
real outing here.

```html
<div class="stack center-y">
  <p class="kicker">Cohort 04</p>
  <p class="bignum">312</p>
  <p class="head head--sm">professionals who now build with AI, not just read about it.</p>
</div>
```

The number is the headline. The line under it is one sentence and it carries the
unit — never label a number with a bare noun like "Students".

---

### 3. Stat row — three facts under a rule

```html
<dl class="stats mt-3">
  <div><dt>Cohort</dt><dd>04</dd></div>
  <div><dt>Weeks</dt><dd>6</dd></div>
  <div><dt>Live calls</dt><dd>12</dd></div>
</dl>
```

Three columns. Use `.stats--2` for two. Four is a table, and a table is not a
social post.

---

### 4. Carousel slide

One idea per slide. Slide 1 is the hook and carries the full lockup; the middle
slides carry a slide number and a swipe cue; the last slide carries the lockup
again and the only call to action in the set.

```html
<!-- slide 1 -->
<header class="head-row">
  <span class="lockup">MARK <span class="lockup__text">AI First <span>Academy</span></span></span>
</header>
<div class="stack stack--lg center-y">
  <h1 class="head head--lg">You don't need to know everything about AI, <span class="editorial">just how to make it work for you.</span></h1>
</div>
<footer class="foot">
  <p class="swipe">Swipe &rarr;</p>
  <p class="foot__meta">1 / 6</p>
</footer>

<!-- middle slides -->
<header class="head-row">
  <p class="kicker kicker--plain">The problem</p>
  <p class="slideno">02 / 06</p>
</header>
<div class="stack center-y">
  <h2 class="head head--md">"I keep learning about AI. I just don't use it enough."</h2>
  <p class="sub">You watch, save, try. Then Monday comes and the old way wins.</p>
</div>

<!-- last slide -->
<div class="stack stack--lg center-y">
  <h2 class="head head--md">Start where you are.</h2>
  <p class="sub">Free lessons and a community of people figuring this out alongside you.</p>
  <p><a class="cta cta--lime" href="#">Join free &rarr;</a></p>
</div>
<footer class="foot">
  <p class="foot__handle">Learn it. Try it. Build with it.</p>
  <p class="foot__meta">aifirstacademy.com</p>
</footer>
```

Render each slide as its own HTML file — `slide-01.html` … — and number the PNGs
so upload order is obvious. Keep every slide on the same ground unless you are
deliberately marking the turn; alternating grounds slide to slide reads as a
mistake.

---

### 5. Quote card

For learner stories and testimonials. The serif carries the quote, the
attribution sits under a hairline. Pull real quotes from
`src/components/Testimonials.astro`; never invent one.

```html
<div class="quote center-y">
  <p class="quote__text">
    &ldquo;I stopped collecting prompts and started shipping workflows.&rdquo;
  </p>
  <div class="quote__attr">
    <span class="quote__name">Name</span>
    <span class="quote__role">Role, Company</span>
  </div>
</div>
```

Under 20 words. A quote that needs three lines of serif at `3.6em` is a caption,
not a card.

---

### 6. Steps / how-it-works

```html
<ol class="steps mt-3">
  <li>
    <span class="steps__num">01</span>
    <h3 class="steps__title">Learn</h3>
    <p class="steps__body">Understand AI without the jargon.</p>
  </li>
  <li>
    <span class="steps__num">02</span>
    <h3 class="steps__title">Apply</h3>
    <p class="steps__body">Use AI on real work, not hypothetical examples.</p>
  </li>
  <li>
    <span class="steps__num">03</span>
    <h3 class="steps__title">Build</h3>
    <p class="steps__body">Turn one-off prompts into reusable workflows.</p>
  </li>
</ol>
```

For a process that is a *system* rather than a sequence, use the brand's own node
motif instead — it already says "AI isn't one tool, it's how you work now":

```html
<div class="motif">
  <span class="motif__root"><span class="motif__dot"></span><span class="motif__root-label">YOU</span></span>
  <ul class="motif__list">
    <li><span class="motif__tick"></span><span class="motif__row">
      <span class="motif__label">THINK</span><span class="motif__note">Sharper questions</span>
    </span></li>
    <li><span class="motif__tick"></span><span class="motif__row">
      <span class="motif__label">RESEARCH</span><span class="motif__note">Faster ground truth</span>
    </span></li>
    <li><span class="motif__tick"></span><span class="motif__row">
      <span class="motif__label">BUILD</span><span class="motif__note">Workflows that persist</span>
    </span></li>
  </ul>
</div>
```

---

### 7. Compare — what it is / what it isn't

The brand is explicit about what it refuses to be, and that reads well in a feed.

```html
<div class="compare center-y">
  <div>
    <p class="kicker kicker--plain kicker--electric">What this is</p>
    <ul class="compare__list compare__list--yes mt-1">
      <li>A path, in order</li>
      <li>Real work, not hypotheticals</li>
      <li>People figuring it out alongside you</li>
    </ul>
  </div>
  <div>
    <p class="kicker kicker--plain">What it isn't</p>
    <ul class="compare__list compare__list--no mt-1">
      <li>Another tools newsletter</li>
      <li>A prompt pack</li>
      <li>A course you never finish</li>
    </ul>
  </div>
</div>
```

Equal counts on both sides. Three and three.

---

### 8. Cohort announcement

The date is the reason to act, so it opens.

```html
<div class="stack stack--lg center-y">
  <p class="pill"><span class="pill__dot"></span>Next cohort</p>
  <h1 class="head head--lg">AI-Powered Leaders</h1>
  <p class="sub">Six weeks, live, for people who don't write code.</p>
  <ul class="arrows">
    <li>Build an AI workflow for your actual job</li>
    <li>Leave with systems, not screenshots</li>
    <li>Learn alongside a cohort, not a playlist</li>
  </ul>
  <dl class="stats stats--2 mt-2">
    <div><dt>Starts</dt><dd>12 Mar</dd></div>
    <div><dt>Seats</dt><dd>40</dd></div>
  </dl>
</div>
<footer class="foot">
  <p class="foot__handle">Enrol at maven.com</p>
  <p class="foot__meta">aifirstacademy.com</p>
</footer>
```

Dates, seat counts and prices come from `src/data/` or from the user. Never
invent one — a wrong date in a feed is worse than no post.

---

## Component index

**Structure** — `stage--square|portrait|story|wide|li`, `canvas`,
`canvas--paper-2|ink|electric`, `canvas__grid` (+`--fade`), `canvas__seal`
(+`--right`), `canvas__accent`, `pad` (+`--center`, `--tight`), `head-row`,
`foot` / `foot__handle` / `foot__meta`, `split--even|copy|shot`.

**Type** — `kicker` (+`--plain`, `--lime`, `--electric`), `head` +
`head--xl|lg|md|sm`, `editorial`, `sub`, `copy`, `meta`, `mono`, `bignum`,
`band-blue`, `band-lime`, `hl`.

**Spacing** — `stack` (+`--lg`, `--sm`), `mt-1`, `mt-2`, `mt-3`, `push`,
`center-y`.

**Surfaces** — `card` (+`--paper`, `--tint`, `--ink`), `chip` / `chips`, `pill` /
`pill__dot`, `cells` + `cells--2|3`, `shot` + `shot--4x5|1x1`.

**Content** — `arrows`, `steps`, `stats` (+`--2`), `compare`, `bars`, `motif`,
`quote`, `slideno`, `swipe`, `cta` (+`--ink`, `--inverse`, `--lime`).

### Type scale, in context

1em = 1% of canvas width, so on a 1080-wide canvas 1em ≈ 10.8px.

| Class | em | ≈ px at 1080 |
|---|---|---|
| `bignum` | 13 | 140 |
| `head--xl` | 7.4 | 80 |
| `head--lg` | 5.8 | 63 |
| `head--md` | 4.3 | 46 |
| `quote__text` | 3.6 | 39 |
| `head--sm` | 3.2 | 35 |
| `sub` | 2.1 | 23 |
| `copy` | 1.8 | 19 |
| `meta` | 1.4 | 15 |
| `kicker` | 1.25 | 13.5 |

On `stage--wide` (1200px) every one of these lands ~11% larger in px, which is
correct — a link card is read smaller and from further away.

### Charts

Only `bars`, and only for a proportion someone can read in two seconds. Series
order is electric → ink → amber on paper, lime → paper → amber on ink. Anything
that needs axes, a legend or more than four bars does not belong in a feed post
— put it on the site.

```html
<ul class="bars">
  <li>
    <div class="bars__label"><span>Use AI weekly</span><span>71%</span></div>
    <div class="bars__track"><div class="bars__fill" style="width:71%"></div></div>
  </li>
  <li>
    <div class="bars__label"><span>Have a repeatable workflow</span><span>12%</span></div>
    <div class="bars__track"><div class="bars__fill bars__fill--2" style="width:12%"></div></div>
  </li>
</ul>
```

Inline `style="width:__%"` is the one place a raw percentage is fine — it is
data, not design.

### Photos

Portraits go in a `.shot--4x5`; the only portrait in the repo is
`public/keyuri-portrait.jpg`. Reference it by absolute path in the working HTML,
or copy it into the working directory. Do not place text over a photo without a
plate behind it — the brand does not have a scrim style, so put the type beside
the image in a `.split--shot` instead.
