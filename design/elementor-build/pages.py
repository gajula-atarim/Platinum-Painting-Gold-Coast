"""Generate Elementor JSON for the inner pages (About, Services, Gallery,
Testimonials, Contact). Reuses the homepage ppx-* classes; new styles live
in pages.css. Output: design/elementor-build/pages/<slug>.json"""
import json, os, hashlib

U = "https://platinum-painting-gold-coast.wsdfy.com/wp-content/uploads/2026/12/"
_n = [0]


def nid(seed=""):
    _n[0] += 1
    return hashlib.md5(f"ppx{seed}{_n[0]}".encode()).hexdigest()[:7]


def px(t, r, b, l):
    return {"unit": "px", "top": str(t), "right": str(r), "bottom": str(b), "left": str(l), "isLinked": False}


def gap(n):
    return {"column": str(n), "row": str(n), "isLinked": True, "unit": "px", "size": n}


def con(children, inner=True, **s):
    base = {"content_width": "full", "flex_direction": "column"}
    base.update(s)
    return {"id": nid(), "elType": "container", "isInner": inner, "settings": base, "elements": children}


def section(children, cls="", eid=None, pad=(110, 110), padm=(56, 56), **s):
    st = {"content_width": "boxed", "boxed_width": {"unit": "px", "size": 1280, "sizes": []},
          "flex_direction": "column", "flex_gap": gap(0), "css_classes": ("ppx-page " + cls).strip(),
          "padding": px(pad[0], 40, pad[1], 40), "padding_mobile": px(padm[0], 16, padm[1], 16)}
    if eid:
        st["_element_id"] = eid
    st.update(s)
    return {"id": nid(), "elType": "container", "isInner": False, "settings": st, "elements": children}


def w(kind, cls="", **s):
    if cls:
        s["_css_classes"] = cls
    return {"id": nid(), "elType": "widget", "widgetType": kind, "settings": s, "elements": []}


def heading(t, cls="ppx-h2", tag="h2"):
    return w("heading", cls, title=t, header_size=tag)


def text(html, cls="ppx-body"):
    return w("text-editor", cls, editor=html)


def btn(t, url, cls="ppx-btn", ext=False):
    return w("button", cls, text=t, link={"url": url, "is_external": "on" if ext else "", "nofollow": ""})


def html(h, cls=""):
    return w("html", cls, html=h)


def img(id_, file, cls="", size="large"):
    return w("image", cls, image={"id": id_, "url": U + file, "source": "library"}, image_size=size)


def ticks(items, cls="ppx-checks"):
    return w("icon-list", cls, icon_list=[{"_id": nid(), "text": t, "selected_icon": {"value": "fas fa-check", "library": "fa-solid"}} for t in items])


def feat(icon, title, desc, cls="ppx-feat"):
    return w("icon-box", cls, selected_icon={"value": icon, "library": "fa-solid"}, title_text=title,
             description_text=desc, position="left", title_size="h3")


def head_block(eyebrow, h2, lead=None, center=False):
    kids = [heading(eyebrow, "ppx-eyebrow", "p"), heading(h2)]
    if lead:
        kids.append(text(f"<p>{lead}</p>"))
    return con(kids, flex_gap=gap(14), css_classes="ppx-head" + (" ppx-head--c" if center else ""),
               margin=px(0, 0, 44, 0), margin_mobile=px(0, 0, 28, 0))


def hero(title, lead, crumb, bg_id, bg_file, pos="center center"):
    return section([
        html(f'<nav class="ppx-crumb" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">{crumb}</span></nav>'),
        heading(title, "ppx-h1 ppx-h1--page", "h1"),
        text(f"<p>{lead}</p>", "ppx-lead"),
    ], cls="ppx-hero ppx-dark ppx-phero", pad=(190, 72), padm=(130, 44),
        flex_justify_content="flex-end", flex_gap=gap(18),
        min_height={"unit": "px", "size": 520, "sizes": []}, min_height_mobile={"unit": "px", "size": 420, "sizes": []},
        background_background="classic", background_image={"id": bg_id, "url": U + bg_file, "source": "library"},
        background_position=pos, background_size="cover",
        background_overlay_background="gradient", background_overlay_color="rgba(10,10,10,0.35)",
        background_overlay_color_b="rgba(10,10,10,0.88)", background_overlay_gradient_type="linear",
        background_overlay_gradient_angle={"unit": "deg", "size": 180, "sizes": []})


