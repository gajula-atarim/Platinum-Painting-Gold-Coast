"""Generate Elementor JSON for the v3 homepage, UAE header and UAE footer.
Media come from media.json: {key: {"id": int, "url": str}}."""
import json, random, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(HERE, 'media.json')))
random.seed(73)
def uid(): return '%07x' % random.getrandbits(28)
def img(k): return {"url": M[k]["url"], "id": M[k]["id"], "source": "library"}

def px(t, r=None, b=None, l=None):
    r = t if r is None else r; b = t if b is None else b; l = r if l is None else l
    return {"unit": "px", "top": str(t), "right": str(r), "bottom": str(b), "left": str(l), "isLinked": False}
def gap(n): return {"column": str(n), "row": str(n), "isLinked": True, "unit": "px", "size": n}
def sz(n, u="px"): return {"unit": u, "size": n, "sizes": []}

def con(children, inner=True, **s):
    st = {"content_width": "full"}
    st.update(s)
    return {"id": uid(), "elType": "container", "isInner": inner, "settings": st, "elements": children}

def sec(children, cls="", eid=None, pad=(120, 40, 120, 40), padm=(56, 16, 56, 16), **s):
    st = {"content_width": "boxed", "boxed_width": sz(1280), "flex_direction": "column", "flex_gap": gap(0),
          "padding": px(*pad), "padding_mobile": px(*padm), "css_classes": cls}
    if eid: st["_element_id"] = eid
    st.update(s)
    return {"id": uid(), "elType": "container", "isInner": False, "settings": st, "elements": children}

def W(t, **s):
    if "width" in s:
        s["_element_width"] = "initial"; s["_element_custom_width"] = s.pop("width")
    if "width_mobile" in s:
        s["_element_width_mobile"] = "initial"; s["_element_custom_width_mobile"] = s.pop("width_mobile")
    return {"id": uid(), "elType": "widget", "widgetType": t, "settings": s, "elements": []}
def H(text, tag="h2", cls="", **s): return W("heading", title=text, header_size=tag, _css_classes=cls, **s)
def T(html, cls="ppx-body", **s): return W("text-editor", editor=html, _css_classes=cls, **s)
def B(text, url, cls="ppx-btn", icon=None, **s):
    st = dict(text=text, link={"url": url, "is_external": "", "nofollow": ""}, _css_classes=cls)
    if icon: st.update(selected_icon={"value": icon, "library": "fa-solid"}, icon_align="left", icon_indent=sz(8))
    st.update(s)
    return W("button", **st)
def ICONS(items, cls, view="inline"):
    return W("icon-list", view=view, _css_classes=cls, icon_list=[
        {"_id": uid(), "text": t, "selected_icon": {"value": i, "library": "fa-brands" if i.startswith("fab ") else "fa-solid"},
         **({"link": {"url": u, "is_external": "", "nofollow": ""}} if u else {})} for t, i, u in items])
def row(children, g=24, **s): return con(children, flex_direction="row", flex_gap=gap(g), flex_wrap="wrap", **s)
def col(children, g=16, **s): return con(children, flex_direction="column", flex_gap=gap(g), **s)
def wpc(n, m=100): return dict(width=sz(n, "%"), width_mobile=sz(m, "%"))

G_SVG = ('<svg aria-hidden="true" viewBox="0 0 48 48" width="20" height="20"><path fill="#FFC107" d="M43.6 20.1H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.6-.4-3.9z"/>'
         '<path fill="#FF3D00" d="m6.3 14.7 6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/>'
         '<path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-7.9l-6.5 5C9.5 39.6 16.2 44 24 44z"/>'
         '<path fill="#1976D2" d="M43.6 20.1H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.6-.4-3.9z"/></svg>')

def ba(before, after, alt_b, alt_a):
    return (f'<div class="ppx-ba"><img src="{M[before]["url"]}" alt="{alt_b}" loading="lazy">'
            f'<img class="after" src="{M[after]["url"]}" alt="{alt_a}" loading="lazy">'
            '<span class="lb l">BEFORE</span><span class="lb r">AFTER</span><span class="knob"></span>'
            '<input type="range" min="0" max="100" value="50" aria-label="Drag to compare before and after" '
            'oninput="this.parentNode.style.setProperty(\'--p\',this.value+\'%\')"></div>')

