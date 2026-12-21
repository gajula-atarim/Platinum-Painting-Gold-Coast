"""Generate Elementor JSON for the five service inner pages from the approved
brand-kit designs (services-*.html). Reuses the helpers and ppx-* classes from
pages.py; new styles live in service-pages.css.
Output: design/elementor-build/pages/service-<slug>.json
"""
import json, os
from pages import (nid, px, gap, con, section, w, heading, text, btn, html,
                   img, ticks, head_block, cta, W, U)

M = {  # media id -> uploaded file name
    342: "ppx-gal-living.jpg", 334: "ppx-gal-riverfront-home.jpg", 322: "ppx-waterfront-home.jpg",
    450: "ppx-ba-hall-before.jpg", 451: "ppx-ba-hall-after.jpg", 353: "ppx-gal-vet-clinic.jpg",
    344: "ppx-gal-roof3-after.jpg", 351: "ppx-gal-jetty.jpg", 453: "ppx-ba-render-after.jpg",
    319: "ppx-commercial-units.jpg", 320: "ppx-commercial-unit2.jpg", 352: "ppx-gal-industrial.jpg",
    335: "ppx-gal-canal-homes.jpg", 345: "ppx-gal-roof4.jpg", 343: "ppx-gal-roof3-before.jpg",
    323: "ppx-timber-alfresco.jpg", 324: "ppx-timber-boardwalk.jpg", 348: "ppx-gal-front-door.jpg",
    350: "ppx-gal-bifolds.jpg", 349: "ppx-gal-timber-ceiling.jpg", 336: "ppx-gal-curved-home.jpg",
    347: "ppx-gal-render-prep.jpg", 452: "ppx-ba-render-before.jpg", 333: "ppx-gal-entry-home.jpg",
}


def im(i, cls="", size="large", alt=None):
    return img(i, M[i], cls, size)


QUOTE_URL = "/testimonials/"
GALLERY_URL = "/gallery/"
QUOTE_CTA = "/contact-us/#quote"


# ------------------------------------------------------------------ blocks
def crumb(label):
    return html('<nav class="ppx-crumb" aria-label="Breadcrumb"><a href="/">Home</a>'
                '<span aria-hidden="true">/</span><a href="/services/">Services</a>'
                f'<span aria-hidden="true">/</span><span aria-current="page">{label}</span></nav>')


def pills(items):
    return con([heading(t, "ppx-spill", "p") for t in items],
               css_classes="ppx-spills", flex_direction="row", flex_wrap="wrap", flex_gap=gap(10))


def ratebox():
    return con([
        heading("5.0", "ppx-rate-n", "p"),
        con([w("star-rating", "ppx-rate-s", rating=5, star_style="star_fontawesome",
               unmarked_star_style="solid", stars_align="left"),
             text("<p>34 Google reviews</p>", "ppx-rate-t")], flex_gap=gap(2)),
    ], css_classes="ppx-ratebox", flex_direction="row", flex_align_items="center", flex_gap=gap(12))