def cta(title="Ready to <em>protect your property?</em>", lead="Free on-site inspection and a written, itemised quote within 24 hours."):
    return section([con([
        con([heading(title), text(f"<p>{lead}</p>", "ppx-lead")], flex_gap=gap(14),
            width={"unit": "%", "size": 60, "sizes": []}, width_mobile={"unit": "%", "size": 100, "sizes": []}),
        con([btn("Get a free quote →", "/contact-us/#quote", "ppx-btn ppx-btn--white"),
             btn("0402 744 737", "tel:0402744737", "ppx-btn ppx-btn--ghost")],
            flex_direction="row", flex_wrap="wrap", flex_gap=gap(12)),
    ], css_classes="ppx-cta ppx-dark", flex_direction="row", flex_wrap="wrap", flex_align_items="center",
        flex_justify_content="space-between", flex_gap=gap(28),
        padding=px(52, 56, 52, 56), padding_mobile=px(32, 22, 32, 22))], cls="e-no-lazyload", pad=(24, 96), padm=(8, 56))


def stats():
    def st(n, suf, t):
        return con([w("counter", "", starting_number=0, ending_number=n, suffix=suf, title=t, duration=1600,
                      thousand_separator="yes", thousand_separator_char=",")],
                   css_classes="ppx-stat", width={"unit": "%", "size": 25, "sizes": []},
                   width_mobile={"unit": "%", "size": 50, "sizes": []},
                   padding=px(4, 28, 4, 28), padding_mobile=px(16, 14, 16, 14))
    return con([st(15, "+", "years on the tools"), st(1500, "+", "homes completed"),
                st(3, "", "generations of painters"), st(5, "-yr", "warranty on every job")],
               css_classes="ppx-stats", flex_direction="row", flex_wrap="wrap", flex_gap=gap(0),
               padding=px(24, 0, 24, 0), padding_mobile=px(0, 0, 0, 0))


W = lambda p: {"unit": "%", "size": p, "sizes": []}

