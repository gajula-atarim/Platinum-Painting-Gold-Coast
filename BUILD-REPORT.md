# Platinum Painting Gold Coast – Homepage Build Report

Site: https://platinum-painting-gold-coast.wsdfy.com (Atarim workspace: VentraIP)
Source design: `design/original/Home v2.dc.html` (approved). Build tooling: `build/`.

## Status legend
✅ completed & verified · ⚠️ completed with notes · ❌ failed · ⏸ not tested · 🚫 unavailable

## Summary
| Area | Status | Notes |
|---|---|---|
| Theme | ✅ | Hello Elementor parent + `platinum-painting` child theme (active). Twenty Twenty-Five left installed. |
| Header / footer | ✅ | Ultimate Addons for Elementor 2.9.7 templates "Site Header" (46) / "Site Footer" (48), display: entire site. UAE Navigation Menu + Search widgets. |
| Homepage | ✅ | Page "Home" (ID 44), set as static front page, template Elementor Full Width. 10 sections in design order. |
| Contact Form 7 | ✅ (built) / ⏸ (submission) | "Homepage Quote Form" (ID 43), recipient test@gmail.com, embedded in the Free Quote section. Submissions not tested by design. |
| Yoast SEO | ⚠️ | Title + meta description set and verified in HTML. One H1, logical H2/H3. Site is set to **Discourage search engines** (`noindex, nofollow`) – left unchanged (staging). |
| Media / performance | ⚠️ | See below. |
| Responsive | ✅ (Chromium only) | 9 viewports checked. |
| Browsers | 🚫 | Only Chromium-based rendering was available. Firefox, Safari, Edge **not tested**. |

## Sections built (design order)
Hero (H1 word reveal, quarter-circle image grid, rings, pulse hub, floating cans/card) · Offer cards (spinning badges) · Rainbow marquee · About (hover-open features, colour fan, parallax images) · Before/After drag slider · Services (6) · Why It Matters (scroll word-fill + animated Sun/Salt/Storm scenes) · Recent Projects gallery (6) · Testimonials carousel (autoplay 5.5 s, arrows, dots) · Free Quote + CF7 form.

## Elementor editability
- Home: 131 containers, 78 Heading, 23 Text Editor, 15 Button, 35 Image, 8 Icon, 5 Star Rating, 1 Icon List, **8 HTML**, **1 Shortcode**.
- All text, buttons, links, photos, icons, stars and testimonial content are native widgets and editable.
- **HTML widgets (decorative only, aria-hidden):** hero rings, hero hub/twinkle/scribble, colour fan, 3 animated weather scenes, 2 brush-stroke swooshes. Reason: animated SVG/shape artwork with no native Elementor equivalent.
- **Shortcode widget:** the CF7 form (required by CF7).
- **Custom code (child theme):** `assets/pp.css` (overlapping compositions, decorative shapes, hover effects, marquee/slider mechanics, CF7 styling, responsive tweaks); `assets/pp.js` (scroll reveals, float/spin/scene animations, marquee loop, word fill, parallax, header shadow, about hover rows, before/after slider, testimonial carousel); `functions.php` (enqueues, hero preload, CF7 autop off). Behaviour is attached via CSS classes visible in each element's Advanced › CSS Classes. Absolute positions of decorations and overlapping images are in CSS, not Elementor controls.

## Media & performance
- Supplied ZIP assets: 6.24 MB originals → 0.66 MB optimised WebP (resized to display size @2x). Hero background 1.94 MB → 314 KB.
- Pexels photos referenced by the design (not in ZIP) imported at display size (1.32 MB JPG); EWWW generated WebP copies (0.83 MB) served via `<picture>` (verified, 11 picture tags).
- Plugins: **WP Super Cache** (Apache server, so LiteSpeed Cache not suitable; simple mode; cached page verified) + **EWWW Image Optimizer** (free; exec() disabled on host so only GD/Imagick WebP conversion works, no lossless JPEG/PNG compression). No overlapping plugins.
- Lighthouse (mobile, simulated throttling): Performance 56, Accessibility 96, Best Practices 100, SEO 66 (noindex). LCP 6.7 s, CLS 0.24. Desktop Performance 83 (LCP 2.0 s). No pre-build baseline existed, so no improvement is claimed.
- Remaining: render-blocking Elementor/Google Fonts CSS (~1.4 s), CLS from font swap/late layout, ~440 KB image-delivery savings (gallery sources 900 px), WordPress core lazy-loads the hero paint-cans and bottom-right hero tile (above the fold on desktop).