def hero(num, eyebrow, h1_html, lead, pill_items, crumb_label, bg_id, side_id):
    left = con([crumb(crumb_label), heading(eyebrow, "ppx-eyebrow", "p"),
                heading(h1_html, "ppx-h1 ppx-h1--page", "h1"),
                text(f"<p>{lead}</p>", "ppx-lead"), pills(pill_items),
                con([btn("Get a free quote →", QUOTE_CTA, "ppx-btn"),
                     btn("Call Brodie · 0402 744 737", "tel:0402744737", "ppx-btn ppx-btn--ghost")],
                    flex_direction="row", flex_wrap="wrap", flex_gap=gap(12))],
               flex_gap=gap(16), width=W(56), width_mobile=W(100))
    right = con([im(side_id, "ppx-shero-img"), ratebox()],
                css_classes="ppx-shero-media", flex_gap=gap(0),
                width={"unit": "px", "size": 360, "sizes": []}, width_mobile=W(100))
    return section([
        heading(num, "ppx-bignum", "p"),
        con([left, right], flex_direction="row", flex_wrap="wrap", flex_align_items="center",
            flex_justify_content="space-between", flex_gap=gap(48)),
    ], cls="ppx-shero ppx-dark e-no-lazyload", pad=(110, 124), padm=(84, 72),
        background_background="classic",
        background_image={"id": bg_id, "url": U + M[bg_id], "source": "library"},
        background_position="center center", background_size="cover",
        background_overlay_background="gradient",
        background_overlay_color="rgba(10,10,10,0.96)", background_overlay_color_stop={"unit": "%", "size": 12, "sizes": []},
        background_overlay_color_b="rgba(20,71,138,0.25)", background_overlay_color_b_stop={"unit": "%", "size": 100, "sizes": []},
        background_overlay_gradient_type="linear", background_overlay_gradient_angle={"unit": "deg", "size": 100, "sizes": []},
        background_overlay_opacity={"unit": "px", "size": 1, "sizes": []})


def marquee(words):
    run = "".join(f'<span>{t}</span><span aria-hidden="true">✦</span>' for t in words)
    return section([html(f'<div class="ppx-smarq" aria-hidden="true"><div class="ppx-smarq-t">{run}{run}{run}</div></div>')],
                   cls="ppx-smarq-s", pad=(0, 0), padm=(0, 0),
                   content_width="full", boxed_width={"unit": "%", "size": 100, "sizes": []})


def included(h2, lead, media_id, badge, cards):
    def card(n, t, d):
        return con([con([heading(n, "ppx-ic-n", "p")], css_classes="ppx-ic-b", flex_gap=gap(0)),
                    con([heading(t, "ppx-ic-t", "h3"), text(f"<p>{d}</p>", "ppx-ic-d")], flex_gap=gap(6))],
                   css_classes="ppx-ic", flex_direction="row", flex_align_items="flex-start", flex_gap=gap(16),
                   padding=px(22, 24, 22, 24))
    return section([
        con([
            con([heading("What's included", "ppx-eyebrow", "p"), heading(h2),
                 text(f"<p>{lead}</p>", "ppx-body ppx-lead--light")],
                flex_gap=gap(14), width=W(100)),
        ], margin=px(0, 0, 44, 0), margin_mobile=px(0, 0, 26, 0)),
        con([
            con([im(media_id, "ppx-ic-img"), heading(badge, "ppx-mediacap", "p")],
                css_classes="ppx-ic-media", flex_gap=gap(0), width=W(42), width_mobile=W(100)),
            con([card(*c) for c in cards], css_classes="ppx-ic-list", flex_gap=gap(14),
                width=W(54), width_mobile=W(100)),
        ], flex_direction="row", flex_wrap="wrap", flex_align_items="flex-start",
            flex_justify_content="space-between", flex_gap=gap(44)),
    ], cls="ppx-dots")


