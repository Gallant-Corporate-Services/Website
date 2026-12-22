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
        return f'<span class="gx-cur st-cur" style="--k:{colour};{style}"><svg viewBox="0 0 16 16"><path d="M1.5 1.5l12 4.6-5.3 2.1-2.1 5.3z"/></svg><b>{name}</b></span>'
    art = [
        # the brief, with the thing that matters selected
        f'<div class="st-doc"><p>Your brief</p><i style="--w:92%"></i><i style="--w:78%"></i><span class="st-pick">What success looks like<em></em><em></em><em></em><em></em></span><i style="--w:86%"></i><i style="--w:54%"></i>{cur("Planner", "#5b4ff0", "left:62%;top:64%")}</div>',
        # the design, circled
        f'<div class="st-shirt"><img src="/assets/img/svc/photo-5-360.webp" alt="" width="{SVC_DIM[4][0]}" height="{SVC_DIM[4][1]}" loading="lazy" decoding="async"><svg viewBox="0 0 400 130" preserveAspectRatio="none"><path pathLength="1" d="M386 52C372 12 268 3 186 6 88 9 8 28 8 68c0 42 100 56 196 55 104-1 190-22 189-62C392 26 300 8 214 12"/></svg><b>Your logo</b></div>',
        # the road between the offices
        f'<div class="st-road"><svg viewBox="0 0 400 350" fill="none"><path class="st-road__base" d="M330 262C250 268 226 214 262 176c40-42 8-92-58-80C146 106 118 84 92 40"/><path class="st-road__go" pathLength="1" d="M330 262C250 268 226 214 262 176c40-42 8-92-58-80C146 106 118 84 92 40"/><circle cx="330" cy="262" r="9"/><circle cx="92" cy="40" r="9"/></svg>{cur("Nairobi", "#5b4ff0", "left:80%;top:77%")}{cur("Juba", "#c4531c", "left:26%;top:12%")}</div>',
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
        extra = '<svg viewBox="0 0 400 130" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M386 52C372 12 268 3 186 6 88 9 8 28 8 68c0 42 100 56 196 55 104-1 190-22 189-62C392 26 300 8 214 12"/></svg>'
    attr = f' data-t="{text}"' if kind == "box" else ""
    return f'<span class="gx-m gx-m--{kind}"{attr}>{text}{extra}</span>'


def names(text, *who):
    cur = "".join(f'<span class="gx-cur" aria-hidden="true" style="{st}"><svg viewBox="0 0 16 16"><path d="M1.5 1.5l12 4.6-5.3 2.1-2.1 5.3z"/></svg><b data-n="{n}"></b></span>' for n, st in who)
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
    <nav class="gx-nav" aria-label="Main"><ul role="list">{links}</ul></nav>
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


def _pond():
    import random as _r
    rnd = _r.Random(11)
    data = _json.load(open(os.path.join(ROOT, "tools", "gx_bubble.json")))
    gap, x = 18, 0
    tilt = [-2.5, 1.5, -1, 2, -2, 1.2, -1.6]
    lift = [4, -14, 6, 0, -20, 8, -6]  # negative = sunk a little deeper
    water = 300
    backs, lets, fronts = [], [], []
    for i, L in enumerate(data["letters"]):
        w, h = L["w"], L["h"]
        cx = x + w / 2
        top = water - h + 26 - lift[i]  # each letter stands a little in the water
        lets.append(f'<g class="gx-lt" style="--i:{i};--r:{tilt[i]}deg"><g transform="translate({x:.1f} {top:.1f})"><path d="{L["d"]}"/></g></g>')
        rings_b, rings_f = "", ""
        for k, (ex, ey) in enumerate([(2, 13), (16, 21), (32, 29)]):
            rx = w / 2 + ex + rnd.uniform(-4, 6)
            cy = water + 2 + k * 3 + rnd.uniform(-1.5, 1.5)
            if k == 2:
                a0 = rnd.choice([20, 35, 60]); a1 = a0 + rnd.choice([70, 95, 120])
            elif k == 1 and rnd.random() < .5:
                a0, a1 = 10, 170
            else:
                a0, a1 = -10, 190
            rings_f += f'<path class="gx-rr gx-rr--{k}" d="{_ring_arcs(cx + rnd.uniform(-6, 6), cy, rx, ey, a0, a1, rnd)}"/>'
            if k < 2:
                rings_b += f'<path class="gx-rr gx-rr--{k}" d="{_ring_arcs(cx, cy, rx, ey, 190, 350, rnd)}"/>'
        o = f"transform-origin:{cx:.0f}px {water + 6}px;--i:{i}"
        backs.append(f'<g class="gx-rg" style="{o}">{rings_b}</g>')
        fronts.append(f'<g class="gx-rg" style="{o}">{rings_f}</g>')
        x += w + gap
    total = x - gap
    return f'''<div class="gx-pond" data-pond aria-hidden="true">
  <svg viewBox="-70 30 {total + 140:.0f} 320" data-water="{water + 6}" preserveAspectRatio="xMidYMid meet" focusable="false">
    <defs><clipPath id="gx-above" clipPathUnits="userSpaceOnUse"><rect x="-300" y="-300" width="{total + 600:.0f}" height="{water + 300 + 4}"/></clipPath></defs>
    <g class="gx-rbk">{"".join(backs)}</g>
    <g class="gx-lts" clip-path="url(#gx-above)">{"".join(lets)}</g>
    <g class="gx-rft">{"".join(fronts)}</g>
    <g data-ripples class="gx-rings"></g>
  </svg>
</div>'''


# One call to action per page: same stitched banner, words for that page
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
    return (f'<section class="gx-cta" data-rise>\n'
            f'    <h2 class="gx-cta__h">{h}</h2>\n'
            f'    <p class="gx-cta__p">{ptxt}</p>\n'
            f'    <a class="gx-cta__go" href="{href}">{go}</a>\n'
            f'    <a class="gx-cta__tel" href="tel:{PHONE_KE_TEL}">or call {PHONE_KE}</a>\n'
            f'  </section>')


def footer(path=""):
    return f'''<footer class="site-footer gx-foot">
  {_note(path)}
  {_pond()}
  <nav class="gx-foot__row" id="site-links" aria-label="Footer">
    <ul class="gx-foot__big" role="list">
      <li><a href="/services/">Services</a></li>
      <li><a href="/group/">About</a></li>
      <li><a href="/contact/">Contact</a></li>
    </ul>
    <ul class="gx-foot__small" role="list">
      <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li><a href="/privacy/">Privacy policy</a></li>
      <li><a href="/terms/">Terms</a></li>
      <li><a href="/cookies/">Cookies</a></li>
    </ul>
    <ul class="gx-foot__small" role="list">{"".join(f'<li><a href="{u}" rel="noopener me" target="_blank">{l.replace("Gallant on ", "")}<span class="visually-hidden"> (opens in a new tab)</span></a></li>' for u, i, l in SOCIALS)}</ul>
  </nav>
  <p class="gx-foot__legal">&copy; <span data-year>2026</span> Gallant Corporate Services Ltd &middot; 519 Embassy House, Nairobi</p>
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
        pip = f'<b>{"A" if i == 0 else i + 1}</b><svg viewBox="0 0 20 20"><path d="{SUITS[suit]}"/></svg>'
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
      <div class="gx-card__row"><a class="gx-card__ask" href="/contact/?service={q}">Ask about this</a><button class="gx-card__flip" type="button" data-flip aria-pressed="true">Back</button></div>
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
def build_home():
    svc = "".join(
        f'<li><span class="svc-list__num">{i + 1:02d}</span><span class="svc-list__name"><a class="svc-list__link" href="/services/#{s[0]}">{s[1]}</a>'
        f'{"" if s[4] == "gcs" else f"<span class=\"svc-list__by svc-list__by--{s[4]}\">via {BY[s[4]].replace(chr(71)+"allant ", "")}</span>"}</span>'
        f'<span class="svc-list__desc">{s[2]}</span><span class="svc-list__arrow" aria-hidden="true">{ARROW}</span></li>'
        for i, s in enumerate(SVC_H))
    reasons = [
        ("One contract instead of many", "One scope, one invoice trail and one team answerable for the day. Fewer handovers mean fewer things that can slip."),
        ("Branding made on our own floor", "Signage, apparel and print come off our production floor at 56 Nanyuki Road, so a late design change doesn't wait on an outside printer."),
        ("Paperwork that passes review", "Budgets tracked, suppliers reconciled and closeout documents ready for whoever signs off. Built for public procurement."),
        ("ESG results you can report", "Gallant Loop Africa recovers banners, lanyards and fabric after the event and remakes them, with outcomes you can put in a report."),
    ]
    feats = "".join(f'<li><div><h3 class="h4">{t}</h3><p>{d}</p></div></li>' for i, (t, d) in enumerate(reasons))
    main = f'''<section class="gx-hero" aria-labelledby="hero-title" data-hero>
  <h1 class="gx-hero__h" id="hero-title"><span class="gx-l"><span class="gx-t" style="--d:3">Great</span> <span class="gx-t" style="--d:1">events</span></span> <span class="gx-l"><span class="gx-t" style="--d:2">are</span> <span class="gx-chip" aria-hidden="true"><img class="is-on" src="/assets/img/chip-planning.webp" alt="" width="432" height="240" data-chip="planning"><img src="/assets/img/chip-delivery.webp" alt="" width="432" height="240" data-chip="delivery" loading="lazy"><img src="/assets/img/chip-branding.webp" alt="" width="432" height="240" data-chip="branding" loading="lazy"><img src="/assets/img/chip-teamwork.webp" alt="" width="432" height="240" data-chip="teamwork" loading="lazy"></span> <span class="gx-t" style="--d:0">built</span> <span class="gx-t" style="--d:3">on</span></span> <span class="gx-l"><span class="gx-t" style="--d:1">great</span> <span class="gx-slot" data-slot><span class="gx-w gx-w--planning is-on">planning</span></span></span></h1>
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
      <h2 class="h2" id="group-title">Three companies, <span style="white-space:nowrap">{m("ring", "one contract")},</span> one team answerable for the day</h2>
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
  <div class="container split">
    <div>
      <h2 class="h2" id="why-title">What you get from {m("ring", "one contract")}</h2>
      <p class="lead mt-m">The same disciplined delivery for a government convening or a corporate launch, and fewer moving parts for you to manage.</p>
      <div class="btn-row mt-l"><a class="gx-pill" href="/contact/">Brief us on your event</a></div>
    </div>
    <ul class="features" role="list" style="grid-template-columns:1fr">{feats}</ul>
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
                  for k, t in (("all", "Everyone"), ("gcs", "Corporate Services"), ("gbi", "Branding International"), ("gla", "Loop Africa")))
    reasons = [
        ("The one-roof advantage", "Event management, in-house manufacturing and sustainability combined, reducing supply-chain risk and giving clients a single point of accountability."),
        ("Procurement and compliance ready", "Structured for public procurement, with budgeting, payment tracking and audit-ready closeout documentation on every project."),
        ("A measurable sustainable edge", "Gallant Loop Africa provides reportable ESG outcomes for clients and donors seeking green event solutions."),
        ("Public and corporate fluency", "Equally at home inside a government convening or a corporate brand activation, with the same disciplined delivery either way."),
        ("Regional delivery capability", "Headquartered in Nairobi, with delivery experience extending into South Sudan and across East Africa."),
    ]
    feats = "".join(f'<li><div><h3 class="h4">{t}</h3><p>{d}</p></div></li>' for i, (t, d) in enumerate(reasons))
    main = f'''<section class="page-hero" aria-labelledby="pg-title">
  <div class="container">
    <p class="eyebrow">About Gallant</p>
    <div class="page-hero__grid">
      <h1 class="h1" id="pg-title">A single accountable partner, from first concept to {m("hl", "final report")}</h1>
      <div>
        <p class="lead">Gallant Corporate Services Ltd is a Nairobi-based holding company delivering event production, brand experiences and public-sector convenings across Kenya and East Africa.</p>
        <a class="link-arrow mt-m" href="/contact/">Talk to the team {ARROW}</a>
      </div>
    </div>
  </div>
</section>
<div class="container"><div class="gx-strip">
  <figure>{photo(2, "(max-width: 700px) 46vw, 400px", False)}</figure>
  <figure>{photo(1, "(max-width: 700px) 92vw, 400px", False)}</figure>
  <figure>{photo(3, "(max-width: 700px) 46vw, 400px", False)}</figure>
</div></div>

<section class="section" aria-labelledby="org-title">
  <div class="container">
    <div class="section-head section-head--stack">
            <h2 class="h2" id="org-title">One holding company, two specialist divisions</h2>
      <p class="lead mt-m">The parent runs the event. The divisions give it a manufacturing arm and a sustainability arm most agencies have to outsource. Planning, design, in-house manufacturing and on-site execution sit under one roof, so clients deal with one accountable partner from concept to closeout.</p>
    </div>
    <div class="org">
      <div class="card card--edge-ink org__parent">
        <span class="pill">Parent company</span>
        <span class="card__logo" aria-hidden="true">{pic("/assets/brand-lion.png", "Gallant Corporate Services lion mark", h=52)}</span>
        <h3 class="h3">Gallant Corporate Services</h3>
        <p class="card__kicker card__kicker--ink">Event production &amp; management</p>
        <p class="body" style="margin-inline:auto">The production entity. Coordinates planning, logistics and financial reporting across every mandate, concept to closeout.</p>
      </div>
      <div class="org__lines" aria-hidden="true"></div>
      <div class="org__children">
        <article class="card card--link card--edge-accent">
          <span class="card__logo" aria-hidden="true">{pic("/assets/gbi-lockup.png", "Gallant Branding International logo", h=56, style="height:56px")}</span>
          <h3 class="h3"><a class="card__link" href="/divisions/#gbi">Gallant Branding International</a></h3>
          <p class="card__kicker">Manufacturing arm</p>
          <p class="body">Industrial apparel, signage and corporate branding, manufactured in-house and backed by over a decade of production.</p>
          <span class="card__foot" style="width:100%"><span>See the division {ARROW}</span></span>
        </article>
        <article class="card card--link card--edge-loop">
          <span class="card__logo" aria-hidden="true">{pic("/assets/gla-lockup.png", "Gallant Loop Africa logo", h=72, style="height:72px")}</span>
          <h3 class="h3"><a class="card__link" href="/divisions/#gla">Gallant Loop Africa</a></h3>
          <p class="card__kicker card__kicker--loop">Circular economy</p>
          <p class="body">Upcycles post-use branded materials into new event and corporate products, with reportable ESG outcomes.</p>
          <span class="card__foot" style="width:100%"><span>See the division {ARROW}</span></span>
        </article>
      </div>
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
      <p class="caps__key" aria-live="polite" data-caps-key>The dot shows who leads. Pick a company to see its part.</p>
    </div>
  </div>
</section>

<section class="section section--ink" aria-labelledby="market-title">
  <div class="container">
    <div class="section-head">
      <div>
        <h2 class="h2" id="market-title">At the centre of a growing events economy</h2>
      </div>
      <p class="lead">Kenya is one of Africa's leading destinations for meetings, incentives, conferences and exhibitions. Gallant is positioned to deliver the production these high-profile convenings demand.</p>
    </div>
    <dl class="gx-nums gx-nums--4">
      <div class="gx-num"><dt>MICE arrivals</dt><dd><span class="gx-num__n" data-count>27%</span><span class="gx-num__d">Share of Kenya's 2024 tourism arrivals</span></dd></div>
      <div class="gx-num"><dt>International delegates</dt><dd><span class="gx-num__n" data-count>37,405</span><span class="gx-num__d">Hosted at conferences in 2024</span></dd></div>
      <div class="gx-num"><dt>Local delegates</dt><dd><span class="gx-num__n" data-count>699K</span><span class="gx-num__d">Hosted at conferences in 2024</span></dd></div>
      <div class="gx-num"><dt>Contribution to GDP</dt><dd><span class="gx-num__n" data-count>KSh&nbsp;1.2T</span><span class="gx-num__d">Travel and tourism, 2024</span></dd></div>
    </dl>
    <div class="note-box"><p>Policy across the region is shifting toward green certification and sustainable events, directly aligned with Gallant Loop Africa.</p></div>
    <p class="source">Source: Tourism Research Institute (Kenya) &amp; WTTC, 2024.</p>
  </div>
</section>

<section class="section" aria-labelledby="why-title">
  <div class="container split">
    <div>
      <h2 class="h2" id="why-title">What Gallant brings to a contract</h2>
      <div class="btn-row mt-l"><a class="btn btn--primary" href="/contact/">Request a proposal</a></div>
    </div>
    <ul class="features" role="list" style="grid-template-columns:1fr">{feats}</ul>
  </div>
</section>'''
    page("/group/", "The Gallant Group: Events, Branding & Upcycling",
         "One group, three capabilities: Gallant Corporate Services runs the event, Gallant Branding International makes it, Gallant Loop Africa upcycles it.",
         "group", main, crumbs=[("The Group", "/group/")], page_type="AboutPage")