# ---------------------------------------------------------------- ABOUT
about = [
    hero("About <em>Platinum.</em>", "A family owned Gold Coast painting business. Three generations of trade knowledge, and Brodie on every job.",
         "About us", 334, "ppx-gal-riverfront-home.jpg"),
    section([con([
        con([img(322, "ppx-waterfront-home.jpg", "ppx-aboutpic"),
             heading("Family owned &amp; operated", "ppx-badge", "p")],
            css_classes="ppx-aboutimg", width=W(46), width_mobile=W(100)),
        con([heading("About us", "ppx-eyebrow", "p"),
             heading("We don't just paint walls. <em>We protect what you've built.</em>"),
             text("<p>Platinum Painting is a family owned business with over 15 years of house painting experience and three generations of trade knowledge. We paint homes, businesses and strata buildings from the northern Gold Coast down into Northern NSW.</p>"
                  "<p>Painting is about more than looks. A quality paint system is a protective coating that helps every surface last longer against Gold Coast sun, salt air and storms, so every job starts with what the surface needs to last.</p>"),
             ticks(["Thorough surface preparation", "Premium Dulux coating systems", "Clean, tidy sites every day",
                    "Written, itemised quotes", "QBCC licensed and fully insured", "5-year warranty on workmanship"]),
             con([btn("Get a free quote →", "/contact-us/#quote"),
                  con([heading("Brodie Rogers", "ppx-sign", "p"), text("<p>Owner &amp; lead painter</p>", "ppx-sign-sub")],
                      flex_gap=gap(4))],
                 flex_direction="row", flex_wrap="wrap", flex_align_items="center", flex_gap=gap(24))],
            flex_gap=gap(20), width=W(48), width_mobile=W(100)),
    ], flex_direction="row", flex_wrap="wrap", flex_align_items="center", flex_justify_content="space-between", flex_gap=gap(56))],
        cls="ppx-dots ppx-ring"),
    section([stats()], pad=(0, 0), padm=(0, 8)),
    section([
        head_block("Why choose us", "When quality matters, <em>here's why we're chosen first.</em>",
                   "From the first inspection to the final walk-through, we treat your property with care and choose every product for how it will hold up on the coast.", True),
        con([con([feat(i, t, d)], css_classes="ppx-why", width=W(31.8), width_tablet=W(47.5), width_mobile=W(100),
                 padding=px(28, 26, 28, 26))
             for i, t, d in [
                 ("fas fa-shield-alt", "Protection first", "Coatings chosen to resist UV, salt air and summer storms."),
                 ("fas fa-paint-roller", "Prepared by hand", "Every surface cleaned, filled, sanded and primed before a drop of colour."),
                 ("fas fa-user-check", "Brodie on every job", "The owner on site, start to finish. No hand-offs, no surprises."),
                 ("fas fa-file-invoice-dollar", "Clear, written quotes", "Itemised quotes within 24 hours, listing each product and step."),
                 ("fas fa-broom", "Respect for your home", "Furniture covered, sites cleaned up daily, and on time."),
                 ("fas fa-award", "5-year warranty", "Workmanship and products backed for five years. QBCC 15250110."),
             ]], flex_direction="row", flex_wrap="wrap", flex_justify_content="center", flex_gap=gap(24)),
    ], cls="ppx-glow"),
    section([
        con([con([heading("Our process", "ppx-eyebrow", "p"), heading("Four steps to a <em>finish that lasts.</em>")],
                 flex_gap=gap(12), width=W(60), width_mobile=W(100)),
             btn("Book an inspection →", "/contact-us/#quote")],
            flex_direction="row", flex_wrap="wrap", flex_align_items="flex-end", flex_justify_content="space-between",
            flex_gap=gap(24), margin=px(0, 0, 48, 0), margin_mobile=px(0, 0, 28, 0)),
        con([con([heading(n, "ppx-step-n", "p"), heading(t, "ppx-step-t", "h3"), text(f"<p>{d}</p>", "ppx-step-d")],
                 css_classes="ppx-step", flex_gap=gap(10), width=W(23.5), width_tablet=W(48), width_mobile=W(100),
                 padding=px(28, 24, 28, 24))
             for n, t, d in [("01", "Inspect", "We check every surface on site and talk through colours, timing and budget."),
                             ("02", "Prepare", "Cleaning, repairs, sanding and filling. This is where a lasting finish is won."),
                             ("03", "Prime", "The right primer or sealer for each surface so the topcoat bonds and stays put."),
                             ("04", "Protect", "Premium topcoats applied to spec, then a final walk-through with you.")]],
            flex_direction="row", flex_wrap="wrap", flex_justify_content="space-between", flex_gap=gap(20)),
    ], cls="ppx-dark", background_background="classic", background_color="#0A0A0A"),
    cta(),
]

# ---------------------------------------------------------------- SERVICES
SV = [
    ("interior-exterior", "Interior &amp; exterior painting", "fas fa-home", 333, "ppx-gal-entry-home.jpg",
     "Full interior and exterior repaints for houses, townhouses and units. Every job starts with proper preparation, so the finish looks sharp on day one and keeps protecting for years.",
     ["Walls, ceilings, doors, trims and skirting", "Feature walls, wainscoting and panelling", "Weatherboard, render, brick and fascia exteriors",
      "Coastal-rated, low-odour premium Dulux systems"]),
    ("commercial", "Commercial &amp; strata painting", "fas fa-building", 319, "ppx-commercial-units.jpg",
     "Offices, retail, industrial units, strata and body corporate complexes. We plan around trading hours and residents, with after-hours and weekend work to keep disruption low.",
     ["Industrial and warehouse units", "Shopfronts, offices and medical clinics", "Strata and body corporate repaint programs",
      "Clear scheduling and site safety"]),
    ("roof-restorations", "Roof restorations", "fas fa-hard-hat", 344, "ppx-gal-roof3-after.jpg",
     "Clean, repair and re-coat concrete, terracotta and metal roofs for a fraction of the cost of replacement. A restored roof seals out water and looks new again.",
     ["High-pressure cleaning", "Re-bedding, re-pointing and broken tile replacement", "Primer and membrane roof coatings",
      "Colour change, e.g. terracotta to charcoal"]),
    ("timber-staining", "Timber staining", "fas fa-tree", 348, "ppx-gal-front-door.jpg",
     "Exterior and interior timber sanded, stained and sealed so it is protected from sun and rain. (We don't refinish furniture.)",
     ["Decks, patios and boardwalks", "Front doors and roller doors", "Timber windows and bifolds",
      "Posts, pergolas and lined ceilings"]),
    ("render-coatings", "Render coatings", "fas fa-layer-group", 321, "ppx-render-home.jpg",
     "Flexible, breathable render coatings that bridge hairline cracks and keep walls weathertight, plus repairs to patchy or blown render before coating.",
     ["Cement and acrylic render", "Brick, block and Hebel", "Crack and patch repairs", "Texture and membrane coatings"]),
]