## Responsive / browser checks (Chromium screenshots via Atarim)
1920, 1440, 1366, 1024, 768, 430, 390, 375, 360: layouts render without broken sections; screenshot widths matched viewports (no overflow observed). Fixed during QA: closing-tag bug, grid breakpoints, header hamburger overlap (tablet/mobile), testimonial widths/dots. Hover states and live animations were **not** interactively tested (static screenshots only).

## Deviations / outstanding
1. Mobile header: phone button and logo slightly smaller than design so the hamburger fits (design overflowed off-screen).
2. Menu/footer links use sitemap URLs (/about/, /services/, /gallery/, /testimonials/, /contact/) – these pages do not exist yet (404). "More About Us", "View Full Gallery", "Learn More", social and Privacy/Terms links are `#` as in the design.
3. Placeholder details kept as supplied (0400 000 000, email, QBCC 0000000, "Customer Name / Suburb").
4. Before/after uses one photo twice with a CSS "weathered" filter (as in the design); both images share one alt text.
5. Colour-contrast flag: the word-fill text starts light grey by design; Hello theme skip link flagged as not focusable.
6. Search engine visibility is off (staging) – switch on before launch.

## Post-build updates
- Site title set to **Platinum Painting Gold Coast** and tagline to **The Platinum Standard In Painting** (Settings › General).
- Site icon (favicon): a white Cinzel "P" monogram on brand blue #1359AC (`design/favicon/pp-site-icon-512.png`, media ID 54). The brand kit had no square icon, so you picked this new mark, derived from the brand. Verified icon + apple-touch-icon tags on the live homepage.
- Responsive round 5 (tablet/mobile): hero card/gradient on mobile, decorations hidden where they overlapped headings, no orphan cards on tablet (offers, weather cards), 2-column gallery on tablet, contact cards keep icon beside text, tighter mobile service cards, 4-column footer at 1024px. Verified live at 360px and previewed at 390/768/1024px (Chromium only).
- Animation audit vs design (Home v2): every animation hook used in the design markup is implemented, with matching counts. Reveals: 63 in the design markup; 73 in the build, because the design's repeating templates (6 hero words, 6 gallery cards) are counted once in markup but appear as separate elements in Elementor. Floats 13, parallax 3, badge spin 3, marquee, word-fill, sun/salt/storm scene loops, fan, twinkle, pulse, scribble draw, header shadow, about hover rows, before/after drag, testimonial autoplay. The design's `drip`/`rock` handlers have no elements in Home v2, so there is nothing to add. Motion verified live by diffing timed screenshots. Hover parity: the glow is limited to the hero CTA, as in the design. Not tested interactively: hover states, drag, and the desktop parallax feel (static screenshots only).
- Responsive sweep (2026-11-16, Chromium via Atarim screenshots) at 320, 360, 375, 390, 430, 768, 1024, 1366, 1440 and 1920px: no horizontal scrolling. Every full-page capture is exactly the viewport width. An overflow probe with the page clip removed shows the only overhang is the rainbow marquee band, which is intentional and clipped. No layout breakdown found. Fixed: email breaking mid-word at 320px, and the "Why It Matters" and Before/After paint cans overlapping text at 1366px. Not tested: Firefox, Safari, Edge.
- Header search removed (2026-11-16): the UAE search button and its divider were deleted from the Site Header template. Verified at 10 widths: phone/tablet header pixel-identical (search was already hidden there); desktop header changed only by the removed search (menu re-centred about 30px right); page heights and widths unchanged; no horizontal scrolling.
- Testimonials (2026-11-16): the "Customer Name / Suburb" placeholders were replaced with sample reviewer names and Gold Coast suburbs, and 3 sample reviews were added (8 total; carousel verified at 1440 and 390px). **These are invented staging placeholders. Replace them with genuine customer reviews before launch:** publishing fabricated testimonials as real reviews is misleading conduct under Australian Consumer Law (ACCC).

---

# Service Inner Pages Build Report

Source design: `design/original/` brand kit (`pages/services-*.html`, approved). Build tooling: `design/elementor-build/service-pages.py` + `service-pages.css`.

## Pages built
| Page | ID | URL | Sections |
|---|---|---|---|
| Interior & Exterior Painting | 565 | `/services/interior-exterior-painting/` | 9 |
| Commercial & Strata Painting | 566 | `/services/commercial-strata-painting/` | 9 |
| Roof Restorations | 567 | `/services/roof-restorations/` | 9 |
| Timber Restorations | 568 | `/services/timber-restorations/` | 9 |
| Render Coatings | 569 | `/services/render-coatings/` | 9 |

