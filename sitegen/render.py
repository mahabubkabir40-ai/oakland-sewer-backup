"""Shared HTML chrome, schema, and page assembly for Oakland Sewer Pros."""

import html
import json
import re
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

from site_config import (
    AVAILABILITY_DISCLAIMER,
    BRAND,
    DISCLAIMER,
    DOMAIN,
    LASTMOD,
    PHONE_DISPLAY,
    PHONE_E164,
    PHONE_TEL,
)
from sitegen.responsive_images import SIZES, srcset_for

_FONTS_CSS = (Path(__file__).resolve().parents[1] / "css" / "fonts.css").read_text(encoding="utf-8")

CITIES = [
    ("royal-oak", "Royal Oak"),
    ("troy", "Troy"),
    ("birmingham", "Birmingham"),
    ("berkley", "Berkley"),
    ("clawson", "Clawson"),
]

EXPANSION_CITIES = [
    ("southfield", "Southfield"),
    ("oak-park", "Oak Park"),
    ("madison-heights", "Madison Heights"),
    ("ferndale", "Ferndale"),
]

ALL_CITIES = CITIES + EXPANSION_CITIES

EXPANSION_SERVICES = ("water-damage-restoration", "flooded-basement", "sewer-cleanup")
_EXPANSION_CITY_SLUGS = {slug for slug, _name in EXPANSION_CITIES}

# slug suffix -> nav label, image stem, width, height
CITY_SERVICES = [
    ("sewer-cleanup", "Sewer Backup Cleanup", "sewer-cleanup", 600, 600),
    ("sewage-extraction", "Sewage Extraction", "sewage-extraction", 800, 800),
    ("flooded-basement", "Flooded Basement Cleanup", "flooded-basement", 600, 600),
    ("sump-pump-repair", "Sump Pump Repair", "sump-pump-repair", 600, 600),
    ("basement-sanitization", "Basement Sanitization", "basement-sanitization", 600, 600),
    ("water-damage-restoration", "Water Damage Restoration", "flooded-basement", 600, 600),
]

SERVICE_HUBS = [
    ("/services", "All services"),
    ("/water-damage-restoration", "Water Damage Restoration"),
    ("/sewer-backup-cleanup", "Sewer Backup Cleanup"),
    ("/sewage-extraction", "Sewage Extraction"),
    ("/flooded-basement-cleanup", "Flooded Basement Cleanup"),
    ("/sump-pump-repair", "Sump Pump Repair"),
    ("/basement-sanitization", "Basement Sanitization"),
]

# Homeowner resource pages (informational, Article schema). Linked from the home page, footer and hubs.
RESOURCE_LINKS = [
    ("/sewer-backup-claim-guide", "Sewer backup claim guide (45-day notice)"),
    ("/george-w-kuhn-drainage-district", "George W. Kuhn Drainage District"),
    ("/basement-flood-checklist", "Printable basement flood checklist"),
]

PULSE_CSS = """
        details summary::-webkit-details-marker { display: none; }
        summary { list-style: none; }
"""

_PHONE_SVG = (
    '<svg class="w-4 h-4 shrink-0" fill="none" stroke="currentColor" stroke-width="2" '
    'viewBox="0 0 24 24" aria-hidden="true">'
    '<path stroke-linecap="round" stroke-linejoin="round" '
    'd="M3 5a2 2 0 012-2h3.28a1 1 0 01.94.725l.548 2.2a1 1 0 01-.321.988l-1.305.98'
    'a10.582 10.582 0 004.872 4.872l.98-1.305a1 1 0 01.988-.321l2.2.548a1 1 0 '
    '01.725.94V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z"></path></svg>'
)


def esc(value):
    return html.escape(str(value), quote=True)


def a(href, text):
    external = ' target="_blank" rel="noopener noreferrer"' if href.startswith("http://") or href.startswith("https://") else ""
    return (
        f'<a href="{esc(href)}"{external} class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 font-medium transition-colors">'
        f"{text}</a>"
    )


def h2(text):
    return f'<h2 class="text-[1.625rem] leading-snug tracking-[-0.02em] font-outfit font-bold text-ink-900 pt-4">{text}</h2>'


def h3(text):
    return f'<h3 class="text-base font-outfit font-bold text-ink-900 pt-2">{text}</h3>'


def p(inner):
    return f'<p class="text-base text-ink-700 leading-[1.68] max-w-[65ch]">{inner}</p>'


def ul(items):
    lis = "".join(f"<li>{item}</li>" for item in items)
    return (
        '<ul class="list-disc pl-5 text-base text-ink-700 leading-[1.68] space-y-2 max-w-[65ch]">'
        f"{lis}</ul>"
    )