def beforeafter(h2, lead, checks, before_id, after_id, cap_a, cap_b):
    ui = ('<div class="ppx-sba-ui"><span class="ppx-sba-h" aria-hidden="true">⟷</span>'
          '<span class="ppx-sba-l ppx-sba-l--b">BEFORE</span>'
          '<span class="ppx-sba-l ppx-sba-l--a">AFTER</span>'
          f'<span class="ppx-sba-c">{cap_a}<em>{cap_b}</em></span></div>'
          '<script>(function(){document.querySelectorAll(".ppx-sba").forEach(function(r){if(r.dataset.ba)return;r.dataset.ba=1;'
          'function s(x){var b=r.getBoundingClientRect();r.style.setProperty("--p",Math.min(100,Math.max(0,(x-b.left)/b.width*100))+"%")}'
          'var d=false;r.addEventListener("pointerdown",function(e){d=true;s(e.clientX)});'
          'r.addEventListener("pointermove",function(e){if(d||matchMedia("(hover:hover)").matches)s(e.clientX)});'
          'window.addEventListener("pointerup",function(){d=false});});})();</script>')
    return section([con([
        con([heading("Before &amp; after", "ppx-eyebrow", "p"), heading(h2),
             text(f"<p>{lead}</p>", "ppx-body ppx-lead--light"), ticks(checks),
             btn("See more in the gallery →", GALLERY_URL, "ppx-btn ppx-btn--line")],
            css_classes="ppx-sbtext", flex_gap=gap(18), width=W(42), width_mobile=W(100)),
        con([im(before_id, "ppx-sba-b"), im(after_id, "ppx-sba-a"), html(ui)],
            css_classes="ppx-sba", flex_gap=gap(0), width=W(52), width_mobile=W(100)),
    ], flex_direction="row", flex_wrap="wrap", flex_align_items="flex-start",
        flex_justify_content="space-between", flex_gap=gap(48))], cls="ppx-glow")


def strip(eyebrow, h2, lead, shots):
    return section([
        con([heading(eyebrow, "ppx-eyebrow", "p"), heading(h2), text(f"<p>{lead}</p>", "ppx-body ppx-lead--light")],
            flex_gap=gap(14), margin=px(0, 0, 40, 0), margin_mobile=px(0, 0, 24, 0)),
        con([con([im(i, "ppx-st-img"), heading(cap, "ppx-st-cap", "p")],
                 css_classes="ppx-st", flex_gap=gap(0), width=W(18.5), width_tablet=W(31.5), width_mobile=W(47))
             for i, cap in shots],
            flex_direction="row", flex_wrap="wrap", flex_gap=gap(16)),
    ], cls="ppx-glow")


def process(h2, steps):
    return section([
        con([con([heading("How it works", "ppx-eyebrow", "p"), heading(h2)], flex_gap=gap(12),
                 width=W(52), width_mobile=W(100)),
             text("<p>Free on-site inspection and a written, itemised quote within 24 hours. "
                  "Brodie runs every job himself.</p>", "ppx-lead"),
             ],
            flex_direction="row", flex_wrap="wrap", flex_align_items="flex-end",
            flex_justify_content="space-between", flex_gap=gap(28),
            margin=px(0, 0, 48, 0), margin_mobile=px(0, 0, 28, 0)),
        con([con([heading(n, "ppx-step-n", "p"), heading(t, "ppx-step-t", "h3"), text(f"<p>{d}</p>", "ppx-step-d")],
                 css_classes="ppx-step", flex_gap=gap(10), width=W(23.5), width_tablet=W(48), width_mobile=W(100),
                 padding=px(28, 24, 28, 24))
             for n, t, d in steps],
            flex_direction="row", flex_wrap="wrap", flex_justify_content="space-between", flex_gap=gap(20)),
    ], cls="ppx-dark", background_background="classic", background_color="#0A0A0A")


def review(media_id, quote, name, meta, initial):
    return section([con([
        con([im(media_id, "ppx-rv-img")], width=W(38), width_mobile=W(100)),
        con([heading("”", "ppx-rv-q", "p"),
             w("star-rating", "ppx-rv-s", rating=5, star_style="star_fontawesome",
               unmarked_star_style="solid", stars_align="left"),
             text(f"<p>{quote}</p>", "ppx-rv-t"),
             con([heading(initial, "ppx-rv-av", "p"),
                  con([heading(name, "ppx-rv-n", "p"), text(f"<p>{meta}</p>", "ppx-rv-m")], flex_gap=gap(2))],
                 flex_direction="row", flex_align_items="center", flex_gap=gap(12)),
             btn("Read all 34 reviews →", QUOTE_URL, "ppx-btn ppx-btn--line")],
            flex_gap=gap(16), width=W(56), width_mobile=W(100)),
    ], css_classes="ppx-rv", flex_direction="row", flex_wrap="wrap", flex_align_items="center",
        flex_justify_content="space-between", flex_gap=gap(44),
        padding=px(36, 40, 36, 40), padding_mobile=px(24, 20, 24, 20))], pad=(40, 40), padm=(28, 28))