All five are children of Services (355), template **Elementor Full Width** (`elementor_header_footer`), published, with Yoast title + meta description set.

## Section order (all pages)
Hero (breadcrumb, eyebrow, H1, lead, 4 pills, 2 CTAs, rotated photo card, 5.0 Google badge, outline numeral) · keyword marquee · What's included (feature photo + caption badge + 6 numbered cards) · **Before/after drag slider** (interior, roof, render) *or* **recent-work strip of 5** (commercial, timber) · 4-step process (dark) · Google review · 4-item FAQ accordion · cross-links to the other four services · CTA.

## Elementor editability
Native widgets throughout: Heading, Text Editor, Image, Button, Icon List, Star Rating, Toggle (FAQ), inside Flexbox Containers with `ppx-` classes.
- **HTML widgets (2 per page, decorative):** the scrolling keyword marquee, and the before/after handle + drag script. The two before/after photos are editable Image widgets; only the handle is markup.
- **No shortcodes.** CTAs link to `/contact-us/#quote`.
- Styling lives in Customizer → Additional CSS, appended after the existing `ppx-` blocks under the marker `/* ===== SERVICE INNER PAGES (ppx-s*) ... */`. Re-running the installer replaces that block in place rather than appending a copy.

## Media
No uploads needed — all 35 photos the designs call for were already in the library (matched by dimensions + byte size). Media IDs are pinned in `service-pages.py`'s `M` map.

## QA
- **Viewports:** 1440, 768, 390 on all five pages. No horizontal overflow, no broken images, exactly one H1 per page, no JavaScript errors.
- **Before/after slider:** driven with a real pointer; clip-path tracks to 20% / 80% correctly.
- **Contrast audit:** every heading, paragraph and list item checked programmatically. Only remaining flags are false positives where the background is a gradient or photo (hero, CTA panel, photo-card captions), all confirmed readable in renders.
- Browsers: **Chromium only.** Firefox, Safari and Edge not tested. Hover states not interactively tested.

## Fixes made during QA (each caught against the rendered page, not the markup)
1. `.ppx-marq` / `@keyframes ppx-marq` already existed in the live Additional CSS — renamed to `ppx-smarq` to avoid breaking the existing marquee elsewhere on the site.
2. Marquee was blue; the design is **yellow** `#FBBC04` with near-black text. Hero primary CTA likewise yellow.
3. Hero photo rebuilt as the design's fixed 360×300 card with a 6px white border and 2° rotation (was a 42% column).
4. Hero overlay: Elementor defaults a background overlay to `opacity:0.5`, halving the gradient and leaving headline and lead hard to read over the photo. Set to 1.
5. Recent-work strip: 5 cards at 19% + gaps exceeded the 1200px row, wrapping the fifth. Now 18.5%.
6. Numbered cards wrapped to badge-above-text on mobile; pinned to one row.
7. **Four lead paragraphs per page rendered white-on-white** — `.ppx-lead` is the hero's white-on-dark style, reused on light sections. Switched to `.ppx-body` + `.ppx-lead--light`.

## Outstanding / needs the client
1. **15 FAQ answers are newly written, not from the design.** Each accordion exported with only answer 01; 02–04 were collapsed panels with no copy in the markup. Written in the site's existing voice. **Brodie should review before launch** — several make factual claims (repaint timeframes, deck re-coat intervals, licence and insurance details).
2. ~~The Services hub (355) still links to in-page anchors.~~ **Fixed** — see Services hub below.
3. ~~Header/footer navigation does not list the service pages.~~ **Fixed** — see Navigation below.
4. The timber page's recent-work copy says "More before and after shots are coming from the client" — as written in the design.
5. Site is still **noindex** (staging). Switch on before launch.


## Navigation wiring (fixed)
The Primary Menu and footer were built as **custom links with placeholder `#` hrefs** (menu items 554–563, predating the service pages) and had never been wired up. Every navigation link on the site was dead.

| Area | Was | Now |
|---|---|---|
| Header menu, 10 items (About Us, Services + 5 service children, Gallery, Testimonials, Contact Us) | all `#` | real page URLs |
| Footer Services icon-list (`07a7ce5` in template 76) | 5 items at `#` | real page URLs |
| Header "Get a Quote" button (template 75) | `/#quote` (homepage anchor) | `/contact-us/#quote`, matching the design's `contact.html` |