def ol(items):
    lis = "".join(f"<li>{item}</li>" for item in items)
    return (
        '<ol class="list-decimal pl-5 text-base text-ink-700 leading-[1.68] space-y-2.5 max-w-[65ch]">'
        f"{lis}</ol>"
    )


def callout(title, inner):
    return f"""<div class="bg-stone-50 border-l-4 border-emergency-600 p-6 rounded-r-md space-y-3 my-6">
        <h3 class="text-base font-outfit font-bold text-ink-900">{title}</h3>
        {inner}
    </div>"""


def note(inner):
    return (
        '<p class="text-base text-ink-600 leading-[1.68] border-l-2 border-stone-300 pl-4 '
        f'py-1 max-w-[65ch]">{inner}</p>'
    )


def picture(src, alt, width, height, eager=False, css="w-full h-auto max-h-[400px] object-cover rounded-md border border-stone-200"):
    webp = src if src.endswith(".webp") else src.rsplit(".", 1)[0] + ".webp"
    loading = "eager" if eager else "lazy"
    priority = ' fetchpriority="high"' if eager else ""
    return f"""<picture>
        <source srcset="{esc(srcset_for(webp))}" sizes="{esc(SIZES)}" type="image/webp">
        <img src="{esc(src)}" alt="{esc(alt)}" width="{width}" height="{height}" class="{css}" loading="{loading}" decoding="async"{priority}>
    </picture>"""


def content_figure(image, eager=False):
    """In-content photo. image keys: src, alt, width, height, optional eager."""
    return (
        '<figure class="my-8">'
        + picture(
            image["src"],
            image["alt"],
            image["width"],
            image["height"],
            eager=image.get("eager", eager),
        )
        + "</figure>"
    )


