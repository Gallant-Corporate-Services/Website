#!/usr/bin/env python3
"""Builds the static HTML pages of the Gallant website.

Every page shares one header, one footer and one <head> template, so they are
generated from this file. Edit the copy here, then run:

    python3 tools/build.py

The output is plain HTML in the repository folders (index.html, group/index.html, ...),
which is what GitHub Pages serves. No build step is needed at deploy time.
"""
import json
import os
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://gallant-group.com"
UPDATED = "2026-12-22"
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _ver(rel):
    """Short content hash, so browsers fetch a file again only when it changes."""
    import hashlib
    with open(os.path.join(_ROOT, rel), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:10]


INLINE_JS = "document.documentElement.className+=' js';"
CSS_V, JS_V = _ver("assets/css/site.css"), _ver("assets/js/site.js")
EMAIL = "sales@gallantbranding.co.ke"
PHONE_KE = "+254&nbsp;740&nbsp;00&nbsp;00&nbsp;10"
PHONE_KE_TEL = "+254740000010"
PHONE_SS = "+211&nbsp;920&nbsp;152&nbsp;154"
PHONE_SS_TEL = "+211920152154"
# Form endpoint. FormSubmit forwards submissions to the inbox; the first one
# sends an activation email to that inbox that must be clicked once.
FORM_ENDPOINT = "https://formsubmit.co/ajax/" + EMAIL

def _minify():
    """site.css is the file to edit; the pages load this smaller copy of it."""
    import re
    with open(os.path.join(ROOT, "assets/css/site.css"), encoding="utf-8") as f:
        c = re.sub(r"/\*.*?\*/", "", f.read(), flags=re.S)
    c = re.sub(r"\s*([{};,])\s*", r"\1", re.sub(r"\s+", " ", c)).replace(";}", "}").strip()
    with open(os.path.join(ROOT, "assets/css/site.min.css"), "w", encoding="utf-8") as f:
        f.write(c)


_minify()

# --------------------------------------------------------------------------- icons
def icon(name):
    L = 'fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"'
    p = {
        "arrow": f'<path d="M5 12h14M13 6l6 6-6 6" {L}/>',
        "up": f'<path d="M12 19V5M6 11l6-6 6 6" {L}/>',
        "down": f'<path d="M12 5v14M6 13l6 6 6-6" {L}/>',
        "phone": f'<path d="M6.6 3.5H4.8A1.8 1.8 0 0 0 3 5.4C3.4 13 11 20.6 18.6 21a1.8 1.8 0 0 0 1.9-1.8v-1.8a1.2 1.2 0 0 0-.9-1.2l-3.1-.8a1.2 1.2 0 0 0-1.2.3l-1.1 1.1a12.5 12.5 0 0 1-5.9-5.9L9.4 9.8a1.2 1.2 0 0 0 .3-1.2l-.8-3.1a1.2 1.2 0 0 0-1.2-.9z" {L}/>',
        "mail": f'<rect x="3" y="5" width="18" height="14" rx="2.5" {L}/><path d="m4 7 8 6 8-6" {L}/>',
        "pin": f'<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z" {L}/><circle cx="12" cy="9.5" r="2.5" {L}/>',
        "clock": f'<circle cx="12" cy="12" r="9" {L}/><path d="M12 7v5l3 2" {L}/>',
        "check": f'<path d="M5 12.5l4.5 4.5L19 7.5" {L}/>',
        "x": f'<path d="M6 6l12 12M18 6 6 18" {L}/>',
        "shield": f'<path d="M12 3 19.5 6v5.5c0 4.6-3.2 8.2-7.5 9.5-4.3-1.3-7.5-4.9-7.5-9.5V6z" {L}/><path d="m9 12 2.2 2.2L15.5 10" {L}/>',
        "leaf": f'<path d="M20 4C10 4 4 8.5 4 15.5c0 2 .8 3.4 1.6 4.1C9.5 13 13.5 11 16 10.3 12.5 12.5 9.5 15.5 7.6 20 16 21.5 20 13.5 20 4z" {L}/>',
        "circle-check": f'<circle cx="12" cy="12" r="9.5" {L}/><path d="m8 12.3 2.8 2.7L16.2 9.5" {L}/>',
        "x-social": '<path d="M13.9 10.4 21.2 2h-1.7l-6.4 7.3L8 2H2.2l7.7 11.1L2.2 22h1.7l6.7-7.7 5.4 7.7H22l-8.1-11.6zm-2.4 2.7-.8-1.1L4.5 3.3h2.7l5 7.1.8 1.1 6.5 9.3h-2.7l-5.3-7.7z" fill="currentColor"/>',
        "instagram": f'<rect x="3" y="3" width="18" height="18" rx="5" {L}/><circle cx="12" cy="12" r="4" {L}/><circle cx="17.4" cy="6.6" r="1" fill="currentColor"/>',
        "facebook": '<path d="M13.6 21.5v-8.4h2.8l.4-3.3h-3.2V7.7c0-.9.3-1.6 1.6-1.6h1.7V3.2c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2.4H7.4v3.3h2.8v8.4h3.4z" fill="currentColor"/>',
        "linkedin": '<path d="M5.4 8.6h3.2V19H5.4V8.6zM7 3.5a1.85 1.85 0 1 1 0 3.7 1.85 1.85 0 0 1 0-3.7zm3.6 5.1h3.1v1.4h.1c.4-.8 1.5-1.7 3.1-1.7 3.3 0 3.9 2.2 3.9 5V19h-3.2v-5c0-1.2 0-2.8-1.7-2.8s-2 1.3-2 2.7V19h-3.2V8.6z" fill="currentColor"/>',
    }[name]
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">{p}</svg>'

ARROW = icon("arrow")

# --------------------------------------------------------------------------- data
SERVICES = [
    ("svc-1", "Event strategy & production", "Concept development, programme design, run of show and end-to-end production management.",
     ["Concept & theme development", "Run-of-show design", "Stage & technical direction", "Production management & crew"], "gcs"),
    ("svc-2", "MICE & conference management", "Meetings, incentives, conferences and exhibitions, including delegate registration, accreditation and protocol.",
     ["Delegate registration & accreditation", "Protocol & VIP handling", "Speaker & session management", "Exhibition & booth coordination"], "gcs"),
    ("svc-3", "Brand activations & experiences", "Product launches, brand activations and experiential campaigns designed for impact and recall.",
     ["Launch concept & creative", "Experiential build & staffing", "Roadshows & activations", "Content capture & amplification"], "gcs"),
    ("svc-4", "Logistics & site operations", "Fleet coordination, venue logistics and ground operations for multi-location and remote sites.",
     ["Fleet & transport coordination", "Venue sourcing & liaison", "Ground operations & site build", "Remote & multi-location delivery"], "gcs"),
    ("svc-5", "Branded apparel, signage & merchandise", "In-house design and manufacture of event apparel, signage and corporate gifting through Gallant Branding International.",
     ["Industrial & event apparel", "Large-format signage & wayfinding", "Corporate gifting & merchandise", "Manufactured in-house"], "gbi"),
    ("svc-6", "Sustainable event solutions", "Upcycled materials, delegate kits and eco-conscious décor through Gallant Loop Africa.",
     ["Upcycled delegate kits", "Eco-conscious décor", "Post-event material recovery", "Reportable ESG outcomes"], "gla"),
    ("svc-7", "Vendor & supplier management", "Sourcing, contracting and on-site management of catering, AV, staging and other suppliers.",
     ["Sourcing & competitive bidding", "Contracting & service levels", "Catering, AV & staging", "On-site supplier coordination"], "gcs"),
    ("svc-8", "Financial reporting & compliance", "Budgeting, payment tracking, supplier reconciliation and audit-ready closeout documentation.",
     ["Budget build & tracking", "Payment & supplier reconciliation", "Procurement-aligned documentation", "Audit-ready closeout reports"], "gcs"),
]

# --------------------------------------------------------------------------- images
def pic(src, alt, w=None, h=None, box=None, lazy=True, style=""):
    """<img> with a 1x file at its display size and a 2x file for sharp screens.

    Give the display width (w) or height (h), or a box (max_w, max_h) to fit inside.
    Sized copies live in /assets/img/ and are made once with Pillow; committed
    copies mean the build itself does not need Pillow.
    """
    path = os.path.join(ROOT, src.lstrip("/"))
    stem, ext = os.path.splitext(os.path.basename(src))
    nw, nh = _natural(path)
    if box:
        scale = min(box[0] / nw, box[1] / nh)
        dw, dh = nw * scale, nh * scale
    elif w:
        dw, dh = w, w * nh / nw
    else:
        dw, dh = h * nw / nh, h
    dw, dh = round(dw), round(dh)

    def variant(width):
        width = min(width, nw)
        rel = f"/assets/img/{stem}-{width}w.webp"
        out = os.path.join(ROOT, rel.lstrip("/"))
        if not os.path.exists(out):
            from PIL import Image
            os.makedirs(os.path.dirname(out), exist_ok=True)
            im = Image.open(path).convert("RGBA").resize((width, round(width * nh / nw)), Image.LANCZOS)
            im.save(out, quality=84, method=6)
        return rel

    one, two = variant(dw), variant(dw * 2)
    srcset = f' srcset="{one} 1x, {two} 2x"' if two != one else ""
    st = f' style="{style}"' if style else ""
    return (f'<img src="{one}"{srcset} alt="{alt}" width="{dw}" height="{dh}"'
            f'{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""}{st}>')


def _natural(path):
    """PNG width and height from the file header (no Pillow needed)."""
    import struct
    with open(path, "rb") as f:
        head = f.read(24)
    return struct.unpack(">II", head[16:24])


def amp(t):
    return t.replace("&", "&amp;")


SVC_H = [(a, amp(b), amp(c), [amp(x) for x in d], e) for a, b, c, d, e in SERVICES]
BY = {"gcs": "Gallant Corporate Services", "gbi": "Gallant Branding International", "gla": "Gallant Loop Africa"}

PROCESS = [
    ("Scope & strategy", "A clear scope, objectives and budget, aligned to a procurement framework or a marketing brief."),
    ("Design & production", "Programme design, run of show, and in-house manufacture of branding, apparel and signage through Gallant Branding International."),
    ("Logistics & mobilisation", "Fleet, venue and supplier coordination, including multi-location and remote-site operations."),
    ("On-site execution", "A dedicated team runs the programme to plan, with protocol, accreditation and brand presence handled on the ground."),
    ("Closeout & reporting", "Audit-ready reconciliation and documentation, plus upcycling of post-event materials through Gallant Loop Africa."),
]

CLIENTS = [
    ("08-executive-office.png", "The Executive Office of the President", "https://www.president.go.ke", 314, 85),
    ("06-tourism-fund.png", "Tourism Fund", "https://www.tourismfund.co.ke", 322, 78),
    ("07-magical-kenya.png", "Magical Kenya", "https://www.magicalkenya.com", 167, 102),
    ("09-communications-authority.png", "Communications Authority of Kenya", "https://www.ca.go.ke", 293, 80),
    ("12-kippra.png", "KIPPRA", "https://kippra.or.ke", 174, 96),
    ("02-tveta.png", "TVETA", "https://www.tveta.go.ke", 116, 104),
    ("05-kcb.png", "KCB", "https://ke.kcbgroup.com", 145, 81),
    ("04-absa.png", "Absa", "https://www.absabank.co.ke", 103, 103),
    ("03-ecobank.png", "Ecobank", "https://www.ecobank.com", 134, 73),
    ("15-sidian-bank.png", "Sidian Bank", "https://sidianbank.co.ke", 228, 98),
    ("16-geminia.png", "Geminia Life Insurance", "https://geminialife.co.ke", 192, 98),
    ("01-capitalpay.png", "CapitalPay", "https://www.capitalpayinternational.com", 183, 69),
    ("11-ketepa.png", "KETEPA", "https://ketepa.com", 123, 115),
    ("13-world-vision.png", "World Vision", "https://www.wvi.org", 231, 98),
    ("10-action-against-hunger.png", "Action Against Hunger", "https://www.actionagainsthunger.org", 161, 101),
    ("14-iavi.png", "IAVI", "https://www.iavi.org", 129, 117),
]

OFFICES = [
    ("Nairobi, CBD", "Head office", "519 Embassy House", "Nairobi, Kenya", "Embassy House, Harambee Avenue, Nairobi"),
    ("Nairobi, Industrial Area", "Production floor", "56 Nanyuki Road", "Industrial Area, Nairobi, Kenya", "56 Nanyuki Road, Industrial Area, Nairobi"),
    ("Juba, South Sudan", "Regional office", "Hamza Inn, Juba Town", "Juba, South Sudan", "Hamza Inn, Juba, South Sudan"),
]

SOCIALS = [
    ("https://x.com/BrandingGallant", "x-social", "Gallant on X"),
    ("https://www.instagram.com/gallantbrands/", "instagram", "Gallant on Instagram"),
    ("https://www.facebook.com/Gallantbrands", "facebook", "Gallant on Facebook"),
    ("https://ke.linkedin.com/company/gallant-branding", "linkedin", "Gallant on LinkedIn"),
]

FAQ = [
    ("What does Gallant Corporate Services do?",
     "Gallant Corporate Services is an event production house. It plans, designs, manufactures and delivers events, brand experiences and public-sector convenings under one roof across Kenya and East Africa."),
    ("Where is Gallant based?",
     "Gallant is based in Nairobi, Kenya, with offices at 519 Embassy House (Nairobi CBD) and 56 Nanyuki Road (Industrial Area), and in Juba, South Sudan (Hamza Inn). It serves clients across Kenya and East Africa."),
    ("What are Gallant's divisions?",
     "Gallant has two divisions: Gallant Branding International (GBI), its in-house manufacturing arm for apparel, signage and corporate branding; and Gallant Loop Africa (GLA), its circular-economy division that upcycles post-use event materials."),
    ("Does Gallant manufacture branding in-house?",
     "Yes. Through Gallant Branding International (GBI), Gallant produces industrial apparel, large-format signage and corporate branding in-house, backed by over a decade of production."),
    ("What services does Gallant offer?",
     "Event strategy and production, MICE and conference management, brand activations, logistics and site operations, branded apparel and signage, sustainable event solutions, vendor management, and financial reporting and compliance."),
    ("Can Gallant work within public procurement rules?",
     "Yes. Gallant is structured for public procurement, with budgeting, payment tracking, supplier reconciliation and audit-ready closeout documentation on every project."),
    ("How do I request a proposal from Gallant?",
     "Email sales@gallantbranding.co.ke, call +254 740 00 00 10, or use the enquiry form on the Contact page. Gallant usually replies with a scope, a budget and a plan within two working days."),
]

NAV = [("/group/", "The Group", "group"), ("/services/", "Services", "services"), ("/divisions/", "Divisions", "divisions")]