def faq(h2, items):
    return section([
        con([
            con([heading("FAQ", "ppx-eyebrow", "p"), heading(h2),
                 text("<p>Anything else, ask Brodie directly.</p>", "ppx-body ppx-lead--light"),
                 btn("0402 744 737", "tel:0402744737", "ppx-btn ppx-btn--line")],
                flex_gap=gap(14), width=W(34), width_mobile=W(100)),
            con([w("toggle", "ppx-faq", tabs=[{"_id": nid(), "tab_title": q, "tab_content": f"<p>{a}</p>"} for q, a in items],
                   selected_icon={"value": "fas fa-plus", "library": "fa-solid"},
                   selected_active_icon={"value": "fas fa-minus", "library": "fa-solid"})],
                width=W(60), width_mobile=W(100)),
        ], flex_direction="row", flex_wrap="wrap", flex_align_items="flex-start",
            flex_justify_content="space-between", flex_gap=gap(44)),
    ], cls="ppx-glow")


def more(current):
    cards = [(n, t, slug, i) for n, t, slug, i in ALL_LINKS if slug != current]
    return section([
        con([con([heading("More services", "ppx-eyebrow", "p"), heading("While we're <em>there.</em>")],
                 flex_gap=gap(12), width=W(60), width_mobile=W(100)),
             btn("All services →", "/services/", "ppx-btn ppx-btn--line")],
            flex_direction="row", flex_wrap="wrap", flex_align_items="flex-end",
            flex_justify_content="space-between", flex_gap=gap(24),
            margin=px(0, 0, 36, 0), margin_mobile=px(0, 0, 24, 0)),
        con([con([w("image", "ppx-mo-img",
                    image={"id": i, "url": U + M[i], "source": "library"}, image_size="large",
                    link_to="custom", link={"url": f"/services/{slug}/", "is_external": "", "nofollow": ""}),
                  con([heading(n, "ppx-mo-n", "p"),
                       w("heading", "ppx-mo-t", title=t, header_size="h3",
                         link={"url": f"/services/{slug}/", "is_external": "", "nofollow": ""})],
                      css_classes="ppx-mo-c", flex_gap=gap(6))],
                 css_classes="ppx-mo", flex_gap=gap(0), width=W(23.5), width_tablet=W(48), width_mobile=W(100))
             for n, t, slug, i in cards],
            flex_direction="row", flex_wrap="wrap", flex_justify_content="space-between", flex_gap=gap(20)),
    ], cls="ppx-dots")


ALL_LINKS = [
    ("01", "Interior &amp; exterior painting", "interior-exterior-painting", 333),
    ("02", "Commercial &amp; strata painting", "commercial-strata-painting", 353),
    ("03", "Roof restorations", "roof-restorations", 344),
    ("04", "Timber restorations", "timber-restorations", 351),
    ("05", "Render coatings", "render-coatings", 453),
]