def spread_article(article_html, images):
    """Place figures inside article copy and return one for the FAQ area when a third exists.

    The first sits after the opening paragraph. The second sits before a middle
    heading. A third, when present, is returned for the area above the FAQ.
    Article text is not rewritten.
    """
    if len(images) > 3:
        raise ValueError(f"expected at most 3 images, got {len(images)}")
    if not images:
        return article_html, ""
    figures = [content_figure(image) for image in images]
    first = figures[0]
    second = figures[1] if len(figures) > 1 else ""
    third = figures[2] if len(figures) > 2 else ""
    first_p = article_html.find("</p>")
    if first_p == -1:
        insert_at = 0
    else:
        insert_at = first_p + len("</p>")
    h2s = [match.start() for match in re.finditer(r"<h2\b", article_html)]
    later = [pos for pos in h2s if pos > insert_at]
    if len(later) >= 2:
        mid_at = later[(len(later) - 1) // 2]
    elif later:
        mid_at = later[0]
    else:
        ends = [match.end() for match in re.finditer(r"</p>", article_html)]
        rest = [end for end in ends if end > insert_at]
        if len(rest) >= 2:
            mid_at = rest[len(rest) // 2]
        elif rest:
            mid_at = rest[0]
        else:
            mid_at = None
    if mid_at is None:
        body = article_html[:insert_at] + first + article_html[insert_at:] + second
    else:
        body = (
            article_html[:insert_at]
            + first
            + article_html[insert_at:mid_at]
            + second
            + article_html[mid_at:]
        )
    return body, third


def phone_link(label=None, css="text-emergency-600 hover:text-emergency-700 font-semibold underline underline-offset-2 tabular-nums transition-colors"):
    text = label or PHONE_DISPLAY
    return f'<a href="tel:{PHONE_TEL}" class="{css}">{esc(text)}</a>'


def city_name(slug):
    for s, name in ALL_CITIES:
        if s == slug:
            return name
    raise KeyError(slug)


def services_for_city(city_slug):
    if city_slug in _EXPANSION_CITY_SLUGS:
        return [row for row in CITY_SERVICES if row[0] in EXPANSION_SERVICES]
    return list(CITY_SERVICES)


def cities_for_service(service_slug):
    if service_slug in EXPANSION_SERVICES:
        return list(ALL_CITIES)
    return list(CITIES)


def city_service_href(city_slug, service_slug):
    return f"/{city_slug}-{service_slug}"


def nearby_links(service_slug, label, current_city):
    parts = []
    for slug, name in cities_for_service(service_slug):
        if slug == current_city:
            continue
        href = city_service_href(slug, service_slug)
        parts.append(a(href, f"{label} in {name}"))
    return ", ".join(parts[:-1]) + (", and " if len(parts) > 1 else "") + parts[-1]


def breadcrumbs(crumbs):
    """crumbs: list of (label, href or None for current)."""
    if not crumbs:
        return "", None
    items_html = []
    schema_items = []
    for i, (label, href) in enumerate(crumbs, start=1):
        if href:
            items_html.append(
                f'<li><a href="{esc(href)}" class="text-slate-300 hover:text-white underline underline-offset-2 transition-colors">{esc(label)}</a></li>'
            )
            schema_items.append({
                "@type": "ListItem",
                "position": i,
                "name": label,
                "item": DOMAIN + href if href.startswith("/") else href,
            })
        else:
            items_html.append(f'<li aria-current="page" class="text-white font-medium">{esc(label)}</li>')
            schema_items.append({
                "@type": "ListItem",
                "position": i,
                "name": label,
            })
        if i != len(crumbs):
            items_html.append('<li aria-hidden="true" class="text-slate-500">/</li>')
    html_nav = (
        '<nav aria-label="Breadcrumb">'
        '<ol class="flex flex-wrap items-center gap-2 text-sm text-slate-300">'
        + "".join(items_html)
        + "</ol></nav>"
    )
    schema = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": schema_items,
    }
    return html_nav, schema


def organization_graph():
    served_cities = [
        "Royal Oak",
        "Troy",
        "Birmingham",
        "Berkley",
        "Clawson",
        "Southfield",
        "Oak Park",
        "Madison Heights",
        "Ferndale",
    ]
    return [
        {
            "@type": ["HomeAndConstructionBusiness", "EmergencyService"],
            "@id": f"{DOMAIN}/#organization",
            "name": BRAND,
            "url": f"{DOMAIN}/",
            "telephone": PHONE_E164,
            "priceRange": "$$",
            "description": (
                f"{BRAND} connects Oakland County, Michigan homeowners with local 24/7 emergency crews for "
                "water damage restoration, frozen and burst pipe drying, flooded basement pumping, "
                "sewer backup cleanup, sewage extraction, sump pump repair, and basement sanitization."
            ),
            "logo": f"{DOMAIN}/apple-touch-icon.png",
            "image": f"{DOMAIN}/apple-touch-icon.png",
            "openingHoursSpecification": [
                {
                    "@type": "OpeningHoursSpecification",
                    "dayOfWeek": [
                        "Monday",
                        "Tuesday",
                        "Wednesday",
                        "Thursday",
                        "Friday",
                        "Saturday",
                        "Sunday",
                    ],
                    "opens": "00:00",
                    "closes": "23:59",
                }
            ],
            "areaServed": [
                {
                    "@type": "AdministrativeArea",
                    "name": "Oakland County, Michigan",
                },
                *[
                    {
                        "@type": "City",
                        "name": city,
                        "containedInPlace": {"@type": "State", "name": "Michigan"},
                    }
                    for city in served_cities
                ],
            ],
        },
        {
            "@type": "WebSite",
            "@id": f"{DOMAIN}/#website",
            "url": f"{DOMAIN}/",
            "name": BRAND,
            "publisher": {"@id": f"{DOMAIN}/#organization"},
        },
    ]


def json_ld(obj):
    payload = json.dumps(obj, ensure_ascii=False, indent=2)
    if "</" in payload:
        payload = payload.replace("</", "<\\/")
    return f'<script type="application/ld+json">\n{payload}\n</script>'


_MD_LINK = re.compile(r"\[([^\]]+)\]\((https://[^)\s]+)\)")


def cite(label, url):
    """Markdown source citation. Rendered the same way in visible FAQs and FAQPage JSON-LD."""
    return f" (Source: [{label}]({url}))"


def render_faq_text(text):
    """Turn [label](https://...) into the same anchor HTML used in the answer text."""
    parts = []
    last = 0
    for match in _MD_LINK.finditer(text):
        parts.append(esc(text[last : match.start()]))
        label, url = match.group(1), match.group(2)
        external = ' target="_blank" rel="noopener noreferrer"' if url.startswith("http://") or url.startswith("https://") else ' rel="noopener"'
        parts.append(
            f'<a href="{esc(url)}"{external} class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 font-medium transition-colors">{esc(label)}</a>'
        )
        last = match.end()
    parts.append(esc(text[last:]))
    return "".join(parts)


def faq_schema(faqs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": question,
                "acceptedAnswer": {
                    "@type": "Answer",
                    # Plain answers stay unescaped, matching the previous JSON-LD.
                    # Answers with a source link use the same HTML as the visible FAQ.
                    "text": render_faq_text(answer) if _MD_LINK.search(answer) else answer,
                },
            }
            for question, answer in faqs
        ],
    }


def service_schema(name, description, url_path, area_name):
    area = {"@type": "AdministrativeArea", "name": area_name}
    if area_name != "Oakland County, Michigan":
        area = {
            "@type": "City",
            "name": area_name,
            "containedInPlace": {"@type": "State", "name": "Michigan"},
        }
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": name,
        "description": description,
        "url": f"{DOMAIN}{url_path}",
        "provider": {"@id": f"{DOMAIN}/#organization"},
        "areaServed": area,
        "serviceType": name,
    }