# ---------------- PAGE ----------------
hero = sec([
    row([
        col([
            W("html", html='<span class="ppx-pill"><b>FAMILY OWNED</b>Gold Coast &amp; Northern NSW · three generations</span>'),
            H('Painted <em>properly.</em><br>Built to last the coast.', "h1", "ppx-h1"),
            T('<p>Family-run house painters for exteriors, interiors, render and roofs. Every surface prepared by hand, finished in premium Dulux systems and backed by a 5-year warranty.</p>', "ppx-lead"),
            row([B("Book a free on-site quote", "#quote"), B("See finished jobs →", "#work", "ppx-btn ppx-btn--ghost")], 12),
            ICONS([("QBCC 15250110", "fas fa-check", ""), ("Dulux Accredited *", "fas fa-check", ""),
                   ("5-year warranty", "fas fa-check", ""), ("Fully insured", "fas fa-check", "")], "ppx-ticks"),
        ], 24, **wpc(68)),
        col([
            W("html", html=f'<a class="ppx-gpill" href="#reviews" aria-label="5.0 star Google rating from 30+ local homeowners. Read reviews"><span class="g">{G_SVG}</span><span class="t"><span><b>5.0</b> <span class="s">★★★★★</span></span><small>30+ Google reviews <span class="ppx-amber">*</span></small></span><span class="bar"></span><span class="arr" aria-hidden="true">→</span></a>'),
            W("html", html='<span class="ppx-drone">Drone footage · our Gold Coast projects</span>', hide_mobile="hidden-mobile"),
        ], 14, **wpc(28), flex_align_items="flex-end", flex_align_items_mobile="flex-start"),
    ], 40, flex_align_items="flex-end", flex_justify_content="space-between"),
], "ppx-hero ppx-dark", "top", pad=(160, 40, 130, 40), padm=(120, 16, 110, 16),
    min_height=sz(780), min_height_mobile=sz(640), flex_justify_content="flex-end",
    background_background="video", background_video_link=M["video"]["url"], background_play_on_mobile="yes",
    background_video_fallback=img("poster"), background_play_once="",
    background_overlay_background="gradient", background_overlay_color="rgba(10,10,10,0.25)", background_overlay_color_stop=sz(0, "%"),
    background_overlay_color_b="rgba(10,10,10,0.9)", background_overlay_color_b_stop=sz(100, "%"),
    background_overlay_gradient_type="linear", background_overlay_gradient_angle=sz(180, "deg"))

def stat(n, suf, title, sep="yes"):
    return con([W("counter", starting_number=0, ending_number=n, suffix=suf, title=title, thousand_separator=sep,
                  thousand_separator_char=",", duration=1600)], css_classes="ppx-stat", padding=px(4, 28), padding_mobile=px(16, 14), **wpc(25, 50))
stats = sec([con([stat(15, "+", "years on the tools"), stat(1500, "+", "homes completed *"),
                  stat(3, "", "generations of painters"), stat(5, "-yr", "warranty on every job")],
                 css_classes="ppx-stats", flex_direction="row", flex_wrap="wrap", flex_gap=gap(0), padding=px(24, 0), padding_mobile=px(0))],
            "", None, pad=(0, 40, 0, 40), padm=(0, 16, 8, 16), margin={"unit": "px", "top": "-56", "right": "0", "bottom": "0", "left": "0", "isLinked": False},
            margin_mobile={"unit": "px", "top": "-84", "right": "0", "bottom": "0", "left": "0", "isLinked": False}, z_index=2)

def feat(icon, title, desc):
    return W("icon-box", selected_icon={"value": icon, "library": "fa-solid"}, title_text=title, description_text=desc,
             position="left", title_size="h3", _css_classes="ppx-feat")