# --------------------------------------------------------------------------- JSON-LD
ORG = {
    "@type": "Organization",
    "@id": SITE + "/#org",
    "name": "Gallant Corporate Services Ltd",
    "legalName": "Gallant Corporate Services Ltd",
    "alternateName": ["Gallant", "Gallant Branding", "Gallant Corporate Services", "Gallant Group"],
    "url": SITE + "/",
    "logo": {"@type": "ImageObject", "url": SITE + "/assets/icon-512.png", "width": 512, "height": 512},
    "image": SITE + "/assets/og-image.png",
    "slogan": "A production house, built for events.",
    "description": "Gallant Corporate Services is a Nairobi-based event production house serving government, development partners and corporates across Kenya, East Africa and South Sudan. It plans, designs, manufactures and delivers events under one roof through its divisions Gallant Branding International (in-house manufacturing) and Gallant Loop Africa (circular economy).",
    "email": EMAIL,
    "telephone": PHONE_KE_TEL,
    "foundingLocation": {"@type": "Place", "name": "Nairobi, Kenya"},
    "areaServed": [{"@type": "Country", "name": "Kenya"}, {"@type": "Country", "name": "South Sudan"}, {"@type": "Place", "name": "East Africa"}],
    "knowsAbout": ["Event production", "Event management", "MICE", "Conferences", "Exhibitions", "Brand activations",
                   "Experiential marketing", "Large-format signage", "Industrial apparel", "Corporate branding", "Event logistics",
                   "Delegate accreditation", "Protocol management", "Sustainable events", "Upcycling", "Circular economy",
                   "ESG reporting", "Public sector procurement", "Government events", "Corporate events"],
    "contactPoint": [{"@type": "ContactPoint", "contactType": "sales", "email": EMAIL, "telephone": PHONE_KE_TEL, "areaServed": ["KE"], "availableLanguage": ["en", "sw"]},
                     {"@type": "ContactPoint", "contactType": "sales", "email": EMAIL, "telephone": PHONE_SS_TEL, "areaServed": ["SS"], "availableLanguage": ["en"]}],
    "sameAs": [s[0] for s in SOCIALS],
    "subOrganization": [
        {"@type": "Organization", "@id": SITE + "/divisions/#gbi", "name": "Gallant Branding International", "alternateName": "GBI", "url": SITE + "/divisions/#gbi",
         "description": "In-house manufacturing arm: industrial apparel, large-format signage and corporate branding."},
        {"@type": "Organization", "@id": SITE + "/divisions/#gla", "name": "Gallant Loop Africa", "alternateName": "GLA", "url": SITE + "/divisions/#gla",
         "description": "Circular economy division upcycling post-use event materials into new delegate kits and corporate products."},
    ],
    "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Event services", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s[1], "description": s[2], "url": SITE + "/services/#" + s[0]}} for s in SERVICES]},
    "location": [
        {"@type": "LocalBusiness", "@id": SITE + "/contact/#nairobi-cbd", "name": "Gallant Corporate Services, Nairobi CBD", "image": SITE + "/assets/og-image.png",
         "address": {"@type": "PostalAddress", "streetAddress": "519 Embassy House", "addressLocality": "Nairobi", "addressCountry": "KE"}, "telephone": PHONE_KE_TEL, "email": EMAIL},
        {"@type": "LocalBusiness", "@id": SITE + "/contact/#nairobi-industrial-area", "name": "Gallant Corporate Services, Industrial Area", "image": SITE + "/assets/og-image.png",
         "address": {"@type": "PostalAddress", "streetAddress": "56 Nanyuki Road, Industrial Area", "addressLocality": "Nairobi", "addressCountry": "KE"}, "telephone": PHONE_KE_TEL, "email": EMAIL},
        {"@type": "LocalBusiness", "@id": SITE + "/contact/#juba", "name": "Gallant Corporate Services, Juba", "image": SITE + "/assets/og-image.png",
         "address": {"@type": "PostalAddress", "streetAddress": "Hamza Inn, Juba Town", "addressLocality": "Juba", "addressCountry": "SS"}, "telephone": PHONE_SS_TEL, "email": EMAIL},
    ],
}
WEBSITE = {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Gallant Corporate Services",
           "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en"}


def ld_graph(path, title, desc, crumbs, page_type="WebPage", extra=None):
    url = SITE + path
    page = {"@type": page_type, "@id": url + "#webpage", "url": url, "name": title, "description": desc,
            "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#org"}, "inLanguage": "en",
            "dateModified": UPDATED, "primaryImageOfPage": {"@type": "ImageObject", "url": SITE + "/assets/og-image.png"}}
    graph = [ORG, WEBSITE, page]
    if crumbs:
        items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
        for i, (name, p) in enumerate(crumbs, start=2):
            items.append({"@type": "ListItem", "position": i, "name": name, "item": SITE + p})
        graph.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": items})
        page["breadcrumb"] = {"@id": url + "#breadcrumb"}
    if extra:
        graph.extend(extra)
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))


# --------------------------------------------------------------------------- shell
def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


def head(path, title, desc, ld, robots="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1", og_type="website"):
    url = SITE + path
    t, d = esc(title), esc(desc)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta name="author" content="Gallant Corporate Services Ltd">
<meta name="theme-color" content="#f9f8f5">
<meta name="format-detection" content="telephone=no">
<meta name="geo.region" content="KE-30"><meta name="geo.placename" content="Nairobi, Kenya"><meta name="geo.position" content="-1.2864;36.8172"><meta name="ICBM" content="-1.2864, 36.8172">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Gallant Corporate Services">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-image.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Gallant Corporate Services: a production house, built for events.">
<meta property="og:locale" content="en_KE">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@BrandingGallant">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{SITE}/assets/og-image.png">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/inter-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.min.css?v={CSS_V}">
<script>{INLINE_JS}</script>
<script type="application/ld+json">{ld}</script>
</head>
'''


def header(active):
    links = "".join(
        f'<li><a class="nav__link" href="{h}"{" aria-current=\"page\"" if a == active else ""}>{n}</a></li>' for h, n, a in NAV)
    links += f'<li class="nav__mobile-only"><a class="nav__link" href="/contact/"{" aria-current=\"page\"" if active == "contact" else ""}>Contact</a></li>'
    return f'''<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container site-header__inner">
    <a class="brand" href="/">
      {pic("/assets/brand-lion.png", "Gallant lion mark", w=34, lazy=False).replace("<img ", "<img aria-hidden=" + chr(34) + "true" + chr(34) + " ")}
      <span class="brand__text"><span class="brand__name">Gallant</span><span class="brand__sub">Corporate Services</span></span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu"><span></span></button>
    <nav class="nav" id="site-nav" aria-label="Main">
      <ul class="nav__list" role="list">{links}</ul>
      <div class="nav__actions">
        <a class="header-phone" href="tel:{PHONE_KE_TEL}" aria-label="Call {PHONE_KE}">{icon("phone")}</a>
        <a class="btn btn--primary btn--sm" href="/contact/">Request a proposal</a>
      </div>
      <p class="nav__contact"><a href="tel:{PHONE_KE_TEL}">{PHONE_KE}</a><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </nav>
  </div>
</header>
'''


def footer():
    short = ["Event production", "Conferences &amp; MICE", "Brand activations", "Logistics", "Branding &amp; signage", "Sustainable events"]
    svc_links = "".join(f'<li><a href="/services/#{SERVICES[i][0]}">{n}</a></li>' for i, n in enumerate(short))
    offices = "".join(f'<address>{o[0]}<span>{o[2]}</span></address>' for o in OFFICES)
    socials = "".join(f'<li><a href="{u}" rel="noopener me" target="_blank" aria-label="{l} (opens in a new tab)">{icon(i)}</a></li>' for u, i, l in SOCIALS)
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-cta">
      <div>
        <p class="eyebrow">Start a project</p>
        <h2 class="h2 mt-m">Ready when the date is set</h2>
      </div>
      <div class="footer-cta__side">
        <p>Tell us the objective and the date. We will come back with a scope, a budget and a plan, usually within two working days.</p>
        <div class="btn-row">
          <a class="btn btn--light" href="/contact/">Request a proposal {ARROW}</a>
          <a class="btn btn--ghost-light" href="tel:{PHONE_KE_TEL}">{icon("phone")} Call&nbsp;us</a>
        </div>
      </div>
    </div>
    <div class="footer-main">
      <div>
        <a class="brand" href="/">
          {pic("/assets/brand-lion-white.png", "Gallant lion mark", w=34).replace("<img ", "<img aria-hidden=" + chr(34) + "true" + chr(34) + " ")}
          <span class="brand__text"><span class="brand__name">Gallant</span><span class="brand__sub">Corporate Services</span></span>
        </a>
        <p class="footer-tagline">A production house, built for events. A single accountable partner, from first concept to final report.</p>
        <ul class="socials" role="list">{socials}</ul>
      </div>
      <div class="footer-cols">
        <div>
          <h2>Company</h2>
          <ul role="list">
            <li><a href="/group/">The Group</a></li>
            <li><a href="/divisions/">Divisions</a></li>
            <li><a href="/services/#process">How we work</a></li>
            <li><a href="/brand/">Brand guidelines</a></li>
            <li><a href="/contact/">Contact</a></li>
          </ul>
        </div>
        <div>
          <h2>Services</h2>
          <ul role="list">{svc_links}<li><a href="/services/">All services</a></li></ul>
        </div>
        <div>
          <h2>Offices</h2>
          {offices}
        </div>
        <div>
          <h2>Talk to us</h2>
          <ul role="list">
            <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
            <li><a href="tel:{PHONE_KE_TEL}">{PHONE_KE}</a> <span class="muted">Kenya</span></li>
            <li><a href="tel:{PHONE_SS_TEL}">{PHONE_SS}</a> <span class="muted">South Sudan</span></li>
          </ul>
        </div>
      </div>
    </div>
    <div class="footer-divs">
      <a href="/group/"><i style="background:var(--paper)"></i><span>Gallant Corporate Services<small>Event production &amp; management</small></span></a>
      <a href="/divisions/#gbi"><i style="background:var(--accent)"></i><span>Gallant Branding International<small>In-house manufacturing</small></span></a>
      <a href="/divisions/#gla"><i style="background:var(--loop-on-ink)"></i><span>Gallant Loop Africa<small>Circular economy</small></span></a>
    </div>
    <div class="footer-bottom">
      <p>© <span data-year>2026</span> Gallant Corporate Services Ltd. All rights reserved.</p>
      <nav aria-label="Legal">
        <ul role="list">
          <li><a href="/privacy/">Privacy policy</a></li>
          <li><a href="/terms/">Terms of use</a></li>
          <li><a href="/cookies/">Cookie policy</a></li>
          <li><a href="/sitemap.xml">Sitemap</a></li>
          <li><a class="to-top" href="#top">Back to top {icon("up")}</a></li>
        </ul>
      </nav>
    </div>
  </div>
  <div class="footer-word" aria-hidden="true" data-word="gallant"></div>
</footer>
<nav class="dock" aria-label="Quick actions">
  <a href="tel:{PHONE_KE_TEL}">{icon("phone")} Call</a>
  <a href="/contact/">Request a proposal {ARROW}</a>
</nav>
<script src="/assets/js/site.js?v={JS_V}" defer></script>
</body>
</html>
'''


def write(path, html):
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/404.html" else os.path.join(ROOT, "404.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    html = html.replace("<body>", '<body id="top">', 1)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", os.path.relpath(out, ROOT))


def page(path, title, desc, active, main, crumbs=None, page_type="WebPage", extra_ld=None, robots=None):
    ld = ld_graph(path, title, desc, crumbs, page_type, extra_ld)
    kw = {"robots": robots} if robots else {}
    write(path, head(path, title, desc, ld, **kw) + header(active) + '<main id="main" tabindex="-1">\n' + main + "\n</main>\n" + footer(path))


# --------------------------------------------------------------------------- shared blocks
def mark(word):
    return (f'<span class="mark">{word}<svg viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true">'
            '<path d="M4 13 C 70 4, 150 4, 296 10"/></svg></span>')


def entity_cards():
    return f'''<div class="grid grid-3">
  <article class="card card--link card--edge-ink">
    <span class="card__index">01 · Parent company</span>
    <span class="card__logo" aria-hidden="true">{pic("/assets/brand-lion.png", "Gallant Corporate Services lion mark", h=52)}</span>
    <h3 class="h3"><a class="card__link" href="/group/">Gallant Corporate Services</a></h3>
    <p class="card__kicker card__kicker--ink">Event production &amp; management</p>
    <p class="body">The production entity, coordinating planning, logistics and financial reporting from concept to closeout.</p>
    <span class="card__foot"><span>Meet the team {ARROW}</span></span>
  </article>
  <article class="card card--link card--edge-accent">
    <span class="card__index">02 · Division</span>
    <span class="card__logo" aria-hidden="true">{pic("/assets/gbi-lockup.png", "Gallant Branding International logo", h=48, style="height:48px")}</span>
    <h3 class="h3"><a class="card__link" href="/divisions/#gbi">Gallant Branding International</a></h3>
    <p class="card__kicker">In-house manufacturing</p>
    <p class="body">Industrial apparel, large-format signage and corporate branding, produced in-house, on time and on budget.</p>
    <span class="card__foot"><span>See the division {ARROW}</span></span>
  </article>
  <article class="card card--link card--edge-loop">
    <span class="card__index">03 · Division</span>
    <span class="card__logo" aria-hidden="true">{pic("/assets/gla-logo-clean.png", "Gallant Loop Africa logo", h=52)}</span>
    <h3 class="h3"><a class="card__link" href="/divisions/#gla">Gallant Loop Africa</a></h3>
    <p class="card__kicker card__kicker--loop">Circular economy</p>
    <p class="body">Post-use event materials, upcycled into new delegate kits and corporate products, with reportable ESG outcomes.</p>
    <span class="card__foot"><span>Meet Loop Africa {ARROW}</span></span>
  </article>
</div>'''


def process_block(ink=False):
    items = "".join(
        f'<li><span class="process__dot"></span><span class="process__num">Step {i + 1}</span><h3 class="h4">{amp(t)}</h3><p>{amp(d)}</p></li>'
        for i, (t, d) in enumerate(PROCESS))
    return f'<ol class="process" role="list">{items}</ol>'


def logo_wall():
    lis = "".join(f'<li>{pic("/assets/logos/" + f, n, box=(160, 44))}</li>' for f, n, u, w, h in CLIENTS)
    return f'<ul class="gx-clients" role="list">{lis}</ul>'


def faq_block(items):
    return '<div class="faq">' + "".join(
        f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(items)) + '</div>'