def article_schema(headline, description, url_path, date_published, date_modified, image=None):
    data = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": headline,
        "description": description,
        "url": f"{DOMAIN}{url_path}",
        "mainEntityOfPage": {"@type": "WebPage", "@id": f"{DOMAIN}{url_path}"},
        "datePublished": date_published,
        "dateModified": date_modified,
        "inLanguage": "en-US",
        "author": {"@type": "Organization", "@id": f"{DOMAIN}/#organization", "name": BRAND, "url": f"{DOMAIN}/"},
        "publisher": {"@type": "Organization", "@id": f"{DOMAIN}/#organization", "name": BRAND, "url": f"{DOMAIN}/"},
    }
    if image:
        data["image"] = image
    return data


def faq_html(faqs, heading):
    blocks = []
    for question, answer in faqs:
        blocks.append(f"""<details class="group border-b border-stone-200">
            <summary class="flex items-center justify-between gap-4 py-5 text-ink-900 font-outfit font-bold text-base cursor-pointer hover:text-emergency-600 transition-colors">
                <span>{esc(question)}</span>
                <span class="faq-chevron text-ink-600 group-hover:text-emergency-600 shrink-0" aria-hidden="true">
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M19 9l-7 7-7-7"></path></svg>
                </span>
            </summary>
            <div class="pb-5 pr-8 text-base text-ink-700 leading-[1.68] max-w-[65ch]">{render_faq_text(answer)}</div>
        </details>""")
    return f"""<section id="faq" class="py-16 md:py-20 bg-white px-4 border-t border-stone-200">
        <div class="max-w-3xl mx-auto">
            <h2 class="text-[1.625rem] leading-snug tracking-[-0.02em] font-outfit font-bold text-ink-900 mb-6">{esc(heading)}</h2>
            <div class="border-t border-stone-200">{''.join(blocks)}</div>
        </div>
    </section>"""


def trust_row():
    cells = [
        ("Direct Insurance Billing", "We document moisture levels, photograph affected materials, and bill your homeowner's insurance directly to minimize out-of-pocket costs."),
        ("30–45 Min Emergency Dispatch", "Dispatched certified local response teams arrive fast with commercial truck-mounted extraction equipment."),
        ("100% Free On-Site Estimates", "Get upfront written scope and pricing before any water damage or sewage cleanup work begins."),
    ]
    inner = []
    for i, (title, text) in enumerate(cells):
        pad = "md:pl-8" if i > 0 else ""
        inner.append(f"""<div class="{pad} space-y-1.5">
                <p class="text-base font-outfit font-bold text-ink-900">{esc(title)}</p>
                <p class="text-sm text-ink-600 leading-relaxed">{esc(text)}</p>
        </div>""")
    return f"""<section class="py-10 bg-stone-50 px-4 border-y border-stone-200">
        <div class="max-w-6xl mx-auto grid grid-cols-1 md:grid-cols-3 gap-8 md:gap-0 md:divide-x md:divide-stone-200">{''.join(inner)}</div>
    </section>"""


def sidebar(city_slug, active_slug):
    name = city_name(city_slug)
    # Only the Troy sewer page drops repeated "in Troy" labels. Other pages stay as they are.
    shorten = city_slug == "troy" and active_slug == "sewer-cleanup"
    links = []
    for slug, label, _stem, _w, _h in services_for_city(city_slug):
        href = city_service_href(city_slug, slug)
        current = slug == active_slug
        text = f"{esc(label)} in {esc(name)}" if not shorten or slug == "sewer-cleanup" else esc(label)
        if current:
            links.append(
                f'<a href="{href}" aria-current="page" class="block px-3.5 py-2.5 text-sm font-semibold text-ink-900 bg-white border-l-2 border-emergency-600 rounded-r-md">{text}</a>'
            )
        else:
            links.append(
                f'<a href="{href}" class="block px-3.5 py-2.5 text-sm font-medium text-ink-700 hover:text-ink-900 hover:bg-white/80 border-l-2 border-transparent hover:border-stone-300 rounded-r-md transition-colors">{text}</a>'
            )
    heading = "Related services" if shorten else f"Services in {esc(name)}"
    area = "City overview" if shorten else f"{esc(name)} service area"
    return f"""<nav aria-label="{heading}" class="lg:col-span-4 lg:sticky lg:top-24 bg-stone-50 border border-stone-200 p-6 rounded-md space-y-4">
        <p class="text-base font-outfit font-bold text-ink-900 border-b border-stone-200 pb-3">{heading}</p>
        <div class="flex flex-col gap-1">{''.join(links)}</div>
        <div class="pt-3 border-t border-stone-200">
            <a href="/{city_slug}" class="inline-block text-sm text-emergency-600 hover:text-emergency-700 underline underline-offset-2 font-medium transition-colors">{area}</a>
        </div>
    </nav>"""