about = sec([row([
    con([W("image", image=img("portrait"), image_size="full", _css_classes="ppx-portrait"),
         W("image", image=img("prep"), image_size="medium_large", _css_classes="ppx-inset"),
         H("Family owned &amp; operated", "p", "ppx-badge")], css_classes="ppx-aboutimg", **wpc(46)),
    col([H("About Platinum", "p", "ppx-eyebrow"),
         H("Your biggest investment, <em>painted like it's ours.</em>", "h2", "ppx-h2"),
         T("<p>Platinum Painting is a family owned business with over 15 years of house painting experience and three generations of trade knowledge. Brodie is on every job, and every one is finished to the highest standard, backed by a 5-year warranty on workmanship and products.</p>"),
         feat("fas fa-paint-roller", "Prepared by hand", "Every surface cleaned, filled and primed before a drop of colour."),
         feat("fas fa-fill-drip", "Premium Dulux systems", "Quality products chosen for Gold Coast sun, salt and storms."),
         feat("fas fa-check-circle", "100% satisfaction", "We are not finished until you are happy with the result."),
         row([B("Talk to Brodie →", "#quote"),
              col([H("Brodie Rogers", "p", "ppx-sign"), T("<p>Owner &amp; lead painter</p>", "ppx-sign-sub")], 4, width=sz(220))],
             24, flex_align_items="center")], 20, **wpc(48)),
], 64, flex_align_items="center", flex_justify_content="space-between")], "ppx-dots ppx-ring", "about")

def tile(k, cap, alt):
    return W("image", image=img(k), image_size="large", caption_source="custom", caption=cap, _css_classes="ppx-tile",
             **wpc(23.5, 100))
work = sec([
    row([col([H("Our work", "p", "ppx-eyebrow"), H("Before. <em>After.</em>", "h2", "ppx-h2")], 12, width=sz(60, "%"), width_mobile=sz(100, "%")),
         T("<p>Every photo is a real Platinum Painting job, no stock images.</p>", "ppx-lead", width=sz(36, "%"), width_mobile=sz(100, "%"))],
        24, flex_align_items="flex-end", flex_justify_content="space-between"),
    W("html", html=ba("roof1_before", "roof1_after", "Terracotta tile roof before restoration", "Same roof after charcoal re-coat"), _margin=px(40, 0, 0, 0)),
    row([H("Terracotta to charcoal, tile roof re-coat", "h3", "", title_color="#FFFFFF"),
         T("<p>Clean &amp; repair · Full re-coat · Gold Coast</p>", "ppx-lead")], 16, flex_justify_content="space-between", flex_align_items="center",
        margin=px(20, 0, 48, 0)),
    row([tile("roof2_after", "Golf-course home, roof re-coat", "Roof after re-coat"),
         tile("shop_after", "Shopfront refresh", "Shopfront after"),
         tile("render_after", "Brick to modern render", "House after render"),
         tile("stairs_after", "Timber stairs", "Stairs after")], 20, flex_justify_content="space-between"),
    row([T("<p>Have a similar job? Brodie will look at it in person and quote within 24 hours.</p>", "ppx-lead"),
         B("Start your project →", "#quote")], 16, flex_justify_content="space-between", flex_align_items="center", margin=px(48, 0, 0, 0)),
], "ppx-dark", "work", background_background="classic", background_color="#0A0A0A")

def card(k, icon, title, desc):
    return col([W("image", image=img(k), image_size="large", _css_classes="ppx-card-img"),
                W("icon", selected_icon={"value": icon, "library": "fa-solid"}, align="left", _css_classes="ppx-card-ico"),
                col([H(title, "h3"), T(f"<p>{desc}</p>"), B("Get a quote →", "#quote", "ppx-link")], 10, padding=px(12, 24, 28, 24))],
               0, css_classes="ppx-card", **wpc(31.8), width_tablet=sz(47.5, "%"))