# ------------------------------------------------------------------ pages
interior = [
    hero("01", "Service 01 · Residential", "Interior &amp; exterior <em>painting.</em>",
         "Full repaints for houses, townhouses and units across the Gold Coast and Northern NSW. Proper preparation first, so the finish looks sharp on day one and keeps protecting for years.",
         ["Houses &amp; townhouses", "Units", "Low-odour interiors", "Coastal-rated exteriors"],
         "Interior &amp; exterior painting", 334, 342),
    marquee(["WALLS &amp; CEILINGS", "DOORS &amp; TRIMS", "FEATURE WALLS", "WEATHERBOARD", "RENDER &amp; BRICK", "FASCIA &amp; EAVES"]),
    included("Inside and out, <em>done properly.</em>",
             "Every surface is cleaned, repaired and primed before a drop of topcoat goes on. That is what makes a repaint last in Gold Coast sun and salt air.",
             322, "Brodie's work — waterfront home, full exterior repaint",
             [("01", "Walls, ceilings &amp; skirting", "Crisp cut-in lines and an even, durable finish room by room."),
              ("02", "Doors, trims &amp; windows", "Sanded, filled and finished in hard-wearing enamel."),
              ("03", "Feature walls &amp; panelling", "Wainscoting, VJ panels and accent walls finished cleanly."),
              ("04", "Weatherboard, render &amp; brick", "Exterior systems matched to each surface."),
              ("05", "Coastal-rated systems", "Premium Dulux products made for UV and salt air."),
              ("06", "Furniture &amp; floors protected", "Everything covered, masked and cleaned up each day.")]),
    beforeafter("Same hallway, <em>new life.</em>",
                "Tired walls and scuffed trims turned into a clean, bright finish. Drag the handle to compare.",
                ["Patching and sanding before paint", "Trims and doors re-enamelled", "Low-odour interior system"],
                450, 451, "Hallway ", "repaint"),
    process("From quote to <em>final coat.</em>",
            [("1", "Inspect &amp; quote", "Brodie walks the house with you and sends a written, itemised quote within 24 hours."),
             ("2", "Protect &amp; prepare", "Floors and furniture covered, then cleaning, patching, sanding and filling."),
             ("3", "Prime &amp; paint", "Surface-matched primers, then premium topcoats applied to spec."),
             ("4", "Walkthrough", "We check every room with you and touch up anything before we leave.")]),
    review(342, "Nothing was too much trouble for Brodie! He was so flexible and personable as well as professional, meticulous and trustworthy. I am very happy with the interior paintwork that he completed for me.",
           "Caitlin Dawes", "31/05/2025 · Google review", "C"),
    faq("House painting <em>questions.</em>",
        [("Do I need to move out while you paint?", "Usually not. We work room by room, use low-odour interior paints and clean up at the end of each day so you can keep living at home."),
         ("How long does a full repaint take?", "Most interior repaints run three to five days, and a full exterior about a week, depending on the size of the house and the weather. Your quote gives you a firm timeframe before we start."),
         ("Do you paint inside and outside in one job?", "Yes, and it usually works out cheaper than booking them separately. We stage the work so you always have rooms you can live in."),
         ("Do you help with colours?", "Yes. We'll talk through schemes and finishes that suit your home and the coastal light when we quote, and can arrange sample pots before you commit.")]),
    more("interior-exterior-painting"),
    cta(),
]