def svc_row(i, s):
    slug, title, icon, iid, ifile, desc, items = s
    rev = i % 2 == 1
    return con([
        con([img(iid, ifile, "ppx-svc-img")], width=W(48), width_mobile=W(100)),
        con([w("icon", "ppx-svc-ico", selected_icon={"value": icon, "library": "fa-solid"}, align="left"),
             heading(title, "ppx-h3", "h2"), text(f"<p>{desc}</p>"), ticks(items),
             btn("Get a quote →", "/contact-us/#quote")],
            flex_gap=gap(18), width=W(46), width_mobile=W(100)),
    ], flex_direction="row-reverse" if rev else "row", flex_direction_mobile="column", flex_wrap="wrap",
        flex_align_items="center", flex_justify_content="space-between", flex_gap=gap(48),
        _element_id=slug, css_classes="ppx-svc-row", padding=px(44, 0, 44, 0), padding_mobile=px(28, 0, 28, 0))


FAQ = [
    ("Are your quotes free?", "Yes. Brodie comes out, looks at the job in person and sends a written, itemised quote within 24 hours."),
    ("Are you licensed and insured?", "Yes. We hold QBCC licence 15250110 and are fully insured. Every job is backed by a 5-year warranty on workmanship and products."),
    ("Which areas do you cover?", "The whole Gold Coast, from Ormeau to Coolangatta, plus the Scenic Rim and Northern NSW down to Byron Bay."),
    ("What paint do you use?", "Premium Dulux systems for most work, and specialist roof, render and timber coatings where the surface needs them."),
    ("Do I need to move out while you paint?", "Usually not. We plan rooms in stages, cover everything and clean up every day so you can keep living at home."),
    ("Do you help with colours?", "Yes. We can talk through colour schemes and finishes that suit your home and the coastal light when we quote."),
]

services = [
    hero("Our <em>services.</em>", "Interior and exterior painting, commercial and strata, roof restorations, timber staining and render coatings across the Gold Coast and Northern NSW.",
         "Services", 344, "ppx-gal-roof3-after.jpg"),
    section([
        head_block("What we do", "Five services, <em>one standard.</em>",
                   "Every job gets the same preparation, premium products and 5-year warranty, whatever the surface.", True),
        con([html("".join(f'<a class="ppx-jump" href="#{s[0]}">{s[1]}</a>' for s in SV), "ppx-jumps")],
            margin=px(0, 0, 20, 0)),
        *[svc_row(i, s) for i, s in enumerate(SV)],
    ], cls="ppx-dots", pad=(96, 96)),
    section([
        con([heading("Also available", "ppx-eyebrow", "p"), heading("Free colour <em>consultations.</em>"),
             text("<p>Not sure which colour or finish to choose? We will talk through schemes that suit your home, the coastal light and how each surface will wear.</p>")],
            flex_gap=gap(14), width=W(55), width_mobile=W(100)),
        btn("Book a consultation →", "/contact-us/#quote", "ppx-btn ppx-btn--white"),
    ], cls="ppx-dark ppx-band e-no-lazyload", pad=(64, 64), padm=(44, 44), flex_direction="row", flex_wrap="wrap",
        flex_align_items="center", flex_justify_content="space-between", flex_gap=gap(24)),
    section([
        head_block("FAQ", "Common <em>questions.</em>", None, True),
        w("toggle", "ppx-faq", tabs=[{"_id": nid(), "tab_title": q, "tab_content": f"<p>{a}</p>"} for q, a in FAQ],
          selected_icon={"value": "fas fa-plus", "library": "fa-solid"},
          selected_active_icon={"value": "fas fa-minus", "library": "fa-solid"}),
    ], cls="ppx-glow ppx-narrow"),
    cta(),
]