SVC_WORD = ["Strategy", "Conferences", "Activations", "Logistics", "Branding", "Sustainability", "Suppliers", "Reporting"]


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
    <div class="sv__foot"><a class="gx-pill" href="/contact/?service={quote(name.replace("&amp;", "&"))}">Request this service</a>{tag(by, "Led by " + BY[by])}</div>
  </div>
</details>'''
    svc_ld = {"@type": "ItemList", "@id": SITE + "/services/#list", "name": "Gallant event services", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "item": {"@type": "Service", "@id": SITE + "/services/#" + s[0], "name": s[1], "description": s[2],
                                                          "serviceType": s[1], "provider": {"@id": SITE + "/#org"},
                                                          "areaServed": [{"@type": "Country", "name": "Kenya"}, {"@type": "Country", "name": "South Sudan"}]}}
        for i, s in enumerate(SERVICES)]}
    main = f'''<section class="sv-page" aria-labelledby="pg-title">
  <div class="container">
    <div class="sv-meta"><h1 id="pg-title">Event services in Nairobi and Juba</h1><p>Hire us for one, or all eight</p><a href="#process">How we work</a></div>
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
    <div class="dir__say"><h3>{title}</h3>{body}<a class="gx-pill" href="{href}">{cta}</a></div>
    <div class="dir__side">{side}</div>
  </div>