commercial = [
    hero("02", "Service 02 · Commercial", "Commercial &amp; strata <em>painting.</em>",
         "Offices, retail, industrial units, strata and body corporate complexes. We plan around trading hours and residents, with after-hours and weekend work to keep disruption low.",
         ["Strata &amp; body corporate", "Retail &amp; offices", "Industrial units", "After-hours available"],
         "Commercial &amp; strata", 319, 353),
    marquee(["STRATA COMPLEXES", "BODY CORPORATE", "MEDICAL CLINICS", "SHOPFRONTS", "WAREHOUSES", "PROTECTIVE COATINGS"]),
    included("Built around <em>your business.</em>",
             "Clear scheduling, a tidy site and a finish that holds up to foot traffic and the weather, with one point of contact from quote to handover.",
             320, "Brodie's work — two-storey commercial units, full repaint",
             [("01", "Industrial &amp; warehouse units", "Tilt-panel, block and metal cladding repaints."),
              ("02", "Shopfronts, offices &amp; clinics", "Fresh, professional finishes for customer-facing spaces."),
              ("03", "Strata &amp; body corporate", "Repaint programs planned around residents."),
              ("04", "After-hours &amp; weekends", "Work scheduled to keep trading going."),
              ("05", "Protective coatings", "Hard-wearing systems for high-traffic areas."),
              ("06", "Clear scope &amp; scheduling", "Itemised quotes and site-safety planning.")]),
    strip("Recent commercial work", "Sites we have <em>looked after.</em>",
          "From vet clinics to industrial units and multi-storey complexes, all painted by Brodie and the team.",
          [(319, "Unit complex"), (353, "Vet clinic"), (352, "Industrial building"),
           (320, "Two-storey units"), (335, "Multi-home repaint")]),
    process("Planned around <em>your site.</em>",
            [("1", "Site walk &amp; scope", "We inspect the site, agree access and send a written, itemised quote within 24 hours."),
             ("2", "Schedule", "Work planned around trading hours, tenants and residents."),
             ("3", "Prepare &amp; coat", "Safe, tidy site with the right system for each surface."),
             ("4", "Handover", "Final inspection with you or the strata manager before sign-off.")]),
    review(353, "Brodie painted our clinic build both inside and out. He did a great job, was always on time and we would highly recommend him.",
           "Mermaid Vet", "01/12/2026 · Google review", "M"),
    faq("Commercial <em>questions.</em>",
        [("Can you work after hours or on weekends?", "Yes. We plan commercial and strata work around trading hours and residents, including after-hours and weekend work where needed."),
         ("Do you work with strata managers and body corporates?", "Regularly. We provide itemised quotes and scopes you can take to a committee meeting, and keep one point of contact from quote through to handover."),
         ("Can you quote multi-stage repaint programs?", "Yes. Larger complexes are often best done in stages across budgets or financial years, and we'll quote each stage separately so you can plan ahead."),
         ("Are you licensed and insured?", "Yes. QBCC licence 15250110, BLD/LIC 282916, and full public liability insurance. Certificates are available on request for your records.")]),
    more("commercial-strata-painting"),
    cta(),
]

roof = [
    hero("03", "Service 03 · Roofs", "Roof <em>restorations.</em>",
         "Clean, repair and re-coat concrete, terracotta and metal roofs for a fraction of the cost of replacement. A restored roof seals out water and looks new again.",
         ["Concrete tile", "Terracotta", "Metal roofs", "Colour changes"],
         "Roof restorations", 345, 344),
    marquee(["HIGH-PRESSURE CLEAN", "RE-BEDDING", "RE-POINTING", "TILE REPLACEMENT", "PRIMER &amp; MEMBRANE", "COLOUR CHANGE"]),
    included("A full restoration, <em>not a paint job.</em>",
             "The coating is only as good as what sits under it. Every roof is cleaned, repaired and sealed before the colour goes on.",
             344, "Brodie's work — tile roof re-coated in charcoal",
             [("01", "High-pressure cleaning", "Moss, lichen and loose coating removed."),
              ("02", "Re-bedding &amp; re-pointing", "Ridge capping secured and re-pointed."),
              ("03", "Broken tile replacement", "Cracked and broken tiles swapped out."),
              ("04", "Primer &amp; membrane coats", "Sealer then flexible membrane topcoats."),
              ("05", "Colour change", "For example, terracotta to charcoal."),
              ("06", "Weathertight finish", "Sealed against water and summer storms.")]),
    beforeafter("Terracotta to <em>charcoal.</em>",
                "A faded terracotta roof cleaned, repaired and re-coated in a modern charcoal.",
                ["Cleaned and repaired first", "Primer plus membrane coats", "Colour changed in one job"],
                343, 344, "Terracotta → ", "charcoal"),
    process("How a roof <em>comes back.</em>",
            [("1", "Roof inspection", "We check tiles, capping and valleys, then quote within 24 hours."),
             ("2", "Clean &amp; repair", "High-pressure clean, re-bed, re-point and replace broken tiles."),
             ("3", "Seal &amp; prime", "Primer or sealer matched to the roof material."),
             ("4", "Membrane coats", "Flexible topcoats in your chosen colour.")]),
    review(345, "Brodie from Platinum Painting delivered a top quality service and outcome. He was professional, always on time, customer centric and meticulous in his approach.",
           "Tony Richter", "20/01/2025 · Google review", "T"),
    faq("Roof <em>questions.</em>",
        [("Is restoring cheaper than replacing a roof?", "In most cases, yes. A restoration costs a fraction of a new roof and, when the tiles are sound, gives you a weathertight, like-new finish."),
         ("Which roofs can you restore?", "Concrete tile, terracotta and metal roofs. If the tiles or sheets are sound a restoration will bring them back; if they are past it, we'll tell you straight."),
         ("Can I change my roof colour?", "Yes. A restoration is the easiest time to change colour, for example terracotta to charcoal, and the membrane comes in a full range of shades."),
         ("What happens if it rains?", "We watch the forecast and only coat when there is a clear enough window. If weather moves in mid-job the roof is left sealed and watertight until we are back.")]),
    more("roof-restorations"),
    cta(),
]