services = sec([
    row([col([H("Services", "p", "ppx-eyebrow"), H("Everything your property <em>needs.</em>", "h2", "ppx-h2")], 12, width=sz(55, "%"), width_mobile=sz(100, "%")),
         ICONS([("5-year warranty", "fas fa-shield-alt", ""), ("Quotes in 24 hours", "fas fa-clock", ""), ("Spray equipped", "fas fa-spray-can", "")], "ppx-chip")],
        24, flex_align_items="flex-end", flex_justify_content="space-between", margin=px(0, 0, 48, 0)),
    row([card("svc_res", "fas fa-home", "Residential painting", "Interior and exterior repaints with full preparation and coatings built for coastal weather."),
         card("svc_com", "fas fa-building", "Commercial &amp; strata", "Offices, retail and body corporate, with after-hours and weekend work."),
         card("svc_render", "fas fa-layer-group", "Render &amp; texture", "Cement and acrylic render over brick, block and Hebel. Bagged, stucco and Granosite finishes."),
         card("svc_roof", "fas fa-hard-hat", "Roof restorations", "Clean, repair and re-coat concrete, terracotta and metal roofs for a fraction of replacement."),
         card("svc_deck", "fas fa-tree", "Timber &amp; decks", "Decks, pergolas, stairs and screens sanded, stained and sealed."),
         card("svc_wash", "fas fa-tint", "Pressure washing", "House washes, driveways, fences and pre-paint cleaning.")],
        28, flex_justify_content="space-between"),
], "ppx-glow", "services")

def rcard(tag, quote, name, src):
    return col([row([W("star-rating", rating=5, star_style="star_fontawesome"), T(f"<p>{tag}</p>", "ppx-sign-sub")], 8,
                    flex_justify_content="space-between", flex_align_items="center"),
                W("testimonial", testimonial_content=quote, testimonial_name=name, testimonial_job=src, testimonial_image={"url": "", "id": ""},
                  testimonial_image_position="aside", testimonial_alignment="left")],
               12, css_classes="ppx-rcard", padding=px(24), **wpc(48.5))
reviews = sec([
    col([H("Reviews", "p", "ppx-eyebrow"), H("Gold Coast homeowners <em>say it best.</em>", "h2", "ppx-h2")], 12, margin=px(0, 0, 40, 0)),
    row([
        col([H("5.0", "p", "ppx-score"), W("star-rating", rating=5, _css_classes="ppx-stars"),
             T('<p>Average rating · hipages &amp; Google <span class="ppx-amber">*</span></p>', "ppx-lead"),
             H("“After being let down by multiple painters, I came across Platinum Painting. I won't use anyone else.”", "p", "ppx-quote"),
             T("<p><strong>Adam Shaw</strong><br>Building inspector &amp; franchise director</p>", "ppx-lead")],
            16, css_classes="ppx-feature ppx-dark", padding=px(36), flex_justify_content="flex-end", **wpc(33),
            background_background="classic", background_image=img("canal"), background_size="cover", background_position="center center",
            background_overlay_background="gradient", background_overlay_opacity=sz(1), background_overlay_color="rgba(20,71,138,0.30)", background_overlay_color_b="rgba(20,71,138,0.96)", background_overlay_color_b_stop=sz(55, "%"),
            background_overlay_gradient_angle=sz(180, "deg")),
        row([rcard("Render &amp; roof", "Brodie is amazing!! We are thrilled with the transformation of our home. Totally professional and nothing was too much trouble. Brodie rendered our home and now coming back to refresh the roof!! 10 out of 10.", "Michelle Robinson", "Website review"),
             rcard("Exterior repaint", "Quote was given promptly and broken down into easy to understand sections so I knew exactly what I was getting for my money. No mess, no hassle.", "Cindy Cousins", "hipages"),
             rcard("House painting", "Meticulous, honest and a pleasure to deal with! I have already recommended Brodie to friends &amp; family.", "Michael Polias", "hipages"),
             rcard("House painting", "From start to finish they did everything they promised. A friendly, committed and confident contractor. Thanks Brodie.", "Alicia King", "hipages")],
            20, flex_justify_content="space-between", **wpc(64.5)),
    ], 24, flex_justify_content="space-between"),
    row([T('<p>Loved by Gold Coast homeowners · <strong>30+ five-star reviews</strong> <span class="ppx-amber">*</span></p>', "ppx-lead"),
         B("Read all reviews on Google →", "#", "ppx-btn ppx-btn--white")],
        16, css_classes="ppx-rbar ppx-dark", padding=px(16, 24), flex_justify_content="space-between", flex_align_items="center", margin=px(24, 0, 0, 0)),
], "", "reviews", background_background="classic", background_color="#FFFFFF")