Each menu item was checked with `url_to_postid` before writing, so a missing target would have been skipped rather than linked to a 404. Verified afterwards: 0 `#` links remain in header or footer, all 11 targets return HTTP 200, and `id="quote"` exists on the contact page.

### Still open in navigation
- The **footer has no About / Gallery / Testimonials / Contact Us links** — its columns are Services, Contact (phone/email), Licensed (text) and Follow. The earlier v2 footer had a "Company" column; the v3 footer does not.
- The footer's **"Recent work" thumbnails all link to `/#work`** (a homepage anchor) rather than `/gallery/`.
- Leftover pages that should probably be removed: **`/home/` (44)**, the superseded v2 homepage, and **`/sample-page/` (2)**, the WordPress default. Not deleted — needs your say-so.

---

# Gallery lightbox (`/gallery/`, page 356)

## Problem
The live gallery is a `pp2-` design that replaced the one generated by `pages.py`. Its 14 tiles were **bare Elementor image widgets with no link and no lightbox** (`tilesWithLink: 0`, `tilesWithElLightbox: 0`), so clicking a photo did nothing — no way to view one full-size or step through them. The earlier `pages.py` gallery had a lightbox; the `pp2-` rebuild kept the filter strip and dropped it. Its unused CSS is still in the stylesheet.

Not broken, and verified so: images all load (no broken images, no failed requests), the page scrolls, and the category filter works.

## Fix
`design/elementor-build/gallery-lightbox.html` — one self-contained HTML widget (style + markup + script) appended to page 356 with class `pp2-lightbox`. Re-running the installer removes the previous copy first, so it is idempotent.

- Click, Enter or Space on any tile opens the photo; tiles are `tabindex="0"`, `role="button"` with an `aria-label`.
- Full-size source derived from the thumbnail by stripping the `-WxH` suffix, handling EWWW's `.jpg.webp` double extension, with an `onerror` fallback to the displayed file. Verified the full-size files exist (both `.jpg` and `.jpg.webp`).
- Prev/next, arrow keys, Esc, click-outside to close. Focus moves to the close button on open and returns to the tile on close. Scroll lock applied to `<html>` and released on close.
- **Filter-aware:** it steps only through tiles without `pp2-hide`, so after filtering to Timber the counter reads `1 / 3`.

Verified live: opens at natural width 1400 (vs the 768 tile), caption and category carry over, counter correct, next/arrow-key/Esc all work, page scroll restored after close, no JS errors, desktop and mobile.

**Styling note:** a site button rule (`#CC3366`) outranked the widget's styles and rendered the controls pink; the button rules now carry `!important`.

## Image sizing — no change needed
An earlier claim in this session that 24 images were "served at more than twice display size" was **wrong**: it was measured at `deviceScaleFactor: 1`, which under-states what retina screens need. Re-measured at DPR 2, every tile image already has `srcset`, `sizes`, `loading="lazy"` and `decoding="async"`, and on desktop the tiles are if anything slightly under-resolved. Forcing smaller files would reduce quality for no useful gain, so nothing was changed.

## Note
The gallery page has **no source in this repo** — unlike the service pages it was edited as live Elementor data, so a future `pp2-` rebuild elsewhere could drop this widget again.


---

# Services hub cards repointed (page 355)

The hub's 01–05 list is an Elementor **icon-list** widget (`c99703c`, class `pp2-snav`), not the `ppx-jump` chips in `pages.py` — the live hub, like the gallery, was rebuilt as a `pp2-` design after the generator ran. Its five items pointed at in-page anchors.

| Item `_id` | Label | Was | Now |
|---|---|---|---|
| `e4407d0` | Interior & exterior painting | `#interior-exterior` | `/services/interior-exterior-painting/` |
| `54c48cd` | Commercial & strata painting | `#commercial` | `/services/commercial-strata-painting/` |
| `c7244d6` | Roof restorations | `#roof-restorations` | `/services/roof-restorations/` |
| `063d167` | Timber restorations | `#timber-staining` | `/services/timber-restorations/` |
| `0a9ce4c` | Render coatings | `#render-coatings` | `/services/render-coatings/` |

Note the fourth anchor was `#timber-staining` while the page slug is `timber-restorations`, so items were matched by `_id` **and** label text rather than by anchor; a mismatch would have been skipped and reported. Every target was checked with `url_to_postid` before writing.

Verified: all five render as real URLs, 0 `#` links left in the hub's main content (only the skip link), clicking card 01 lands on `/services/interior-exterior-painting/` with the right H1, no overflow, no JS errors, no failed requests.