def nearby_section(service_slug, label, current_city):
    name = city_name(current_city)
    # The five sewer-cleanup pages keep the existing sentence. Other city pages use the shorter line.
    if service_slug == "sewer-cleanup":
        sentence = (
            f"If the house is in a neighboring city, the same number covers {nearby_links(service_slug, label, current_city)}. "
            f"Open the city where the house stands. The details there match that place, not {esc(name)}."
        )
    else:
        others = [slug for slug, _city in cities_for_service(service_slug) if slug != current_city]
        links = [a(city_service_href(slug, service_slug), f"{label[:1].lower() + label[1:]} in {city_name(slug)}") for slug in others]
        joined = ", ".join(links[:-1]) + " or " + links[-1]
        sentence = f"Same problem, different city? See {joined}."
    return f"""<div class="border-t border-stone-200 pt-6 mt-8">
        <h2 class="text-[1.625rem] leading-snug tracking-[-0.02em] font-outfit font-bold text-ink-900 mb-3">{esc(label)} in nearby cities</h2>
        <p class="text-base text-ink-700 leading-[1.68] max-w-[65ch]">{sentence}</p>
    </div>"""


def _menu_links():
    service_links = "".join(
        f'<a href="{href}" class="block px-4 py-2 text-sm text-ink-700 hover:text-ink-900 hover:bg-stone-50 transition-colors" role="menuitem">{esc(label)}</a>'
        for href, label in SERVICE_HUBS
    )
    city_links = "".join(
        f'<a href="/{slug}" class="block px-4 py-2 text-sm text-ink-700 hover:text-ink-900 hover:bg-stone-50 transition-colors">{esc(name)}</a>'
        for slug, name in ALL_CITIES
    )
    mobile_services = "".join(
        f'<a href="{href}" class="block px-4 py-2 text-sm text-ink-700 hover:text-ink-900 hover:bg-stone-50 transition-colors">{esc(label)}</a>'
        for href, label in SERVICE_HUBS
    )
    mobile_cities = "".join(
        f'<a href="/{slug}" class="block px-4 py-2 text-sm text-ink-700 hover:text-ink-900 hover:bg-stone-50 transition-colors">{esc(name)}</a>'
        for slug, name in ALL_CITIES
    )
    desktop = f"""<nav class="hidden md:flex items-center gap-7 text-sm font-medium" aria-label="Primary">
        <div class="relative group py-2">
            <button type="button" class="text-slate-200 group-hover:text-white transition-colors flex items-center gap-1.5 cursor-pointer" aria-haspopup="true">
                <span>Services</span>
                <svg class="w-3.5 h-3.5 opacity-80" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M19 9l-7 7-7-7"></path></svg>
            </button>
            <div class="nav-dropdown absolute left-0 mt-1.5 w-64 bg-white border border-stone-200 rounded-md py-1.5 shadow-xl z-50" role="menu">
                {service_links}
            </div>
        </div>
        <div class="relative group py-2">
            <button type="button" class="text-slate-200 group-hover:text-white transition-colors flex items-center gap-1.5 cursor-pointer" aria-haspopup="true">
                <span>Service Areas</span>
                <svg class="w-3.5 h-3.5 opacity-80" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M19 9l-7 7-7-7"></path></svg>
            </button>
            <div class="nav-dropdown absolute left-0 mt-1.5 w-48 bg-white border border-stone-200 rounded-md py-1.5 shadow-xl z-50">
                {city_links}
            </div>
        </div>
        <a href="/about" class="text-slate-200 hover:text-white transition-colors">About</a>
        <a href="/contact" class="text-slate-200 hover:text-white transition-colors">Contact</a>
    </nav>"""
    mobile = f"""<details class="md:hidden relative">
        <summary class="cursor-pointer px-3 py-2 text-sm font-semibold text-white border border-white/25 rounded-md hover:border-white/40 transition-colors">Menu</summary>
        <div class="absolute right-0 mt-2 w-64 max-h-96 overflow-y-auto bg-white border border-stone-200 rounded-md py-2 shadow-xl z-50">
            <p class="px-4 pt-2 pb-1 text-sm font-outfit font-bold text-ink-900">Services</p>
            {mobile_services}
            <p class="px-4 pt-3 pb-1 text-sm font-outfit font-bold text-ink-900 border-t border-stone-200 mt-1">Service areas</p>
            {mobile_cities}
            <div class="border-t border-stone-200 mt-1 pt-1">
                <a href="/about" class="block px-4 py-2 text-sm text-ink-700 hover:text-ink-900 hover:bg-stone-50">About</a>
                <a href="/contact" class="block px-4 py-2 text-sm text-ink-700 hover:text-ink-900 hover:bg-stone-50">Contact</a>
                <a href="/privacy" class="block px-4 py-2 text-sm text-ink-700 hover:text-ink-900 hover:bg-stone-50">Privacy</a>
            </div>
        </div>
    </details>"""
    return desktop, mobile