</details>'''
    size = "(max-width: 860px) 92vw, 380px"
    rows = row("gcs", "Corporate Services", "Event production", "Plans and runs the event", photo(1, size),
               "The team that answers for the day",
               "<p>Gallant Corporate Services runs the whole event: planning, logistics, suppliers, the day itself and the closeout report.</p>",
               facts(("Offices", "Nairobi CBD<br>Juba"), ("Leads", f'<ul role="list">{led}</ul>')), "Request a proposal", "/contact/")
    rows += row("gbi", "Branding International", "Manufacturing", "Makes what delegates see", photo(5, size),
                "One floor makes everything your delegates see",
                "<p>Outsourcing critical branding adds risk to cost, quality and timelines. Gallant Branding International removes it by keeping manufacturing in-house.</p><p>For procurement officers and brand managers, that means fewer points of failure, and one party accountable for everything delegates and the public see.</p>",
                facts(("Production floor", "56 Nanyuki Road,<br>Industrial Area, Nairobi"), ("In-house production", "10+ years"), ("Makes", '<ul role="list"><li>Industrial apparel</li><li>Large-format signage</li><li>Corporate branding</li><li>Embroidery &amp; finishing</li></ul>')),
                "Get a branding quote", "/contact/?service=Branded%20apparel%2C%20signage%20%26%20merchandise")
    rows += row("gla", "Loop Africa", "Circular economy", "Remakes what is left over", f'<div class="dir__loop">{loop_svg}</div>',
                "Every event leaves materials behind. We put them back to work",
                "<p>Gallant Loop Africa upcycles post-use banners, lanyards, stage fabrics and signage into new delegate kits and corporate products.</p><p>For clients and donors with ESG targets, it turns disposal cost into a measurable, reportable advantage.</p>",
                facts(("Recover", "Post-use materials collected on site"), ("Remake", "Upcycled into kits and products"), ("Report", "Measurable ESG outcomes documented")),
                "Plan a sustainable event", "/contact/?service=Sustainable%20event%20solutions")
    main = f'''<section class="sv-page" aria-labelledby="pg-title">
  <div class="container">
    <div class="sv-meta"><h1 id="pg-title">Gallant companies and divisions</h1><p>Three companies under one roof</p><a href="/group/">About the group</a></div>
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
        f'''<label class="spot" id="{ids[i]}"><input type="radio" name="spot" value="{esc(o[4])}"{" checked" if i == 0 else ""}><span class="spot__b"><i aria-hidden="true"></i><span><small>{o[1]}</small><b>{o[0]}</b><span>{o[2]}, {o[3]}</span></span></span></label>''' for i, o in enumerate(OFFICES))
    links = "".join(f'<li><a class="text-link" href="https://www.google.com/maps/dir/?api=1&amp;destination={quote_plus(o[4])}" rel="noopener" target="_blank">Directions to {o[0]}</a></li>' for o in OFFICES)
    ways = "".join(f'<label class="pick"><input type="radio" name="way" value="{v}"{" checked" if i == 0 else ""}><span>{t}</span></label>' for i, (v, t) in enumerate([("driving", "Drive"), ("transit", "Bus"), ("walking", "Walk")]))
    main = f'''<section class="ct" aria-labelledby="pg-title">
  <div class="container">
    <div class="ct__top">
      <div><p class="ct__hi" data-greet>Contact</p>
      <h1 class="h1" id="pg-title">Let's talk about<br>{m("ring", "your event")}</h1></div>
      <ul class="ct__call" role="list">
        <li><a href="tel:{PHONE_KE_TEL}"><span><small>Call Nairobi</small><span data-scramble>{PHONE_KE}</span></span><b aria-hidden="true">{icon("phone")}</b></a></li>
        <li><a href="tel:{PHONE_SS_TEL}"><span><small>Call Juba</small><span data-scramble>{PHONE_SS}</span></span><b aria-hidden="true">{icon("phone")}</b></a></li>
        <li><a href="mailto:{EMAIL}"><span><small>Email</small><span data-scramble>{EMAIL}</span></span><b aria-hidden="true">{icon("mail")}</b></a></li>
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
        <div class="say__go"><button class="btn btn--primary send" type="submit"><span class="send__t">Send enquiry</span></button><p class="form-status" role="status" aria-live="polite"></p></div>
      </div>
    </form>
    <div class="success-panel" id="form-success" hidden tabindex="-1">
      {icon("circle-check")}
      <h2 class="h2">Thank you. Your enquiry is with us</h2>
      <p class="body mt-s" style="margin-inline:auto">A member of the team will reply within two working days. If your event is urgent, call <a class="text-link" href="tel:{PHONE_KE_TEL}">{PHONE_KE}</a>.</p>
    </div>
    <div class="ct__next">
      <h2>What happens next</h2>
      <ol role="list"><li><h3>We read your brief</h3><p>A producer reviews the objective, date and scale.</p></li><li><h3>We call you</h3><p>A short conversation to confirm scope and constraints.</p></li><li><h3>You get a proposal</h3><p>Scope, budget and plan, usually within two working days.</p></li></ol>
    </div>
  </div>
</section>

<section class="section section--paper-2" aria-labelledby="offices-title">
  <div class="container">
    <div class="section-head">
      <div><h2 class="h2" id="offices-title">Three offices in {m("hl", "two countries")}</h2></div>
      <p class="lead">Head office in Nairobi's CBD, a production floor in Industrial Area, and a regional office in Juba.</p>
    </div>
    <div class="map" data-map>
      <div class="map__side">
        <fieldset class="spots"><legend class="visually-hidden">Choose an office</legend>{offices}</fieldset>
        <form class="map__go" data-route>
          <label for="m-from">Coming from</label>
          <input id="m-from" type="text" autocomplete="street-address" placeholder="Your area, hotel or airport">
          <div class="map__ways" role="radiogroup" aria-label="How you are travelling">{ways}</div>
          <div class="map__btns"><button class="btn btn--primary" type="submit">Show the route</button><a class="text-link" data-open href="https://www.google.com/maps/dir/?api=1&amp;destination={quote_plus(OFFICES[0][4])}" rel="noopener" target="_blank">Open in Google Maps<span class="visually-hidden"> (opens in a new tab)</span></a></div>
        </form>
      </div>
      <div class="map__view">
        <svg class="map__draw" viewBox="0 0 800 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="800" height="600" fill="#ebe9e4"/><path d="M-20 470C160 430 250 520 420 470s220-120 420-90V620H-20z" fill="#cfe6cf"/><path d="M560-20c-30 120 40 160 10 260s-110 90-130 190-20 140-30 200" fill="none" stroke="#a9d3ee" stroke-width="26"/><g fill="none" stroke="#fff" stroke-linecap="round"><path d="M-20 150 820 250M120-20l90 640M330-20l70 640M680-20 610 620M-20 340l840 60" stroke-width="15"/><path d="M-20 60 820 130M-20 250l840 70M230-20l80 640M480-20l40 640M20-20l60 640M770-20l-50 640M-20 430l840 70M-20 540l840 50" stroke-width="6"/></g><path d="M-20 200C200 190 300 300 470 290S700 170 820 190" fill="none" stroke="#f3cf6a" stroke-width="17"/></svg>
        <div class="map__ask"><span class="gx-cur map__pin" style="--k:#d62e6a" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M1.5 1.5l12 4.6-5.3 2.1-2.1 5.3z"/></svg><b data-pin>Nairobi, CBD</b></span>
        <button class="btn btn--primary" type="button" data-show-map>Open the live map</button><p>Loads Google Maps, which sets its own cookies</p></div>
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
    <p class="eyebrow">The Gallant brand</p>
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
      <div class="card"><p class="eyebrow eyebrow--plain">Display &amp; headlines · Inter Display Medium</p><p class="specimen-display" aria-hidden="true">Aa Bb Cc 0123</p><p class="body">One semibold weight with tight tracking for headlines. Sentence case, never all-caps shouting.</p></div>
      <div class="card"><p class="eyebrow eyebrow--plain">Body &amp; labels · Inter Regular</p><p class="specimen-body" aria-hidden="true">Aa Bb Cc 0123</p><p class="body">One typeface, used with discipline: a quieter weight for body copy, labels, figures and captions, the connective tissue of every layout.</p></div>
    </div>
  </div>
</section>

<section class="section section--ink" aria-labelledby="names-title">
  <div class="container split">
    <div><p class="eyebrow">Naming</p><h2 class="h2 mt-m" id="names-title">A production house, built for events</h2></div>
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


def legal_page(path, title, h1, desc, body):
    side = "".join(f'<li><a href="{p}"{" aria-current=\"page\"" if p == path else ""}>{n}</a></li>' for p, n in LEGAL)
    main = f'''<section class="page-hero" aria-labelledby="pg-title" style="padding-bottom:clamp(32px,4vw,56px)">
  <div class="container">
    <p class="eyebrow">Legal</p>
    <h1 class="h1" id="pg-title">{h1}</h1>
    <p class="lead mt-m">Effective 20 December 2026. Last updated 20 December 2026.</p>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="container legal-layout">
    <nav class="legal-meta" aria-label="Legal pages"><p>Legal pages</p><ul role="list">{side}</ul></nav>
    <div class="prose">{body}</div>
  </div>