brands = sec([row([H("Specified with", "p", "ppx-eyebrow")] + [H(b, "p", "ppx-brands") for b in ["Dulux", "Cabot's", "Intergrain", "Sikkens", "Acratex", "Berger"]]
                  + [T('<p class="ppx-amber" style="font-size:12px">Official logos to supply</p>', "")], 36, flex_align_items="center")],
             "", None, pad=(56, 40, 56, 40), padm=(28, 16, 28, 16), border_border="solid",
             border_width={"unit": "px", "top": "0", "right": "0", "bottom": "1", "left": "0", "isLinked": False}, border_color="#C9CCD1")

def area(title, txt): return col([H(title, "h4"), T(f"<p>{txt}</p>")], 4, css_classes="ppx-area")
areas = sec([row([
    col([H("From Ormeau <em>to Byron Bay.</em>", "h2", "ppx-h2"),
         T("<p>Based in Robina and all in on the Gold Coast, out to the Scenic Rim and south into Northern NSW.</p>"),
         area("Northern Gold Coast", "Ormeau · Pimpama · Coomera · Hope Island · Helensvale · Oxenford"),
         area("Central", "Southport · Labrador · Surfers Paradise · Broadbeach · Nerang · Robina · Varsity Lakes"),
         area("Southern", "Burleigh Heads · Mudgeeraba · Palm Beach · Currumbin · Coolangatta"),
         area("Northern NSW &amp; Scenic Rim", "Tweed Heads · Kingscliff · Cabarita Beach · Byron Bay · Beaudesert")], 18, **wpc(44)),
    W("google_maps", address="Robina QLD 4226, Australia", zoom=sz(9), height=sz(480), _css_classes="ppx-map", **wpc(52)),
], 48, flex_align_items="center", flex_justify_content="space-between")], "ppx-rings", "areas")

quote = sec([
    row([
        col([H("Let's talk about <em>your place.</em>", "h2", "ppx-h2"),
             T("<p>Tell us about the job and we'll book a time to look in person. Your written, itemised quote arrives within 24 hours.</p>", "ppx-lead"),
             W("icon-box", selected_icon={"value": "fas fa-phone", "library": "fa-solid"}, title_text="0402 744 737",
               description_text="Or call Brodie", position="left", link={"url": "tel:0402744737", "is_external": "", "nofollow": ""},
               _css_classes="ppx-call")], 24, **wpc(44)),
        W("shortcode", shortcode='[contact-form-7 id="43" title="Homepage Quote Form"]', _css_classes="ppx-cf7", **wpc(50)),
    ], 48, css_classes="ppx-quote-card ppx-dark", padding=px(64), padding_mobile=px(32, 20), flex_justify_content="space-between"),
    T('<p class="ppx-amber" style="font-size:12px;margin-top:20px">* Figures and accreditation to be confirmed by Brodie before launch.</p>', ""),
], "", "quote", pad=(40, 40, 120, 40), padm=(8, 12, 48, 12))

page = [hero, stats, about, work, services, reviews, brands, areas, quote]
for s in page: s["settings"]["css_classes"] = (s["settings"].get("css_classes", "") + " ppx-page").strip()

# ---------------- HEADER ----------------
van = ('<span class="ppx-van" aria-hidden="true"><span class="ppx-speed"><i></i><i></i><i></i></span>'
       f'<img src="{M["van"]["url"]}" alt=""></span>')