# ---------------------------------------------------------------- GALLERY
G = [  # (file, cat, caption, portrait)
    ("ppx-gal-riverfront-home.jpg", "exterior", "Riverfront home repaint", 0),
    ("ppx-gal-hallway.jpg", "interior", "Hallway &amp; wainscoting", 1),
    ("ppx-gal-roof3-after.jpg", "roof", "Tile roof, charcoal re-coat", 0),
    ("ppx-gal-front-door.jpg", "timber", "Stained front doors", 1),
    ("ppx-commercial-units.jpg", "commercial", "Industrial units", 0),
    ("ppx-render-home.jpg", "render", "Render recoat", 0),
    ("ppx-gal-columned-home.jpg", "exterior", "Columned entry", 1),
    ("ppx-gal-stair-void.jpg", "interior", "Stair void", 1),
    ("ppx-timber-alfresco.jpg", "timber", "Timber alfresco", 1),
    ("ppx-roof1-after.jpg", "roof", "Canal home roof", 0),
    ("ppx-gal-vet-clinic.jpg", "commercial", "Vet clinic exterior", 1),
    ("ppx-gal-render-before.jpg", "render", "Render before repair", 1),
    ("ppx-waterfront-home.jpg", "exterior", "Waterfront home", 0),
    ("ppx-gal-wainscot.jpg", "interior", "Panelled entry", 1),
    ("ppx-gal-jetty.jpg", "timber", "Marina jetty", 1),
    ("ppx-gal-roof3-before.jpg", "roof", "Roof before restoration", 1),
    ("ppx-commercial-unit2.jpg", "commercial", "Warehouse unit", 0),
    ("ppx-gal-render-prep.jpg", "render", "Render patched &amp; prepped", 1),
    ("ppx-gal-canal-homes.jpg", "exterior", "Canal-front homes", 0),
    ("ppx-gal-panel-wall.jpg", "interior", "Feature panel wall", 1),
    ("ppx-gal-bifolds.jpg", "timber", "Timber bifolds", 1),
    ("ppx-roof2-after.jpg", "roof", "Golf-course home roof", 0),
    ("ppx-gal-industrial.jpg", "commercial", "Industrial complex", 0),
    ("ppx-gal-curved-home.jpg", "exterior", "Curved render home", 1),
    ("ppx-gal-living.jpg", "interior", "Open-plan living", 1),
    ("ppx-gal-timber-ceiling.jpg", "timber", "Lined timber ceiling", 1),
    ("ppx-gal-roof4.jpg", "roof", "Roof mid-restoration", 1),
    ("ppx-gal-acreage-home.jpg", "exterior", "Patio &amp; exterior", 0),
    ("ppx-timber-boardwalk.jpg", "timber", "Boardwalk staining", 1),
]
CATS = [("all", "All work"), ("exterior", "Exterior"), ("interior", "Interior"), ("roof", "Roofs"),
        ("timber", "Timber"), ("render", "Render"), ("commercial", "Commercial")]


def med(f, portrait):
    # WordPress medium_large (768w) sizes for the uploaded originals
    base = f[:-4]
    if f in ("ppx-roof1-after.jpg", "ppx-roof2-after.jpg"):
        return U + f
    if f == "ppx-gal-hallway.jpg":  # 1106x1400 original
        return U + base + "-768x972.jpg"
    return U + base + ("-768x1024.jpg" if portrait else "-768x576.jpg")