def faq_ld(items):
    return {"@type": "FAQPage", "@id": SITE + "/#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def tag(kind, label=None, soft=False):
    label = label or {"gcs": "Corporate Services", "gbi": "Branding International", "gla": "Loop Africa"}[kind]
    cls = "tag tag--soft" if soft else f"tag tag--{kind}"
    return f'<span class="{cls}">{label}</span>'


# ---------------------------------------------------------------- gx redesign parts
import json as _json
GX_JS_V = _ver("assets/js/gx.js")
SVC_NAV = {
    "svc-1": "Concept, run of show, stage and crew",
    "svc-2": "Delegates, protocol, speakers and exhibitions",
    "svc-3": "Launches, roadshows and experiential builds",
    "svc-4": "Fleet, venues and ground operations",
    "svc-5": "Made in-house on our own production floor",
    "svc-6": "Upcycled kits and ESG results you can report",
    "svc-7": "Sourcing, contracts and on-site suppliers",
    "svc-8": "Budgets, reconciliation and audit-ready closeout",
}
SVC_SHORT = {
    "svc-1": "We plan the concept, run of show, stage and crew",
    "svc-2": "We handle delegates, protocol, speakers and exhibitors",
    "svc-3": "We build launches, roadshows and brand experiences",
    "svc-4": "We move people and kit, and run the venue on the day",
    "svc-5": "We make apparel, signage and merchandise in-house",
    "svc-6": "We recover event materials and report the ESG results",
    "svc-7": "We source, contract and manage every supplier",
    "svc-8": "We track the budget and hand over audit-ready reports",
}
GX_NAV = [("/services/", "Services", "services"), ("/divisions/", "Divisions", "divisions"), ("/group/", "About", "group"), ("/contact/", "Contact", "contact")]
LION = pic("/assets/brand-lion.png", "Gallant lion logo", w=28, lazy=False)


def header(active):
    links = "".join(
        f'<li><a class="nav__link" href="{h}"{" aria-current=\"page\"" if a == active else ""}>{n}</a></li>' for h, n, a in NAV)
    links += f'<li class="nav__mobile-only"><a class="nav__link" href="/contact/"{" aria-current=\"page\"" if active == "contact" else ""}>Contact</a></li>'
    return f'''<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container site-header__inner">
    <a class="brand" href="/">
      {pic("/assets/brand-lion.png", "Gallant lion mark", w=34, lazy=False).replace("<img ", "<img aria-hidden=" + chr(34) + "true" + chr(34) + " ")}
      <span class="brand__text"><span class="brand__name">Gallant</span><span class="brand__sub">Corporate Services</span></span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu"><span></span></button>
    <nav class="nav" id="site-nav" aria-label="Main">
      <ul class="nav__list" role="list">{links}</ul>
      <div class="nav__actions">
        <a class="header-phone" href="tel:{PHONE_KE_TEL}" aria-label="Call {PHONE_KE}">{icon("phone")}</a>
        <a class="btn btn--primary btn--sm" href="/contact/">Request a proposal</a>
      </div>
      <p class="nav__contact"><a href="tel:{PHONE_KE_TEL}">{PHONE_KE}</a><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </nav>
  </div>
</header>
'''


def footer():
    short = ["Event production", "Conferences &amp; MICE", "Brand activations", "Logistics", "Branding &amp; signage", "Sustainable events"]
    svc_links = "".join(f'<li><a href="/services/#{SERVICES[i][0]}">{n}</a></li>' for i, n in enumerate(short))
    offices = "".join(f'<address>{o[0]}<span>{o[2]}</span></address>' for o in OFFICES)
    socials = "".join(f'<li><a href="{u}" rel="noopener me" target="_blank" aria-label="{l} (opens in a new tab)">{icon(i)}</a></li>' for u, i, l in SOCIALS)
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-cta">
      <div>
        <p class="eyebrow">Start a project</p>
        <h2 class="h2 mt-m">Ready when the date is set</h2>
      </div>
      <div class="footer-cta__side">
        <p>Tell us the objective and the date. We will come back with a scope, a budget and a plan, usually within two working days.</p>
        <div class="btn-row">
          <a class="btn btn--light" href="/contact/">Request a proposal {ARROW}</a>
          <a class="btn btn--ghost-light" href="tel:{PHONE_KE_TEL}">{icon("phone")} Call&nbsp;us</a>
        </div>
      </div>
    </div>
    <div class="footer-main">
      <div>
        <a class="brand" href="/">
          {pic("/assets/brand-lion-white.png", "Gallant lion mark", w=34).replace("<img ", "<img aria-hidden=" + chr(34) + "true" + chr(34) + " ")}
          <span class="brand__text"><span class="brand__name">Gallant</span><span class="brand__sub">Corporate Services</span></span>
        </a>
        <p class="footer-tagline">A production house, built for events. A single accountable partner, from first concept to final report.</p>
        <ul class="socials" role="list">{socials}</ul>
      </div>
      <div class="footer-cols">
        <div>
          <h2>Company</h2>
          <ul role="list">
            <li><a href="/group/">The Group</a></li>
            <li><a href="/divisions/">Divisions</a></li>
            <li><a href="/services/#process">How we work</a></li>
            <li><a href="/brand/">Brand guidelines</a></li>
            <li><a href="/contact/">Contact</a></li>
          </ul>
        </div>
        <div>
          <h2>Services</h2>
          <ul role="list">{svc_links}<li><a href="/services/">All services</a></li></ul>
        </div>
        <div>
          <h2>Offices</h2>
          {offices}
        </div>
        <div>
          <h2>Talk to us</h2>
          <ul role="list">
            <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
            <li><a href="tel:{PHONE_KE_TEL}">{PHONE_KE}</a> <span class="muted">Kenya</span></li>
            <li><a href="tel:{PHONE_SS_TEL}">{PHONE_SS}</a> <span class="muted">South Sudan</span></li>
          </ul>
        </div>
      </div>
    </div>
    <div class="footer-divs">
      <a href="/group/"><i style="background:var(--paper)"></i><span>Gallant Corporate Services<small>Event production &amp; management</small></span></a>
      <a href="/divisions/#gbi"><i style="background:var(--accent)"></i><span>Gallant Branding International<small>In-house manufacturing</small></span></a>
      <a href="/divisions/#gla"><i style="background:var(--loop-on-ink)"></i><span>Gallant Loop Africa<small>Circular economy</small></span></a>
    </div>
    <div class="footer-bottom">
      <p>© <span data-year>2026</span> Gallant Corporate Services Ltd. All rights reserved.</p>
      <nav aria-label="Legal">
        <ul role="list">
          <li><a href="/privacy/">Privacy policy</a></li>
          <li><a href="/terms/">Terms of use</a></li>
          <li><a href="/cookies/">Cookie policy</a></li>
          <li><a href="/sitemap.xml">Sitemap</a></li>
          <li><a class="to-top" href="#top">Back to top {icon("up")}</a></li>
        </ul>
      </nav>
    </div>
  </div>
  <div class="footer-word" aria-hidden="true" data-word="gallant"></div>
</footer>
<nav class="dock" aria-label="Quick actions">
  <a href="tel:{PHONE_KE_TEL}">{icon("phone")} Call</a>
  <a href="/contact/">Request a proposal {ARROW}</a>
</nav>
<script src="/assets/js/site.js?v={JS_V}" defer></script>
</body>
</html>
'''


def write(path, html):
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/404.html" else os.path.join(ROOT, "404.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    html = html.replace("<body>", '<body id="top">', 1)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", os.path.relpath(out, ROOT))


def page(path, title, desc, active, main, crumbs=None, page_type="WebPage", extra_ld=None, robots=None):
    ld = ld_graph(path, title, desc, crumbs, page_type, extra_ld)
    kw = {"robots": robots} if robots else {}
    write(path, head(path, title, desc, ld, **kw) + header(active) + '<main id="main" tabindex="-1">\n' + main + "\n</main>\n" + footer(path))


# --------------------------------------------------------------------------- shared blocks
def mark(word):
    return (f'<span class="mark">{word}<svg viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true">'
            '<path d="M4 13 C 70 4, 150 4, 296 10"/></svg></span>')


def entity_cards():
    return f'''<div class="grid grid-3">
  <article class="card card--link card--edge-ink">
    <span class="card__index">01 · Parent company</span>
    <span class="card__logo" aria-hidden="true">{pic("/assets/brand-lion.png", "Gallant Corporate Services lion mark", h=52)}</span>
    <h3 class="h3"><a class="card__link" href="/group/">Gallant Corporate Services</a></h3>
    <p class="card__kicker card__kicker--ink">Event production &amp; management</p>
    <p class="body">The production entity, coordinating planning, logistics and financial reporting from concept to closeout.</p>
    <span class="card__foot"><span>Meet the team {ARROW}</span></span>
  </article>
  <article class="card card--link card--edge-accent">
    <span class="card__index">02 · Division</span>
    <span class="card__logo" aria-hidden="true">{pic("/assets/gbi-lockup.png", "Gallant Branding International logo", h=48, style="height:48px")}</span>
    <h3 class="h3"><a class="card__link" href="/divisions/#gbi">Gallant Branding International</a></h3>
    <p class="card__kicker">In-house manufacturing</p>
    <p class="body">Industrial apparel, large-format signage and corporate branding, produced in-house, on time and on budget.</p>
    <span class="card__foot"><span>See the division {ARROW}</span></span>
  </article>
  <article class="card card--link card--edge-loop">
    <span class="card__index">03 · Division</span>
    <span class="card__logo" aria-hidden="true">{pic("/assets/gla-logo-clean.png", "Gallant Loop Africa logo", h=52)}</span>
    <h3 class="h3"><a class="card__link" href="/divisions/#gla">Gallant Loop Africa</a></h3>
    <p class="card__kicker card__kicker--loop">Circular economy</p>
    <p class="body">Post-use event materials, upcycled into new delegate kits and corporate products, with reportable ESG outcomes.</p>
    <span class="card__foot"><span>Meet Loop Africa {ARROW}</span></span>
  </article>
</div>'''


def process_block():
    """Five cards that stack as the page scrolls; each carries a small working scene."""
    tick = '<svg class="st-tick" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10.5l4 4 8-9"/></svg>'

    def cur(name, colour, style=""):
        return f'<span class="gx-cur st-cur" style="--k:{colour};{style}"><svg viewBox="0 0 16 16"><path d="M1.5 1.5l12 4.6-5.3 2.1-2.1 5.3z"/></svg><span class="gx-cur__n">{name}</span></span>'
    art = [
        # the brief, with the thing that matters selected
        f'<div class="st-doc"><p>Your brief</p><i style="--w:92%"></i><i style="--w:78%"></i><span class="st-pick">What success looks like<em></em><em></em><em></em><em></em></span><i style="--w:86%"></i><i style="--w:54%"></i>{cur("Planner", "#5b4ff0", "left:62%;top:64%")}</div>',
        # the design, circled
        f'<div class="st-shirt"><img src="/assets/img/svc/photo-5-360.webp" alt="White T-shirt with a space for your logo" width="{SVC_DIM[4][0]}" height="{SVC_DIM[4][1]}" loading="lazy" decoding="async"><svg viewBox="0 0 400 130" preserveAspectRatio="none"><path pathLength="1" d="M306 13C226 2 122 3 62 12 17 19 4 38 5 66c1 36 20 49 76 55 76 7 178 7 246-2 52-7 69-24 68-56-1-31-19-46-73-53C262 3 186 4 124 13"/></svg><span class="st-shirt__t">Your logo</span></div>',
        # the road between the offices
        f'<div class="st-road"><svg viewBox="0 0 400 350" fill="none"><path class="st-road__base" d="M330 262C250 268 226 214 262 176c40-42 8-92-58-80C146 106 118 84 92 40"/><path class="st-road__go" pathLength="1" d="M330 262C250 268 226 214 262 176c40-42 8-92-58-80C146 106 118 84 92 40"/><circle cx="330" cy="262" r="9"/><circle cx="92" cy="40" r="9"/></svg>{cur("Nairobi", "#1c1b19", "left:80%;top:77%")}{cur("Juba", "#c4531c", "left:26%;top:12%")}</div>',
        # the day itself
        "<div class=\"st-sheet\"><p>On the day</p>" + "".join(f'<span style="--i:{i}"><em>{t}</em>{w}{tick}</span>' for i, (t, w) in enumerate([("06:00", "Build"), ("08:00", "Doors"), ("09:00", "Opening"), ("17:30", "Breakdown")])) + "</div>",
        # the file you can hand over
        "<div class=\"st-sheet st-sheet--close\"><p>Closeout file</p>" + "".join(f'<span style="--i:{i}">{w}{tick}</span>' for i, w in enumerate(["Budget reconciled", "Suppliers settled", "Materials recovered", "Report handed over"])) + "</div>",
    ]
    items = "".join(
        f'<li class="st st--{i + 1}" style="--n:{i}"><div class="st__text"><p class="st__no"><span class="visually-hidden">Step </span>{i + 1}</p><div><h3 class="st__name">{amp(t)}</h3><p class="st__desc">{amp(d)}</p></div></div><div class="st__art" aria-hidden="true">{art[i]}</div></li>'
        for i, (t, d) in enumerate(PROCESS))
    return f'<ol class="st-stack" role="list" data-stages>{items}</ol>'


def logo_wall():
    lis = "".join(f'<li>{pic("/assets/logos/" + f, n, box=(160, 44))}</li>' for f, n, u, w, h in CLIENTS)
    return f'<ul class="gx-clients" role="list">{lis}</ul>'


def faq_block(items):
    return '<div class="faq">' + "".join(
        f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(items)) + '</div>'


def faq_ld(items):
    return {"@type": "FAQPage", "@id": SITE + "/#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def tag(kind, label=None, soft=False):
    label = label or {"gcs": "Corporate Services", "gbi": "Branding International", "gla": "Loop Africa"}[kind]
    cls = "tag tag--soft" if soft else f"tag tag--{kind}"
    return f'<span class="{cls}">{label}</span>'


# ---------------------------------------------------------------- gx redesign parts
import json as _json
GX_JS_V = _ver("assets/js/gx.js")
SVC_NAV = {
    "svc-1": "Concept, run of show, stage and crew",
    "svc-2": "Delegates, protocol, speakers and exhibitions",
    "svc-3": "Launches, roadshows and experiential builds",
    "svc-4": "Fleet, venues and ground operations",
    "svc-5": "Made in-house on our own production floor",
    "svc-6": "Upcycled kits and ESG results you can report",
    "svc-7": "Sourcing, contracts and on-site suppliers",
    "svc-8": "Budgets, reconciliation and audit-ready closeout",
}
SVC_SHORT = {
    "svc-1": "We plan the concept, run of show, stage and crew",
    "svc-2": "We handle delegates, protocol, speakers and exhibitors",
    "svc-3": "We build launches, roadshows and brand experiences",
    "svc-4": "We move people and kit, and run the venue on the day",
    "svc-5": "We make apparel, signage and merchandise in-house",
    "svc-6": "We recover event materials and report the ESG results",
    "svc-7": "We source, contract and manage every supplier",
    "svc-8": "We track the budget and hand over audit-ready reports",
}
GX_NAV = [("/services/", "Services", "services"), ("/divisions/", "Divisions", "divisions"), ("/group/", "About", "group"), ("/contact/", "Contact", "contact")]
LION = pic("/assets/brand-lion.png", "Gallant lion logo", w=28, lazy=False)


def m(kind, text):
    """Mark one phrase of a heading the way the hero does: box, ring or hl."""
    extra = ""
    if kind == "box":
        extra = "<i></i>" * 4
    if kind == "ring":
        extra = '<svg viewBox="0 0 400 130" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M306 13C226 2 122 3 62 12 17 19 4 38 5 66c1 36 20 49 76 55 76 7 178 7 246-2 52-7 69-24 68-56-1-31-19-46-73-53C262 3 186 4 124 13"/></svg>'
    attr = f' data-t="{text}"' if kind == "box" else ""
    return f'<span class="gx-m gx-m--{kind}"{attr}>{text}{extra}</span>'


def names(text, *who):
    cur = "".join(f'<span class="gx-cur" aria-hidden="true" style="{st}"><svg viewBox="0 0 16 16"><path d="M1.5 1.5l12 4.6-5.3 2.1-2.1 5.3z"/></svg><span class="gx-cur__n" data-n="{n}"></span></span>' for n, st in who)
    return f'<span class="gx-m gx-m--names">{text}{cur}</span>'


def header(active):
    def cur(a):
        return ' aria-current="page"' if a == active else ""
    links = "".join(f'<li><a class="gx-nav__link" href="{h}"{cur(a)}>{n}</a></li>' for h, n, a in GX_NAV)
    mob = "".join(f'<li><a href="{h}"{cur(a)}>{n}</a></li>' for h, n, a in [("/", "Home", "home")] + GX_NAV)
    return f'''<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="gx-head">
  <div class="gx-head__bar">
    <a class="gx-brand" href="/" aria-label="Gallant, home">{LION}<span>Gallant</span></a>
    <nav class="gx-nav" aria-label="Main" data-glide><ul role="list">{links}</ul></nav>
    <div class="gx-head__end">
      <a class="gx-head__tel" href="tel:{PHONE_KE_TEL}" aria-label="Call Gallant on {PHONE_KE}">{icon("phone")}</a>
      <a class="gx-head__go" href="/contact/">Get a proposal</a>
      <button class="gx-dots" type="button" data-menu-toggle aria-expanded="false" aria-controls="gx-menu"><span class="visually-hidden" data-menu-label>Menu</span><span class="gx-dots__i" aria-hidden="true"><i></i><i></i><i></i></span></button>
      <a class="gx-nojs" href="#site-links">Menu</a>
    </div>
  </div>
</header>
<div class="gx-menu" id="gx-menu">
  <div class="gx-menu__panel">
    <nav aria-label="Mobile"><ul role="list">{mob}</ul></nav>
    <div class="gx-menu__foot">
      <a class="gx-pill gx-pill--accent" href="/contact/">Get a proposal</a>
      <p><a href="tel:{PHONE_KE_TEL}">{icon("phone")}{PHONE_KE}</a><a href="mailto:{EMAIL}">{icon("mail")}Email us</a></p>
    </div>
  </div>
</div>
'''


def _wave(x0, x1, y, amp, period, seed):
    import math as _m
    pts, x = [], x0
    while x <= x1 + 1:
        t = 2 * _m.pi * x / period
        yy = y + amp * _m.sin(t + seed) + amp * .35 * _m.sin(2 * t + seed * 1.7) + amp * .18 * _m.sin(3 * t + seed * .6)
        pts.append(f"{x:.0f} {yy:.1f}")
        x += period / 12
    return "M" + " L".join(pts)


def _ring_arcs(cx, cy, rx, ry, a0, a1, rnd, gaps=True):
    """A hand-drawn ellipse arc from angle a0 to a1 (degrees, 0 = right, 90 = front), broken into dashes."""
    import math as _m
    out, seg, a = [], [], a0
    step = 4
    while a <= a1:
        r = _m.radians(a)
        j = rnd.uniform(-.5, .5)
        seg.append((cx + (rx + j) * _m.cos(r), cy + (ry + j * .4) * _m.sin(r)))
        a += step
        if gaps and len(seg) > 4 and rnd.random() < .04:
            out.append(seg); seg = []; a += rnd.choice([5, 8, 12, 18])
    if len(seg) > 1:
        out.append(seg)
    return "".join("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in s) for s in out)


ENV = {"inside": 960, "flap": 600, "open": 600, "front": 960, "twine": 960}


def env_img(k, lazy=True):
    """One sheet of the paper envelope. All of it is drawn by us, see assets/img/svc/CREDITS.md."""
    return f'<img class="env__{k}" src="/assets/img/post-{k}.webp" alt="" width="1400" height="{ENV[k]}" loading="lazy" decoding="async">'


CTA = {
    "/": ("Got a date? We&rsquo;ll bring the plan", "Send the date and a rough budget. You get a costed plan, usually within two working days.", "Get a proposal"),
    "/services/": ("One service or all eight? Tell us which", "Pick the workstreams you need and we price each one, with what&rsquo;s included.", "Ask for a quote"),
    "/group/": ("Want one team answerable for the day?", "Tell us about the event. One contact owns it from the brief to the closeout report.", "Start a brief"),
    "/divisions/": ("Need branding made on a deadline?", "Send the quantities and the date. Our own floor at 56 Nanyuki Road makes it.", "Send the details"),
    "/contact/": ("Rather talk it through?", "Call the Nairobi office, or email the team and tell us what you&rsquo;re planning.", "Email us"),
}
CTA_DEFAULT = ("Planning something? Let&rsquo;s talk", "Send the date and a rough budget. You get a costed plan, usually within two working days.", "Get a proposal")


def _note(path):
    h, ptxt, go = CTA.get(path, CTA_DEFAULT)
    href = f"mailto:{EMAIL}" if path == "/contact/" else "/contact/"
    return f'''<section class="gx-cta fin__cta" aria-labelledby="cta-title">
      <h2 class="gx-cta__h" id="cta-title">{h}</h2>
      <p class="gx-cta__p">{ptxt}</p>
      <p class="fin__go"><a class="gx-cta__go" href="{href}">{go}</a><a class="gx-cta__tel" href="tel:{PHONE_KE_TEL}">{PHONE_KE}</a></p>
    </section>'''


def footer(path=""):
    return f'''<footer class="site-footer gx-foot">
  <div class="fin">
    {_note(path)}
    <div class="fin__top">
      <div class="fin__talk">
        <a class="fin__mail" href="mailto:{EMAIL}">{EMAIL}</a>
        <p><a href="tel:{PHONE_KE_TEL}">{PHONE_KE}</a><a href="/contact/#offices-title">Nairobi and Juba</a></p>
      </div>
      <nav class="fin__nav" id="site-links" aria-label="Footer">
        <ul role="list">
          <li><a href="/services/">Services</a></li>
          <li><a href="/divisions/">Divisions</a></li>
          <li><a href="/group/">About</a></li>
          <li><a href="/contact/">Contact</a></li>
        </ul>
        <ul role="list">{"".join(f'<li><a href="{u}" rel="noopener me" target="_blank">{l.replace("Gallant on ", "")}<span class="visually-hidden"> (opens in a new tab)</span></a></li>' for u, i, l in SOCIALS)}</ul>
      </nav>
    </div>
    <div class="fin__word" data-word aria-hidden="true"><p>{"".join(f'<span style="--i:{i}"><b>{c}</b></span>' for i, c in enumerate("Gallant"))}</p><span class="gx-cur fin__cur" style="--k:#c9285f"><svg viewBox="0 0 16 16"><path d="M1.5 1.5l12 4.6-5.3 2.1-2.1 5.3z"/></svg><span class="gx-cur__n">See you there</span></span></div>
    <div class="fin__legal">
      <p>&copy; <span data-year>2026</span> Gallant Corporate Services Ltd</p>
      <ul role="list"><li><a href="/privacy/">Privacy</a></li><li><a href="/terms/">Terms</a></li><li><a href="/cookies/">Cookies</a></li></ul>
    </div>
  </div>
</footer>
<script src="/assets/js/site.js?v={JS_V}" defer></script>
<script src="/assets/js/gx.js?v={GX_JS_V}" defer></script>
</body>
</html>
'''


# Short service clips, self-hosted under /assets/video/. Add a file path per service id when Gallant sends footage.
SVC_VIDEO = {}

SVC_SUIT = {"gcs": "", "gbi": " gx-card--gbi", "gla": " gx-card--gla"}


SVC_PHOTO_EXT = (".jpg", ".webp", ".png")


def svc_media(i):
    """Photo for service card i (1-based) if one has been added, else the line drawing."""
    for ext in SVC_PHOTO_EXT:
        rel = f"/assets/img/svc/photo-{i}{ext}"
        if os.path.exists(os.path.join(ROOT, rel.lstrip("/"))):
            return rel, True
    return f"/assets/img/svc/svc-{i}.svg", False


SVC_ALT = ['Speaker on a round stage in front of a full conference hall', 'Conference hall set with round tables and presentation screens', 'Confetti falling over a crowd at a live event', 'Truck driving on an open road', 'Plain white T-shirt ready for branding', 'Blue, red and green recycling bins', 'Two people shaking hands', 'Laptop showing a reporting dashboard']
SVC_DIM = [(720, 760), (720, 760), (720, 760), (720, 760), (720, 760), (720, 760), (720, 760), (720, 760)]


def photo(n, sizes, lazy=True):
    """Stock stand-in number n (1 to 8). See assets/img/svc/CREDITS.md."""
    w, h = SVC_DIM[n - 1]
    p = f"/assets/img/svc/photo-{n}"
    return (f'<img src="{p}-360.webp" srcset="{p}-360.webp 360w, {p}.webp 720w" sizes="{sizes}" alt="{SVC_ALT[n - 1]}" '
            f'width="{w}" height="{h}"{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""} decoding="async">')


SVC_WORD = ["Strategy", "Conferences", "Activations", "Logistics", "Branding", "Sustainability", "Suppliers", "Reporting"]

SUITS = {  # drawn, so no phone swaps them for emoji
    "heart": "M10 17.6C4.2 13.3 1.8 10.2 1.8 7a4.2 4.2 0 0 1 8.2-1.5A4.2 4.2 0 0 1 18.2 7c0 3.2-2.4 6.3-8.2 10.6z",
    "spade": "M10 1.6c4.6 4.2 8 6.7 8 10.1a3.7 3.7 0 0 1-6.7 2.2c.2 2 .9 3.4 2.2 4.5h-7c1.3-1.1 2-2.5 2.2-4.5A3.7 3.7 0 0 1 2 11.7C2 8.3 5.4 5.8 10 1.6z",
    "diamond": "M10 1.2 17.2 10 10 18.8 2.8 10z",
    "club": "M10 1.6a4 4 0 0 1 3.3 6.3 4 4 0 1 1-1.9 6.5c.2 1.6.9 2.9 2.1 4h-7c1.2-1.1 1.9-2.4 2.1-4a4 4 0 1 1-1.9-6.5A4 4 0 0 1 10 1.6z",
}


def deck(uid="deck"):
    from urllib.parse import quote
    cards, idx = "", ""
    for i, (sid, name, desc, bullets, by) in enumerate(SVC_H):
        n = f"{i + 1:02d}"
        lis = "".join(f"<li>{b}</li>" for b in bullets)
        q = quote(name.replace("&amp;", "&"))
        art, is_photo = svc_media(i + 1)
        vid = SVC_VIDEO.get(sid)
        media = f'<img src="/assets/img/svc/photo-{i + 1}-360.webp" srcset="/assets/img/svc/photo-{i + 1}-360.webp 360w, {art} 720w" sizes="324px" alt="{SVC_ALT[i]}" width="{SVC_DIM[i][0]}" height="{SVC_DIM[i][1]}" loading="lazy" decoding="async">'
        if vid:
            media += f'<video muted loop playsinline preload="none" poster="{art}" data-src="{vid}" aria-hidden="true"></video>'
        suit = ("spade", "heart", "club", "diamond")[i % 4]
        pip = f'<span class="gx-card__rank">{"A" if i == 0 else i + 1}</span><svg viewBox="0 0 20 20"><path d="{SUITS[suit]}"/></svg>'
        cards += f'''<li class="gx-card gx-card--{suit}{" gx-card--photo" if is_photo else ""}" data-name="{n} {name}">
  <div class="gx-card__in">
    <button class="gx-card__face gx-card__front" type="button" data-flip aria-pressed="false" aria-label="{name}: see what's included">
      <span class="gx-card__media">{media}</span>
      <span class="gx-card__pip" aria-hidden="true">{pip}</span><span class="gx-card__pip gx-card__pip--end" aria-hidden="true">{pip}</span>
      <span class="gx-card__txt">
        <span class="gx-card__name">{name}</span>
        <span class="gx-card__desc">{SVC_SHORT[sid]}.</span>
      </span>
    </button>
    <div class="gx-card__face gx-card__back">
      <p class="gx-card__name">{name}</p>
      <ul role="list">{lis}</ul>
      <div class="gx-card__row"><a class="gx-card__ask" rel="nofollow" href="/contact/?service={q}">Ask about {SVC_WORD[i].lower()}</a><button class="gx-card__flip" type="button" data-flip aria-pressed="true">Back</button></div>
      <span class="gx-card__cover" aria-hidden="true"></span>
    </div>
  </div>
</li>'''
        idx += f'<li><a href="/services/#{sid}" data-deck-go="{i}" ><span>{name}</span></a></li>'
    return f'''<div class="gx-deck" data-deck>
  <div class="gx-deck__table">
    <ul class="gx-deck__stack" role="list" aria-label="Service cards">{cards}</ul>
    <div class="gx-deck__ctrl">
      <button type="button" data-deck-prev aria-label="Previous card"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
      <button type="button" data-deck-next aria-label="Next card"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
    </div>
    <ol class="gx-deck__index" role="list" aria-label="Jump to a service">{idx}</ol>
    <p class="visually-hidden" aria-live="polite" data-deck-live></p>
  </div>
</div>'''


def company_cards():
    """The three companies, side by side."""
    cos = [
        ("gcs", "/assets/brand-lion.png", "Gallant Corporate Services",
         "Runs the whole event: planning, logistics, suppliers, the day itself and the closeout report.", "/group/", "Who does what"),
        ("gbi", "/assets/gbi-lockup.png", "Gallant Branding International",
         "Makes the apparel, signage and merchandise at 56 Nanyuki Road, so design changes don't wait on an outside printer.", "/divisions/#gbi", "See the production floor"),
        ("gla", "/assets/gla-logo-clean.png", "Gallant Loop Africa",
         "Recovers banners, lanyards and fabric after the event and remakes them, with ESG results you can report.", "/divisions/#gla", "How recovery works"),
    ]
    firms = "".join(
        f'<article class="gx-firm"><span class="gx-firm__logo">{pic(logo, name + " logo", h=40)}</span><div><h3 class="gx-firm__name">{name}</h3>'
        f'<p class="gx-firm__desc">{desc}</p><a class="text-link" href="{href}">{cta}</a></div></article>'
        for k, logo, name, desc, href, cta in cos)
    return f'<div class="gx-firms">{firms}</div>'


# =========================================================================== PAGES
def tiles(items):
    """Reasons as coloured tiles, each with a small working scene. items: (scene, title, text)"""
    tick = '<svg class="st-tick" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10.5l4 4 8-9"/></svg>'

    def cur(name, colour, style):
        return f'<span class="gx-cur st-cur" style="--k:{colour};{style}"><svg viewBox="0 0 16 16"><path d="M1.5 1.5l12 4.6-5.3 2.1-2.1 5.3z"/></svg><span class="gx-cur__n">{name}</span></span>'
    sheet = lambda rows: '<div class="st-sheet">' + "".join(f'<span style="--i:{i}">{w}{tick}</span>' for i, w in enumerate(rows)) + "</div>"
    art = {
        "roof": '<div class="bt-roof"><svg viewBox="0 0 240 90" fill="none"><path pathLength="1" d="M8 82 120 12 232 82" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg><p><span style="--i:0">Plan</span><span style="--i:1">Make</span><span style="--i:2">Recover</span></p></div>',
        "sheet": sheet(["Budget approved", "Payments tracked", "Closeout signed"]),
        "loop": '<div class="bt-loop"><svg viewBox="0 0 300 220" fill="none" stroke-linecap="round" stroke-linejoin="round"><g class="bl__b"><path class="bl__f" d="M28 74h72v78l-12-9-12 9-12-9-12 9-12-9-12 9z"/><path d="M20 74h88M64 74V60"/><path class="bl__t" d="M44 94h40M44 108h26"/></g><g class="bl__g"><path class="bl__f" d="M200 90h72l7 66q1 8-7 8h-72q-8 0-7-8z"/><path d="M217 104V84q0-20 19-20t19 20v20"/><path class="bl__t" d="M221 128h30M221 141h20"/></g><path class="bl__a" pathLength="1" d="M88 48Q150 4 212 48"/><path class="bl__h" d="M195.0 47.9L212 48L206.3 32.0"/><path class="bl__a bl__a--2" pathLength="1" d="M212 178Q150 222 88 178"/><path class="bl__h bl__h--2" d="M105.0 178.1L88 178L93.7 194.0"/></svg></div>',
        "both": '<div class="bt-both"><span style="--i:0">Government summit</span><span style="--i:1">Corporate launch</span></div>',
        "road": f'<div class="st-road"><svg viewBox="0 0 400 230" fill="none"><path class="st-road__base" d="M340 176C262 190 236 134 262 104c34-38-6-70-66-50-52 18-84 0-108-22"/><path class="st-road__go" pathLength="1" d="M340 176C262 190 236 134 262 104c34-38-6-70-66-50-52 18-84 0-108-22"/><circle cx="340" cy="176" r="9"/><circle cx="88" cy="32" r="9"/></svg>{cur("Nairobi", "#1c1b19", "left:78%;top:78%")}{cur("Juba", "#c2255a", "left:25%;top:17%")}</div>',
        "press": f'<div class="bt-press"><span>YOUR LOGO</span>{cur("Our own floor", "#c22d7e", "left:56%;top:66%")}</div>',
    }
    return f'<ul class="bts bts--{len(items)}" role="list">' + "".join(
        f'<li class="bt bt--{k}"><div class="bt__art" aria-hidden="true">{art[k]}</div><h3 class="bt__t">{t}</h3><p class="bt__d">{d}</p></li>' for k, t, d in items) + "</ul>"


def build_home():
    svc = "".join(
        f'<li><span class="svc-list__num">{i + 1:02d}</span><span class="svc-list__name"><a class="svc-list__link" href="/services/#{s[0]}">{s[1]}</a>'
        f'{"" if s[4] == "gcs" else f"<span class=\"svc-list__by svc-list__by--{s[4]}\">via {BY[s[4]].replace(chr(71)+"allant ", "")}</span>"}</span>'
        f'<span class="svc-list__desc">{s[2]}</span><span class="svc-list__arrow" aria-hidden="true">{ARROW}</span></li>'
        for i, s in enumerate(SVC_H))
    reasons = [
        ("roof", "One contract instead of many", "One scope, one invoice trail and one team answerable for the day. Fewer handovers mean fewer things that can slip."),
        ("press", "Branding made on our own floor", "Signage, apparel and print come off our production floor at 56 Nanyuki Road, so a late design change doesn't wait on an outside printer."),
        ("sheet", "Paperwork that passes review", "Budgets tracked, suppliers reconciled and closeout documents ready for whoever signs off. Built for public procurement."),
        ("loop", "ESG results you can report", "Gallant Loop Africa recovers banners, lanyards and fabric after the event and remakes them, with outcomes you can put in a report."),
    ]
    main = f'''<section class="gx-hero" aria-labelledby="hero-title" data-hero>
  <h1 class="gx-hero__h" id="hero-title"><span class="gx-l"><span class="gx-t" style="--d:3">Great</span> <span class="gx-t" style="--d:1">events</span></span> <span class="gx-l"><span class="gx-t" style="--d:2">are</span> <span class="gx-chip" aria-hidden="true"><img class="is-on" src="/assets/img/chip-planning-216.webp" srcset="/assets/img/chip-planning-216.webp 216w, /assets/img/chip-planning.webp 432w" sizes="(max-width: 860px) 62px, 200px" alt="Bright conference hall set with round tables" width="432" height="240" data-chip="planning"><img src="/assets/img/chip-delivery-216.webp" srcset="/assets/img/chip-delivery-216.webp 216w, /assets/img/chip-delivery.webp 432w" sizes="(max-width: 860px) 62px, 200px" alt="Ballroom laid out for a gala dinner" width="432" height="240" data-chip="delivery" loading="lazy"><img src="/assets/img/chip-branding-216.webp" srcset="/assets/img/chip-branding-216.webp 216w, /assets/img/chip-branding.webp 432w" sizes="(max-width: 860px) 62px, 200px" alt="Plain white T-shirt ready for branding" width="432" height="240" data-chip="branding" loading="lazy"><img src="/assets/img/chip-teamwork-216.webp" srcset="/assets/img/chip-teamwork-216.webp 216w, /assets/img/chip-teamwork.webp 432w" sizes="(max-width: 860px) 62px, 200px" alt="Two people shaking hands" width="432" height="240" data-chip="teamwork" loading="lazy"></span> <span class="gx-t" style="--d:0">built</span> <span class="gx-t" style="--d:3">on</span></span> <span class="gx-l"><span class="gx-t" style="--d:1">great</span> <span class="gx-slot" data-slot><span class="gx-w gx-w--planning is-on">planning</span></span></span></h1>
  <p class="gx-hero__sub">Event production, conferences and in-house branding for government, banks and NGOs in Kenya and South Sudan.</p>
  <a class="gx-hero__go" href="/contact/">Get a proposal</a>
  <ul class="gx-hero__links" role="list">
    <li><a class="is-now" data-for="planning" href="/services/#svc-1">Planning {ARROW}</a></li>
    <li><a data-for="delivery" href="/services/#svc-4">Delivery {ARROW}</a></li>
    <li><a data-for="branding" href="/services/#svc-5">Branding {ARROW}</a></li>
  </ul>
  <button class="gx-hero__pause" type="button" data-hero-pause hidden aria-pressed="false" aria-label="Pause the animation"><i></i></button>
</section>

<section class="logos" id="clients" aria-labelledby="clients-title">
  <div class="container">
    <h2 class="logos__label" id="clients-title">Some of the institutions we have worked with</h2>
    {logo_wall()}
  </div>
</section>

<section class="section" aria-labelledby="group-title">
  <div class="container">
    <div class="gx-head2">
      <h2 class="h2" id="group-title">Three companies, <span style="white-space:nowrap">{m("ring", "one contract")}<span class="gx-tight">,</span></span> one team answerable for the day</h2>
      <p class="lead">Most agencies stitch an event together from outside suppliers, and every handover adds cost and risk. Gallant keeps planning, manufacturing and material recovery in-house, so quality, timelines and accountability stay with one team.</p>
    </div>
    {company_cards()}
  </div>
</section>

<section class="gx-run-text" data-run-text>
  <div class="gx-run-text__pin"><p class="gx-run-text__line">One team plans it, builds it, runs it on the day and clears up after</p></div>
</section>

<section class="section gx-stats-sec" aria-labelledby="reach-title">
  <div class="container">
    <div class="gx-nums-head">
      <h2 class="h2" id="reach-title">{names("Two countries, and a production floor of our own", ("Nairobi", "--k:#5b4ff0;--x:91%;--y:2%;--w:.3s"), ("Juba", "--k:#d9601a;--x:101%;--y:56%;--w:.5s"))}</h2>
      <p class="lead">A decade of production experience, working for institutions that cannot afford a bad day.</p>
    </div>
    <dl class="gx-nums">
      <div class="gx-num"><dt>Years</dt><dd><span class="gx-num__n" data-count>10+</span><span class="gx-num__d">Combined production experience</span></dd></div>
      <div class="gx-num"><dt>Institutions</dt><dd><span class="gx-num__n" data-count>50+</span><span class="gx-num__d">Public and private clients served</span></dd></div>
      <div class="gx-num"><dt>Countries</dt><dd><span class="gx-num__n" data-count>2</span><span class="gx-num__d">Offices in Kenya and South Sudan</span></dd></div>
    </dl>
  </div>
</section>

<section class="section gx-deck-sec" aria-labelledby="svc-title">
  <div class="container">
    <div class="gx-head2">
      <h2 class="h2" id="svc-title">Hire us for {m("box", "one service")} or all eight</h2>
      <p class="lead">The same team runs a single workstream or the whole production. Flip a card to see what's included.</p>
    </div>
    {deck()}
  </div>
</section>

<section class="section section--paper-2" aria-labelledby="process-title">
  <div class="container">
    <div class="section-head">
      <div>
        <h2 class="h2" id="process-title">How we run an event, from concept to {m("hl", "closeout")}</h2>
      </div>
      <p class="lead">Five stages, one accountable team. You always know what happens next, who owns it and what it costs.</p>
    </div>
    {process_block()}
  </div>
</section>

<section class="section" aria-labelledby="why-title">
  <div class="container">
    <h2 class="h2 bts__h" id="why-title">What you get from {m("ring", "one contract")}</h2>
    {tiles(reasons)}
  </div>
</section>

<section class="section section--paper-2" aria-labelledby="faq-title">
  <div class="container split">
    <div>
      <h2 class="h2" id="faq-title">What clients ask before they call</h2>
      <p class="lead mt-m">Something else on your mind? Email <a class="text-link" href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    </div>
    {faq_block(FAQ)}
  </div>
</section>
'''
    title = "Event Production & Branding in Nairobi | Gallant"
    desc = "Gallant produces conferences, government events and brand activations in Nairobi, planned, built and delivered under one roof."
    page("/", title, desc, "home", main, extra_ld=[faq_ld(FAQ)])


def build_group():
    rows = [
        ("Event strategy &amp; production", ["gcs"]), ("MICE &amp; conference management", ["gcs"]), ("Logistics &amp; site operations", ["gcs"]),
        ("Apparel, signage &amp; branding", ["gbi", "gcs"]), ("Brand activations &amp; experiences", ["gcs", "gbi"]),
        ("Sustainable event solutions", ["gla", "gcs"]), ("Upcycling &amp; ESG reporting", ["gla", "gcs"]), ("Financial reporting &amp; closeout", ["gcs"]),
    ]
    def owner(ks):
        return f"led by {BY[ks[0]]}" + (f", with {BY[ks[1]]}" if len(ks) > 1 else "")
    caps = "".join(
        f'<li class="cap cap--{ks[0]}" data-by="{" ".join(ks)}"><span class="cap__n">{n}</span><i aria-hidden="true"></i><span class="visually-hidden">, {owner(ks)}</span></li>'
        for n, ks in rows)
    who = "".join(f'<label class="pick pick--{k}"><input type="radio" name="who" value="{k}"{" checked" if k == "all" else ""}><span>{"<i></i>" if k != "all" else ""}{t}</span></label>'
                  for k, t in (("all", "All three"), ("gcs", "Corporate Services"), ("gbi", "Branding International"), ("gla", "Loop Africa")))
    reasons = [
        ("roof", "The one-roof advantage", "Event management, in-house manufacturing and sustainability combined, reducing supply-chain risk and giving clients a single point of accountability."),
        ("sheet", "Procurement and compliance ready", "Structured for public procurement, with budgeting, payment tracking and audit-ready closeout documentation on every project."),
        ("loop", "A measurable sustainable edge", "Gallant Loop Africa provides reportable ESG outcomes for clients and donors seeking green event solutions."),
        ("both", "Public and corporate fluency", "Equally at home inside a government convening or a corporate brand activation, with the same disciplined delivery either way."),
        ("road", "Regional delivery capability", "Headquartered in Nairobi, with delivery experience extending into South Sudan and across East Africa."),
    ]
    main = f'''<section class="ab" aria-labelledby="pg-title">
  <div class="container ab__in">
    <h1 class="ab__h" id="pg-title">A single accountable partner, <span class="ab__l">from first concept to {m("hl", "final report")}</span></h1>
    <p class="lead ab__p">Gallant Corporate Services Ltd is a Nairobi-based holding company delivering event production, brand experiences and public-sector convenings across Kenya and East Africa.</p>
    <p class="ab__go"><a class="gx-pill" href="/contact/">Talk to the team</a></p>
  </div>
  <div class="ab__stage" data-fan>
    <div class="ab__c ab__c--1" style="--n:-2" aria-hidden="true"><div class="ab__card ab__sketch">
      <svg viewBox="0 0 220 210" fill="none" stroke="#1c1b19" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 150c40 5 128 6 178-1M22 150l-10 24c60 8 142 7 198-1l-10-24M44 148 45 62c30-6 98-7 131-1l1 87M45 62l-1-8c40-8 96-8 133-1l-1 8M62 78c30-4 66-4 97 0M62 78l1 46c30 4 64 4 95 0l1-46"/><path d="M60 40 74 58M160 40l-14 18M110 34v20"/><path stroke="#d62e6a" stroke-width="3.2" d="M78 104c16-14 20 16 34 2s18 12 32-4"/><path d="M30 192c8-7 14 5 22-1s14 5 22-1 14 5 22-1 14 5 22-1 14 5 22-1 14 5 22-1 10 4 18 0" opacity=".55"/></svg>
      <p>First concept</p></div></div>
    <figure class="ab__c ab__c--2" style="--n:-1"><div class="ab__card ab__photo">{photo(2, "(max-width: 860px) 34vw, 250px", False)}</div></figure>
    <figure class="ab__c ab__c--3" style="--n:0"><svg class="ab__strap" viewBox="0 0 300 170" fill="none" aria-hidden="true"><path d="M150 168C96 120 20 92 40 44 58 2 242 2 260 44c20 48-56 76-110 124" stroke="#d62e6a" stroke-width="17"/><path d="M150 168C96 120 20 92 40 44 58 2 242 2 260 44c20 48-56 76-110 124" stroke="#fff" stroke-opacity=".28" stroke-width="1.6" stroke-dasharray="5 5"/></svg>
      <div class="ab__card ab__badge"><i aria-hidden="true"></i>{photo(1, "(max-width: 860px) 38vw, 270px", False)}<p aria-hidden="true"><b>All access</b><span>Event day</span></p></div></figure>
    <figure class="ab__c ab__c--4" style="--n:1"><div class="ab__card ab__photo">{photo(5, "(max-width: 860px) 34vw, 250px", False)}</div></figure>
    <div class="ab__c ab__c--5" style="--n:2" aria-hidden="true"><div class="ab__card ab__report">
      <p>Final report</p><ul role="list"><li>Budget</li><li>Suppliers</li><li>Attendance</li><li>Recovery</li></ul><img src="/assets/img/post-seal.webp" alt="" width="520" height="520" decoding="async"></div></div>
  </div>
</section>

<section class="section cr-sec" aria-labelledby="org-title">
  <div class="container">
    <h2 class="h2 cr-h" id="org-title">One holding company, two specialist divisions</h2>
    <div class="cr" data-crayon>
      <article class="cr__stop cr__stop--1">{pic("/assets/brand-lion.png", "Gallant Corporate Services lion mark", h=52)}<h3>Gallant Corporate Services</h3><p>The parent company. It plans the event, runs the day and answers for the budget, from concept to closeout.</p><a class="text-link" href="/divisions/#gcs">Event production</a></article>
      <article class="cr__stop cr__stop--2">{pic("/assets/gbi-lockup.png", "Gallant Branding International logo", h=56)}<h3>Gallant Branding International</h3><p>Makes what the event needs: apparel, signage and corporate branding, on our own production floor.</p><a class="text-link" href="/divisions/#gbi">The manufacturing arm</a></article>
      <article class="cr__stop cr__stop--3">{pic("/assets/gla-lockup.png", "Gallant Loop Africa logo", h=72)}<h3>Gallant Loop Africa</h3><p>Takes back the banners, lanyards and fabric afterwards, and remakes them for the next event.</p><a class="text-link" href="/divisions/#gla">The circular arm</a></article>
    </div>
  </div>
</section>

<section class="section section--paper-2" aria-labelledby="who-title">
  <div class="container">
    <div class="section-head">
      <div>
        <h2 class="h2" id="who-title">Who does what, and who owns it</h2>
      </div>
      <p class="lead">Every capability an event needs, mapped to the entity that owns it. One team coordinates all three.</p>
    </div>
    <div class="caps-box" data-caps>
      <fieldset class="picks"><legend class="visually-hidden">Show who leads what</legend>{who}</fieldset>
      <ul class="caps" role="list">{caps}</ul>
      <p class="caps__key" aria-live="polite" data-caps-key>The dot shows who leads.</p>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="market-title">
  <div class="container">
    <div class="gx-head2">
      <h2 class="h2" id="market-title">Kenya's events are {m("hl", "growing")}, and we are in the middle of it</h2>
      <p class="lead">Kenya is one of Africa's leading destinations for meetings, conferences and exhibitions. In 2024 that looked like this.</p>
    </div>
    <dl class="mk">
      <div class="mk__c"><dt>Local delegates hosted at conferences</dt><dd class="gx-num__n" data-count>699K</dd></div>
      <div class="mk__c"><dt>International delegates hosted at conferences</dt><dd class="gx-num__n" data-count>37,405</dd></div>
      <div class="mk__c"><dt>Share of tourism arrivals that came for meetings and events</dt><dd class="gx-num__n" data-count>27%</dd></div>
      <div class="mk__c"><dt>Travel and tourism's contribution to GDP</dt><dd class="gx-num__n" data-count>KSh&nbsp;1.2T</dd></div>
    </dl>
    <p class="source">Source: Tourism Research Institute (Kenya) and WTTC, 2024.</p>
  </div>
</section>

<section class="section" aria-labelledby="why-title">
  <div class="container">
    <h2 class="h2 bts__h" id="why-title">What Gallant brings to a contract</h2>
    {tiles(reasons)}
  </div>
</section>'''
    page("/group/", "The Gallant Group: Events, Branding & Upcycling",
         "One group, three capabilities: Gallant Corporate Services runs the event, Gallant Branding International makes it, Gallant Loop Africa upcycles it.",
         "group", main, crumbs=[("The Group", "/group/")], page_type="AboutPage")




def build_services():
    from urllib.parse import quote
    rows = shots = ""
    for i, (sid, name, desc, bullets, by) in enumerate(SVC_H):
        lis = "".join(f"<li>{b}</li>" for b in bullets)
        shots += f'<figure{" class=\"is-on\"" if i == 0 else ""} data-shot="{sid}">{photo(i + 1, "(max-width: 900px) 1px, 460px")}<figcaption>{name}</figcaption></figure>'
        rows += f'''<details class="sv" id="{sid}" name="service">
  <summary><h2 class="sv__word">{SVC_WORD[i]}</h2><span class="sv__plus" aria-hidden="true"></span></summary>
  <div class="sv__more">
    <div class="sv__photo">{photo(i + 1, "(max-width: 900px) 92vw, 1px")}</div>
    <h3 class="sv__name">{name}</h3>
    <p class="sv__desc">{desc}</p>
    <ul class="sv__points" role="list">{lis}</ul>
    <div class="sv__foot"><a class="gx-pill" rel="nofollow" href="/contact/?service={quote(name.replace("&amp;", "&"))}">Request this service</a>{tag(by, "Led by " + BY[by])}</div>
  </div>
</details>'''
    svc_ld = {"@type": "ItemList", "@id": SITE + "/services/#list", "name": "Gallant event services", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "item": {"@type": "Service", "@id": SITE + "/services/#" + s[0], "name": s[1], "description": s[2],
                                                          "serviceType": s[1], "provider": {"@id": SITE + "/#org"},
                                                          "areaServed": [{"@type": "Country", "name": "Kenya"}, {"@type": "Country", "name": "South Sudan"}]}}
        for i, s in enumerate(SERVICES)]}
    main = f'''<section class="sv-page" aria-labelledby="pg-title">
  <div class="container">
    <h1 class="sv-h" id="pg-title">What we can do for your event</h1>
    <div class="sv-grid" data-services>
      <div class="sv-shots" aria-hidden="true">{shots}</div>
      <div class="sv-list">{rows}</div>
    </div>
  </div>
</section>

<section class="section section--paper-2" id="process" aria-labelledby="process-title">
  <div class="container">
    <div class="section-head">
      <div>
        <h2 class="h2" id="process-title">How we run an event, from concept to {m("hl", "closeout")}</h2>
      </div>
      <p class="lead">Five stages, one accountable team. Join at any stage or hand us the whole thing.</p>
    </div>
    {process_block()}
  </div>
</section>'''
    page("/services/", "Event Services in Nairobi & East Africa | Gallant",
         "Event strategy and production, conferences, brand activations, logistics, signage and apparel, sustainable events and audit-ready reporting in Kenya.",
         "services", main, crumbs=[("Services", "/services/")], page_type="CollectionPage", extra_ld=[svc_ld])


def build_divisions():
    loop_svg = '''<svg viewBox="0 0 400 400" role="img" aria-labelledby="loop-t">
  <title id="loop-t">The Gallant Loop Africa cycle: recover, remake, report</title>
  <defs><marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="#1e5b3e"/></marker></defs>
  <circle cx="200" cy="200" r="140" fill="none" stroke="#e1ddd3" stroke-width="2"/>
  <path d="M 228 62 A 140 140 0 0 1 332 236" fill="none" stroke="#1e5b3e" stroke-width="3" marker-end="url(#ah)"/>
  <path d="M 300 300 A 140 140 0 0 1 100 300" fill="none" stroke="#1e5b3e" stroke-width="3" marker-end="url(#ah)"/>
  <path d="M 68 236 A 140 140 0 0 1 172 62" fill="none" stroke="#1e5b3e" stroke-width="3" marker-end="url(#ah)"/>
  <g font-family="Inter, sans-serif" text-anchor="middle">
    <circle cx="200" cy="60" r="40" fill="#1e5b3e"/><text x="200" y="66" fill="#fff" font-size="16" font-weight="600">Recover</text>
    <circle cx="321" cy="270" r="40" fill="#1e5b3e"/><text x="321" y="276" fill="#fff" font-size="16" font-weight="600">Remake</text>
    <circle cx="79" cy="270" r="40" fill="#1e5b3e"/><text x="79" y="276" fill="#fff" font-size="16" font-weight="600">Report</text>
  </g>
  <image href="/assets/gla-logo-clean.png" x="146" y="160" width="108" height="97"/>
</svg>'''
    led = "".join(f'<li><a href="/services/#{x[0]}">{x[1]}</a></li>' for x in SVC_H if x[4] == "gcs")

    def facts(*rows):
        return '<dl class="dir__facts">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"

    def row(cid, name, role, does, visual, title, body, side, cta, href):
        return f'''<details class="dir" id="{cid}" name="company">
  <summary><h2 class="dir__name">{name}</h2><span class="dir__role">{role}</span><span class="dir__does">{does}</span><span class="dir__plus" aria-hidden="true"></span></summary>
  <div class="dir__more">
    <div class="dir__pic">{visual}</div>
    <div class="dir__say"><h3>{title}</h3>{body}</div>
    <div class="dir__side">{side}</div>
    <a class="gx-pill dir__go" href="{href}">{cta}</a>
  </div>
</details>'''
    size = "(max-width: 860px) 92vw, 380px"
    rows = row("gcs", "Corporate Services", "Event production", "Plans and runs the event", photo(1, size),
               "The team that answers for the day",
               "<p>Gallant Corporate Services runs the whole event: planning, logistics, suppliers, the day itself and the closeout report.</p>",
               facts(("Offices", "Nairobi CBD and Juba"), ("Leads", f'<ul class="chipset" role="list">{led}</ul>')), "Request a proposal", "/contact/")
    rows += row("gbi", "Branding International", "Manufacturing", "Makes what delegates see", photo(5, size),
                "One floor makes everything your delegates see",
                "<p>Outsourcing critical branding adds risk to cost, quality and timelines. Gallant Branding International removes it by keeping manufacturing in-house.</p><p>For procurement officers and brand managers, that means fewer points of failure, and one party accountable for everything delegates and the public see.</p>",
                facts(("Production floor", "56 Nanyuki Road, Industrial Area"), ("In-house production", "10+ years"), ("Makes", '<ul class="chipset" role="list"><li>Industrial apparel</li><li>Large-format signage</li><li>Corporate branding</li><li>Embroidery &amp; finishing</li></ul>')),
                "Get a branding quote", "/contact/?service=Branded%20apparel%2C%20signage%20%26%20merchandise")
    rows += row("gla", "Loop Africa", "Circular economy", "Remakes what is left over", f'<div class="dir__loop">{loop_svg}</div>',
                "Every event leaves materials behind. We put them back to work",
                "<p>Gallant Loop Africa upcycles post-use banners, lanyards, stage fabrics and signage into new delegate kits and corporate products.</p><p>For clients and donors with ESG targets, it turns disposal cost into a measurable, reportable advantage.</p>",
                facts(("Recover", "Post-use materials collected on site"), ("Remake", "Upcycled into kits and products"), ("Report", "Measurable ESG outcomes documented")),
                "Plan a sustainable event", "/contact/?service=Sustainable%20event%20solutions")
    main = f'''<section class="sv-page" aria-labelledby="pg-title">
  <div class="container">
    <h1 class="sv-h" id="pg-title">Three companies, one team for your event</h1>
    <div class="dirs" data-dirs>{rows}</div>
  </div>
</section>'''
    gbi = dict(ORG["subOrganization"][0]); gbi["parentOrganization"] = {"@id": SITE + "/#org"}
    gla = dict(ORG["subOrganization"][1]); gla["parentOrganization"] = {"@id": SITE + "/#org"}
    page("/divisions/", "Divisions: Gallant Branding International & Loop Africa",
         "GBI makes apparel, large-format signage and corporate branding in-house. Gallant Loop Africa upcycles event materials into kits with ESG data.",
         "divisions", main, crumbs=[("Divisions", "/divisions/")], extra_ld=[gbi, gla])


def build_contact():
    opts = [("Conference or MICE", "a conference"), ("Public-sector convening", "a public-sector meeting"), ("Brand activation or launch", "a brand launch"),
            ("AGM or corporate event", "an AGM"), ("Branding, apparel & signage", "branding and apparel"), ("Sustainable events", "a sustainable event"), ("Something else", "something else")]
    kes = [("Under KSh 1M", "Under KSh 1M"), ("KSh 1M to 5M", "KSh 1M to 5M"), ("KSh 5M to 20M", "KSh 5M to 20M"), ("Over KSh 20M", "Over KSh 20M"),
           ("Donor-funded, to be confirmed", "Donor-funded"), ("", "I'd rather not say")]
    svc_pills = "".join(f'<label class="pick"><input type="radio" name="service" value="{esc(v)}"{" id=\"f-service\" required aria-describedby=\"f-service-err\"" if i == 0 else ""}><span><i></i>{t}</span></label>' for i, (v, t) in enumerate(opts))
    kes_pills = "".join(f'<label class="pick"><input type="radio" name="budget" value="{esc(v)}"{" checked" if not v else ""}><span><i></i>{t}</span></label>' for v, t in kes)
    from urllib.parse import quote_plus
    ids = ["nairobi-cbd", "nairobi-industrial-area", "juba"]
    offices = "".join(
        f'''<label class="spot" id="{ids[i]}"><input type="radio" name="spot" value="{esc(o[4])}"{" checked" if i == 0 else ""}><span class="spot__b"><strong>{o[0]}</strong><span>{o[1]}, {o[2]}</span></span></label>''' for i, o in enumerate(OFFICES))
    links = "".join(f'<li><a class="text-link" href="https://www.google.com/maps/dir/?api=1&amp;destination={quote_plus(o[4])}" rel="noopener" target="_blank">Directions to {o[0]}</a></li>' for o in OFFICES)
    ways = "".join(f'<label class="pick"><input type="radio" name="way" value="{v}"{" checked" if i == 0 else ""}><span>{t}</span></label>' for i, (v, t) in enumerate([("driving", "Drive"), ("transit", "Bus"), ("walking", "Walk")]))
    main = f'''<section class="ct" aria-labelledby="pg-title">
  <div class="container">
    <div class="ct__top">
      <div><p class="ct__hi" data-greet aria-live="polite"></p>
      <h1 class="h1" id="pg-title">Let's talk about<br>{m("ring", "your event")}</h1></div>
      <ul class="ct__call" role="list">
        <li><a href="tel:{PHONE_KE_TEL}"><span><small>Call Nairobi</small><span data-scramble>{PHONE_KE}</span></span><span class="ct__ico" aria-hidden="true">{icon("phone")}</span></a></li>
        <li><a href="tel:{PHONE_SS_TEL}"><span><small>Call Juba</small><span data-scramble>{PHONE_SS}</span></span><span class="ct__ico" aria-hidden="true">{icon("phone")}</span></a></li>
        <li><a href="mailto:{EMAIL}"><span><small>Email</small><span data-scramble>{EMAIL}</span></span><span class="ct__ico" aria-hidden="true">{icon("mail")}</span></a></li>
      </ul>
    </div>
    <form class="say" id="enquiry-form" action="https://formsubmit.co/{EMAIL}" method="POST" data-endpoint="{FORM_ENDPOINT}" data-mailto="{EMAIL}" novalidate>
      <input type="hidden" name="_subject" value="New enquiry from the website">
      <input type="hidden" name="_next" value="{SITE}/contact/?sent=1#form-success">
      <input type="hidden" name="_template" value="table">
      <div class="hp" aria-hidden="true"><label for="f-hp">Leave this empty</label><input id="f-hp" type="text" name="_honey" tabindex="-1" autocomplete="off"></div>
      <div class="say__row">
        <span class="say__f"><label for="f-name">Hi! My name is</label><span class="say__in"><input id="f-name" name="name" type="text" autocomplete="name" required aria-describedby="f-name-err" placeholder="Type your name*"><span class="field__error" id="f-name-err"></span></span></span>
        <span class="say__f"><label for="f-org">and I work at</label><span class="say__in"><input id="f-org" name="organisation" type="text" autocomplete="organization" placeholder="Type your organisation"></span></span>
      </div>
      <div class="say__row say__row--pills" role="radiogroup" aria-labelledby="q-service"><span class="say__q" id="q-service">I'm planning</span>{svc_pills}<span class="field__error" id="f-service-err"></span></div>
      <div class="say__row say__row--pills" role="radiogroup" aria-labelledby="q-budget"><span class="say__q" id="q-budget">My budget is around</span>{kes_pills}</div>
      <div class="say__row">
        <span class="say__f"><label for="f-email">Reach me at</label><span class="say__in"><input id="f-email" name="email" type="email" autocomplete="email" required aria-describedby="f-email-err" placeholder="Type your work email*"><span class="field__error" id="f-email-err"></span></span></span>
        <span class="say__f"><label for="f-phone">or call</label><span class="say__in"><input id="f-phone" name="phone" type="tel" autocomplete="tel" placeholder="Type your phone number"></span></span>
      </div>
      <div class="say__row">
        <span class="say__f say__f--date"><label for="f-date">The date, if I know it, is</label><span class="say__in"><input id="f-date" name="date" type="date" aria-describedby="f-date-err"><span class="field__error" id="f-date-err"></span></span></span>
      </div>
      <div class="say__row say__row--more"><label for="f-msg">Here is more about it:</label>
        <span class="say__in"><textarea id="f-msg" name="message" rows="1" required aria-describedby="f-msg-err" placeholder="Venue, number of guests, anything useful*"></textarea><span class="field__error" id="f-msg-err"></span></span></div>
      <div class="say__end">
        <div class="say__ok"><label class="consent"><input id="f-consent" name="consent" type="checkbox" value="yes" required aria-describedby="f-consent-err"><span>I agree that Gallant may use these details to respond to my enquiry, as described in the <a class="text-link" href="/privacy/">privacy policy</a>*</span></label><span class="field__error" id="f-consent-err"></span></div>
        <div class="say__go"><button class="btn btn--primary send" type="submit"><span class="send__t">Send enquiry</span></button><p class="form-status" role="status" aria-live="polite"></p><p class="send__help" hidden><a class="gx-pill" data-help-mail href="mailto:{EMAIL}">Email it instead</a><a class="gx-pill gx-pill--soft" href="tel:{PHONE_KE_TEL}">Call {PHONE_KE}</a></p></div>
      </div>
    </form>
    <div class="post" data-post hidden>
      <div class="post__s" aria-hidden="true">
        {env_img("inside")}
        <div class="post__letter"><p>Dear Gallant,</p><p data-letter></p><p data-sign></p></div>
        {env_img("front")}
        <span class="post__flap">{env_img("open")}{env_img("flap")}</span>
        {env_img("twine")}
        <img class="post__seal" src="/assets/img/post-seal.webp" alt="" width="520" height="520" loading="lazy" decoding="async">
        <img class="post__stamp" src="/assets/img/post-stamp.webp" alt="" width="360" height="640" loading="lazy" decoding="async">
      </div>
      <p class="post__say" role="status"></p>
    </div>
    <div class="success-panel" id="form-success" hidden tabindex="-1">
      <h2 class="h2">Thank you. Your enquiry is with us</h2>
      <ol class="ct__steps" role="list"><li><p class="ct__when">Now</p><h3>We read your brief</h3><p>A producer goes through your goal, date and guest numbers.</p></li><li><p class="ct__when">Next</p><h3>We call you</h3><p>A short talk to agree what is in, what is out and what it must achieve.</p></li><li><p class="ct__when">Usually in two working days</p><h3>You get a proposal</h3><p>Scope, budget and plan in one document, ready to share with your team.</p></li></ol>
      <p class="body">Urgent? Call <a class="text-link" href="tel:{PHONE_KE_TEL}">{PHONE_KE}</a>.</p>
    </div>
  </div>
</section>

<section class="section section--paper-2" aria-labelledby="offices-title">
  <div class="container">
    <h2 class="h2 map__h" id="offices-title">Three offices in two countries</h2>
    <div class="map" data-map>
      <div class="map__side">
        <fieldset class="spots"><legend class="visually-hidden">Choose an office</legend>{offices}</fieldset>
        <form class="map__go" data-route>
          <label class="visually-hidden" for="m-from">Where are you coming from?</label>
          <input id="m-from" type="text" autocomplete="street-address" placeholder="Where are you coming from?">
          <div class="map__ways" role="radiogroup" aria-label="How you are travelling">{ways}</div>
          <div class="map__btns"><button class="btn btn--primary" type="submit">Show the route</button><a class="text-link" data-open href="https://www.google.com/maps/dir/?api=1&amp;destination={quote_plus(OFFICES[0][4])}" rel="noopener" target="_blank">Open in Google Maps<span class="visually-hidden"> (opens in a new tab)</span></a></div>
        </form>
      </div>
      <div class="map__view">
      </div>
      <noscript><ul>{links}</ul></noscript>
    </div>
  </div>
</section>'''
    page("/contact/", "Contact Gallant Corporate Services | Nairobi & Juba",
         "Request an event proposal from Gallant. Call +254 740 00 00 10, email sales@gallantbranding.co.ke, or visit us in Nairobi or Juba.",
         "contact", main, crumbs=[("Contact", "/contact/")], page_type="ContactPage")


def build_brand():
    sw = [("Paper", "#F4F1EA", "Backgrounds"), ("Ink", "#14120E", "Type, dark sections"), ("Stone", "#6B675E", "Secondary text"),
          ("Hairline", "#E1DDD3", "Rules and borders"), ("Accent", "#D62E6A", "One detail at a time"), ("Loop Green", "#1E5B3E", "Gallant Loop Africa only")]
    sws = "".join(
        f'<li><button class="swatch" type="button" data-copy="{h}"><span class="swatch__chip" style="background:{h}"></span>'
        f'<span class="swatch__info"><span class="swatch__name">{n}</span><span class="swatch__hex">{h}</span></span><span class="swatch__use">{u}</span></button></li>' for n, h, u in sw)
    dl = icon("down")
    main = f'''<section class="page-hero" aria-labelledby="pg-title">
  <div class="container">
    <div class="page-hero__grid">
      <h1 class="h1" id="pg-title">One mark and one voice, everywhere</h1>
      <p class="lead">The assets and rules that keep Gallant consistent, on a summit stage, a tender document, or this website.</p>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0" aria-labelledby="mark-title">
  <div class="container">
    <h2 class="h2" id="mark-title">The lion mark</h2>
    <div class="mark-grid mt-l">
      <div class="mark-tile"><div class="mark-tile__art"><img src="/assets/brand-lion.png" alt="Gallant lion mark, ink on paper" width="80" height="87" loading="lazy"><span class="mark-tile__word">Gallant</span></div>
        <div class="mark-tile__meta"><span>Primary, on paper</span><a href="/assets/brand-lion.png" download>Download PNG {dl}</a></div></div>
      <div class="mark-tile mark-tile--ink"><div class="mark-tile__art"><img src="/assets/brand-lion-white.png" alt="Gallant lion mark, white on ink" width="80" height="87" loading="lazy"><span class="mark-tile__word">Gallant</span></div>
        <div class="mark-tile__meta"><span>Reversed, white on ink</span><a href="/assets/brand-lion-white.png" download>Download PNG {dl}</a></div></div>
      <div class="mark-tile"><div class="mark-tile__art">{pic("/assets/brand-logo.png", "Full Gallant Branding International lockup", w=120)}</div>
        <div class="mark-tile__meta"><span>Lockup, Branding International</span><a href="/assets/brand-logo.png" download>Download PNG {dl}</a></div></div>
      <div class="mark-tile"><div class="mark-tile__art">{pic("/assets/gla-logo-clean.png", "Gallant Loop Africa logo", w=134)}</div>
        <div class="mark-tile__meta"><span>Gallant Loop Africa</span><a href="/assets/gla-logo-clean.png" download>Download PNG {dl}</a></div></div>
    </div>
  </div>
</section>

<section class="section section--paper-2" aria-labelledby="use-title">
  <div class="container">
    <h2 class="h2" id="use-title">Using the mark</h2>
    <div class="dodont mt-l">
      <div class="card do"><h3 class="h4">Do</h3><ul role="list">
        <li>{icon("check")}<span>Keep clear space around the mark equal to the height of the lion.</span></li>
        <li>{icon("check")}<span>Use the reversed white mark on ink or photography.</span></li>
        <li>{icon("check")}<span>Reproduce the lion no smaller than 24px tall on screen.</span></li></ul></div>
      <div class="card dont"><h3 class="h4">Don't</h3><ul role="list">
        <li>{icon("x")}<span>Stretch, rotate, recolour or add effects to the mark.</span></li>
        <li>{icon("x")}<span>Place the ink mark on busy or low-contrast backgrounds.</span></li>
        <li>{icon("x")}<span>Wash the accent gradient across backgrounds or headlines.</span></li></ul></div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="colour-title">
  <div class="container">
    <div class="section-head">
      <h2 class="h2" id="colour-title">Colour</h2>
      <p class="lead">An austere paper-and-ink world. A single accent colour, used sparingly, one detail at a time. Loop green appears only inside Loop Africa content. Select a swatch to copy its hex.</p>
    </div>
    <ul class="swatches" role="list">{sws}</ul>
  </div>
</section>

<section class="section section--paper-2" aria-labelledby="type-title">
  <div class="container">
    <h2 class="h2" id="type-title">Typography</h2>
    <div class="type-specimen mt-l">
      <div class="card"><p class="muted">Inter Display, medium. For headlines</p><p class="specimen-display" aria-hidden="true">Aa Bb Cc 0123</p><p class="body">One semibold weight with tight tracking for headlines. Sentence case, never all-caps shouting.</p></div>
      <div class="card"><p class="muted">Inter, regular. For body text and labels</p><p class="specimen-body" aria-hidden="true">Aa Bb Cc 0123</p><p class="body">One typeface, used with discipline: a quieter weight for body copy, labels, figures and captions, the connective tissue of every layout.</p></div>
    </div>
  </div>
</section>

<section class="section section--ink" aria-labelledby="names-title">
  <div class="container split">
    <div><h2 class="h2 mt-m" id="names-title">A production house, built for events</h2></div>
    <div>
      <ul class="chips" role="list" style="margin-top:0"><li style="background:transparent;border-color:var(--hairline-ink)">Gallant Corporate Services Ltd</li><li style="background:transparent;border-color:var(--hairline-ink)">Gallant Branding International</li><li style="background:transparent;border-color:var(--hairline-ink)">Gallant Loop Africa</li></ul>
      <p class="lead mt-m" style="max-width:none">Always write entity names in full on first use. Never abbreviate to initials in public-facing copy. The holding company is “Gallant Corporate Services”; the divisions are “Gallant Branding International” and “Gallant Loop Africa”.</p>
      <p class="mt-m muted">Brand queries: <a class="text-link" style="color:var(--paper)" href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
  </div>
</section>'''
    page("/brand/", "Brand Guidelines | Gallant Corporate Services",
         "Gallant brand guidelines: the lion mark, logo downloads, usage rules, colour palette and typography for every company in the Gallant group.",
         "brand", main, crumbs=[("Brand guidelines", "/brand/")])


# --------------------------------------------------------------------------- legal
LEGAL = [("/privacy/", "Privacy policy"), ("/terms/", "Terms of use"), ("/cookies/", "Cookie policy")]


def legal_page(path, title, h1, lead, desc, short, parts):
    side = "".join(f'<li><a href="{p}"{" aria-current=" + chr(34) + "page" + chr(34) if p == path else ""}>{n}</a></li>' for p, n in LEGAL)
    toc = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t, _ in parts)
    cards = "".join(f'<li><p class="lg-short__t">{t}</p><p>{d}</p></li>' for t, d in short)
    body = "".join(f'<section class="lg__part" id="{i}" aria-labelledby="{i}-t"><h2 id="{i}-t">{t}</h2>{b}</section>' for i, t, b in parts)
    main = f'''<section class="lg-top" aria-labelledby="pg-title">
  <div class="container">
    <nav class="lg-tabs" aria-label="Legal pages"><ul role="list">{side}</ul></nav>
    <h1 class="h1" id="pg-title">{h1}</h1>
    <p class="lead">{lead}</p>
    <p class="lg-date">In effect from 20 December 2026. Last updated <time datetime="2026-12-22">22 December 2026</time>.</p>
    <ul class="lg-short" role="list" aria-label="In short">{cards}</ul>
  </div>
</section>
<section class="section lg-body">
  <div class="container lg">
    <nav class="lg__toc" aria-label="On this page"><p>On this page</p><ol role="list">{toc}</ol></nav>
    <div class="prose lg__text">{body}</div>
  </div>
</section>'''
    page(path, title, desc, "legal", main, crumbs=[(h1, path)])


def ltable(heads, rows):
    """A table whose rows become labelled blocks on a phone."""
    return ('<table class="lt"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in heads) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f'<td data-l="{heads[i]}">{c}</td>' for i, c in enumerate(r)) + "</tr>" for r in rows) + "</tbody></table>")


def build_legal():
    mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    legal_page("/privacy/", "Privacy Policy | Gallant Corporate Services", "Privacy policy",
        "What we do with your personal data when you use this website, contact us or attend an event we run.",
        "How Gallant Corporate Services collects, uses and protects personal data under the Kenya Data Protection Act, 2019, and your rights.",
        [("We collect what you send us", "Mostly the details in your enquiry: who you are, how to reach you and what you are planning."),
         ("We do not sell or track", "No advertising trackers, no analytics cookies and no selling or buying of personal data."),
         ("You stay in control", "Ask to see, correct or delete your data at any time by emailing us.")],
        [("who", "Who we are", f'''<p>Gallant Corporate Services Ltd (“Gallant”, “we”, “us”) operates gallant-group.com. We are the data controller for the personal data described in this policy, including data handled by our two divisions, Gallant Branding International and Gallant Loop Africa.</p>
<p>We process personal data under the Kenya Data Protection Act, 2019 and its regulations.</p>
<p>For any question about your data, write to {mail} with the subject line “Data protection”, or to Gallant Corporate Services Ltd, 519 Embassy House, Nairobi, Kenya.</p>'''),
         ("collect", "What we collect", '''<ul><li><strong>Enquiry details</strong> you send by form, email or phone: your name, organisation, email, phone number, event date, budget range, the service you need and your message.</li>
<li><strong>Client and supplier records</strong> that follow, such as proposals, contracts, invoices and the contact details of the people we work with.</li>
<li><strong>Technical data</strong> that any web server receives, such as your IP address and browser type, kept in our hosting provider's logs for security and reliability.</li></ul>
<p>On the enquiry form, the fields marked with an asterisk are needed so that we can answer you. The rest are optional. If you leave out a required field, the form cannot be sent, but you can still call or email us.</p>
<p>Please do not include sensitive information, such as health details or identity numbers, in an enquiry.</p>'''),
         ("why", "Why we use it, and our lawful basis", ltable(["Purpose", "Lawful basis"], [
             ("Answering your enquiry and preparing a proposal", "Your consent, and steps you ask us to take before a contract"),
             ("Delivering an event or service you have contracted", "Performance of a contract"),
             ("Invoicing, tax and audit records", "Compliance with a legal obligation"),
             ("Keeping the website secure and working", "Our legitimate interests")]) + '''
<p>We do not add you to a mailing list because you sent an enquiry. If we want to send you marketing, we will ask you separately, and you can stop it at any time.</p>
<p>We do not make decisions about you by automated means alone.</p>'''),
         ("events", "Data we handle at events", '''<p>When we run an event for a client, we may handle data about delegates, speakers and suppliers, for example for registration, accreditation, travel or badges. The client normally decides why and how that data is used, and we process it on the client's instructions. If you attended such an event, the organiser's own privacy notice applies, and we will pass your request on to the organiser if you send it to us.</p>'''),
         ("share", "Who we share it with", '''<p>We share personal data only where it is needed for the work you asked for:</p>
<ul><li><strong>Form delivery.</strong> The website form is relayed to our inbox by FormSubmit (formsubmit.co).</li>
<li><strong>Hosting and email providers</strong> that store this website and our email. The website is hosted by Vercel.</li>
<li><strong>Google Maps.</strong> The map on our contact page is loaded from Google, which receives your IP address and any starting point you type. See our <a href="/cookies/">cookie policy</a>.</li>
<li><strong>Event suppliers</strong> such as venues, transport and accreditation partners, for an event you have contracted, and only the data they need.</li>
<li><strong>Professional advisers and authorities</strong>, such as auditors or a regulator, where the law requires or allows it.</li></ul>'''),
         ("abroad", "Data outside Kenya", '''<p>Some of these providers store or process data outside Kenya. We transfer personal data abroad only on a ground that the Data Protection Act allows, for example where appropriate safeguards are in place, or where the transfer is necessary to take the steps you asked for or to perform a contract with you.</p>'''),
         ("keep", "How long we keep it", ltable(["Record", "Kept for"], [
             ("Enquiries that do not lead to work", "Up to 24 months, then deleted"),
             ("Contracts, invoices and other financial records", "As long as Kenyan tax and company law requires, generally seven years"),
             ("Event data held for a client", "As agreed with that client")])),
         ("rights", "Your rights", '<p>Under the Data Protection Act and its General Regulations, you can ask us to do any of the following.</p>' + ltable(["You can ask us to", "We act within"], [
             ("Give you access to the data we hold about you", "7 days"),
             ("Correct data that is wrong or out of date", "14 days"),
             ("Delete data we no longer have a reason to keep", "14 days"),
             ("Restrict how we use your data", "14 days"),
             ("Move your data to you or to another organisation", "30 days")]) + f'''
<p>You also have the right to be told how your data is used, to object to its use, and to withdraw your consent at any time. Withdrawing consent does not affect what we did before you withdrew it.</p>
<p>Email {mail} with the subject line “Data protection”. We may ask for information to confirm who you are. If we cannot do what you ask, we will tell you why.</p>'''),
         ("complain", "Complaints", '''<p>We would like the chance to put things right first. You can also complain at any time to the Office of the Data Protection Commissioner, which takes complaints online at <a href="https://www.odpc.go.ke/file-a-complaint/" rel="noopener">odpc.go.ke/file-a-complaint</a>.</p>'''),
         ("security", "Security", '''<p>The website is served over an encrypted connection (HTTPS). Access to enquiries and client records is limited to the staff who need it.</p>
<p>If a breach creates a real risk of harm to you, we will notify the Data Commissioner within 72 hours of becoming aware of it and tell you in writing within a reasonable time, as the Act requires.</p>'''),
         ("children", "Children", '''<p>This website is for organisations and professionals. We do not knowingly collect data from children through it. If you believe a child has sent us personal data, tell us and we will delete it.</p>'''),
         ("changes", "Changes to this policy", '''<p>We may update this policy when our work or the law changes. The date at the top shows the latest version.</p>''')])

    legal_page("/terms/", "Terms of Use | Gallant Corporate Services", "Terms of use",
        "The rules for using this website. Work we do for you is covered by a separate signed contract.",
        "The terms that govern use of the Gallant Corporate Services website, including intellectual property, acceptable use and governing law.",
        [("The website is information", "Nothing here is a quote or an offer. Prices and scope come in a written proposal."),
         ("Our brand stays ours", "You may use the files on our brand page to refer to Gallant, following the rules there."),
         ("Kenyan law applies", "These terms are governed by the laws of Kenya.")],
        [("about", "About these terms", '''<p>These terms apply to your use of gallant-group.com (the “website”), operated by Gallant Corporate Services Ltd, 519 Embassy House, Nairobi, Kenya (“Gallant”, “we”, “us”). By using the website you accept them. If you do not accept them, please do not use the website.</p>'''),
         ("info", "Information on the website", '''<p>The website describes our services and divisions for general information. It is not an offer that can be accepted to form a contract, and it is not professional advice.</p>
<p>Some photographs illustrate the kind of event described and do not show a Gallant event. Market figures come from the sources named beside them, and we have not verified them independently.</p>'''),
         ("contract", "Proposals and contracts", '''<p>Sending an enquiry does not create a contract or oblige you or us to go further. The scope, price, timeline, payment and cancellation terms for any work are set only in a written proposal or contract signed by both sides. If that contract and these terms differ, the contract applies.</p>'''),
         ("ip", "Intellectual property", '''<p>The Gallant name, the lion mark, the Gallant Branding International and Gallant Loop Africa logos, and the website's text and design belong to Gallant Corporate Services Ltd or are used with permission.</p>
<p>You may download the files on the <a href="/brand/">brand page</a> to refer to Gallant accurately, following the rules shown there. Any other use needs our written permission.</p>
<p>Client names and logos identify organisations we have worked with. They remain the property of their owners.</p>'''),
         ("send", "Material you send us", '''<p>If you send us a brief, logo or artwork, you keep your rights in it. You confirm that you are allowed to share it, and you let us use it to prepare our reply and proposal.</p>'''),
         ("use", "Acceptable use", '''<p>You agree not to:</p><ul><li>try to gain unauthorised access to the website or its systems</li><li>send spam, malicious code or false enquiries through the form</li><li>present yourself as Gallant or suggest that we endorse you</li><li>use the website in a way that breaks Kenyan law or the rights of others</li></ul>'''),
         ("links", "Links and outside services", '''<p>The website links to or shows services run by others, such as Google Maps and social networks. Their own terms apply, and we are not responsible for their content or availability.</p>'''),
         ("liability", "Liability", '''<p>We take care to keep the website accurate and available, but we provide it “as is” and do not promise that it will be free of errors or interruptions. To the extent the law allows, we are not liable for loss that arises from using the website or relying on it.</p>
<p>Nothing in these terms limits liability that cannot be limited by law, or your rights as a consumer.</p>'''),
         ("privacy", "Privacy", '''<p>Our <a href="/privacy/">privacy policy</a> and <a href="/cookies/">cookie policy</a> explain how we handle personal data.</p>'''),
         ("changes", "Changes", '''<p>We may update these terms. The date at the top shows the latest version, which applies from the day it is published. If one part of these terms cannot be enforced, the rest still applies.</p>'''),
         ("law", "Governing law", '''<p>These terms are governed by the laws of Kenya, and the courts of Kenya have jurisdiction over any dispute that arises from them.</p>'''),
         ("contact", "Contact", f'''<p>Questions about these terms: {mail}.</p>''')])

    legal_page("/cookies/", "Cookie Policy | Gallant Corporate Services", "Cookie policy",
        "This website sets no cookies of its own, so you do not see a cookie banner.",
        "Gallant Corporate Services' website sets no cookies and uses no tracking. Here is what the site does use and how to manage cookies.",
        [("No cookies of ours", "We do not use cookies for analytics, advertising or social media."),
         ("Pages saved for speed", "Your browser keeps a copy of our pages so that they open fast, even offline."),
         ("One map from Google", "It loads only when you reach the map on our contact page.")],
        [("what", "What cookies are", '''<p>Cookies are small files that a website stores in your browser. Some are needed for a site to work. Others recognise you or follow what you do. Similar technologies, such as browser storage, can do the same job.</p>'''),
         ("use", "What this website uses", ltable(["Technology", "What it does", "Stored on your device"], [
             ("Saved pages and files", "Keeps copies of our pages, fonts, styles and images so that they load quickly and still open without a connection. It holds nothing about you.", "Yes, in your browser's cache"),
             ("Enquiry form", "Sends what you typed to FormSubmit (formsubmit.co), which forwards it to our inbox, when you press “Send enquiry”.", "No"),
             ("Google Maps", "Shows our offices and your route on the contact page. Google receives your IP address and any starting point you type.", "Not in browsers that support the private mode we load it in. In other browsers, Google may set its own cookies"),
             ("Social network links", "Open X, Instagram, Facebook or LinkedIn in a new tab. We load nothing from them on our pages.", "Only by those sites, once you visit them")])),
         ("manage", "How to manage them", '''<p>You can clear saved pages, and block or delete cookies, in your browser's privacy settings. This website keeps working if you do. To avoid contact with Google, use the addresses on our contact page and do not scroll to the map.</p>'''),
         ("changes", "If this changes", '''<p>If we ever add analytics or another non-essential cookie, we will update this page and ask for your consent before it is set.</p>'''),
         ("contact", "Contact", f'''<p>Questions about cookies: {mail}. Our <a href="/privacy/">privacy policy</a> explains your rights over your personal data.</p>''')])


