"""Generate every HTML page and sitemap.xml from site_config and sitegen copy.

Run this, or run build.py, after changing the phone number in site_config.py.
"""

import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from site_config import BRAND, DOMAIN, LASTMOD, PHONE_DISPLAY, PHONE_TEL
from sitegen.copy_core import (
    ABOUT_FAQS,
    CONTACT_FAQS,
    NOT_FOUND_LINKS_INTRO,
    PRIVACY_FAQS,
    TERMS_FAQS,
    THANK_YOU,
    about_article,
    contact_article,
    privacy_article,
    terms_article,
)
from sitegen.copy_expansion import (
    CITY_OVERVIEWS as EXPANSION_OVERVIEWS,
    EXPANSION_CITIES,
    EXPANSION_SERVICES,
    SERVICE_PAGES as EXPANSION_SERVICE_PAGES,
)
from sitegen.copy_flood import ALT as FLOOD_ALT
from sitegen.copy_flood import ARTICLES as FLOOD_ARTICLES
from sitegen.copy_flood import DESCRIPTIONS as FLOOD_DESC
from sitegen.copy_flood import FAQS as FLOOD_FAQS
from sitegen.copy_flood import HERO as FLOOD_HERO
from sitegen.copy_hubs import (
    CITY_ARTICLES,
    CITY_DESC,
    CITY_FAQS,
    CITY_H1,
    CITY_HERO,
    HUB_FAQS,
    flood_hub,
    sanit_hub,
    services_article,
    sewage_hub,
    sewer_hub,
    sump_hub,
    water_hub,
)
from sitegen.copy_resources import RESOURCE_FAQS, RESOURCE_PAGES
from sitegen.copy_sanit import ALT as SANIT_ALT
from sitegen.copy_sanit import ARTICLES as SANIT_ARTICLES
from sitegen.copy_sanit import DESCRIPTIONS as SANIT_DESC
from sitegen.copy_sanit import FAQS as SANIT_FAQS
from sitegen.copy_sanit import HERO as SANIT_HERO
from sitegen.copy_sewage import ALT as SEWAGE_ALT
from sitegen.copy_sewage import ARTICLES as SEWAGE_ARTICLES
from sitegen.copy_sewage import DESCRIPTIONS as SEWAGE_DESC
from sitegen.copy_sewage import FAQS as SEWAGE_FAQS
from sitegen.copy_sewage import HERO as SEWAGE_HERO
from sitegen.copy_sewer import ALT as SEWER_ALT
from sitegen.copy_sewer import DESCRIPTIONS as SEWER_DESC
from sitegen.copy_sewer import FAQS as SEWER_FAQS
from sitegen.copy_sewer import HERO as SEWER_HERO
from sitegen.copy_sewer import article as sewer_article
from sitegen.copy_sump import ALT as SUMP_ALT
from sitegen.copy_sump import ARTICLES as SUMP_ARTICLES
from sitegen.copy_sump import DESCRIPTIONS as SUMP_DESC
from sitegen.copy_sump import FAQS as SUMP_FAQS
from sitegen.copy_sump import HERO as SUMP_HERO
from sitegen.copy_water import ALT as WATER_ALT
from sitegen.copy_water import ARTICLES as WATER_ARTICLES
from sitegen.copy_water import DESCRIPTIONS as WATER_DESC
from sitegen.copy_water import FAQS as WATER_FAQS
from sitegen.copy_water import HERO as WATER_HERO
from sitegen.page_images import images_for
from sitegen.responsive_images import ensure_variants
from sitegen.render import (
    ALL_CITIES,
    CITIES,
    CITY_SERVICES,
    RESOURCE_LINKS,
    SERVICE_HUBS,
    call_button,
    city_name,
    content_figure,
    esc,
    faq_html,
    form_fields,
    h2,
    h3,
    p,
    picture,
    render_document,
    require_meta,
    service_body,
    services_for_city,
    spread_article,
    trust_row,
    ul,
    write_sitemap,
)

ROOT = Path(__file__).resolve().parent
META_ERRORS = []
SITEMAP = []


def fill(text):
    return text.format(PHONE_DISPLAY=PHONE_DISPLAY)


# Page path -> content modules. Dates come from git, not from the build clock.
_SERVICE_SOURCES = {
    "sewer-cleanup": "sitegen/copy_sewer.py",
    "sewage-extraction": "sitegen/copy_sewage.py",
    "flooded-basement": "sitegen/copy_flood.py",
    "sump-pump-repair": "sitegen/copy_sump.py",
    "basement-sanitization": "sitegen/copy_sanit.py",
    "water-damage-restoration": "sitegen/copy_water.py",
}
_HUBS = {
    "services",
    "water-damage-restoration",
    "sewer-backup-cleanup",
    "sewage-extraction",
    "flooded-basement-cleanup",
    "sump-pump-repair",
    "basement-sanitization",
}
_GUIDES = {
    "sewer-backup-claim-guide",
    "george-w-kuhn-drainage-district",
    "basement-flood-checklist",
}
_CORE = {"about", "contact", "privacy", "terms", "thank-you", "404"}
_CITIES = {"royal-oak", "troy", "birmingham", "berkley", "clawson"}


def content_sources(path):
    if path in ("", "/"):
        return []
    if path in _CORE:
        return ["sitegen/copy_core.py"]
    if path in _GUIDES:
        return ["sitegen/copy_resources.py"]
    if path == "sewer-backup-cleanup":
        return ["sitegen/copy_hubs.py", "generate_site.py"]
    if path in _HUBS or path in _CITIES:
        return ["sitegen/copy_hubs.py"]
    for suffix, source in _SERVICE_SOURCES.items():
        if path.endswith("-" + suffix):
            return [source]
    return []