header = [con([
    con([T("<p>QBCC 15250110 &nbsp;&nbsp;·&nbsp;&nbsp; Free written quotes within 24 hours</p>", "ppx-top", text_color="#FFFFFF"),
         T("<p>Gold Coast &amp; Northern NSW</p>", "ppx-top", text_color="#FFFFFF")],
        content_width="boxed", boxed_width=sz(1280), flex_direction="row", flex_justify_content="space-between",
        flex_align_items="center", padding=px(9, 40), background_background="classic", background_color="#0A0A0A",
        hide_tablet="hidden-tablet", hide_mobile="hidden-mobile"),
    con([
        con([W("site-logo", site_logo_fallback="yes", custom_image=img("logo_white"), site_logo_size_size="full",
               align="left", link_to="default", _css_classes="ppx-logo"),
             W("html", html=van, _css_classes="ppx-vanw")], css_classes="ppx-logowrap", width=sz(170), width_mobile=sz(130),
            ),
        W("navigation-menu", menu="primary-menu", layout="horizontal", navmenu_align="center", dropdown="tablet",
          resp_align="left", full_width_dropdown="yes", pointer="none", color_menu_item="#FFFFFF", color_menu_item_hover="#FFFFFF",
          _flex_size="grow"),
        con([B("0402 744 737", "tel:0402744737", "ppx-btn", "fas fa-phone", hide_mobile="hidden-mobile"),
             B("Get a Quote", "/#quote")], flex_direction="row", flex_gap=gap(10), width=sz(330), width_mobile=sz(130)),
    ], content_width="boxed", boxed_width=sz(1280), flex_direction="row", flex_align_items="center", flex_gap=gap(24),
        flex_wrap="nowrap", padding=px(16, 40), padding_mobile=px(12, 16), css_classes="ppx-hdr-bar"),
], inner=False, flex_direction="column", flex_gap=gap(0), padding=px(0, 0, 0, 0), css_classes="ppx-hdr")]
header[0]["isInner"] = False

# ---------------- FOOTER ----------------
footer = [con([
    row([
        col([W("site-logo", site_logo_fallback="yes", custom_image=img("logo_color"), site_logo_size_size="medium", align="left", link_to="default", width=sz(200)),
             T("<p>Family owned painters for the Gold Coast and Northern NSW.</p>", "")], 12, **wpc(30)),
        col([H("Contact", "h4"), ICONS([("0402 744 737", "fas fa-phone", "tel:0402744737"),
                                        ("platinumpainting@outlook.com", "fas fa-envelope", "mailto:platinumpainting@outlook.com"),
                                        ("Robina, Gold Coast QLD", "fas fa-map-marker-alt", "")], "", "traditional")], 12, **wpc(22)),
        col([H("Licensed", "h4"), ICONS([("QBCC 15250110", "fas fa-certificate", ""), ("ABN 85 350 605 698", "fas fa-file-alt", ""),
                                         ("Fully insured", "fas fa-shield-alt", "")], "", "traditional")], 12, **wpc(20)),
        col([H("Follow", "h4"), ICONS([("Instagram", "fab fa-instagram", "https://www.instagram.com/platinumpaintinggoldcoast/"), ("Facebook", "fab fa-facebook", "#")], "", "traditional")], 12, **wpc(14)),
    ], 32, flex_justify_content="space-between"),
    row([W("copyright", shortcode="© [hfe_current_year] Platinum Painting Gold Coast"),
         T('<p class="ppx-amber" style="font-size:12px">* Figures and accreditation to be confirmed by Brodie before launch.</p>', "")],
        16, flex_justify_content="space-between", flex_align_items="center",
        border_border="solid", border_width={"unit": "px", "top": "1", "right": "0", "bottom": "0", "left": "0", "isLinked": False},
        border_color="#E3E8EF", padding=px(20, 0, 0, 0), margin=px(40, 0, 0, 0)),
], inner=False, content_width="boxed", boxed_width=sz(1280), flex_direction="column", flex_gap=gap(0),
    padding=px(64, 40, 28, 40), padding_mobile=px(40, 16, 24, 16), css_classes="ppx-ftr")]
for c in footer[0]["elements"][0]["elements"]:
    for w in c["elements"]:
        if w.get("widgetType") == "icon-list": w["settings"]["icon_color"] = "#1C5DB0"

out = {"page": page, "header": header, "footer": footer}
for k, v in out.items():
    json.dump(v, open(os.path.join(HERE, f"{k}.json"), "w"), ensure_ascii=False)
    print(k, len(json.dumps(v, ensure_ascii=False)))