</section>'''
    page(path, title, desc, "legal", main, crumbs=[(h1, path)])


def build_legal():
    privacy = f'''
<p>This policy explains how Gallant Corporate Services Ltd (“Gallant”, “we”, “us”) collects and uses personal data through this website, gallant-group.com, and when you contact us. We process personal data in line with the Kenya Data Protection Act, 2019 and its regulations.</p>
<h2>Who we are</h2>
<p>The data controller is Gallant Corporate Services Ltd, 519 Embassy House, Nairobi, Kenya. For any question about this policy or your data, email <a href="mailto:{EMAIL}">{EMAIL}</a> with the subject line “Data protection”.</p>
<h2>What we collect</h2>
<ul>
<li><strong>Enquiry details</strong> you send through the contact form, by email or by phone: your name, organisation, work email, phone number, event date, indicative budget, the service you are interested in and your message.</li>
<li><strong>Correspondence</strong> that follows from your enquiry, such as proposals, contracts and invoices.</li>
<li><strong>Basic technical data</strong> that any web server receives, such as your IP address and browser type, held in server logs by our hosting provider for security and reliability.</li>
</ul>
<p>We do not use advertising trackers or analytics cookies on this website, and we do not buy personal data.</p>
<h2>Why we use it, and our lawful basis</h2>
<table><thead><tr><th>Purpose</th><th>Lawful basis</th></tr></thead><tbody>
<tr><td>Replying to your enquiry and preparing a proposal</td><td>Your consent, and steps taken at your request before entering into a contract</td></tr>
<tr><td>Delivering an event or service you have contracted</td><td>Performance of a contract</td></tr>
<tr><td>Invoicing, tax and audit records</td><td>Compliance with legal obligations</td></tr>
<tr><td>Keeping the website secure</td><td>Our legitimate interests</td></tr>
</tbody></table>
<h2>Who we share it with</h2>
<p>We share personal data only where needed to do the work you asked for:</p>
<ul>
<li><strong>Form delivery:</strong> enquiries sent through the website form are relayed to our inbox by FormSubmit (formsubmit.co), a form-forwarding service.</li>
<li><strong>Hosting and email providers</strong> that store the website and our email.</li>
<li><strong>Event suppliers</strong> such as venues, transport and accreditation partners, only for an event you have contracted, and only the data they need.</li>
<li><strong>Authorities</strong> where the law requires it.</li>
</ul>
<p>Some of these providers process data outside Kenya. Where they do, we rely on the safeguards the Data Protection Act requires.</p>
<h2>How long we keep it</h2>
<p>Enquiries that do not lead to work are deleted within 24 months. Records of contracted work, including financial records, are kept for as long as Kenyan tax and company law requires, generally seven years.</p>
<h2>Your rights</h2>
<p>You have the right to be informed about how your data is used, to access it, to have it corrected or deleted, to object to its processing, to withdraw consent at any time, and to data portability. To use any of these rights, email <a href="mailto:{EMAIL}">{EMAIL}</a>. We will reply within the time the law allows.</p>
<p>If you are not satisfied with our answer, you may complain to the Office of the Data Protection Commissioner (ODPC), Kenya, at <a href="https://www.odpc.go.ke" rel="noopener">www.odpc.go.ke</a>.</p>
<h2>Security</h2>
<p>The website is served over HTTPS. Access to enquiries and client records is limited to the staff who need it.</p>
<h2>Children</h2>
<p>This website is intended for organisations and professionals. We do not knowingly collect data from children.</p>
<h2>Changes to this policy</h2>
<p>We may update this policy. The date at the top of the page shows when it last changed.</p>'''
    terms = f'''