def _git_date(relpath):
    try:
        logged = subprocess.check_output(
            ["git", "log", "-1", "--format=%cs", "--", relpath],
            cwd=ROOT,
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""
    return logged


def _source_dirty(relpath):
    try:
        diff = subprocess.check_output(
            ["git", "diff", "--name-only", "HEAD", "--", relpath],
            cwd=ROOT,
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False
    return bool(diff)


_COMMITTED_LASTMODS = None


def _is_shallow():
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--is-shallow-repository"], cwd=ROOT, text=True, stderr=subprocess.DEVNULL
        ).strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return True
    return out != "false"


def _committed_lastmod(path):
    """Lastmod already in sitemap.xml. Cloudflare builds from a shallow clone, where git log
    would give every file the newest commit date, so it reuses the dates committed from a full clone."""
    global _COMMITTED_LASTMODS
    if _COMMITTED_LASTMODS is None:
        _COMMITTED_LASTMODS = {}
        sitemap = ROOT / "sitemap.xml"
        if sitemap.exists():
            for loc, day in re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", sitemap.read_text(encoding="utf-8")):
                key = loc.rstrip("/").rsplit("/", 1)[-1] if loc.rstrip("/") != DOMAIN.rstrip("/") else ""
                _COMMITTED_LASTMODS[key] = day
    return _COMMITTED_LASTMODS.get("" if path in ("", "/") else path)


def page_lastmod(path):
    """Latest YYYY-MM-DD among the page's content source files.

    A dirty content module uses today's UTC date for that page only.
    Rebuilding shared chrome does not stamp every URL with the build date.
    """
    # The built HTML is not used: a chrome-only rebuild commits every page and would
    # stamp all 50 URLs with the same day. Pages without a mapped module use LASTMOD.
    if _is_shallow():
        return _committed_lastmod(path) or LASTMOD
    dates = []
    for source in content_sources(path):
        logged = _git_date(source)
        if logged:
            dates.append(logged)
        if _source_dirty(source):
            dates.append(datetime.now(timezone.utc).date().isoformat())
    return max(dates) if dates else LASTMOD


# Extra clauses used only to land unique descriptions in the 140–155 character window.
_META_TAILS = [
    " Keep people and pets out of the water.",
    " Get the scope and price in writing.",
    " Ask the crew for license and insurance.",
    " Say where the water came from.",
    " Photograph the water before cleanup.",
    " Stop using water and call.",
    " A local crew handles the cleanup.",
]

_BANNED_META_SENTENCES = {
    "the form is not stored",
    "a number",
}


def _meta_sentences(text):
    # Keep initials such as "George W. Kuhn"; still split after "MI." and "URL."
    chunks = re.split(r"(?<!\b[A-Z])\.\s+", text.strip())
    return [chunk.strip().rstrip(".") for chunk in chunks if chunk.strip()]


def _tail_body(tail):
    return tail.strip().rstrip(".").lower()


def _tail_already_in(tail, base):
    return _tail_body(tail) in base.lower()


def _pair_ok(first, second):
    first_l = first.lower()
    second_l = second.lower()
    if "crew" in first_l and "crew" in second_l:
        return False
    if "price" in first_l and "price" in second_l:
        return False
    return True


def _has_dup_sentences(text):
    parts = [part.lower() for part in _meta_sentences(text)]
    return len(parts) != len(set(parts))


def _clean_meta_base(text):
    kept = []
    for sentence in _meta_sentences(text):
        lowered = sentence.lower()
        if lowered in _BANNED_META_SENTENCES:
            continue
        if lowered.startswith("we refer") or lowered.startswith("connect with"):
            continue
        if lowered in [item.lower() for item in kept]:
            continue
        kept.append(sentence)
    if not kept:
        return text
    return ". ".join(kept) + "."


# Clause text is taken from _META_TAILS. A second clause is used only when one
# clause cannot land the description in the 140–155 window.
_META_CLAUSES = [
    ("keep people and pets out of the water", ""),
    ("get the scope and price in writing", "price"),
    ("ask the crew for license and insurance", "crew"),
    ("say where the water came from", ""),
    ("photograph the water before cleanup", ""),
    ("stop using water", ""),
]

USED_METAS = set()


def _clause_ok(clause, tag, base):
    lowered = base.lower()
    if clause in lowered:
        return False
    if tag and tag in lowered:
        return False
    return True


def _michigan(sentence):
    return sentence.replace(", MI", ", Michigan").replace(" MI", " Michigan")


def _valid_pair(item, source_had_phone):
    parts = _meta_sentences(item)
    lowered = item.lower()
    if not (140 <= len(item) <= 155 and len(parts) == 2):
        return False
    if _has_dup_sentences(item):
        return False
    if "we refer" in lowered or "connect with" in lowered or "the form is not stored" in lowered:
        return False
    if source_had_phone and "825-8312" not in item:
        return False
    if item in USED_METAS:
        return False
    return True


def _call_sentences(base, doubles):
    singles = []
    paired = []
    usable = [(clause, tag) for clause, tag in _META_CLAUSES if _clause_ok(clause, tag, base)]
    for clause, _tag in usable:
        singles.append(f"Call (248) 825-8312 and {clause}.")
    if doubles:
        for index, (first, first_tag) in enumerate(usable):
            for second, second_tag in usable[index + 1 :]:
                if first_tag and second_tag and first_tag == second_tag:
                    continue
                paired.append(f"Call (248) 825-8312, {first}, and {second}.")
    return singles, paired


def _topic_variants(parts):
    topic = parts[0]
    variants = [topic]
    expanded = _michigan(topic)
    if expanded != topic:
        variants.append(expanded)
    clarifiers = []
    for part in parts[1:]:
        lowered = part.lower()
        if "825-8312" in part:
            continue
        if lowered.startswith("not "):
            clarifiers.append("not " + part[4:])
        elif "means michigan" in lowered:
            clarifiers.append(part)
    widened = []
    for base in variants:
        for clarifier in clarifiers:
            if clarifier[:1].isupper():
                widened.append(f"{base}, and {clarifier}")
            else:
                widened.append(f"{base}, {clarifier}")
    return variants + widened


def _extend_phone_sentence(phone_sentence):
    base = _michigan(phone_sentence).rstrip(".")
    extended = []
    for clause, tag in _META_CLAUSES:
        if _clause_ok(clause, tag, base):
            extended.append(f"{base} and {clause}.")
    usable = [(clause, tag) for clause, tag in _META_CLAUSES if _clause_ok(clause, tag, base)]
    for index, (first, first_tag) in enumerate(usable):
        for second, second_tag in usable[index + 1 :]:
            if first_tag and second_tag and first_tag == second_tag:
                continue
            extended.append(f"{base}, {first}, and {second}.")
    return extended


def _content_extras(parts):
    clause_text = {clause for clause, _tag in _META_CLAUSES}
    extras = []
    for part in parts[1:]:
        lowered = part.lower()
        if "825-8312" in part or lowered.startswith("not ") or "means michigan" in lowered:
            continue
        if lowered in clause_text or any(lowered.startswith(clause) for clause in clause_text):
            continue
        if len(part.split()) < 4:
            continue
        first = part.split()[0].strip(",")
        if first in {"Royal", "Troy", "Birmingham", "Berkley", "Clawson", "Oakland", "Michigan", "George"}:
            piece = part
        else:
            piece = part[0].lower() + part[1:]
        extras.append(piece)
    return extras


def _openings(parts):
    bases = _topic_variants(parts)
    openings = list(bases)
    for base in bases:
        if ", not " in base or "means Michigan" in base:
            continue
        for extra in _content_extras(parts):
            openings.append(f"{base}, and {extra}")
    return openings


def _pair_score(item, source):
    parts = _meta_sentences(item)
    second = parts[1].lower() if len(parts) > 1 else ""
    source_l = source.lower()
    item_l = item.lower()
    dropped = 0
    for marker in ("not alabama", "extraction page", "means michigan", "form was not saved", "find a city", "keep people and pets out of the water"):
        if marker in source_l and marker not in item_l:
            dropped += 1
    stacked = 1 if "keep people and pets out of the water" in item_l and "stop using water" in item_l else 0
    return (dropped, stacked, second.count(","), len(item))


def fit_meta(text):
    return fill(text).strip()

def remember(path, title, description, body, crumbs, faqs=None, service=None, robots="index, follow", priority="0.8", index=True, article=None, extra_css=""):
    description = fit_meta(description)
    length = len(description)
    if length < 140 or length > 155 or "...." in description:
        META_ERRORS.append((path or "/", length, description))
    html_out = render_document(
        path,
        title,
        description,
        body,
        crumbs,
        faqs=faqs,
        service=service,
        robots=robots,
        article=article,
        extra_css=extra_css,
    )
    filename = "index.html" if path in ("", "/") else f"{path}.html"
    (ROOT / filename).write_text(html_out, encoding="utf-8")
    if index:
        SITEMAP.append((path, priority))


def emit_city_service(city_slug, service_slug, title, h1, description, hero, article_html, faqs, alt, priority):
    city = city_name(city_slug)
    del alt  # per-photo alt text lives in the image manifest
    label = next(label for slug, label, *_rest in CITY_SERVICES if slug == service_slug)
    body = service_body(
        city_slug,
        service_slug,
        h1,
        esc(hero),
        article_html,
        images_for(f"{city_slug}-{service_slug}"),
        "Questions" if city_slug == "troy" and service_slug == "sewer-cleanup" else f"{city} questions",
        faqs,
    )
    remember(
        f"{city_slug}-{service_slug}",
        title,
        fill(description),
        body,
        [("Home", "/"), (city, f"/{city_slug}"), (label, None)],
        faqs=faqs,
        service={
            "name": f"{label} in {city}, Michigan",
            "description": f"A local crew handles {label.lower()} in {city}, Michigan.",
            "area": city,
        },
        priority=priority,
    )


def prose_body(h1, lead, article, faqs=None, faq_heading="Questions", images=None):
    near = ""
    if images:
        article, near_fig = spread_article(article, images)
        if near_fig:
            near = f'<div class="bg-white"><div class="max-w-3xl mx-auto px-4 pt-12">{near_fig}</div></div>'
    faq = faq_html(faqs, faq_heading) if faqs else ""
    return f"""<section class="bg-navy-900 text-white pt-8 pb-14 md:pt-12 md:pb-20 px-4">
        <div class="max-w-6xl mx-auto">
            <div class="max-w-4xl">
                <h1 class="text-[2.125rem] md:text-[3.125rem] font-outfit font-extrabold text-white leading-[1.08] tracking-[-0.03em]">{h1}</h1>
                <div class="text-base text-slate-200 mt-5 leading-[1.68] space-y-4 max-w-[65ch]">{lead}</div>
                <div class="mt-8">{call_button()}</div>
            </div>
        </div>
    </section>
    <section class="py-14 md:py-16 bg-white px-4">
        <div class="max-w-4xl mx-auto space-y-5">{article}</div>
    </section>
    {trust_row()}
    {near}
    {faq}
    """


def city_directory():
    cards = []
    for slug, name in ALL_CITIES:
        links = [f'<li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 font-medium transition-colors" href="/{slug}">{esc(name)} overview</a></li>']
        for service_slug, label, _stem, _w, _h in services_for_city(slug):
            links.append(
                f'<li><a class="text-ink-700 hover:text-emergency-600 underline underline-offset-2 transition-colors" href="/{slug}-{service_slug}">{esc(label)}</a></li>'
            )
        cards.append(
            f"""<div class="bg-stone-50 border border-stone-200 p-6 rounded-md text-left">
                <h3 class="text-base font-outfit font-bold text-ink-900 pb-3 mb-3.5 border-b border-stone-200">{esc(name)}</h3>
                <ul class="space-y-2 text-sm">{''.join(links)}</ul>
            </div>"""
        )
    return f'<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">{"".join(cards)}</div>'


def home_body():
    photos = images_for("index")
    home_faqs = [
        (
            "What should I do before a crew arrives?",
            "Stop using water. Keep people and pets out of the flooded area. Do not snake a sewage backup with a household tool, and do not wade in if the water has reached outlets, the panel, or the furnace. Then call (248) 825-8312 and say your city and whether a drain backed up.",
        ),
        (
            "Which Oakland County cities have their own sewer and water damage pages?",
            "Royal Oak, Troy, Birmingham, Berkley, Clawson, Southfield, Oak Park, Madison Heights, and Ferndale. Each city page covers local housing stock, drainage districts, and water or sewage cleanup steps.",
        ),
        (
            "What is the George W. Kuhn district?",
            "It is the regional drainage district, formerly Twelve Towns, upstream of the Red Run Drain. It serves all or part of 14 communities, including those five cities, about 24,500 acres. Dry-weather flow goes to the Detroit plant. Wet-weather flow is typically more than 93 percent stormwater. It does not name the pipe in front of one house.",
        ),
        (
            "How long do I have to notify a city after a sewer backup?",
            "Michigan law requires written notice within 45 days of discovering the damage before compensation for a sewage disposal event is possible. The notice needs your name, address, and phone, the property address, the discovery date, and a brief description. Each city has its own contact. That letter is not your insurance claim.",
        ),
        (
            "Will homeowners insurance pay for an Oakland County sewer backup?",
            "Not automatically. Sewer backup is often excluded unless the policy has an endorsement, and groundwater is often limited. Ask your insurer. Photograph the water before anything is thrown away.",
        ),
    ]
    arrow_svg = '<svg class="tile-arrow w-4 h-4 text-ink-600 shrink-0" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M9 5l7 7-7 7"></path></svg>'
    services = f"""<section id="services" class="py-16 md:py-20 bg-white text-ink-900 px-4">
        <div class="max-w-6xl mx-auto">
            <h2 class="text-[1.625rem] leading-snug tracking-[-0.02em] font-outfit font-bold text-ink-900 mb-10">Cleanup help you can call for</h2>
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                <a href="/water-damage-restoration" class="editorial-tile bg-white border border-stone-200 p-6 rounded-md block">
                    <div class="flex items-center justify-between gap-2 mb-2.5"><h3 class="text-base font-outfit font-bold text-ink-900">Water damage restoration</h3>{arrow_svg}</div>
                    <p class="text-base text-ink-700 leading-[1.65]">Extraction, drying, and water damage repair decisions after a flood or backup. Get the scope in writing before work starts.</p>
                </a>
                <a href="/sewer-backup-cleanup" class="editorial-tile bg-white border border-stone-200 p-6 rounded-md block">
                    <div class="flex items-center justify-between gap-2 mb-2.5"><h3 class="text-base font-outfit font-bold text-ink-900">Sewer backup cleanup</h3>{arrow_svg}</div>
                    <p class="text-base text-ink-700 leading-[1.65]">Sewage that came up through a floor drain or basement fixture. Open your city for the local steps, then call.</p>
                </a>
                <a href="/sewage-extraction" class="editorial-tile bg-white border border-stone-200 p-6 rounded-md block">
                    <div class="flex items-center justify-between gap-2 mb-2.5"><h3 class="text-base font-outfit font-bold text-ink-900">Sewage extraction</h3>{arrow_svg}</div>
                    <p class="text-base text-ink-700 leading-[1.65]">Removing contaminated water with pumps and protective gear built for sewage. A household vac only spreads it.</p>
                </a>
                <a href="/flooded-basement-cleanup" class="editorial-tile bg-white border border-stone-200 p-6 rounded-md block">
                    <div class="flex items-center justify-between gap-2 mb-2.5"><h3 class="text-base font-outfit font-bold text-ink-900">Flooded basement cleanup</h3>{arrow_svg}</div>
                    <p class="text-base text-ink-700 leading-[1.65]">Basement water removal after storms, window wells, or a sump overflow. If a drain backed up, treat the water as sewage.</p>
                </a>
                <a href="/sump-pump-repair" class="editorial-tile bg-white border border-stone-200 p-6 rounded-md block">
                    <div class="flex items-center justify-between gap-2 mb-2.5"><h3 class="text-base font-outfit font-bold text-ink-900">Sump pump repair</h3>{arrow_svg}</div>
                    <p class="text-base text-ink-700 leading-[1.65]">A stuck, dead, or overflowing pump. If the floor is already wet, you need the water removed as well as the repair.</p>
                </a>
                <a href="/basement-sanitization" class="editorial-tile bg-white border border-stone-200 p-6 rounded-md block">
                    <div class="flex items-center justify-between gap-2 mb-2.5"><h3 class="text-base font-outfit font-bold text-ink-900">Basement sanitization</h3>{arrow_svg}</div>
                    <p class="text-base text-ink-700 leading-[1.65]">Cleaning after sewage or a contaminated flood. Not a routine house-cleaning visit.</p>
                </a>
            </div>
        </div>
    </section>"""
    steps = """<section class="py-16 md:py-20 bg-navy-900 text-white px-4">
        <div class="max-w-6xl mx-auto">
            <h2 class="text-[1.625rem] leading-snug tracking-[-0.02em] font-outfit font-bold text-white mb-10">How a call works</h2>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
                <div class="border-t-2 border-emergency-600 pt-5">
                    <h3 class="text-base font-outfit font-bold text-white mb-2">1. You call</h3>
                    <p class="text-base text-slate-300 leading-[1.65]">Call the number above and say your city and whether the water came from a drain, a sump, or a storm.</p>
                </div>
                <div class="border-t-2 border-white/25 pt-5">
                    <h3 class="text-base font-outfit font-bold text-white mb-2">2. A local crew takes the job</h3>
                    <p class="text-base text-slate-300 leading-[1.65]">They look at the water, tell you what has to come out, and say when they can be there.</p>
                </div>
                <div class="border-t-2 border-white/25 pt-5">
                    <h3 class="text-base font-outfit font-bold text-white mb-2">3. Get it in writing</h3>
                    <p class="text-base text-slate-300 leading-[1.65]">Before anyone starts, ask for a written scope, the price, and proof of license and insurance.</p>
                </div>
            </div>
        </div>
    </section>"""
    cities = f"""<section class="py-16 md:py-20 bg-white px-4 border-t border-stone-200">
        <div class="max-w-6xl mx-auto">
            <h2 class="text-[1.625rem] leading-snug tracking-[-0.02em] font-outfit font-bold text-ink-900 mb-3">Oakland County cities</h2>
            <p class="text-base text-ink-700 leading-[1.65] max-w-[65ch] mb-10">Royal Oak, Troy, Birmingham, Berkley, and Clawson each have pages for sewer backup, sewage extraction, flooded basement cleanup, water damage restoration, sump pump repair, and basement sanitization.</p>
            {city_directory()}
            <div class="mt-14 pt-10 border-t border-stone-200">
                <h2 class="text-[1.625rem] leading-snug tracking-[-0.02em] font-outfit font-bold text-ink-900 mb-3">Find your city and the job</h2>
                <p class="text-base text-ink-700 leading-[1.65] max-w-[65ch] mb-6">If sewage came up a drain, use that city's sewer backup link. Extraction is only the pumping step.</p>
                <ul class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-x-8 gap-y-2.5 text-sm">
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/troy-sewer-cleanup">Sewage cleanup in Troy, MI</a></li>
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/royal-oak-sewer-cleanup">Sewage cleanup in Royal Oak, MI</a></li>
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/birmingham-sewer-cleanup">Sewage cleanup in Birmingham, MI</a></li>
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/berkley-sewer-cleanup">Sewage cleanup in Berkley, MI</a></li>
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/clawson-sewer-cleanup">Sewage cleanup in Clawson, MI</a></li>
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/clawson-flooded-basement">Flooded basement cleanup in Clawson, MI</a></li>
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/berkley-sewage-extraction">Sewage extraction in Berkley, MI</a></li>
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/berkley-basement-sanitization">Basement sanitization in Berkley, MI</a></li>
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/clawson-sewage-extraction">Sewage extraction in Clawson</a></li>
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/clawson-basement-sanitization">Basement sanitization in Clawson</a></li>
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/royal-oak-sewage-extraction">Sewage extraction in Royal Oak</a></li>
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/royal-oak-flooded-basement">Flooded basement cleanup in Royal Oak</a></li>
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/troy-flooded-basement">Flooded basement cleanup in Troy</a></li>
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/troy-basement-sanitization">Basement sanitization in Troy</a></li>
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/birmingham-sewage-extraction">Sewage extraction in Birmingham</a></li>
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/birmingham-basement-sanitization">Basement sanitization in Birmingham</a></li>
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/contact">Contact</a></li>
                    <li><a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 transition-colors" href="/terms">Terms of service</a></li>
                </ul>
            </div>
        </div>
    </section>"""
    resources = f"""<section id="resources" class="py-16 md:py-20 bg-stone-50 text-ink-900 px-4 border-t border-stone-200">
        <div class="max-w-6xl mx-auto">
            <h2 class="text-[1.625rem] leading-snug tracking-[-0.02em] font-outfit font-bold text-ink-900 mb-3">Homeowner resources</h2>
            <p class="text-base text-ink-700 leading-[1.65] max-w-[65ch] mb-10">Plain-language guides with links to the official city, county and state sources. Information only, not legal advice.</p>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
                <a href="/sewer-backup-claim-guide" class="editorial-tile bg-white border border-stone-200 p-6 rounded-md block">
                    <div class="flex items-center justify-between gap-2 mb-2.5"><h3 class="text-base font-outfit font-bold text-ink-900">Sewer backup claim guide</h3>{arrow_svg}</div>
                    <p class="text-base text-ink-700 leading-[1.65]">Michigan's 45-day written notice rule, what to document, and the claim contact for Royal Oak, Troy, Birmingham, Berkley and Clawson.</p>
                </a>
                <a href="/george-w-kuhn-drainage-district" class="editorial-tile bg-white border border-stone-200 p-6 rounded-md block">
                    <div class="flex items-center justify-between gap-2 mb-2.5"><h3 class="text-base font-outfit font-bold text-ink-900">George W. Kuhn Drainage District</h3>{arrow_svg}</div>
                    <p class="text-base text-ink-700 leading-[1.65]">The regional combined sewer district behind many southeast Oakland County basements, and why heavy rain backs it up.</p>
                </a>
                <a href="/basement-flood-checklist" class="editorial-tile bg-white border border-stone-200 p-6 rounded-md block">
                    <div class="flex items-center justify-between gap-2 mb-2.5"><h3 class="text-base font-outfit font-bold text-ink-900">Printable basement flood checklist</h3>{arrow_svg}</div>
                    <p class="text-base text-ink-700 leading-[1.65]">Before, during and after a storm, with city sewer numbers, DTE outage reporting and the claim notice step.</p>
                </a>
            </div>
        </div>
    </section>"""
    form = f"""<section id="contact" class="py-16 md:py-20 bg-stone-50 px-4 border-t border-stone-200">
        <div class="max-w-2xl mx-auto">
            <h2 class="text-[1.625rem] leading-snug tracking-[-0.02em] font-outfit font-bold text-ink-900 mb-2">Call first</h2>
            <p class="text-base text-ink-700 mb-8 max-w-[65ch]">Calling {esc(PHONE_DISPLAY)} is how you reach a crew. This form only opens a confirmation screen.</p>
            <div class="bg-white border border-stone-200 p-6 sm:p-8 rounded-md">
                {form_fields(id_prefix="home")}
            </div>
        </div>
    </section>"""
    intro = f"""<section class="bg-navy-900 text-white pt-5 pb-12 md:pt-10 md:pb-16 px-4">
        <div class="max-w-6xl mx-auto">
            <div class="border-l-2 border-emergency-600 pl-3.5 py-0.5 mb-5 md:mb-7 max-w-3xl">
                <p class="text-sm text-slate-200 leading-snug">Sewage in a basement is contaminated water. Keep people and pets out. Do not wade in if it has reached outlets or the furnace.</p>
            </div>
            <div class="max-w-5xl">
                <h1 class="text-[1.75rem] sm:text-[2.5rem] md:text-[3.125rem] font-outfit font-extrabold text-white leading-[1.08] tracking-[-0.03em]">24/7 Emergency Sewer Backup &amp; Sewage Cleanup in Oakland County, MI</h1>
                <p class="text-base text-slate-200 mt-4 md:mt-5 leading-[1.62] max-w-[65ch]">Call one local number to reach a 24/7 Oakland County cleanup and restoration crew for sewer backups, burst winter pipes, flooded basements, and structural drying. Crews arrive with truck-mounted extractors, moisture meters, and written scope for your insurance carrier.</p>
                <p class="text-sm text-slate-300 mt-3.5 leading-relaxed max-w-[65ch]">County pages: <a class="text-white hover:text-slate-200 underline underline-offset-2 font-medium" href="/sewer-backup-cleanup">sewage cleanup and sewer backup in Oakland County</a>, <a class="text-white hover:text-slate-200 underline underline-offset-2 font-medium" href="/flooded-basement-cleanup">basement flood cleanup in Oakland County</a>, and <a class="text-white hover:text-slate-200 underline underline-offset-2 font-medium" href="/water-damage-restoration">water damage restoration</a>. If a drain backed up, that is sewage, not a rain flood.</p>
                <div class="mt-5 md:mt-7">{call_button()}</div>
            </div>
            <div class="mt-8 md:mt-10">
                {picture(photos[0]["src"], photos[0]["alt"], photos[0]["width"], photos[0]["height"], eager=True, css="w-full h-64 sm:h-80 md:h-[400px] object-cover rounded-md border border-white/10")}
            </div>
        </div>
    </section>"""
    mid = ""
    if len(photos) > 1:
        mid = f'<div class="bg-white px-4 pt-12 pb-4"><div class="max-w-4xl mx-auto">{content_figure(photos[1])}</div></div>'
    near_faq = ""
    if len(photos) > 2:
        near_faq = f'<div class="bg-white px-4 pt-12"><div class="max-w-3xl mx-auto">{content_figure(photos[2])}</div></div>'
    return intro + trust_row() + services + steps + mid + resources + cities + form + near_faq + faq_html(home_faqs, "Questions about a sewer backup"), home_faqs


def main():
    META_ERRORS.clear()
    SITEMAP.clear()
    USED_METAS.clear()
    ensure_variants()

    home_html, home_faqs = home_body()
    remember(
        "",
        "24/7 Emergency Sewage Cleanup & Sewer Backup Oakland County MI",
        "Call (248) 825-8312 for 24/7 emergency sewage cleanup, sewer backup & flooded basement water removal in Oakland County, MI. Fast 30-min local dispatch.",
        home_html,
        [],
        faqs=home_faqs,
        priority="1.0",
    )

    # City services
    packs = [
        ("sewer-cleanup", "24/7 Sewer Backup Cleanup {city} MI | Emergency Sewage Cleanup", "Sewer Backup Cleanup {city} MI", SEWER_HERO, SEWER_DESC, SEWER_FAQS, SEWER_ALT, "0.9", None),
        ("sewage-extraction", "24/7 Sewage Extraction {city} MI | Emergency Water Removal", "Sewage Extraction in {city}, MI", SEWAGE_HERO, SEWAGE_DESC, SEWAGE_FAQS, SEWAGE_ALT, "0.8", SEWAGE_ARTICLES),
        ("flooded-basement", "24/7 Flooded Basement Cleanup {city} MI | Emergency Water Removal", "Flooded Basement Cleanup & Water Removal in {city}, MI", FLOOD_HERO, FLOOD_DESC, FLOOD_FAQS, FLOOD_ALT, "0.8", FLOOD_ARTICLES),
        ("sump-pump-repair", "24/7 Sump Pump Repair {city} MI | Emergency Pump Replacement", "24/7 Sump Pump Repair & Basement Pump Replacement in {city}, MI", SUMP_HERO, SUMP_DESC, SUMP_FAQS, SUMP_ALT, "0.8", SUMP_ARTICLES),
        ("basement-sanitization", "24/7 Basement Sanitization {city} MI | Disinfection & Odor Removal", "24/7 Basement Sanitization & Disinfection in {city}, MI", SANIT_HERO, SANIT_DESC, SANIT_FAQS, SANIT_ALT, "0.8", SANIT_ARTICLES),
        ("water-damage-restoration", "24/7 Water Damage Restoration {city} MI | Emergency Drying", "Water Damage Restoration in {city}, MI", WATER_HERO, WATER_DESC, WATER_FAQS, WATER_ALT, "0.9", WATER_ARTICLES),
    ]
    for city_slug, city in CITIES:
        for service_slug, title_t, h1_t, heroes, descriptions, faqs, alts, priority, articles in packs:
            if service_slug == "sewer-cleanup":
                article_html = sewer_article(city_slug, city)
            else:
                article_html = articles[city_slug]()
            title = title_t.format(city=city)
            h1 = h1_t.format(city=city)
            if city_slug == "clawson" and service_slug == "flooded-basement":
                title = "24/7 Flooded Basement Cleanup Clawson MI | Water Removal"
                h1 = "Flooded Basement Cleanup & Water Removal in Clawson, MI"
            if city_slug == "clawson" and service_slug == "sewage-extraction":
                title = "24/7 Sewage Extraction Clawson MI | Emergency Water Removal"
                h1 = "24/7 Emergency Sewage Extraction & Pumping in Clawson, MI"
            if city_slug == "clawson" and service_slug == "water-damage-restoration":
                title = "24/7 Water Damage Restoration Clawson MI | Emergency Repair"
                h1 = "24/7 Water Damage Restoration & Repair in Clawson, MI"
            if city_slug == "clawson" and service_slug == "sewer-cleanup":
                title = "24/7 Sewer Backup Cleanup Clawson MI | Emergency Cleanup"
                h1 = "24/7 Sewer Backup Cleanup & Sewage Removal in Clawson, MI"
            if city_slug == "royal-oak" and service_slug == "flooded-basement":
                title = "24/7 Flooded Basement Cleanup Royal Oak MI | Water Removal"
                h1 = "Flooded Basement Cleanup & Water Removal in Royal Oak, MI"
            if city_slug == "royal-oak" and service_slug == "sewage-extraction":
                title = "24/7 Sewage Extraction Royal Oak MI | Emergency Water Removal"
                h1 = "24/7 Emergency Sewage Extraction & Pumping in Royal Oak, MI"
            if city_slug == "royal-oak" and service_slug == "water-damage-restoration":
                title = "24/7 Water Damage Restoration Royal Oak MI | Water Removal"
                h1 = "24/7 Water Damage Restoration & Cleanup in Royal Oak, MI"
            if city_slug == "royal-oak" and service_slug == "sewer-cleanup":
                title = "24/7 Sewer Backup Cleanup Royal Oak MI | Emergency Cleanup"
                h1 = "24/7 Sewer Backup Cleanup & Sewage Removal in Royal Oak, MI"
            if city_slug == "troy" and service_slug == "flooded-basement":
                title = "24/7 Flooded Basement Cleanup Troy MI | Emergency Water Removal"
                h1 = "Flooded Basement Cleanup & Emergency Water Removal in Troy, MI"
            if city_slug == "troy" and service_slug == "water-damage-restoration":
                title = "24/7 Water Damage Restoration Troy MI | Water Damage Repair"
                h1 = "24/7 Water Damage Restoration & Repair in Troy, MI"
            if city_slug == "troy" and service_slug == "sewer-cleanup":
                title = "24/7 Sewer Backup Cleanup Troy MI | Emergency Sewage Removal"
                h1 = "24/7 Sewer Backup Cleanup & Sewage Removal in Troy, MI"
            if city_slug == "troy" and service_slug == "sewage-extraction":
                title = "24/7 Sewage Extraction Troy MI | Emergency Water Removal"
                h1 = "24/7 Emergency Sewage Extraction & Pumping in Troy, MI"
            if city_slug == "birmingham" and service_slug == "flooded-basement":
                title = "24/7 Flooded Basement Cleanup Birmingham MI | Water Removal"
                h1 = "24/7 Flooded Basement Cleanup & Water Removal in Birmingham, MI"
            if city_slug == "birmingham" and service_slug == "water-damage-restoration":
                title = "24/7 Water Damage Restoration Birmingham MI | Rapid Drying"
                h1 = "24/7 Water Damage Restoration & Structural Drying in Birmingham, MI"
            if city_slug == "birmingham" and service_slug == "sewer-cleanup":
                title = "24/7 Sewer Backup Cleanup Birmingham MI | Emergency Cleanup"
                h1 = "24/7 Sewer Backup Cleanup & Sewage Removal in Birmingham, MI"
            if city_slug == "birmingham" and service_slug == "sewage-extraction":
                title = "24/7 Sewage Extraction Birmingham MI | Emergency Water Removal"
                h1 = "24/7 Emergency Sewage Extraction & Pumping in Birmingham, MI"
            if city_slug == "berkley" and service_slug == "flooded-basement":
                title = "24/7 Flooded Basement Cleanup Berkley MI | Water Removal"
                h1 = "Flooded Basement Cleanup & Water Removal in Berkley, MI"
            if city_slug == "berkley" and service_slug == "sewage-extraction":
                title = "24/7 Sewage Extraction Berkley MI | Emergency Water Removal"
                h1 = "24/7 Emergency Sewage Extraction & Pumping in Berkley, MI"
            if city_slug == "berkley" and service_slug == "water-damage-restoration":
                title = "24/7 Water Damage Restoration Berkley MI | Emergency Cleanup"
                h1 = "24/7 Water Damage Restoration & Cleanup in Berkley, MI"
            if city_slug == "berkley" and service_slug == "sewer-cleanup":
                title = "24/7 Sewer Backup Cleanup Berkley MI | Emergency Cleanup"
                h1 = "24/7 Sewer Backup Cleanup & Sewage Removal in Berkley, MI"
            if city_slug == "berkley" and service_slug == "basement-sanitization":
                title = "24/7 Basement Sanitization Berkley MI | Disinfection"
            emit_city_service(
                city_slug,
                service_slug,
                title,
                h1,
                descriptions[city_slug],
                heroes[city_slug],
                article_html,
                faqs[city_slug],
                alts[city_slug],
                priority,
            )

    for city_slug, city in CITIES:
        faqs = CITY_FAQS[city_slug]
        body = prose_body(
            esc(CITY_H1[city_slug]),
            f"<p>{esc(CITY_HERO[city_slug])}</p>",
            CITY_ARTICLES[city_slug](),
            faqs=faqs,
            faq_heading=f"{city} questions",
            images=images_for(city_slug),
        )
        remember(
            city_slug,
            f"{city} Sewer & Water Damage Help | Oakland Sewer Pros",
            fill(CITY_DESC[city_slug]),
            body,
            [("Home", "/"), (city, None)],
            faqs=faqs,
            service={
                "name": f"Sewer and water help in {city}, Michigan",
                "description": f"A local crew handles sewer and water damage in {city}.",
                "area": city,
            },
            priority="0.8",
        )

    # 4-city expansion: Southfield, Oak Park, Madison Heights, Ferndale (16 pages)
    for city_slug, city in EXPANSION_CITIES:
        for service_slug in EXPANSION_SERVICES:
            spec = EXPANSION_SERVICE_PAGES[(city_slug, service_slug)]
            priority = "0.9" if service_slug in ("water-damage-restoration", "sewer-cleanup") else "0.8"
            emit_city_service(
                city_slug,
                service_slug,
                spec["title"],
                spec["h1"],
                spec["desc"],
                spec["hero"],
                spec["article"](),
                spec["faqs"],
                spec["alt"],
                priority,
            )
        ov = EXPANSION_OVERVIEWS[city_slug]
        body = prose_body(
            esc(ov["city_h1"]),
            f"<p>{esc(ov['city_hero'])}</p>",
            ov["city_article"](),
            faqs=ov["city_faqs"],
            faq_heading=f"{city} questions",
            images=images_for(city_slug),
        )
        remember(
            city_slug,
            ov["city_title"],
            fill(ov["city_desc"]),
            body,
            [("Home", "/"), (city, None)],
            faqs=ov["city_faqs"],
            service={
                "name": f"Water damage and sewer backup cleanup in {city}, Michigan",
                "description": f"Local 24/7 emergency water damage restoration, flooded basement pumping, and sewer backup cleanup in {city}, Michigan.",
                "area": city,
            },
            priority="0.8",
        )

    hub_pages = [
        ("services", "24/7 Emergency Sewer & Water Cleanup Services Oakland County", "Call (248) 825-8312 for 24/7 sewer backup, sewage extraction, flooded basement & water damage services in Oakland County, MI. Direct insurance billing.", "Services for Oakland County homeowners", "One phone number connects Oakland County homeowners with local crews for burst-pipe water damage restoration, flooded basement pumping, sewer backup cleanup, sewage extraction, sump pump repair, and sanitization.", services_article(), "0.8"),
        ("water-damage-restoration", "24/7 Water Damage Restoration Oakland County | Rapid Drying", "Call (248) 825-8312 for 24/7 water damage restoration in Oakland County, MI. 30-min dispatch, structural drying, water removal & direct insurance billing.", "24/7 Water Damage Restoration & Structural Drying in Oakland County, MI", "Burst winter pipe, ceiling leak, or soaked drywall and hardwood? Connect with local Oakland County water damage restoration technicians for infrared moisture mapping, controlled structural drying, and clear insurance documentation.", water_hub(), "0.9"),
        ("sewer-backup-cleanup", "24/7 Sewer Backup Cleanup Oakland County | Emergency Response", "Call (248) 825-8312 for 24/7 sewer backup cleanup in Oakland County, MI. Fast emergency sewage extraction, sanitizing, drying & direct insurance billing.", "24/7 Emergency Sewer Backup Cleanup & Sewage Removal in Oakland County, MI", "Wastewater backing up through a basement floor drain, toilet, or laundry tub is contaminated Category 3 sewage. Reach a local Oakland County crew for contained biohazard removal, antimicrobial wash, and written scope.", sewer_hub(), "0.8"),
        ("sewage-extraction", "24/7 Sewage Extraction Oakland County MI | Emergency Removal", "Call (248) 825-8312 for 24/7 sewage extraction in Oakland County, MI. Rapid biohazard pump-out, certified water removal & direct insurance billing.", "24/7 Emergency Sewage Extraction & Cleanup in Oakland County, MI", "Standing raw sewage requires truck-mounted vacuum extraction—never a household shop vac. Call for an Oakland County extraction crew to pump out blackwater, bag ruined pad and drywall, and keep living areas clean.", sewage_hub(), "0.8"),
        ("flooded-basement-cleanup", "24/7 Flooded Basement Cleanup Oakland County | Water Removal", "Call (248) 825-8312 for 24/7 flooded basement cleanup in Oakland County, MI. 30-min emergency response, standing water removal & direct insurance billing.", "24/7 Basement Flood Cleanup & Water Removal in Oakland County, MI", "When heavy rain, overflowing window wells, or a failed sump pit leaves standing water across your basement floor, reach a local Oakland County pumping crew for rapid extraction and soaked carpet removal.", flood_hub(), "0.8"),
        ("sump-pump-repair", "24/7 Sump Pump Repair Oakland County MI | Emergency Replacement", "Call (248) 825-8312 for 24/7 sump pump repair in Oakland County, MI. Rapid 30-min dispatch, emergency pump replacement & basement water removal.", "24/7 Emergency Sump Pump Repair & Replacement in Oakland County, MI", "A stuck float switch, failed check valve, or dead sump motor can flood a basement during a storm. Call for local Oakland County pump replacement, battery backup installation, and overflow water removal.", sump_hub(), "0.8"),
        ("basement-sanitization", "24/7 Basement Sanitization Oakland County MI | Odor Removal", "Call (248) 825-8312 for 24/7 basement sanitization in Oakland County, MI. Professional antimicrobial disinfection, odor removal & sewage cleanup.", "24/7 Basement Sanitization & Antimicrobial Disinfection in Oakland County, MI", "Once standing sewage or dirty floodwater is pumped out, residue and odor still linger in concrete pores and framing. Connect with an Oakland County crew for porous-material removal and antimicrobial disinfection.", sanit_hub(), "0.8"),
    ]
    for path, title, description, h1, lead, article, priority in hub_pages:
        faqs = HUB_FAQS[path]
        article_html = article() if callable(article) else article
        body = prose_body(esc(h1), f"<p>{esc(lead)}</p>", article_html, faqs=faqs, faq_heading="Questions", images=images_for(path))
        service = None
        if path != "services":
            service = {
                "name": h1,
                "description": f"A local crew handles this work in Oakland County.",
                "area": "Oakland County, Michigan",
            }
        crumbs = [("Home", "/"), ("Services", "/services"), (h1, None)] if path != "services" else [("Home", "/"), ("Services", None)]
        remember(path, title, fill(description), body, crumbs, faqs=faqs, service=service, priority=priority)

    for slug, title, h1, description, lead, article_fn, css, label in RESOURCE_PAGES:
        faqs = RESOURCE_FAQS[slug]
        photos = images_for(slug)
        modified = page_lastmod(slug)
        body = prose_body(esc(h1), lead, article_fn(), faqs=faqs, images=photos)
        remember(
            slug,
            title,
            fill(description),
            body,
            [("Home", "/"), (label, None)],
            faqs=faqs,
            priority="0.7",
            article={
                "headline": h1,
                "published": "2026-09-28",
                "modified": modified,
                "image": f"{DOMAIN}{photos[0]['src']}",
            },
            extra_css=css,
        )

    remember(
        "about",
        "About Oakland Sewer Pros | Oakland County Sewage Cleanup",
        "About Oakland Sewer Pros: one number for sewage and flooded basement cleanup in Oakland County, MI, handled by a local crew. Call (248) 825-8312.",
        prose_body("About Oakland Sewer Pros", f"<p>Who handles the cleanup when you call {esc(PHONE_DISPLAY)}, and what to check first.</p>", about_article(), faqs=ABOUT_FAQS, images=images_for("about")),
        [("Home", "/"), ("About", None)],
        faqs=ABOUT_FAQS,
        priority="0.5",
    )
    remember(
        "contact",
        "Contact Oakland Sewer Pros | Oakland County MI",
        "Contact Oakland Sewer Pros for sewage and flooded basement cleanup in Oakland County, MI. Call (248) 825-8312 to reach a local crew; the form is not saved.",
        prose_body(
            "Contact Oakland Sewer Pros",
            f"<p>Phone is the real contact. The form does not save what you type.</p>",
            contact_article() + form_fields(include_email=True, include_priority=True, id_prefix="contact"),
            faqs=CONTACT_FAQS,
            images=images_for("contact"),
        ),
        [("Home", "/"), ("Contact", None)],
        faqs=CONTACT_FAQS,
        priority="0.6",
    )
    remember(
        "privacy",
        "Privacy Policy | Oakland Sewer Pros",
        "Privacy policy for Oakland Sewer Pros in Oakland County, MI. Website forms do not store your details. For sewage cleanup help, call (248) 825-8312.",
        prose_body("Privacy", "<p>What this static site does with the details you might type or the number you call.</p>", privacy_article(), faqs=PRIVACY_FAQS, images=images_for("privacy")),
        [("Home", "/"), ("Privacy", None)],
        faqs=PRIVACY_FAQS,
        priority="0.4",
    )
    remember(
        "terms",
        "Terms of Service | Oakland Sewer Pros",
        "Terms of service for Oakland Sewer Pros in Oakland County, MI. Check the crew's license and insurance and get the scope in writing. Call (248) 825-8312.",
        prose_body("Terms of Service", "<p>Last updated September 27, 2026.</p>", terms_article(), faqs=TERMS_FAQS, images=images_for("terms")),
        [("Home", "/"), ("Terms", None)],
        faqs=TERMS_FAQS,
        priority="0.4",
    )

    thank_body = prose_body(
        "Call if water is in the house",
        f"<p>{esc(THANK_YOU[0][1])}</p><p>{esc(THANK_YOU[1][1])}</p>",
        p(f"Return to the <a class=\"text-emergency-600 hover:text-emergency-700 underline underline-offset-2 font-medium\" href=\"/\">home page</a> or open <a class=\"text-emergency-600 hover:text-emergency-700 underline underline-offset-2 font-medium\" href=\"/services\">services</a>."),
    )
    remember(
        "thank-you",
        "Call for help | Oakland Sewer Pros",
        "Your form was not saved. For a sewer backup or flooded basement in Oakland County, MI, call (248) 825-8312 now to reach a local cleanup crew.",
        thank_body,
        [("Home", "/"), ("Confirmation", None)],
        robots="noindex, nofollow",
        index=False,
    )

    missing_links = ul(
        [f'<a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 font-medium" href="{href}">{esc(label)}</a>' for href, label in SERVICE_HUBS]
        + [f'<a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 font-medium" href="{href}">{esc(label)}</a>' for href, label in RESOURCE_LINKS]
        + [f'<a class="text-emergency-600 hover:text-emergency-700 underline underline-offset-2 font-medium" href="/{slug}">{esc(name)}</a>' for slug, name in CITIES]
    )
    remember(
        "404",
        "Page not found | Oakland Sewer Pros",
        "Page not found. Find sewage cleanup and flooded basement help for your Oakland County, MI city, or call (248) 825-8312 to reach a local crew.",
        prose_body(
            "Page not found",
            f"<p>{esc(NOT_FOUND_LINKS_INTRO)}</p>",
            h2("Services and cities") + missing_links,
        ),
        [("Home", "/"), ("Page not found", None)],
        robots="noindex, nofollow",
        index=False,
    )

    lastmods = {path: page_lastmod(path) for path, _priority in SITEMAP}
    (ROOT / "sitemap.xml").write_text(write_sitemap(SITEMAP, lastmods), encoding="utf-8")
    if META_ERRORS:
        print("META LENGTH ERRORS:")
        for path, length, text in META_ERRORS:
            print(f"  {length:3} {path}: {text}")
        raise SystemExit(1)
    image_errors = []
    for path, _priority in SITEMAP:
        filename = "index.html" if path in ("", "/") else f"{path}.html"
        count = (ROOT / filename).read_text(encoding="utf-8").count("<img ")
        if count > 3:
            image_errors.append(f"{filename}: {count} img tags")
    for filename in ("thank-you.html", "404.html"):
        count = (ROOT / filename).read_text(encoding="utf-8").count("<img ")
        if count:
            image_errors.append(f"{filename}: unexpected {count} img tags")
    if image_errors:
        print("IMAGE COUNT ERRORS:")
        for item in image_errors:
            print(" ", item)
        raise SystemExit(1)
    print(f"Generated {len(SITEMAP)} indexable URLs plus noindex pages. lastmod {LASTMOD}.")


if __name__ == "__main__":
    main()