gal_html = ('<div class="ppx-gal" data-ppx-gal>'
            '<div class="ppx-gal-f" role="toolbar" aria-label="Filter projects">' +
            "".join(f'<button type="button" data-f="{k}"{" aria-pressed=\"true\"" if k == "all" else " aria-pressed=\"false\""}>{v}</button>' for k, v in CATS) +
            '</div><div class="ppx-gal-g">' +
            "".join(f'<figure class="ppx-gi{" ppx-gi--t" if p else ""}" data-c="{c}"><a href="{U + f}" aria-label="Open photo: {cap}"><img src="{med(f, p)}" alt="{cap}" loading="lazy"></a><figcaption>{cap}</figcaption></figure>'
                    for f, c, cap, p in G) +
            '</div><div class="ppx-lb" hidden><button type="button" class="ppx-lb-x" aria-label="Close">&times;</button>'
            '<button type="button" class="ppx-lb-p" aria-label="Previous">&#8249;</button><img alt=""><button type="button" class="ppx-lb-n" aria-label="Next">&#8250;</button><p></p></div></div>'
            """<script>(function(){var r=document.querySelector('[data-ppx-gal]');if(!r||r.dataset.on)return;r.dataset.on=1;
var bs=r.querySelectorAll('.ppx-gal-f button'),fs=[].slice.call(r.querySelectorAll('.ppx-gi')),lb=r.querySelector('.ppx-lb'),li=lb.querySelector('img'),lc=lb.querySelector('p'),cur=0;
function vis(){return fs.filter(function(f){return !f.hidden})}
bs.forEach(function(b){b.addEventListener('click',function(){var k=b.dataset.f;bs.forEach(function(x){x.setAttribute('aria-pressed',x===b)});fs.forEach(function(f){f.hidden=!(k==='all'||f.dataset.c===k)})})});
function show(i){var v=vis();cur=(i+v.length)%v.length;var a=v[cur].querySelector('a');li.src=a.href;li.alt=a.querySelector('img').alt;lc.textContent=v[cur].querySelector('figcaption').textContent}
fs.forEach(function(f){f.querySelector('a').addEventListener('click',function(e){e.preventDefault();lb.hidden=false;document.body.style.overflow='hidden';show(vis().indexOf(f));lb.querySelector('.ppx-lb-x').focus()})});
function close(){lb.hidden=true;document.body.style.overflow=''}
lb.querySelector('.ppx-lb-x').onclick=close;lb.querySelector('.ppx-lb-p').onclick=function(){show(cur-1)};lb.querySelector('.ppx-lb-n').onclick=function(){show(cur+1)};
lb.addEventListener('click',function(e){if(e.target===lb)close()});
document.addEventListener('keydown',function(e){if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(cur-1);if(e.key==='ArrowRight')show(cur+1)});})();</script>""")

gallery = [
    hero("Our <em>work.</em>", "Real Platinum Painting jobs from around the Gold Coast. No stock photos. Filter by service to see the kind of job you are planning.",
         "Gallery", 335, "ppx-gal-canal-homes.jpg"),
    section([html(gal_html)], cls="ppx-glow", pad=(80, 100)),
    cta("Have a similar <em>job in mind?</em>", "Brodie will look at it in person and send a written quote within 24 hours."),
]

# ---------------------------------------------------------------- TESTIMONIALS
GBADGE = open(os.path.join(os.path.dirname(__file__), "google-badge.html")).read() if os.path.exists(
    os.path.join(os.path.dirname(__file__), "google-badge.html")) else ""
GBADGE = GBADGE.replace("ppx-render-after-150x150", "ppx-render-home-150x150")

testimonials = [
    hero("What our <em>clients say.</em>", "Rated 5.0 on Google by Gold Coast homeowners, businesses and strata managers.",
         "Testimonials", 337, "ppx-gal-acreage-home.jpg"),
    section([
        con([heading("Reviews", "ppx-eyebrow", "p"), heading("Gold Coast homeowners <em>say it best.</em>"),
             html(GBADGE, "ppx-gbadge-w")], flex_gap=gap(12), margin=px(0, 0, 40, 0)),
        w("shortcode", "ppx-gwidget", shortcode="[trustindex no-registration=google]"),
    ], pad=(96, 56)),
    section([con([
        con([heading("Worked with us?", "ppx-eyebrow", "p"), heading("Share your <em>experience.</em>"),
             text("<p>Your review helps other Gold Coast property owners choose with confidence. It only takes a minute.</p>")],
            flex_gap=gap(14), width=W(56), width_mobile=W(100)),
        con([btn("Review us on Google →", "https://maps.app.goo.gl/1aijpU1KQYtGxxbG6", "ppx-btn", True),
             btn("Review us on Facebook", "https://www.facebook.com/platinumpaintersgoldcoast/reviews", "ppx-btn ppx-btn--line", True)],
            flex_direction="row", flex_wrap="wrap", flex_gap=gap(12)),
    ], css_classes="ppx-share", flex_direction="row", flex_wrap="wrap", flex_align_items="center",
        flex_justify_content="space-between", flex_gap=gap(28), padding=px(48, 52, 48, 52), padding_mobile=px(30, 22, 30, 22))],
        cls="ppx-dots", pad=(40, 40)),
    cta(),
]

# ---------------------------------------------------------------- CONTACT
CARDS = [("fas fa-phone-alt", "Call Brodie", "0402 744 737", "tel:0402744737"),
         ("fas fa-envelope", "Email us", "platinumpainting@outlook.com", "mailto:platinumpainting@outlook.com"),
         ("fas fa-map-marker-alt", "Service area", "Gold Coast &amp; Northern NSW", "#areas"),
         ("fas fa-certificate", "Licensed", "QBCC 15250110", "")]