def header():
    desktop, mobile = _menu_links()
    return f"""<a href="tel:{PHONE_TEL}" class="fixed bottom-0 left-0 right-0 z-50 bg-emergency-600 hover:bg-emergency-700 text-white py-3.5 px-4 text-center font-outfit font-bold text-sm shadow-lg border-t border-emergency-700 md:hidden block transition-colors" aria-label="Emergency call: {PHONE_DISPLAY} (24/7 dispatch)">
        <span class="flex items-center justify-center gap-2 tabular-nums">{_PHONE_SVG}<span>Emergency call: {PHONE_DISPLAY} (24/7 dispatch)</span></span>
    </a>
    <header id="site-header" class="site-header sticky top-0 z-40">
        <div class="max-w-6xl mx-auto px-4 h-[72px] flex items-center justify-between gap-4">
            <a href="/" class="flex items-center gap-3 shrink-0 group" aria-label="Oakland Sewer Pros home">
                <span class="w-1 h-7 bg-emergency-600 rounded-xs shrink-0" aria-hidden="true"></span>
                <span class="text-white font-outfit font-extrabold text-xl sm:text-[1.375rem] tracking-[-0.03em] leading-none">Oakland Sewer Pros</span>
            </a>
            {desktop}
            <div class="flex items-center gap-2.5 shrink-0">
                {mobile}
                <a href="tel:{PHONE_TEL}" aria-label="Call {PHONE_DISPLAY}" class="cta-call flex items-center justify-center gap-2 px-3.5 py-2 sm:px-4 sm:py-2.5 bg-emergency-600 hover:bg-emergency-700 text-white font-semibold text-sm rounded-md tabular-nums">
                    {_PHONE_SVG}
                    <span class="hidden sm:inline">{PHONE_DISPLAY}</span>
                </a>
            </div>
        </div>
    </header>"""


def footer():
    services = "".join(
        f'<li><a href="{href}" class="text-slate-300 hover:text-white transition-colors">{esc(label)}</a></li>'
        for href, label in SERVICE_HUBS
    )
    cities = "".join(
        f'<li><a href="/{slug}" class="text-slate-300 hover:text-white transition-colors">{esc(name)}</a></li>'
        for slug, name in ALL_CITIES
    )
    resources = "".join(
        f'<li><a href="{href}" class="text-slate-300 hover:text-white transition-colors">{esc(label)}</a></li>'
        for href, label in RESOURCE_LINKS
    )
    return f"""<footer class="bg-navy-900 text-slate-300 py-14 border-t border-navy-800">
        <div class="max-w-6xl mx-auto px-4 text-left">
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-10 text-sm">
                <nav aria-label="Footer services">
                    <p class="text-white font-outfit font-bold text-base mb-3.5">Services</p>
                    <ul class="space-y-2.5">{services}</ul>
                </nav>
                <nav aria-label="Footer service areas">
                    <p class="text-white font-outfit font-bold text-base mb-3.5">Service areas</p>
                    <ul class="space-y-2.5">{cities}</ul>
                </nav>
                <nav aria-label="Footer homeowner resources">
                    <p class="text-white font-outfit font-bold text-base mb-3.5">Homeowner resources</p>
                    <ul class="space-y-2.5">{resources}</ul>
                </nav>
                <nav aria-label="Footer company">
                    <p class="text-white font-outfit font-bold text-base mb-3.5">Company</p>
                    <ul class="space-y-2.5">
                        <li><a href="/about" class="text-slate-300 hover:text-white transition-colors">About</a></li>
                        <li><a href="/contact" class="text-slate-300 hover:text-white transition-colors">Contact</a></li>
                        <li><a href="/privacy" class="text-slate-300 hover:text-white transition-colors">Privacy</a></li>
                        <li><a href="/terms" class="text-slate-300 hover:text-white transition-colors">Terms of Service</a></li>
                        <li><a href="tel:{PHONE_TEL}" class="text-white font-semibold hover:text-slate-200 tabular-nums transition-colors">Call {PHONE_DISPLAY}</a></li>
                    </ul>
                </nav>
            </div>
            <div class="mt-12 border-t border-white/12 pt-8 space-y-3 text-sm leading-relaxed text-slate-300">
                <p>{esc(DISCLAIMER)}</p>
                <p>{esc(AVAILABILITY_DISCLAIMER)}</p>
                <p class="text-slate-400 pt-2">&copy; 2026 {esc(BRAND)}. All rights reserved.</p>
            </div>
        </div>
    </footer>"""


