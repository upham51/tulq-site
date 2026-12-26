# TULQ site design

How the site looks today, read from `styles.css`, `pages.css`, `tools/landing.py`, `tools/pagekit.py` and the house style in `CLAUDE.md`. New work matches this. Where `CLAUDE.md` says something more specific, `CLAUDE.md` wins.

## The feel

Warm cream daylight sections alternating with dark basalt sections, each dark band carrying a scene photograph, a large editorial serif for headlines, and plain, factual copy from a nurse. Calm and credible, never a startup dashboard.

## Two stylesheets, two page shapes

1. `styles.css` styles the hand-written pages (`index.html`, `story.html`, `contact.html`, `privacy.html`) and every `landing.LandingPage` (the services hub, the three money pages and the tools). Components added for landing pages are namespaced `.lp-*` in the LANDING PAGES block at the bottom of `care/styles.css`.
2. `pages.css` styles the narrow article column of `pagekit.Page` (resource posts, segment pages, comparisons).
3. Both exist in the root and mirrored in `care/`. Their URLs carry a content hash written by `tools/stamp-assets.py`; never hand-write `?v=`.

## Color (hex from the code)

`styles.css` tokens:

| Token | Hex | Use |
|---|---|---|
| `--cream` | `#f5f1ea` | light section ground |
| `--cream-card` | `#fbf8f2` | cards on cream |
| `--fog` | `#e8e4d8` | text on basalt, primary button fill on dark |
| `--basalt` | `#1c2628` | dark section ground, footer |
| `--basalt-soft` | `#232f31` | raised dark surface |
| `--basalt-lift` | `#2a3739` | higher dark surface |
| `--ink` | `#1f2a2a` | body text on cream |
| `--ink-soft` | `#4a5555` | secondary text on cream |
| `--ink-mute` | `#5e6666` | quiet labels and small print on cream |
| `--rule` | `#e6dfd3` | hairlines on cream |
| `--teal-deep` | `#0f5f53` | links and actions on cream |
| `--teal` | `#1c7a6a` | accents |
| `--cedar` | `#3a5a4a` | accents |
| `--river-tolt` | `#a8c8c4` | eyebrows and accents on dark |
| `--river-snoq` | `#6b8a96` | accents |
| `--amber` | `#d98a4a` | the warm accent, used sparingly; on cream, shapes and rules only, never small text |
| `--amber-ink` | `#9a5a22` | amber for small text on cream |

`pages.css` shares the cream, ink, rule, amber, basalt and fog values and adds `--bg-sink #f0ebe1`, `--teal-wash #d7ece6`, `--teal-tint #eaf4f1` and `--amber-wash #f5e2cf`. Note that its `--teal` is `#1f8a7a`, not the `#1c7a6a` of `styles.css`.

The "How the line works" section in `index.html` carries its own scoped block (`.how-v2`) with hard-coded basalt, amber and river values.

## Type

1. Serif: Instrument Serif for headlines and display numbers. Sans: Inter for body and UI. Mono: JetBrains Mono for small labels. All load from Google Fonts.
2. The homepage hero is one typeface in two styles and nothing else: everything in `.hero` is the serif roman, with the single `<em>` in the H1 as the only italic. Four elements at most (H1, `.hero-sub`, `.hero-facts`, `.hero-ctas`), landing whole above the fold at 1280x720 and 360x640.
3. Headlines are fluid with `clamp()` (for example the hero H1 at `clamp(38px, 5.2vw, 66px)`) and tighten letter spacing as they grow.
4. Eyebrows are small spaced capitals (letter spacing 0.18em).
5. Exception: the `.how-v2` block in `index.html` uses Cormorant Garamond and DM Sans. Do not spread those fonts to other sections.

## Spacing and layout