## Still open
The hub **still carries the five full detail sections** (ids `interior-exterior`, `commercial`, `roof-restorations`, `timber-staining`, `render-coatings`) below the cards, which now duplicate the service pages and are no longer linked from anywhere. Worth deciding whether the hub should be trimmed to the cards plus the FAQ and CTA.

---

# Testimonials hero overlay dulled (page 357)

The hero's background photo (`ppx-gal-curved-home.jpg`) was almost completely hidden behind a near-opaque brand-blue wash. The overlay is not an Elementor background-overlay — it is a `::before` rule in Customizer → Additional CSS on the `pp2-thero` class, which is used on **this page only** (`pp2-hero` is the shared class; `pp2-thero` is the testimonials variant), so the change is contained to this hero.

```css
/* was */
.pp2-thero{min-height:0;background-color:#14478A}
.pp2-thero::before{...linear-gradient(100deg,rgba(20,71,138,.97) 25%,rgba(20,71,138,.8) 60%,rgba(10,10,10,.45))}

/* now */
.pp2-thero{min-height:0;background-color:#16233A}
.pp2-thero::before{...linear-gradient(100deg,rgba(12,26,45,.90) 0%,rgba(14,40,74,.72) 45%,rgba(16,52,96,.40) 70%,rgba(10,10,10,.25) 100%)}
```

Blue opacity drops from .97/.80 to .90/.72/.40, and the hue shifts off saturated brand blue toward neutral slate, so the rendered-home photo reads while the left side stays dark enough for the headline.

The edit was made by exact string replacement with a guard: it aborted unless each old rule matched exactly once, so it could not partially apply or hit the wrong rule.