def call_button(extra_class=""):
    return (
        f'<a href="tel:{PHONE_TEL}" class="cta-call inline-flex items-center justify-center gap-2.5 px-6 py-3.5 bg-emergency-600 hover:bg-emergency-700 text-white font-outfit font-bold text-base rounded-md w-full sm:w-auto tabular-nums {extra_class}">'
        f"{_PHONE_SVG}<span>Call {PHONE_DISPLAY} — 24/7 Live Emergency Dispatch</span></a>"
    )


def form_fields(include_email=False, include_priority=False, id_prefix="lead"):
    email = ""
    if include_email:
        email = f"""<div>
            <label for="{id_prefix}-email" class="block text-sm font-semibold text-ink-900 mb-1.5">Email</label>
            <input type="email" id="{id_prefix}-email" name="email" autocomplete="email" class="w-full bg-white border border-stone-300 rounded-md px-3.5 py-2.5 text-ink-900 text-base focus:border-navy-900">
        </div>"""
    priority = ""
    if include_priority:
        priority = f"""<fieldset>
            <legend class="block text-sm font-semibold text-ink-900 mb-2">How urgent is it?</legend>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-sm">
                <label class="flex items-center gap-2.5 p-3 bg-white border border-emergency-600/40 rounded-md cursor-pointer text-ink-900"><input type="radio" name="priority" value="Emergency"> <span>Active backup</span></label>
                <label class="flex items-center gap-2.5 p-3 bg-white border border-stone-300 rounded-md cursor-pointer text-ink-900"><input type="radio" name="priority" value="Urgent"> <span>Needs a visit soon</span></label>
                <label class="flex items-center gap-2.5 p-3 bg-white border border-stone-300 rounded-md cursor-pointer text-ink-900"><input type="radio" name="priority" value="Standard"> <span>Question</span></label>
            </div>
        </fieldset>"""
    options = "".join(
        f'<option value="{esc(name)}">{esc(name)}</option>' for _slug, name in ALL_CITIES
    )
    return f"""<form method="post" action="/thank-you" class="space-y-4" onsubmit="event.preventDefault(); window.location.assign('/thank-you');">
        <div>
            <label for="{id_prefix}-name" class="block text-sm font-semibold text-ink-900 mb-1.5">Name</label>
            <input type="text" id="{id_prefix}-name" name="name" autocomplete="name" class="w-full bg-white border border-stone-300 rounded-md px-3.5 py-2.5 text-ink-900 text-base focus:border-navy-900">
        </div>
        <div>
            <label for="{id_prefix}-phone" class="block text-sm font-semibold text-ink-900 mb-1.5">Phone</label>
            <input type="tel" id="{id_prefix}-phone" name="phone" autocomplete="tel" class="w-full bg-white border border-stone-300 rounded-md px-3.5 py-2.5 text-ink-900 text-base focus:border-navy-900">
        </div>
        {email}
        <div>
            <label for="{id_prefix}-location" class="block text-sm font-semibold text-ink-900 mb-1.5">City</label>
            <select id="{id_prefix}-location" name="location" class="w-full bg-white border border-stone-300 rounded-md px-3.5 py-2.5 text-ink-900 text-base focus:border-navy-900">
                <option value="">Select a city</option>
                {options}
                <option value="Other Oakland County">Other Oakland County</option>
            </select>
        </div>
        {priority}
        <div>
            <label for="{id_prefix}-message" class="block text-sm font-semibold text-ink-900 mb-1.5">What is happening?</label>
            <textarea id="{id_prefix}-message" name="message" rows="4" class="w-full bg-white border border-stone-300 rounded-md px-3.5 py-2.5 text-ink-900 text-base focus:border-navy-900"></textarea>
        </div>
        <button type="submit" class="cta-call w-full py-3 bg-navy-900 hover:bg-navy-800 text-white font-outfit font-bold rounded-md text-base cursor-pointer">Show confirmation page</button>
        <p class="text-sm text-ink-600 leading-relaxed">This form does not save or email your details. For a live connection, call {phone_link()}. Submitting only opens the confirmation page, and your name, phone, and email are not added to the page address.</p>
    </form>"""