AREAS = [("Northern Gold Coast", "Ormeau · Pimpama · Coomera · Hope Island · Helensvale · Oxenford"),
         ("Central", "Southport · Labrador · Surfers Paradise · Broadbeach · Nerang · Robina · Varsity Lakes"),
         ("Southern", "Burleigh Heads · Mudgeeraba · Palm Beach · Currumbin · Coolangatta"),
         ("Northern NSW &amp; Scenic Rim", "Tweed Heads · Kingscliff · Cabarita Beach · Byron Bay · Beaudesert")]

contact = [
    hero("Get in <em>touch.</em>", "Call, email or send us the details of your project. We'll book a free on-site inspection and send a written, itemised quote within 24 hours.",
         "Contact us", 322, "ppx-waterfront-home.jpg"),
    section([con([
        con([w("icon-box", "ppx-ccard", selected_icon={"value": i, "library": "fa-solid"}, title_text=t, description_text=d,
               position="top", title_size="h3", **({"link": {"url": u, "is_external": "", "nofollow": ""}} if u else {}))],
            width=W(23.5), width_tablet=W(48), width_mobile=W(100))
        for i, d, t, u in CARDS], flex_direction="row", flex_wrap="wrap", flex_justify_content="space-between", flex_gap=gap(20))],
        pad=(0, 0), padm=(0, 8), margin=px(-56, 0, 0, 0), z_index=2, css_classes="ppx-page ppx-ccards"),
    section([con([
        con([heading("Free on-site quote", "ppx-eyebrow", "p"), heading("Let's talk about <em>your place.</em>"),
             text("<p>Tell us about the job and we'll book a time to look in person. Your written, itemised quote arrives within 24 hours.</p>", "ppx-lead"),
             ticks(["No-obligation inspection", "Itemised quote within 24 hours", "5-year warranty on every job"], "ppx-checks ppx-checks--dark"),
             w("icon-box", "ppx-call", selected_icon={"value": "fas fa-phone-alt", "library": "fa-solid"}, title_text="0402 744 737",
               description_text="Or call Brodie", position="left", link={"url": "tel:0402744737", "is_external": "", "nofollow": ""})],
            flex_gap=gap(22), width=W(44), width_mobile=W(100)),
        w("shortcode", "ppx-cf7", shortcode='[contact-form-7 id="43" title="Homepage Quote Form"]',
          _element_width="initial", _element_custom_width=W(50), _element_width_mobile="initial", _element_custom_width_mobile=W(100)),
    ], css_classes="ppx-quote-card ppx-dark", flex_direction="row", flex_wrap="wrap", flex_justify_content="space-between",
        flex_gap=gap(48), padding=px(48, 64, 48, 64), padding_mobile=px(32, 20, 32, 20))], eid="quote", pad=(72, 40), padm=(40, 24)),
    section([con([
        con([heading("Service area", "ppx-eyebrow", "p"), heading("From Ormeau <em>to Byron Bay.</em>"),
             text("<p>All of the Gold Coast, out to the Scenic Rim and south into Northern NSW. Not sure if we cover your suburb? Give us a call.</p>"),
             *[con([heading(h, "", "h4"), text(f"<p>{t}</p>")], css_classes="ppx-area", flex_gap=gap(4)) for h, t in AREAS]],
            flex_gap=gap(18), width=W(44), width_mobile=W(100)),
        w("google_maps", "ppx-map", address="Robina QLD 4226, Australia", zoom={"unit": "px", "size": 9, "sizes": []},
          height={"unit": "px", "size": 520, "sizes": []}, _element_width="initial", _element_custom_width=W(52),
          _element_width_mobile="initial", _element_custom_width_mobile=W(100)),
    ], flex_direction="row", flex_wrap="wrap", flex_align_items="center", flex_justify_content="space-between", flex_gap=gap(48))],
        cls="ppx-rings", eid="areas"),
]

PAGES = {"about-us": ("About Us", about), "services": ("Services", services), "gallery": ("Gallery", gallery),
         "testimonials": ("Testimonials", testimonials), "contact-us": ("Contact Us", contact)}

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages")
    os.makedirs(out, exist_ok=True)
    for slug, (title, tree) in PAGES.items():
        with open(os.path.join(out, slug + ".json"), "w") as f:
            json.dump(tree, f, ensure_ascii=False)
        print(slug, len(json.dumps(tree)))