def build_404():
    main = f'''<section class="page-hero" aria-labelledby="pg-title" style="min-height:52vh">
  <div class="container">
    <h1 class="h1" id="pg-title">This page is not on the programme</h1>
    <p class="lead mt-m">The link may be old, or the page may have moved. Here is where most people want to go.</p>
    <div class="btn-row mt-l"><a class="btn btn--primary" href="/">Go to the home page</a><a class="btn btn--ghost" href="/services/">Services</a><a class="btn btn--ghost" href="/contact/">Contact</a></div>
  </div>
</section>'''
    ld = ld_graph("/404.html", "Page not found | Gallant Corporate Services", "Page not found.", None)
    write("/404.html", head("/404.html", "Page not found | Gallant Corporate Services", "The page you were looking for could not be found.", ld, robots="noindex, follow") + header("") + '<main id="main" tabindex="-1">\n' + main + "\n</main>\n" + footer("/404.html"))


def build_print_redirect():
    out = os.path.join(ROOT, "brand", "print", "index.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Brand guidelines | Gallant Corporate Services</title>
<meta name="robots" content="noindex, follow"><link rel="canonical" href="{SITE}/brand/">
<meta http-equiv="refresh" content="0; url=/brand/"></head>
<body><p>The brand guide has moved to <a href="/brand/">/brand/</a>. It prints cleanly from there.</p></body></html>
''')
    print("wrote brand/print/index.html")


def build_sitemap():
    pages = [("/", "1.0", "monthly"), ("/services/", "0.9", "monthly"), ("/group/", "0.8", "monthly"), ("/divisions/", "0.8", "monthly"),
             ("/contact/", "0.8", "yearly"), ("/brand/", "0.4", "yearly"), ("/privacy/", "0.2", "yearly"), ("/terms/", "0.2", "yearly"), ("/cookies/", "0.2", "yearly")]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for p, pr, cf in pages:
        xml += f"  <url><loc>{SITE}{p}</loc><lastmod>{UPDATED}</lastmod><changefreq>{cf}</changefreq><priority>{pr}</priority></url>\n"
    xml += "</urlset>\n"
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write(xml)
    print("wrote sitemap.xml")


def sync_csp():
    """Keep the Content-Security-Policy in vercel.json allowing exactly the one inline script."""
    import base64, hashlib, re
    h = base64.b64encode(hashlib.sha256(INLINE_JS.encode()).digest()).decode()
    path = os.path.join(ROOT, "vercel.json")
    with open(path) as f:
        cfg = json.load(f)
    for rule in cfg["headers"]:
        for hd in rule["headers"]:
            if hd["key"] == "Content-Security-Policy":
                hd["value"] = re.sub(r"'sha256-[^']+'", f"'sha256-{h}'", hd["value"])
    with open(path, "w") as f:
        f.write(json.dumps(cfg, indent=2) + "\n")
    print("wrote vercel.json")


if __name__ == "__main__":
    build_home(); build_group(); build_services(); build_divisions(); build_contact(); build_brand()
    build_legal(); build_404(); build_print_redirect(); build_sitemap(); sync_csp()


def write_sw():
    """Offline copy: after one visit the main pages open with no connection."""
    import hashlib
    pages = ["/", "/services/", "/divisions/", "/group/", "/contact/"]
    files = pages + [f"/assets/css/site.min.css?v={CSS_V}", f"/assets/js/site.js?v={JS_V}", f"/assets/js/gx.js?v={GX_JS_V}",
                     "/assets/fonts/inter-var.woff2", "/assets/brand-lion.png"]
    h = hashlib.sha256("".join(files).encode())
    for p in pages:
        h.update(open(os.path.join(ROOT, p.strip("/"), "index.html"), "rb").read())
    with open(os.path.join(ROOT, "sw.js"), "w", encoding="utf-8") as f:
        f.write("""/* Written by tools/build.py. Network first, saved copy when there is no connection. */
var CACHE = 'gallant-%s';
var FILES = %s;
self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(FILES); }).then(function () { return self.skipWaiting(); }));
});
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) { return Promise.all(ks.filter(function (k) { return k !== CACHE; }).map(function (k) { return caches.delete(k); })); }).then(function () { return self.clients.claim(); }));
});
self.addEventListener('fetch', function (e) {
  var r = e.request;
  if (r.method !== 'GET' || new URL(r.url).origin !== location.origin) return;
  e.respondWith(fetch(r).then(function (res) {
    if (res.ok) { var copy = res.clone(); e.waitUntil(caches.open(CACHE).then(function (c) { return c.put(r, copy); })); }
    return res;
  }).catch(function () {
    return caches.match(r, { ignoreSearch: r.mode === 'navigate' }).then(function (m) { return m || (r.mode === 'navigate' ? caches.match('/') : Response.error()); });
  }));
});
""" % (h.hexdigest()[:10], json.dumps(files)))
    print("wrote sw.js")


write_sw()