<p>These terms govern your use of gallant-group.com (the “website”), operated by Gallant Corporate Services Ltd, 519 Embassy House, Nairobi, Kenya. By using the website you accept these terms.</p>
<h2>Information on the website</h2>
<p>The website describes Gallant's services and divisions for general information. It is not an offer capable of acceptance. Scope, pricing and delivery for any event are set only in a written proposal or contract signed by both parties.</p>
<h2>Intellectual property</h2>
<p>The Gallant name, the lion mark, the Gallant Branding International and Gallant Loop Africa logos, and the website's text and design belong to Gallant Corporate Services Ltd. You may download the brand assets on the <a href="/brand/">brand page</a> to refer to Gallant accurately, following the usage rules shown there. Any other use needs our written permission.</p>
<p>Client names and logos are shown to identify organisations we have worked with and remain the property of their owners.</p>
<h2>Acceptable use</h2>
<p>You agree not to misuse the website: no attempts to gain unauthorised access, no sending of spam or malicious code through the enquiry form, and no use that breaks Kenyan law.</p>
<h2>Links to other websites</h2>
<p>The website links to third-party sites, such as client websites and social networks. We are not responsible for their content or practices.</p>
<h2>Liability</h2>
<p>We take care to keep the website accurate and available, but we provide it “as is” and do not guarantee that it will be error-free or uninterrupted. To the extent the law allows, we are not liable for loss arising from use of the website. Nothing in these terms limits liability that cannot be limited by law.</p>
<h2>Privacy and cookies</h2>
<p>Our <a href="/privacy/">privacy policy</a> and <a href="/cookies/">cookie policy</a> explain how we handle personal data on the website.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of Kenya, and the courts of Kenya have jurisdiction over any dispute arising from them.</p>
<h2>Contact</h2>
<p>Questions about these terms: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'''
    cookies = f'''