def render_document(path, title, description, body, crumbs, faqs=None, service=None, robots="index, follow", article=None, extra_css=""):
    canonical = f"{DOMAIN}/" if path in ("", "/") else f"{DOMAIN}/{path.strip('/')}"
    url_path = "/" if path in ("", "/") else f"/{path.strip('/')}"
    crumb_html, crumb_schema = breadcrumbs(crumbs)
    if crumb_html:
        crumb_html = f'<div class="bg-navy-900"><div class="max-w-6xl mx-auto px-4 pt-6">{crumb_html}</div></div>'
    scripts = [json_ld({"@context": "https://schema.org", "@graph": organization_graph()})]
    if crumb_schema:
        scripts.append(json_ld(crumb_schema))
    if faqs:
        scripts.append(json_ld(faq_schema(faqs)))
    if service:
        scripts.append(json_ld(service_schema(
            service["name"],
            service["description"],
            url_path,
            service["area"],
        )))
    if article:
        scripts.append(json_ld(article_schema(
            article["headline"],
            description,
            url_path,
            article["published"],
            article["modified"],
            article.get("image"),
        )))
    og_type = "article" if article else "website"
    robots_tag = f'<meta name="robots" content="{esc(robots)}">'
    canonical_line = "" if path == "404" else f'    <link rel="canonical" href="{esc(canonical)}">\n'
    header_script = """<script>
        (function(){var h=document.getElementById('site-header');if(!h)return;var u=function(){h.classList.toggle('is-scrolled',window.scrollY>8);};window.addEventListener('scroll',u,{passive:true});u();})();
    </script>"""
    return f"""<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="format-detection" content="telephone=no">
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(description)}">
    {robots_tag}
{canonical_line}    <meta property="og:title" content="{esc(title)}">
    <meta property="og:description" content="{esc(description)}">
    <meta property="og:url" content="{esc(canonical)}">
    <meta property="og:type" content="{og_type}">
    <meta property="og:site_name" content="{esc(BRAND)}">
    <meta name="twitter:card" content="summary">
    <meta name="twitter:title" content="{esc(title)}">
    <meta name="twitter:description" content="{esc(description)}">
    <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
    <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
    <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
    <link rel="shortcut icon" href="/favicon.ico">
    <link rel="preload" href="/fonts/outfit-800.woff2" as="font" type="font/woff2" crossorigin>
    <link rel="preload" href="/fonts/inter-400.woff2" as="font" type="font/woff2" crossorigin>
    <style>
{_FONTS_CSS}
    </style>
    <link rel="stylesheet" href="/css/main.css">
    <style>{PULSE_CSS}{extra_css}</style>
    {''.join(scripts)}
</head>
<body class="font-sans text-ink-900 bg-white min-h-screen flex flex-col justify-between pb-16 md:pb-0">
    {header()}
    <main class="flex-grow">
        {crumb_html}
        {body}
    </main>
    {footer()}
    {header_script}
</body>
</html>
"""


def service_body(city_slug, service_slug, h1, hero_lead, article_html, images, faq_heading, faqs):
    article_html, near_faq = spread_article(article_html, images)
    return f"""<section class="bg-navy-900 text-white pt-8 pb-14 md:pt-12 md:pb-20 px-4">
        <div class="max-w-6xl mx-auto">
            <div class="max-w-4xl">
                <h1 class="text-[2.125rem] md:text-[3.125rem] font-outfit font-extrabold text-white leading-[1.08] tracking-[-0.03em]">{esc(h1)}</h1>
                <p class="text-base text-slate-200 mt-5 leading-[1.68] max-w-[65ch]">{hero_lead}</p>
                <div class="mt-8">{call_button()}</div>
            </div>
        </div>
    </section>
    <section class="py-14 md:py-16 bg-white px-4">
        <div class="max-w-6xl mx-auto grid grid-cols-1 lg:grid-cols-12 gap-10 lg:gap-12 items-start">
            <article class="lg:col-span-8 space-y-5">
                {article_html}
            </article>
            {sidebar(city_slug, service_slug)}
        </div>
    </section>
    {trust_row()}
    {f'<div class="bg-white"><div class="max-w-3xl mx-auto px-4 pt-12">{near_faq}</div></div>' if near_faq else ""}
    {faq_html(faqs, faq_heading)}
    """


def write_sitemap(paths_with_priority, lastmods=None):
    """paths_with_priority: list of (path, priority) where path is '' for home.

    lastmods maps path -> YYYY-MM-DD. Missing keys fall back to the build date.
    """
    urls = []
    for path, priority in paths_with_priority:
        loc = f"{DOMAIN}/" if path in ("", "/") else f"{DOMAIN}/{path}"
        lastmod = LASTMOD if not lastmods else lastmods.get(path, LASTMOD)
        urls.append(
            "  <url>\n"
            f"    <loc>{xml_escape(loc)}</loc>\n"
            f"    <lastmod>{lastmod}</lastmod>\n"
            f"    <priority>{priority}</priority>\n"
            "  </url>"
        )
    body = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )
    return body


def require_meta(description, label):
    length = len(description)
    if length < 140 or length > 155:
        raise SystemExit(f"Meta description for {label} is {length} characters: {description}")
    if "...." in description or description.endswith("..."):
        raise SystemExit(f"Truncated meta on {label}")
    return description