1. Content width `--max` 1180px; prose `--max-prose` 760px.
2. Landing pages are full-bleed sections alternating `.section-cream` and `.section-dark`, each dark band with a scene photo behind it.
3. The closing run of each homepage is one continuous fall into the footer through `.sec-seam--from-cream` and `.sec-seam--to-ink`; the cream seam reaches alpha 0 and its alpha is front-loaded (see `CLAUDE.md`).
4. Card footers sit on the card floor (`margin-top: auto`); if one card in a row gets a link, all of them do.

## Radius and depth

1. Buttons and pills are fully round (`999px`). Cards use 18 to 22px; `pages.css` sets `--radius-md` 14px and `--radius-lg` 22px. Avatars and dots are circles.
2. Three soft shadows (`--shadow-sm`, `--shadow-md`, `--shadow-lg`), all tinted with the ink color.

## Components

1. Buttons: `.btn` is a pill with an arrow; variants `.btn-primary` (fog on dark), `.btn-amber`, `.btn-dark`, `.btn-ghost`, and the pre-launch call buttons `.btn-call-soon` and `.btn-call-coming`.
2. Landing sections from `tools/landing.py`: `hero()`, `band()`, `serve_cards()`, `pillars()`, `steps()`, `numbers()`, `routes()`, `split()`, `compare_table()`, `ledger()`, `note()`, `faq()` and `contact_close()`. Use these before inventing a new section.
3. FAQ accordions with a linked source on each answer (`.faq-source`).
4. Nav: three destinations plus a Contact us call to action, never one link per homepage section.
5. The logo is the metallic "T" mark in `assets/logo.webp`, small in the nav (about 38px) and footer (about 68px), always with width and height set.

## Motion

1. Landing and homepage sections rise in on scroll (`.rise`, eased with `cubic-bezier(.22,1,.36,1)`), driven by `IntersectionObserver` in `landing.js`.
2. `prefers-reduced-motion` turns every animation and transition off.
3. Article pages on `pages.css` use no opacity entrance animations: a blank column while CSS loads is the wrong trade for rural, low bandwidth readers.

## Voice of copy

1. Written as a nurse: plain, specific, factual. Lead with the RN, never with Native-owned framing.
2. Pre-launch and honest: design intent, not claims of operation.
3. Every factual claim cites a public primary source with a link.
4. Titles follow `Primary Keyword | Benefit | TULQ` under 60 characters; meta descriptions 120 to 165 characters ending in a call to action. The poetic homepage H1s stay, with search intent in the `hero-sub`.
5. No em dashes in visible copy.

## Accessibility floor

1. Text at least 4.5 to 1. Measured on cream `#f5f1ea`: ink 13.1, ink-soft 6.9, teal-deep 6.7, ink-mute 5.2, amber-ink 4.8 and `styles.css` teal 4.6 pass; `pages.css` teal `#1f8a7a` is 3.75 and amber 2.4 do not, so keep those off small text on cream. On basalt, fog (12.2), river-tolt (8.6) and amber (5.7) pass. Faded text on basalt stays at or above fog 0.62 (5.6, and 4.8 on `--basalt-lift`) and river 0.8 (6.1, and 5.0 on `--basalt-lift`).
2. Text over a scene photograph is measured against the rendered photo, not the section token. On cream photo bands use ink for prose and `#0a463d` for eyebrows and emphasis; on dark photo bands use fog or river-tolt at full strength, or give the card the `rgba(22, 31, 33, .74)` ground with a 7px blur. Never put `.faq-section`'s cream wash over a `.section-dark` band.
3. Keyboard focus is visible (`:focus-visible` on FAQ summaries and route cards); never remove an outline without replacing it.
4. Every image has width and height (no layout shift) and alt text, or empty alt when decorative.
5. Reduced motion is respected everywhere.

## Avoid

1. A second font, a fifth hero element or an eyebrow in the hero.
2. Hard top or bottom edges on the closing contact band.
3. Opacity entrance animations on article pages.
4. Changing an image's contents without a new filename (assets are cached for a year).
5. Hand edits to generated pages or to `care/tribal/`.
6. Reintroducing the old gradient "t" placeholder mark.