**Measured after, by sampling the rendered pixels behind the text** (brightest quartile excluded so the glyphs themselves don't skew it):

| Element | Contrast vs white |
|---|---|
| Headline | 13.2:1 (worst case 11.2:1) |
| Lead paragraph | 15.4:1 (13.2:1) |
| Breadcrumb | 12.6:1 (12.2:1) |

All far above the WCAG AA 4.5:1 threshold. Checked at 1440px and 390px.

**Not a site fault:** screenshots from this session show an Atarim toast reading "Failed to load site details" — the build container blocks `api.atarim.io` and `hh.atarim.io`, so the Atarim plugin cannot reach its API from here. It does not appear for normal visitors.

---

# "More services" cards made clickable (pages 565–569)

The 01–05 cross-link cards at the foot of each service page were built with an **Elementor container-level link** (`settings.link` on the `ppx-mo` container). This Elementor version does not render that: the cards came out as plain `<div class="... e-con ...">` with no anchor anywhere, so none of them was clickable — the arrow implied a link that did not exist.

Fixed by putting real links on the widgets instead, which also keeps the URLs editable in Elementor:

- **Image widget** — `link_to: custom` pointing at the service page, so the photo (which fills the card) is the click target.
- **Heading widget** — the same URL on the title, so the caption bar and the `→` are clickable too.

A CSS-only stretched-link (`::after` with `inset:0`) was considered and rejected: `.ppx-mo-c` is `position:absolute`, so it is the nearest positioned ancestor and the hit area would have covered only the caption strip, not the card.

CSS added so the links are invisible as links: `.ppx-mo-t a` keeps white, no underline, on hover and visited; `.ppx-mo-img a{display:block;height:100%}`; plus a yellow `:focus-visible` ring for keyboard users.

Verified live on all five pages: 4 cards each, exactly one distinct href per card, **no card links to the page it is on**, title renders `rgb(255,255,255)` with `text-decoration: none`, and clicking a card photo navigates to the right page with the right H1. The section is pixel-unchanged.

**Note on verification:** the installer's own counters reported `card_image_links: 0`, which was a false alarm — the PHP `substr_count` patterns did not match WordPress's stored slash-escaping. The authoritative check was the rendered HTML, which showed all four anchors per card. `roundtrip_ok` was true throughout.

---

# Before/after text column now rides with the photo (pages 565, 567, 569)

The before/after photo is a tall 4:5 panel (~819px at desktop) next to a ~327px text column, so the text sat still while a lot of empty space scrolled past it. The text column (`ppx-sbtext`) is now `position:sticky; top:116px` with the row aligned to the top, so it pins under the header and holds while the photo scrolls past, releasing at the end of the section — roughly 490px of travel. It reverts to normal flow at 1024px and below, where the columns stack.

Only the three pages with a before/after section are affected: Interior & exterior (565), Roof restorations (567), Render coatings (569). Commercial and Timber have the recent-work photo strip instead and were untouched — the installer confirmed `has_sticky_class: false` for those two.

## Why it did not work at first
The first deploy applied cleanly but the text still tracked the image exactly (`textTop` and `imgTop` both ran to -900 instead of the text pinning at 116). The cause was **an inline `style="overflow: auto"` on `<body>`, added at runtime by a script**:

- It is not in the server-rendered HTML, and it is absent with JavaScript disabled.
- No stylesheet sets it — a full CSSOM scan of every rule matching `body`/`html` returned nothing.
- It is not `pp.js` or `hello-frontend.js`; the exact script was not pinned down.

`overflow-y: auto` makes `<body>` a scroll container, and `position:sticky` then resolves against body's scrollport, which never scrolls — so sticky silently does nothing. This would break **any** sticky element anywhere on the site, so it is worth tracking down separately.

Fixed with `body.page-id-565,body.page-id-567,body.page-id-569{overflow-y:visible!important}` — `!important` beats the inline style, and the page-id scope keeps it off every other page, since `overflow-x: clip` elsewhere is load-bearing (the homepage marquee overhangs deliberately and is clipped).

Verified across all three pages at 1440px: sticky engages, the text pins at exactly 116px while the photo continues past it, and no horizontal scrolling is introduced. At 390px it correctly computes to `static`.

---

# Responsive audit — all 11 pages

Automated sweep in Chromium. Pass 1: 11 pages × 9 widths (320, 360, 390, 430, 768, 1024, 1280, 1440, 1920) = **99 combinations**. Pass 2: 11 pages × 3 widths (320, 390, 768) with touch emulation, for tap targets, clipped text and image distortion.

## Clean across all 99 combinations
| Check | Result |
|---|---|
| Horizontal overflow | **0** |
| JavaScript errors | **0** |
| Failed requests (4xx/5xx) | **0** |
| Broken images | 0 real |
| Text clipped by fixed heights | 0 |
| Unclipped elements wider than viewport | 0 real |

## Findings

### 1. Header logo is squashed at every width (pre-existing, header template 75)
Natural `ppx-logo-white.png` is 612×235 (ratio 2.60). Rendered:

| Width | Rendered | Ratio | Distortion |
|---|---|---|---|
| 1440 / 768 | 150×64 | 2.34 | ~10% |
| 390–430 | 110×48 | 2.29 | ~12% |
| 360 | 92×48 | 1.92 | ~26% |
| ≤349 | 76×48 | 1.58 | **~39%** |

Cause: `.ppx-logo img{height:64px!important;width:auto!important}` (48px under 767px) forces the height, while `max-width:100%` clamps the width against a deliberately narrowed box — `.ppx-hdr-bar .ppx-logowrap{width:112px}` at ≤389px and `96px` at ≤349px. `object-fit` is `fill`, so the image squashes rather than scaling.

Trialled fix (verified in-browser, restores 2.60 at every width with no overflow):
```css
.ppx-logo img{height:auto!important;width:auto!important;max-height:64px;max-width:100%;object-fit:contain}
@media (max-width:767px){.ppx-logo img{max-height:48px!important}}
```
**Trade-off, needs a decision:** correcting the ratio makes the logo shorter at small widths (29px tall at 320px rather than 48px squashed). The alternative is widening the logo box on small screens, which competes with the phone button, quote button and hamburger that the 96px clamp was added to accommodate. Not applied.

### 2. Tap targets below the WCAG 2.5.8 AA minimum of 24×24 (pre-existing)
9–18 per page at 390px.

| Element | Size | Pages |
|---|---|---|
| All 9 footer links (services, phone, email, Instagram, Facebook) | 21px tall (full width) | every page |
| Breadcrumb "Home" | 18×35 | 5 |
| FAQ accordion titles | 16px tall | services + service pages |

Horizontal size is fine (footer links span the column); they are simply too short. Fix is vertical padding on those links. Not applied.

### 3. "FINISHED COLOUR" label renders at 10px on /services/
Below the ~12px readability floor. Pre-existing `pp2-` design detail.

## Checked and dismissed (not faults)
- **Gallery "broken image"** — the lightbox's own `<img>`, which has no `src` until a photo is opened. Zero-size, `offsetParent` null, inside `.pp2-lb`. A 1×1 transparent placeholder would keep future audits clean.
- **About-us elements 1821–2324px wide** — the marquee track, clipped by `body{overflow-x:clip}`, which is intentional.
- **"Skip to main content" at 1×1** — correct hidden skip-link behaviour; visible on focus.

## Not covered
Chromium only — Firefox, Safari and Edge untested. Hover states and real-device touch behaviour not exercised.

---

# Fixed: hamburger menu text disappeared on tap

**Reported:** tapping "Services" in the mobile menu made the text vanish.

**Cause.** The desktop header sits on a blue bar, so its hover rule forces white:

```css
.ppx-hdr .hfe-nav-menu a.hfe-menu-item:hover{color:#fff!important; ...}
```

That selector also matches the **mobile hamburger dropdown**, whose panel is white — so the item became white on white. The dropdown's normal colour comes from `.ppx-hdr .hfe-dropdown a.hfe-menu-item{color:var(--ppx-black)!important}` (0,3,1), but the hover rule is (0,4,1) and therefore wins. Mobile browsers apply `:hover` on tap, so it fires on touch as well as pointer.

**Scope was wider than reported:** all five top-level items (About Us, Services, Gallery, Testimonials, Contact Us) went invisible on tap, measured at `rgb(255,255,255)` on a `rgb(255,255,255)` panel — a contrast ratio of 1:1. It is only *noticeable* on Services, because that item stays on screen while its submenu opens; the others navigate away immediately. Submenu items were never affected — they have their own hover rule (`#1C5DB0` on `#EEF4FC`).

**Fix** (appended to the service-pages CSS block for source order; it is a header fix, not service-page specific):

```css
.ppx-hdr .hfe-dropdown a.hfe-menu-item:hover,
.ppx-hdr .hfe-dropdown a.hfe-menu-item:focus,
.ppx-hdr .hfe-dropdown a.hfe-menu-item:active{color:var(--ppx-black)!important}
```

One specificity step above the offending rule and later in source order.

**Verified after, with no regressions:**

| Context | Hover colour |
|---|---|
| Mobile dropdown, all 5 top-level items | `rgb(10,10,10)` — visible |
| Desktop top-level items (blue bar) | `rgb(255,255,255)` — unchanged |
| Desktop submenu items | `rgb(28,93,176)` — unchanged |

---

# Fixed: testimonial carousel had no arrows on mobile or tablet

**Reported:** no arrows to scroll the testimonials on mobile and tablet.

The carousel is the **Trustindex Google-reviews widget on the homepage**. (`/testimonials/` has no carousel — its reviews are a static layout, so nothing to fix there.)

**Cause — Trustindex's own stylesheet:**
```css
.ti-widget.ti-goog .ti-controls{display:none}                 /* base */
@media (min-width:1024px){.ti-widget.ti-goog .ti-controls{display:block}}
@media (max-width:479px){.ti-widget.ti-goog .ti-controls-line{display:block!important}}
```
So arrows appear only at **≥1024px**, and a drag-line only at **≤479px**. Between **480px and 1023px there was no navigation at all** — no arrows, no line. Below 1024px the arrows measured `0×0` while still reporting `display:block`, because their parent `.ti-controls` was hidden.

Trustindex's stylesheet is linked from `<body>`, i.e. **after** Additional CSS in document order, so it wins on equal specificity — every override needs `!important`.

**Fix** (below 1024px only; desktop untouched): show `.ti-controls`, and move the arrows **under the review card, centred**, with `order` so prev sits left of next. A first attempt left them overlaid at the card edges as on desktop, which covered the review text at 390px — visible in testing, hence the change to a control row beneath. The `≤479px` drag-line is hidden so there is only one set of controls.

**Verified live at 8 widths:**

| Width | Arrow | Position | Advances on click | Overflow |
|---|---|---|---|---|
| 360, 390, 480, 600, 768, 1023 | 30×30 visible | below card | yes | none |
| 1024, 1440 | 30×30 visible | at card sides (unchanged) | yes | none |

`.ti-prev` being hidden on the first slide is Trustindex's own behaviour, not a fault — it appears once you advance.

---

# Re-verification — all 11 pages, mobile and tablet

Run after the sticky column, card links, hero overlay, menu fix, lightbox and carousel work.

## Sweep: 11 pages × 9 widths (320–1920) = 99 combinations
**0 horizontal overflow · 0 JavaScript errors · 0 failed requests.**
Two recurring non-faults, both previously identified: the gallery lightbox's `<img>` with no `src` until a photo opens (9 rows), and the 10px "FINISHED COLOUR" label on /services/ (9 rows).

## Correction to the earlier audit
The first audit judged overflow with `scrollWidth > clientWidth`. **That test is blind on this site**, because `body` carries `overflow-x: clip` — content can overrun the viewport, be cut off, and still report no overflow. A stricter pass was run that measures every content-bearing element's box against the viewport and ignores clipping.

Result: **no genuine clipped overflow on any page.** Every hit was decorative and intentional — the header van cutout (`ppx-van`, deliberately offset left), the keyword marquee tracks, the Trustindex carousel track, and the gallery's fanned photo cluster, each clipped by its own container by design.

## Functional checks, 11 pages × 390px and 768px = 22 combinations
| Check | Result |
|---|---|
| Hamburger opens, 5 items, 0 dead links | pass, 22/22 |
| Menu item colour on tap (the white-on-white bug) | pass, 22/22 |
| Footer: 18 links, 0 dead | pass, 22/22 |
| Homepage carousel arrow 30×30 with chevron inside | pass, both widths |
| Gallery lightbox opens (`1 / 14`) and closes on Esc | pass, both widths |
| Service pages: 4/4 cross-link cards linked | pass, 10/10 |
| Sticky before/after column reverts to `static` | pass on all three B/A pages |

## Known and unchanged
- **Header logo still squashed** (39% at ≤349px) — awaiting a decision on the trade-off.
- **Tap targets below 24×24** — footer links 21px, breadcrumb 18px, FAQ titles 16px.
- **Homepage Google Maps embed cannot be verified from this container**: `www.google.com` and `maps.google.com` are blocked by the build environment's network policy, so the iframe renders blank here regardless of its state. The iframe element itself measures correctly (359×480 at 411px, no stray width/height attributes, `loading="lazy"`).

---

# About page — three mobile layout fixes

All three were real and are now live. Scoped to `max-width:767px`; tablet and desktop are untouched.

### 1. Credibility strip collapsed to one column
`.pp2-cred` is a grid: 4 columns at desktop, `1fr 1fr` at ≤1024px, but **`1fr` at ≤767px** — so the four trust points stacked into a 586px blue slab. Mobile now uses the same 2×2 as tablet.

| Width | Before | After |
|---|---|---|
| 320 | 1 col, 586px | 2 cols (144px), 376px |
| 390 | 1 col, 586px | 2 cols (179px), 354px |
| 430 | 1 col, 586px | 2 cols (199px), 314px |

### 2. Hero crop put Brodie's face behind the headline
`.pp2-ahero-img img` used `object-position:50% 18%`. On mobile the image goes full width at 45% opacity, so the face sat centred — directly behind "One painter. / Every job." (H1 spans 26–276px of 390).

Two changes were needed. Re-cropping to `72% 8%` moved the face right and up, but his chin was still behind the headline and pills. The text block now also starts lower: `.pp2-hero .pp2-hero-c` padding-top goes from **72px to 142px** below 768px, which puts the face entirely above the text.

| Width | H1 top before | H1 top after | Hero height |
|---|---|---|---|
| 320 | 313px | 383px | 823px |
| 390 | 292px | 362px | 802px |
| 430 | 292px | 362px | 802px |

Tablet and desktop keep their own 96px padding and are untouched. Three padding values were rendered side by side (72 / 142 / 182px) and 142px was chosen as the smallest that fully clears the face.

### 3. "Where it's won" photo card was too short
`.pp2-bt-photo` measured only **210px** tall on mobile, so the gold badge, heading and two lines of body were crammed into the bottom — over the brightest part of the photo, where the white heading was hard to read. Now `min-height:300px`, and the scrim gradient starts at 22% instead of 40% so the text has something dark under it. More of the photo is visible and the text is legible.

## Verified after
320 / 390 / 430 / 768 / 1024 / 1440 — fixes apply only below 768px, desktop and tablet values unchanged (`50% 18%` crop, 210px and 478px photo card, 2-col and 4-col strip), no horizontal overflow, no JavaScript errors at any width.

## Note
The photo card is also 210px at 768–1024px, but at that width it is 720px wide so the text has ample horizontal room and does not crowd. Left as designed.

## Correction recorded
An earlier reply stated that nothing on the About page was broken and that the three items were by design. That was wrong on all three counts above. What **was** correct: the page matches the approved brand-kit design heading-for-heading, the trust card gutters are symmetric (16px each side), and the five story photos are a crossfade stack that shares one box at every width including desktop — not a mobile collapse.