<p>This policy explains how gallant-group.com uses cookies and similar technologies.</p>
<h2>The short version</h2>
<p>This website does not set any cookies of its own. It does not use analytics, advertising or social-media tracking, so there is no cookie banner. The one exception is the Google map on our contact page, which loads only when you choose to open it.</p>
<h2>What we do use</h2>
<table><thead><tr><th>Technology</th><th>Purpose</th><th>Stored on your device?</th></tr></thead><tbody>
<tr><td>Self-hosted font and styles</td><td>Display the website. Served from our own domain, not from Google or another font service.</td><td>Browser cache only</td></tr>
<tr><td>Enquiry form</td><td>When you press “Send enquiry”, your form details are sent to FormSubmit (formsubmit.co), which forwards them to our inbox.</td><td>No</td></tr>
<tr><td>Google Maps</td><td>Show our offices and your route on the contact page. The map loads only after you open it; Google then sets its own cookies and receives any starting point you type.</td><td>Only if you open the map</td></tr>
<tr><td>Links to social networks</td><td>Open X, Instagram, Facebook or LinkedIn in a new tab. Those sites set their own cookies under their own policies once you visit them.</td><td>Only on those sites</td></tr>
</tbody></table>
<h2>Managing cookies</h2>
<p>You can block or delete cookies in your browser settings at any time. Because this website sets none, doing so does not affect how it works.</p>
<h2>Changes</h2>
<p>If we add analytics or any other cookie in future, we will update this policy and ask for your consent before setting non-essential cookies.</p>
<h2>Contact</h2>
<p>Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'''
    legal_page("/privacy/", "Privacy Policy | Gallant Corporate Services", "Privacy policy",
               "How Gallant Corporate Services collects, uses and protects personal data under the Kenya Data Protection Act, 2019, and your rights.", privacy)
    legal_page("/terms/", "Terms of Use | Gallant Corporate Services", "Terms of use",
               "The terms that govern use of the Gallant Corporate Services website, including intellectual property, acceptable use and governing law.", terms)
    legal_page("/cookies/", "Cookie Policy | Gallant Corporate Services", "Cookie policy",
               "Gallant Corporate Services' website sets no cookies and uses no tracking. Here is what the site does use and how to manage cookies.", cookies)


def build_404():
    main = f'''<section class="page-hero" aria-labelledby="pg-title" style="min-height:52vh">
  <div class="container">
    <p class="eyebrow">Error 404</p>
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