timber = [
    hero("04", "Service 04 · Timber", "Timber <em>restorations.</em>",
         "Exterior and interior timber sanded, stained and sealed so it is protected from sun and rain. Decks, doors, windows, pergolas and lined ceilings brought back to life.",
         ["Decks &amp; boardwalks", "Front doors", "Windows &amp; bifolds", "Pergolas &amp; ceilings"],
         "Timber restorations", 323, 351),
    marquee(["DECKS", "BOARDWALKS", "FRONT DOORS", "ROLLER DOORS", "BIFOLDS", "PERGOLAS", "LINED CEILINGS"]),
    included("Timber that looks <em>cared for.</em>",
             "Grey, weathered timber sanded back to fresh grain, then stained and sealed to stand up to the Gold Coast sun. (We don't refinish furniture.)",
             324, "Brodie's work — timber boardwalk, sanded and sealed",
             [("01", "Decks, patios &amp; boardwalks", "Cleaned, sanded and oiled or stained."),
              ("02", "Front &amp; roller doors", "Stripped back and refinished."),
              ("03", "Windows &amp; bifolds", "Timber frames sanded and sealed."),
              ("04", "Posts, pergolas &amp; ceilings", "Lined ceilings and pergolas refreshed."),
              ("05", "UV protection", "Coatings chosen for harsh sun."),
              ("06", "Water protection", "Sealed against rain and moisture.")]),
    strip("Recent timber work", "Grain you can <em>see again.</em>",
          "Photos from Brodie's own timber jobs. More before and after shots are coming from the client.",
          [(323, "Alfresco"), (351, "Jetty"), (348, "Front door"), (350, "Bifolds"), (349, "Lined ceiling")]),
    process("Back to <em>fresh grain.</em>",
            [("1", "Inspect &amp; quote", "We check the timber condition and send a quote within 24 hours."),
             ("2", "Clean &amp; sand", "Old coatings and grey weathering removed."),
             ("3", "Stain", "Colour and tone chosen with you."),
             ("4", "Seal", "Protective coats against sun and rain.")]),
    review(323, "Every detail was carefully attended to, and the finished product looks absolutely stunning.",
           "Regan McGuigan", "22/11/2024 · outdoor area · Google review", "R"),
    faq("Timber <em>questions.</em>",
        [("Do you refinish furniture?", "No. We restore timber that is part of the home, such as decks, doors, windows, pergolas and lined ceilings, but we don't refinish furniture."),
         ("Stain or paint, which is better?", "Stain lets the grain show and wears back gradually, so it is easier to re-coat. Paint hides the grain but covers damaged timber better. We'll recommend one when we look at the job."),
         ("How often should a deck be re-coated?", "On the Gold Coast a deck in full sun usually wants a fresh coat every one to two years. Shaded or covered timber lasts longer."),
         ("Can you match an existing colour?", "Usually, yes. We can match an existing stain or tone closely, and will do a test patch on your timber so you can see it before the whole job goes ahead.")]),
    more("timber-restorations"),
    cta(),
]

