"""Three in-content photos per indexable page, from images/manifest.json."""

import json
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "images" / "manifest.json"

# City centers used only when a generic indoor or equipment photo is tagged.
# Outdoor photos and anything with an identifiable place are left without GPS.
GPS = {
    "royal-oak": (42.4895, -83.1446),
    "troy": (42.6064, -83.1498),
    "birmingham": (42.5467, -83.2113),
    "berkley": (42.5031, -83.1835),
    "clawson": (42.5334, -83.1463),
    "southfield": (42.4734, -83.2219),
    "oak-park": (42.4595, -83.1827),
    "madison-heights": (42.4859, -83.1052),
    "ferndale": (42.4606, -83.1346),
    "oakland-county": (42.5922, -83.3362),
}

# Curated WebP images (<=3 per page) for the 4-city expansion pages, reusing verified local assets.
EXPANSION_PAGES = {
    "southfield": [
        {"file": "worker-in-protective-suit-using-wet-dry-vacuum.webp", "alt": "Technician in protective gear extracting basement water in Southfield, MI.", "width": 1200, "height": 800, "eager": False},
        {"file": "standing-water-in-room-with-peeling-walls.webp", "alt": "Standing water on a lower-level floor beside peeling painted walls.", "width": 1200, "height": 800, "eager": False},
    ],
    "southfield-water-damage-restoration": [
        {"file": "leaking-pipe-wrapped-in-plastic.webp", "alt": "Burst residential supply pipe leaking water before structural drying.", "width": 1200, "height": 1800, "eager": False},
        {"file": "peeling-paint-on-damaged-wall.webp", "alt": "Moisture-damaged drywall and peeling paint requiring structural drying in Southfield.", "width": 972, "height": 648, "eager": False},
    ],
    "southfield-flooded-basement": [
        {"file": "floodwater-in-basement-through-cellar-doorway.webp", "alt": "Standing storm floodwater covering a concrete basement floor.", "width": 1200, "height": 795, "eager": False},
        {"file": "worker-in-protective-suit-using-wet-dry-vacuum.webp", "alt": "Commercial extraction crew pumping standing basement water in Southfield.", "width": 1200, "height": 800, "eager": False},
    ],
    "southfield-sewer-cleanup": [
        {"file": "worker-in-protective-suit-holding-spray-bottle.webp", "alt": "Biohazard technician in PPE preparing antimicrobial treatment after a sewer backup.", "width": 1200, "height": 1798, "eager": False},
        {"file": "floodwater-on-concrete-floor-by-stairs.webp", "alt": "Contaminated backup water on a concrete basement floor near the stairs.", "width": 1200, "height": 1600, "eager": False},
    ],
    "oak-park": [
        {"file": "standing-water-on-floor-of-water-damaged-room.webp", "alt": "Standing water across a residential basement floor in Oak Park, MI.", "width": 1200, "height": 900, "eager": False},
        {"file": "plumber-tightening-brass-pipe-fitting.webp", "alt": "Technician inspecting basement plumbing fittings after a leak.", "width": 1200, "height": 800, "eager": False},
    ],
    "oak-park-water-damage-restoration": [
        {"file": "hole-in-plaster-wall.webp", "alt": "Water-damaged plaster and drywall opened for cavity drying in Oak Park.", "width": 1200, "height": 675, "eager": False},
        {"file": "leaking-pipe-wrapped-in-plastic.webp", "alt": "Leaking residential water pipe after a winter freeze.", "width": 1200, "height": 1800, "eager": False},
    ],
    "oak-park-flooded-basement": [
        {"file": "standing-water-on-floor-of-water-damaged-room.webp", "alt": "Basement floor covered with standing stormwater in Oak Park, MI.", "width": 1200, "height": 900, "eager": False},
        {"file": "worker-in-protective-suit-using-wet-dry-vacuum.webp", "alt": "Crew removing standing floodwater from a residential basement.", "width": 1200, "height": 800, "eager": False},
    ],
    "oak-park-sewer-cleanup": [
        {"file": "yellow-mop-bucket-with-dirty-water.webp", "alt": "Contaminated wastewater collected during basement sewer cleanup.", "width": 1200, "height": 1800, "eager": False},
        {"file": "worker-in-protective-suit-holding-spray-bottle.webp", "alt": "Technician in protective suit disinfecting surfaces after an Oak Park sewer backup.", "width": 1200, "height": 1798, "eager": False},
    ],
    "madison-heights": [
        {"file": "floodwater-in-basement-through-cellar-doorway.webp", "alt": "Basement flooding near a lower-level doorway in Madison Heights, MI.", "width": 1200, "height": 795, "eager": False},
        {"file": "worker-in-protective-suit-using-wet-dry-vacuum.webp", "alt": "Water removal specialist operating commercial extraction equipment.", "width": 1200, "height": 800, "eager": False},
    ],
    "madison-heights-water-damage-restoration": [
        {"file": "crumbling-plaster-over-brick.webp", "alt": "Water-damaged masonry and interior wall finish needing structural drying.", "width": 707, "height": 943, "eager": False},
        {"file": "leaking-pipe-wrapped-in-plastic.webp", "alt": "Split residential water line causing ceiling and wall water damage.", "width": 1200, "height": 1800, "eager": False},
    ],
    "madison-heights-flooded-basement": [
        {"file": "standing-water-in-room-with-peeling-walls.webp", "alt": "Flooded basement room with standing water along the wall base.", "width": 1200, "height": 800, "eager": False},
        {"file": "floodwater-in-basement-through-cellar-doorway.webp", "alt": "Storm runoff pooled on a Madison Heights concrete basement slab.", "width": 1200, "height": 795, "eager": False},
    ],
    "madison-heights-sewer-cleanup": [
        {"file": "close-up-of-protective-suit-and-mask.webp", "alt": "Protective suit and respirator worn for Category 3 sewage cleanup in Madison Heights.", "width": 1200, "height": 1800, "eager": False},
        {"file": "floodwater-on-concrete-floor-by-stairs.webp", "alt": "Sewage backup water pooled on a basement concrete floor beside stairs.", "width": 1200, "height": 1600, "eager": False},
    ],
    "ferndale": [
        {"file": "standing-water-on-floor-of-water-damaged-room.webp", "alt": "Standing water in an older Ferndale bungalow basement.", "width": 1200, "height": 900, "eager": False},
        {"file": "crumbling-plaster-over-brick.webp", "alt": "Moisture-affected masonry and plaster in an older residential basement.", "width": 707, "height": 943, "eager": False},
    ],
    "ferndale-water-damage-restoration": [
        {"file": "peeling-paint-on-damaged-wall.webp", "alt": "Water-stained interior wall surface needing moisture mapping and drying in Ferndale.", "width": 972, "height": 648, "eager": False},
        {"file": "hole-in-plaster-wall.webp", "alt": "Opened plaster cavity for controlled structural drying after a pipe leak.", "width": 1200, "height": 675, "eager": False},
    ],
    "ferndale-flooded-basement": [
        {"file": "floodwater-in-basement-through-cellar-doorway.webp", "alt": "Standing storm water in a Ferndale basement after heavy rainfall.", "width": 1200, "height": 795, "eager": False},
        {"file": "standing-water-on-floor-of-water-damaged-room.webp", "alt": "Flooded lower-level floor awaiting commercial water extraction.", "width": 1200, "height": 900, "eager": False},
    ],
    "ferndale-sewer-cleanup": [
        {"file": "worker-in-protective-suit-holding-spray-bottle.webp", "alt": "Biohazard remediation technician treating a Ferndale basement after a sewer backup.", "width": 1200, "height": 1798, "eager": False},
        {"file": "person-mopping-tile-floor-with-bucket.webp", "alt": "Deep sanitizing of hard basement flooring after sewage extraction.", "width": 1200, "height": 1800, "eager": False},
    ],
}


@lru_cache(maxsize=1)
def _manifest():
    if not MANIFEST.exists():
        raise SystemExit(f"Missing {MANIFEST}. Image manifest is required to build pages.")
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    pages = data["pages"] if isinstance(data, dict) and "pages" in data else data
    return pages


def images_for(page):
    pages = _manifest()
    if page in pages:
        rows = pages[page]
    elif page in EXPANSION_PAGES:
        rows = EXPANSION_PAGES[page]
    else:
        raise SystemExit(f"Image manifest has no entry for {page!r}")
    if len(rows) > 3:
        raise SystemExit(f"{page} has {len(rows)} images; expected at most 3")
    images = []
    for row in rows:
        images.append({
            "src": f"/images/{row['file']}",
            "alt": row["alt"],
            "width": int(row["width"]),
            "height": int(row["height"]),
            "eager": bool(row.get("eager")),
        })
    return images