render = [
    hero("05", "Service 05 · Render", "Render <em>coatings.</em>",
         "Flexible, breathable render coatings that bridge hairline cracks and keep walls weathertight, plus repairs to patchy or blown render before coating.",
         ["Cement &amp; acrylic render", "Brick &amp; block", "Hebel", "Crack repairs"],
         "Render coatings", 336, 453),
    marquee(["CEMENT RENDER", "ACRYLIC RENDER", "BRICK &amp; BLOCK", "HEBEL", "CRACK REPAIRS", "TEXTURE COATS", "MEMBRANE COATS"]),
    included("Walls that stay <em>weathertight.</em>",
             "Patchy, cracked or blown render repaired first, then coated with a flexible system that moves with the wall instead of cracking.",
             347, "Brodie's work — render repairs prepared by hand",
             [("01", "Cement &amp; acrylic render", "Coating systems matched to the substrate."),
              ("02", "Brick, block &amp; Hebel", "Rendered or coated for a modern finish."),
              ("03", "Crack &amp; patch repairs", "Hairline cracks filled and bridged."),
              ("04", "Texture &amp; membrane coats", "Flexible, breathable finishes."),
              ("05", "Weatherproofing", "Keeps driving rain out of the wall."),
              ("06", "Colour refresh", "A whole new look for the house.")]),
    beforeafter("Patchy to <em>flawless.</em>",
                "Patchy render repaired and finished in a flexible membrane coating.",
                ["Blown render cut out and patched", "Cracks bridged by a flexible coat", "Even colour across the whole wall"],
                452, 453, "Render ", "membrane coat"),
    process("Fixed first, <em>then coated.</em>",
            [("1", "Inspect &amp; quote", "We tap-test the render and quote within 24 hours."),
             ("2", "Repair", "Cracks filled, blown render cut out and patched."),
             ("3", "Prime", "Sealer matched to the render type."),
             ("4", "Coat", "Flexible texture or membrane topcoats.")]),
    review(336, "We couldn't be happier with the job Brodie did painting the exterior of our house. His workmanship was outstanding, and the house honestly looks brand new!",
           "Glen Casey", "08/10/2026 · Google review", "G"),
    faq("Render <em>questions.</em>",
        [("Can you fix cracked render before painting?", "Yes. Cracks are filled and blown or patchy render is cut out and patched before any coating goes on."),
         ("What is a membrane coating?", "A thicker, flexible coating that stretches with the wall instead of cracking. It bridges hairline cracks and keeps driving rain out, where a standard paint would split again."),
         ("Can you coat brick or Hebel?", "Yes. Brick, block and Hebel can all be rendered or coated directly, depending on the look you are after and the condition of the surface."),
         ("Will the patches show through?", "Not when the repair is done properly. Patches are floated flush and sealed, and a texture or membrane coat evens out the surface so the wall reads as one colour.")]),
    more("render-coatings"),
    cta(),
]

PAGES = {
    "interior-exterior-painting": ("Interior &amp; Exterior Painting", interior),
    "commercial-strata-painting": ("Commercial &amp; Strata Painting", commercial),
    "roof-restorations": ("Roof Restorations", roof),
    "timber-restorations": ("Timber Restorations", timber),
    "render-coatings": ("Render Coatings", render),
}

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages")
    os.makedirs(out, exist_ok=True)
    for slug, (title, tree) in PAGES.items():
        p = os.path.join(out, "service-" + slug + ".json")
        with open(p, "w") as f:
            json.dump(tree, f, ensure_ascii=False)
        print(slug, len(json.dumps(tree)), "bytes")
