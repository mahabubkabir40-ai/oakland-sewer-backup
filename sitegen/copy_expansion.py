"""Locally grounded expansion copy for Southfield, Oak Park, Madison Heights, and Ferndale.

Provides 4 city overview pages and 12 high-intent Offer 8915 service pages
(water-damage-restoration, flooded-basement, sewer-cleanup) — 16 pages total.
"""

from site_config import PHONE_DISPLAY, PHONE_TEL
from sitegen.citations import FEMA_2014, MCL1419, WRC_GWK, cite
from sitegen.render import a, callout, h2, h3, note, ol, p, phone_link, ul

EXPANSION_CITIES = [
    ("southfield", "Southfield"),
    ("oak-park", "Oak Park"),
    ("madison-heights", "Madison Heights"),
    ("ferndale", "Ferndale"),
]

EXPANSION_SERVICES = [
    "water-damage-restoration",
    "flooded-basement",
    "sewer-cleanup",
]

_CLAIM_GUIDE = a("/sewer-backup-claim-guide", "Michigan 45-day sewer backup claim guide")
_CHECKLIST = a("/basement-flood-checklist", "printable basement flood checklist")
_GWK = a("/george-w-kuhn-drainage-district", "George W. Kuhn Drainage District")


# ---------------------------------------------------------------------------
# SOUTHFIELD (ZIPs 48033, 48034, 48075, 48076)
# ---------------------------------------------------------------------------

def _southfield_overview():
    return "\n".join([
        h2("Water and sewer emergencies across Southfield neighborhoods"),
        p(
            "Southfield covers roughly 26 square miles and about 76,000 residents across ZIP codes 48033, "
            "48034, 48075, and 48076. Most residential streets between Telegraph Road, Evergreen Road, "
            "12 Mile Road, and I-696 were built in the 1950s through the 1970s as brick ranches, tri-levels, "
            "and colonials with broad lower levels. Because many of those basements were finished decades ago "
            "with wood paneling, carpet, and recessed framing, even an inch of water turns into a multi-day "
            "drying job if it sits unattended."
        ),
        p(
            "Much of the city drains through the Rouge River watershed, including tributaries such as Evans "
            "Ditch and Pebble Creek. Clay-rich glacial soil slows natural percolation after heavy rain or spring "
            "snowmelt, putting sustained hydrostatic pressure against block foundations and footing drains. "
            "When you need immediate private pumping, drying, or sewage cleanup inside a Southfield home, call "
            + phone_link()
            + " to reach a local restoration crew directly."
        ),
        h2("Choosing the right Southfield emergency service"),
        ul([
            a("/southfield-water-damage-restoration", "Water damage restoration in Southfield")
            + " covers burst winter pipes, appliance and ceiling leaks, wet hardwood or subfloors, thermal "
            "moisture mapping, and structural drying.",
            a("/southfield-flooded-basement", "Flooded basement cleanup in Southfield")
            + " handles standing storm runoff, window-well intrusion, footing-drain seepage, and failed sump "
            "pits when floor drains stay clear.",
            a("/southfield-sewer-cleanup", "Sewer backup cleanup in Southfield")
            + " addresses Category 3 raw sewage from floor drains, basement toilets, and laundry standpipes, "
            "including biohazard extraction and antimicrobial disinfection.",
        ]),
        p(
            "For county-wide scope details on related steps, you can also review "
            + a("/water-damage-restoration", "Oakland County water damage restoration")
            + ", " + a("/flooded-basement-cleanup", "flooded basement cleanup")
            + ", and " + a("/sewer-backup-cleanup", "sewer backup cleanup") + "."
        ),
        h2("Public sewer main vs. private Southfield house lateral"),
        p(
            "In Southfield, the municipality maintains the public sewer main in the street or easement, while "
            "the homeowner is responsible for the private building sewer lateral running from the foundation "
            "to the public connection. Mature silver maples and oaks along older subdivisions off Lahser, "
            "Southfield Road, and Northwestern Highway routinely send roots into aging clay tile joints. "
            "Report suspected street-main surcharges through the City of Southfield Public Works portal, and "
            "arrange private interior extraction separately."
        ),
        callout(
            "Before a Southfield crew opens drywall or pulls carpet",
            ol([
                "Shut off the main water valve if a supply line burst, or stop running fixtures if a floor drain backed up.",
                "Stay out of standing water if the electrical panel, furnace, or water heater base is submerged.",
                "Photograph the high-water mark on walls, paneling, and mechanicals from dry stairs.",
                "Use the " + _CHECKLIST + " to track insurer notes and, if public sewage was involved, review the " + _CLAIM_GUIDE + ".",
            ]),
        ),
        note(
            "Need help in an adjacent city? See our guides for "
            + a("/oak-park", "Oak Park") + ", "
            + a("/berkley", "Berkley") + ", and "
            + a("/birmingham", "Birmingham") + "."
        ),
    ])


def _southfield_water():
    return "\n".join([
        h2("Burst pipes and structural drying in Southfield homes"),
        p(
            "Water damage restoration in Southfield is rarely just mopping a puddle. In 1950s to 1970s "
            "ranches and tri-levels across 48033, 48034, 48075, and 48076, pressurized water from a split "
            "copper pipe, a failed water heater, or an upstairs bathroom supply line travels fast along "
            "subfloor seams and down wall cavities. By the time water shows on a basement ceiling tile or "
            "living-room baseboard, moisture is already trapped behind drywall, insulation, and sill plates."
        ),
        p(
            "Call " + phone_link()
            + " as soon as the supply valve is shut off. Local restoration technicians map hidden moisture "
            "with thermal imaging cameras and pinless hygrometers, extract bound water from carpet and wood "
            "assemblies, and set commercial low-grain refrigerant (LGR) dehumidifiers so structural framing "
            "reaches safe equilibrium moisture levels before mold can colonize."
        ),
        h2("Winter frozen and burst pipe emergencies in Southfield"),
        p(
            "Sub-zero January and February cold snaps hit Southfield's attached garages, exterior kitchen "
            "walls, and crawlspace transitions particularly hard. Copper lines routed above unheated garage "
            "ceilings or near foundation sill boxes freeze overnight and split as temperatures rebound. "
            "Once thawed, a half-inch supply line can release hundreds of gallons per hour into drywall, "
            "oak hardwood flooring, and finished tri-level rooms."
        ),
        ul([
            "Non-invasive thermal scanning locates wet insulation bays without tearing out dry walls.",
            "Hardwood floor drying mats pull moisture through tongue-and-groove planks to reduce cupping.",
            "Controlled air movement and dehumidification protect cabinets, trim, and framing joists.",
            "Daily moisture logs document drying progress for your homeowner's insurance adjuster.",
        ]),
        h2("How water damage restoration differs from basement flood pumping"),
        p(
            "If storm rain or a dead sump pump left standing water across a concrete basement floor, start "
            "with " + a("/southfield-flooded-basement", "flooded basement cleanup in Southfield")
            + ". If a floor drain or basement toilet overflowed, that is Category 3 biohazard work covered on "
            + a("/southfield-sewer-cleanup", "Southfield sewer backup cleanup")
            + ". Water damage restoration focuses on pressurized plumbing leaks, ceiling and wall saturation, "
            "and verified structural drying of building materials."
        ),
        h2("Insurance documentation for Southfield water losses"),
        p(
            "Standard homeowner policies typically evaluate sudden and accidental pipe bursts differently "
            "from long-term seepage or drain backups. Ask the on-site restoration team for itemized moisture "
            "readings, before-and-after photos, and a written drying scope before demolition begins. You can "
            "also compare county-wide drying standards on our "
            + a("/water-damage-restoration", "Oakland County water damage restoration hub") + "."
        ),
        callout(
            "Details to share when calling from Southfield",
            ul([
                "Whether the water came from a burst pipe, water heater, roof/ceiling, or appliance line.",
                "Which floor levels are wet (main-floor hardwood, tri-level mid-floor, or finished basement).",
                "Whether the main shutoff valve has been closed.",
                "Your neighborhood corridor (such as 12 Mile, Telegraph, Evergreen, or I-696) for routing.",
            ]),
        ),
        p(
            "Return to the " + a("/southfield", "Southfield city overview")
            + " or check nearby restoration pages for "
            + a("/oak-park-water-damage-restoration", "Oak Park") + ", "
            + a("/berkley-water-damage-restoration", "Berkley") + ", and "
            + a("/birmingham-water-damage-restoration", "Birmingham") + "."
        ),
    ])


def _southfield_flood():
    return "\n".join([
        h2("Standing basement water removal in Southfield"),
        p(
            "Heavy storms along the Rouge River watershed and Evans Ditch routinely push Southfield's clay "
            "soils past saturation. When downspouts dump near the foundation, window wells fill faster than "
            "they can drain, or a sump pump quits during a DTE outage, inches of storm runoff collect across "
            "basement slabs. In Southfield's 1950s–70s ranches and colonials, that standing water immediately "
            "wicks into carpet pad, wood paneling, and lower drywall."
        ),
        p(
            "Calling " + phone_link()
            + " connects you with a local extraction crew equipped with truck-mounted vacuum units and "
            "submersible trash pumps. Fast extraction removes bulk water before hydrostatic moisture climbs "
            "further up wall studs or damages furnace burners and water heater controls."
        ),
        h2("Common causes of basement flooding in 48033, 48034, 48075, and 48076"),
        ul([
            "Window-well overflow on low-grade lots near Telegraph Road, Lahser, and Evergreen.",
            "Primary sump pump burnout or stuck float switches during multi-hour thunderstorms.",
            "Hydrostatic seepage through block wall mortar joints and floor-to-wall cove seams.",
            "Clogged exterior foundation drains and disconnected downspouts pooling runoff at the slab.",
        ]),
        h2("Extraction, wet carpet removal, and drying verification"),
        p(
            "Pumping out visible water is step one. Saturated carpet padding traps gallons of gritty storm "
            "runoff that standard shop vacuums leave behind, creating a mildew odor within 24 to 48 hours. "
            "Crews lift unsalvageable pad, detach baseboards where water wicked into gypsum, and place "
            "air movers and dehumidifiers until concrete and framing test dry. If the basement also suffered "
            "upstairs or pressurized pipe saturation, see "
            + a("/southfield-water-damage-restoration", "Southfield water damage restoration") + "."
        ),
        p(
            "If the floodwater has a sewage odor or came up through a basement floor drain, stop treating "
            "it as storm runoff and open "
            + a("/southfield-sewer-cleanup", "Southfield sewer backup cleanup")
            + " immediately. For failed pits and backup batteries, review our county "
            + a("/sump-pump-repair", "sump pump repair hub") + " and "
            + a("/flooded-basement-cleanup", "Oakland County flooded basement cleanup guide") + "."
        ),
        callout(
            "Safety steps before basement pumping begins",
            ol([
                "Do not wade into standing water if outlets, extension cords, or the breaker panel are wet.",
                "Snap clear photos of the water depth against basement stairs or utility supports.",
                "Move dry cardboard boxes off lower shelves so wicking does not ruin stored keepsakes.",
                "Keep our " + _CHECKLIST + " handy for insurance documentation.",
            ]),
        ),
        p(
            "See the " + a("/southfield", "Southfield service overview")
            + " or neighboring basement flood pages for "
            + a("/oak-park-flooded-basement", "Oak Park") + ", "
            + a("/berkley-flooded-basement", "Berkley") + ", and "
            + a("/royal-oak-flooded-basement", "Royal Oak") + "."
        ),
    ])


def _southfield_sewer():
    return "\n".join([
        h2("Category 3 raw sewage cleanup in Southfield"),
        p(
            "When raw sewage backs up through a basement floor drain, lower-level shower, or laundry "
            "standpipe in Southfield, the standing water is classified as Category 3 blackwater. It carries "
            "enteric bacteria, viruses, and organic solids that household bleach and consumer wet-vacs cannot "
            "safely remediate. Call " + phone_link()
            + " to dispatch a trained biohazard cleanup crew for containment, pumping, and disinfection."
        ),
        h2("Why Southfield basements experience sewer backups"),
        p(
            "Across established Southfield subdivisions from 12 Mile to 8 Mile and Telegraph to Southfield "
            "Road, decades-old clay and cast-iron private laterals run beneath mature tree canopies. Tree "
            "roots enter tiny pipe joints and trap grease or wipes until wastewater reverses into the lowest "
            "basement drain. During extreme cloudbursts, heavy inflow can also surcharge municipal lines."
        ),
        ul([
            "Full vacuum extraction of blackwater and solid waste into sealed disposal tanks.",
            "Controlled tear-out and bagged disposal of sewage-soaked carpet, pad, paneling, and lower drywall.",
            "Power-washing and EPA-registered antimicrobial disinfection of concrete slabs, sill plates, and floor drains.",
            "HEPA air scrubbing and commercial dehumidification to eliminate lingering sewage odor and moisture.",
        ]),
        h2("Separate tracks: private cleanup, insurance, and the 45-day notice"),
        p(
            "Clearing a private lateral blockage requires a plumber with a sewer cable or hydro-jetter, while "
            "sanitizing and drying the basement requires a restoration crew. If you suspect a public sewer "
            "main surcharge caused the event, notify Southfield Public Works through the city website and "
            "follow Michigan's statutory 45-day written notice rule detailed in our "
            + _CLAIM_GUIDE + ". Cleanup inside the home does not pause that 45-day deadline."
        ),
        p(
            "For related county guidance on biohazard extraction and disinfection, visit "
            + a("/sewer-backup-cleanup", "Oakland County sewer backup cleanup")
            + ", " + a("/sewage-extraction", "sewage extraction")
            + ", and " + a("/basement-sanitization", "basement sanitization")
            + ". If your drains stayed clear and only rainwater entered, see "
            + a("/southfield-flooded-basement", "Southfield flooded basement cleanup") + "."
        ),
        callout(
            "Protect your household during a Southfield sewer backup",
            ul([
                "Stop flushing toilets, running sinks, or using washing machines until the line is cleared.",
                "Keep children, pets, and HVAC return airflow isolated from the affected basement.",
                "Do not let anyone dry sewage-soaked carpet pad in place; porous materials must be removed.",
                "Verify the crew's license, insurance, and written Category 3 scope before work starts.",
            ]),
        ),
        p(
            "Back to " + a("/southfield", "Southfield overview")
            + " or nearby sewage cleanup pages in "
            + a("/oak-park-sewer-cleanup", "Oak Park") + ", "
            + a("/berkley-sewer-cleanup", "Berkley") + ", and "
            + a("/ferndale-sewer-cleanup", "Ferndale") + "."
        ),
    ])


# ---------------------------------------------------------------------------
# OAK PARK (ZIP 48237)
# ---------------------------------------------------------------------------

def _oak_park_overview():
    return "\n".join([
        h2("Combined sewers and post-war brick homes in Oak Park"),
        p(
            "Oak Park is home to roughly 29,500 residents concentrated in ZIP code 48237 along 9 Mile Road, "
            "Coolidge Highway, Greenfield Road, 10 Mile Road, and the I-696 corridor. Most neighborhoods "
            "feature post-war brick ranches and bungalows built in the late 1940s and 1950s on tight residential "
            "lots. Those full basements typically house the furnace, water heater, laundry tub, and finished "
            "paneling in a compact footprint where water spreads wall-to-wall within minutes."
        ),
        p(
            "Oak Park participates in the " + _GWK
            + ", a regional combined-sewer network serving 14 southeastern Oakland County communities. "
            "Because sanitary sewage and stormwater travel in shared pipes, intense summer downpours can "
            "rapidly raise hydraulic pressure in the street main. For immediate interior extraction, drying, "
            "or sewage sanitization in 48237, call " + phone_link() + "."
        ),
        h2("Oak Park emergency services by water source"),
        ul([
            a("/oak-park-water-damage-restoration", "Water damage restoration in Oak Park")
            + " — frozen exterior-wall pipes, burst water heaters, kitchen or bath leaks, moisture detection, "
            "and structural drying of wood joists and finishes.",
            a("/oak-park-flooded-basement", "Flooded basement cleanup in Oak Park")
            + " — standing rainwater from narrow side-yard downspouts, window wells, foundation seepage, and "
            "overflowing sump crocks.",
            a("/oak-park-sewer-cleanup", "Sewer backup cleanup in Oak Park")
            + " — Category 3 combined-sewer floor drain backups, biohazard extraction, contaminated drywall "
            "removal, and antimicrobial disinfection.",
        ]),
        h2("Understanding the 45-day Michigan claim clock in Oak Park"),
        p(
            "Municipal public works crews inspect street mains and catch basins, while private homeowners "
            "handle interior cleanup and private sewer laterals. Under Michigan's Public Act 222 (MCL 691.1419), "
            "if you believe a municipal sewer system defect contributed to a sewage backup, written notice "
            "must reach the responsible government agency within 45 days of discovery. Read the step-by-step "
            "requirements in our " + _CLAIM_GUIDE + " and keep our " + _CHECKLIST + " near your breaker box."
        ),
        callout(
            "Quick triage for Oak Park homeowners",
            ul([
                "Clear water from a supply line or upstairs leak: shut off the main valve and request structural drying.",
                "Stormwater through a window well or wall seam with quiet drains: request basement extraction.",
                "Dark water or odor rising from the floor drain or laundry tub: treat as Category 3 sewage.",
                "Never step into standing water near a basement furnace or electrical panel.",
            ]),
        ),
        note(
            "Looking for a neighboring city? View "
            + a("/southfield", "Southfield") + ", "
            + a("/ferndale", "Ferndale") + ", "
            + a("/berkley", "Berkley") + ", or "
            + a("/royal-oak", "Royal Oak") + "."
        ),
    ])


def _oak_park_water():
    return "\n".join([
        h2("Pipe bursts and structural drying in Oak Park brick homes"),
        p(
            "Post-war brick ranches and bungalows across Oak Park (48237) often have copper or galvanized "
            "water lines tucked tightly against exterior brick-and-block rim joists. When January wind chills "
            "drop below zero along 9 Mile, Coolidge, or Greenfield, uninsulated hose bibbs and basement "
            "perimeter pipes split. Pressurized water sprays across wooden floor joists, soaks subfloor "
            "sheathing from below, and saturates finished basement paneling before anyone hears a drip."
        ),
        p(
            "Call " + phone_link()
            + " to dispatch an Oak Park water damage restoration team. Technicians use thermal imaging and "
            "calibrated moisture meters to trace water behind walls and under kitchen or hallway hardwood, "
            "then run commercial LGR dehumidifiers and directional air movers to dry framing thoroughly."
        ),
        h2("Winter freeze-thaw leaks and appliance failures"),
        p(
            "Not every Oak Park water loss comes from outside rain. Aging 40- and 50-gallon tank water "
            "heaters, braided washing machine hoses, and upstairs tub drains fail year-round. In tight "
            "1950s floor plans, a kitchen or bath leak quickly migrates under linoleum, hardwood, and "
            "basement ceiling drywall."
        ),
        ul([
            "Moisture mapping distinguishes damp framing that can be dried in place from swollen gypsum that must come out.",
            "Subfloor and joist-bay drying prevents oak hardwood cupping on the main living level.",
            "Cavity air injection dries behind built-in cabinets and baseboards with minimal tear-out.",
            "Detailed moisture logs and photos support homeowner insurance claims for sudden pipe discharge.",
        ]),
        h2("Keeping water damage restoration separate from storm and sewer calls"),
        p(
            "If rainwater pooled across your basement floor through a window well or foundation crack while "
            "plumbing stayed intact, open "
            + a("/oak-park-flooded-basement", "Oak Park flooded basement cleanup")
            + ". If wastewater backed up out of a basement floor drain, go straight to "
            + a("/oak-park-sewer-cleanup", "Oak Park sewer backup cleanup")
            + ". You can also review county-level drying standards on the "
            + a("/water-damage-restoration", "Oakland County water damage restoration page") + "."
        ),
        callout(
            "What to mention on an Oak Park water restoration call",
            ul([
                "Whether the break is a frozen exterior-wall pipe, water heater, or second-floor leak.",
                "If first-floor oak hardwood or kitchen cabinetry took on water.",
                "Whether the basement ceiling is open joists, drop tile, or finished drywall.",
                "Your street area (9 Mile, 10 Mile, Coolidge, or Greenfield) and driveway access.",
            ]),
        ),
        p(
            "Explore the " + a("/oak-park", "Oak Park city page")
            + " or nearby water restoration guides for "
            + a("/southfield-water-damage-restoration", "Southfield") + ", "
            + a("/ferndale-water-damage-restoration", "Ferndale") + ", and "
            + a("/berkley-water-damage-restoration", "Berkley") + "."
        ),
    ])


def _oak_park_flood():
    return "\n".join([
        h2("Basement flood extraction for Oak Park's compact lots"),
        p(
            "Oak Park's 1950s subdivisions were built with narrow side yards between brick homes. When a "
            "heavy Michigan thunderstorm dumps two inches of rain in an hour, roof runoff from neighboring "
            "downspouts has nowhere to go except along foundation walls and into low basement window wells. "
            "Once groundwater breaches the block wall or overwhelms a sump pit, standing water spreads "
            "rapidly across the basement slab."
        ),
        p(
            "Call " + phone_link()
            + " for immediate flooded basement cleanup in 48237. Local crews bring high-capacity extraction "
            "hoses that reach narrow driveways, pump standing water down to bare concrete, remove soaked "
            "carpet pad or cardboard storage, and set commercial drying equipment to halt secondary humidity."
        ),
        h2("Where storm water enters Oak Park basements"),
        ul([
            "Low-lying window wells without snug polycarbonate covers along 9 Mile and Oak Park Blvd.",
            "Cove-joint seepage where the poured concrete floor meets block foundation walls.",
            "Failed sump pumps or frozen discharge lines during spring thaw and summer power outages.",
            "Reverse grading on older lots where soil has settled toward the brickwork over decades.",
        ]),
        h2("Distinguishing clear storm water from combined-sewer backups"),
        p(
            "Because Oak Park sits inside the " + _GWK
            + ", homeowners must check the floor drain before assuming floodwater is clean rain. If the "
            "floor drain stayed quiet and water came strictly through a window well or wall seam, standard "
            "extraction and structural drying apply. If the drain burped or the water smells foul, switch "
            "to " + a("/oak-park-sewer-cleanup", "Oak Park sewer backup cleanup")
            + " for full Category 3 disinfection."
        ),
        p(
            "For burst supply lines or wet main-floor finishes, see "
            + a("/oak-park-water-damage-restoration", "Oak Park water damage restoration")
            + ". Additional county resources are available on "
            + a("/flooded-basement-cleanup", "Oakland County flooded basement cleanup")
            + " and " + a("/sump-pump-repair", "sump pump repair") + "."
        ),
        callout(
            "First steps when your Oak Park basement takes on storm water",
            ol([
                "Stay off the basement floor if water touches the furnace base, water heater, or electrical cords.",
                "Photograph the entry point (window well, wall crack, or overflowing sump crock) from the stairs.",
                "Check the " + _CHECKLIST + " to log storm time, depth, and damaged contents for your insurer.",
                "Ask the crew for a written extraction and drying scope before demolition begins.",
            ]),
        ),
        p(
            "See " + a("/oak-park", "Oak Park services")
            + " or neighboring flood pages in "
            + a("/ferndale-flooded-basement", "Ferndale") + ", "
            + a("/southfield-flooded-basement", "Southfield") + ", and "
            + a("/berkley-flooded-basement", "Berkley") + "."
        ),
    ])


def _oak_park_sewer():
    return "\n".join([
        h2("Combined-sewer backup cleanup in Oak Park (48237)"),
        p(
            "In Oak Park's combined sewer network, heavy downpours push stormwater and sanitary sewage "
            "through the same street pipes. Even when storm flow dilutes the wastewater, anything rising "
            "out of a basement floor drain, toilet, or laundry tub is Category 3 sewage containing hazardous "
            "pathogens. Call " + phone_link()
            + " for 24/7 emergency biohazard extraction, contaminated material tear-out, and thorough "
            "antimicrobial sanitization."
        ),
        h2("What a proper Oak Park Category 3 cleanup includes"),
        p(
            "A quick mop with bleach leaves bacteria trapped inside concrete pores, wood tack strips, and "
            "the bottom edge of basement paneling. Certified sewage remediation follows strict containment "
            "and removal steps so contaminants do not migrate up the basement stairs into living areas."
        ),
        ul([
            "Dedicated wastewater extraction pumps that never vent contaminated aerosols into the house.",
            "Removal and sealed disposal of sewage-soaked carpet, pad, baseboards, insulation, and lower drywall.",
            "Scrubbing and EPA-registered antimicrobial disinfection of concrete slabs, block walls, and floor drains.",
            "Commercial air scrubbers and dehumidifiers to dry remaining framing and clear sewage odors.",
        ]),
        h2("George W. Kuhn district context and Michigan's 45-day rule"),
        p(
            "Oak Park is one of 14 communities draining into the " + _GWK
            + ", where wet-weather flow is typically more than 93 percent stormwater. Still, a regional "
            "storm does not automatically tell you whether the blockage sits in the street main or in your "
            "private yard lateral. Report suspected main surcharges via the City of Oak Park public works "
            "website, and review the " + _CLAIM_GUIDE
            + " to preserve your rights under Michigan's 45-day written notice statute (MCL 691.1419)."
        ),
        p(
            "For deeper detail on related remediation phases, read "
            + a("/sewer-backup-cleanup", "Oakland County sewer backup cleanup")
            + ", " + a("/sewage-extraction", "sewage extraction")
            + ", and " + a("/basement-sanitization", "basement sanitization")
            + ". If your floor drains never backed up, see "
            + a("/oak-park-flooded-basement", "Oak Park flooded basement cleanup") + "."
        ),
        callout(
            "Do not make these mistakes after an Oak Park floor-drain backup",
            ul([
                "Do not run a household shop-vac; it atomizes sewage droplets onto joists and stairs.",
                "Do not keep sewage-soaked carpet pad or rugs after a surface spray.",
                "Do not run the furnace blower while raw sewage sits on the basement floor.",
                "Do not delay photographing the high-water mark before cleanup crews begin tear-out.",
            ]),
        ),
        p(
            "Return to " + a("/oak-park", "Oak Park overview")
            + " or view nearby sewer cleanup pages for "
            + a("/ferndale-sewer-cleanup", "Ferndale") + ", "
            + a("/southfield-sewer-cleanup", "Southfield") + ", and "
            + a("/royal-oak-sewer-cleanup", "Royal Oak") + "."
        ),
    ])


# ---------------------------------------------------------------------------
# MADISON HEIGHTS (ZIP 48071)
# ---------------------------------------------------------------------------

def _madison_heights_overview():
    return "\n".join([
        h2("Drainage and basement water realities in Madison Heights"),
        p(
            "Madison Heights sits at the geographic heart of southeastern Oakland County's regional drainage "
            "infrastructure. Covering ZIP code 48071 with roughly 28,500 residents between 10 Mile and 14 Mile "
            "Roads along John R, Dequindre, I-75, and I-696, the city is literally the site of the "
            + _GWK
            + " Retention Treatment Basin—the 150-million-gallon underground facility beneath I-75 at 12 Mile "
            "Road that treats regional wet-weather flow before discharging into the Red Run Drain."
        ),
        p(
            "Residential streets in Madison Heights are predominantly 1950s and 1960s brick ranches, modest "
            "bungalows, and slab-or-basement starter homes resting on flat, heavy clay ground. That flat "
            "topography leaves little natural runoff slope during intense rainstorms. When water or sewage "
            "enters your home, call " + phone_link()
            + " for immediate private extraction, drying, or biohazard cleanup."
        ),
        h2("Match your Madison Heights emergency to the right service"),
        ul([
            a("/madison-heights-water-damage-restoration", "Water damage restoration in Madison Heights")
            + " — burst winter pipes, leaking water heaters, appliance hose ruptures, ceiling leaks, "
            "thermal moisture detection, and structural drying.",
            a("/madison-heights-flooded-basement", "Flooded basement cleanup in Madison Heights")
            + " — standing storm runoff on flat clay lots, window-well flooding, cove-joint seepage, and "
            "failed sump pump extraction.",
            a("/madison-heights-sewer-cleanup", "Sewer backup cleanup in Madison Heights")
            + " — Category 3 raw sewage from floor drains or basement fixtures, biohazard removal, "
            "contaminated material disposal, and antimicrobial disinfection.",
        ]),
        h2("City reporting, lateral ownership, and the 45-day notice"),
        p(
            "While Madison Heights Department of Public Services maintains public sewer mains in the street, "
            "homeowners own and maintain the private lateral extending from the house foundation to the main. "
            "If you suspect a street-main surcharge during a storm, log the event through the City of Madison "
            "Heights official portal. Under MCL 691.1419, written notice for any municipal sewage claim must "
            "be submitted within 45 days of discovery—see our " + _CLAIM_GUIDE + " and " + _CHECKLIST + "."
        ),
        callout(
            "What to verify before cleanup starts in 48071",
            ul([
                "Confirm whether water came from a supply pipe, a window well/sump, or a floor drain.",
                "Verify the restoration crew's license, insurance, and written scope before tear-out.",
                "Photograph water depth against block walls, drywall, and mechanical units.",
                "Check your homeowner policy for a separate sewer-backup endorsement.",
            ]),
        ),
        note(
            "Need a neighboring Oakland County city? See "
            + a("/royal-oak", "Royal Oak") + ", "
            + a("/troy", "Troy") + ", "
            + a("/clawson", "Clawson") + ", or "
            + a("/ferndale", "Ferndale") + "."
        ),
    ])


def _madison_heights_water():
    return "\n".join([
        h2("Structural drying and burst pipe repair in Madison Heights"),
        p(
            "In Madison Heights' 1950s and 1960s brick ranches along John R, Dequindre, and the 11 to 14 Mile "
            "corridors, plumbing runs often pass through tight utility closets, unheated crawlspaces, and "
            "exterior kitchen walls. When a supply line splits or a water heater tank ruptures, clean "
            "pressurized water rapidly saturates drywall, baseboards, kitchen cabinetry, and laminate or "
            "hardwood flooring."
        ),
        p(
            "Call " + phone_link()
            + " right after shutting off your main water valve. Local restoration crews arrive with thermal "
            "imaging cameras, moisture meters, truck-mounted extractors, and commercial LGR dehumidifiers to "
            "dry concealed wall cavities and subfloors before mold develops."
        ),
        h2("Frozen and burst winter pipes in 48071"),
        p(
            "Michigan freeze-thaw cycles routinely catch Madison Heights homeowners off guard in January "
            "and February. Pipes routed near foundation sill plates, outdoor spigots, or slab-to-crawlspace "
            "transitions freeze during overnight sub-zero snaps and burst when daytime temperatures rise. "
            "Because water travels behind baseboard trim and under floating floors, surface toweling leaves "
            "trapped moisture that warps subfloor plywood."
        ),
        ul([
            "Infrared moisture scanning pinpoints wet drywall and insulation without guesswork demolition.",
            "Controlled cavity drying and baseboard removal release trapped water behind painted walls.",
            "Commercial dehumidification stabilizes indoor humidity to protect wood framing and cabinets.",
            "Itemized moisture readings and photo logs streamline direct insurance billing.",
        ]),
        h2("Choosing between water restoration, basement flooding, and sewage cleanup"),
        p(
            "Pressurized plumbing breaks, appliance leaks, and ceiling or hardwood saturation belong on this "
            "water damage restoration track. If storm rain flooded a basement floor through a window well "
            "or dead sump pit, visit "
            + a("/madison-heights-flooded-basement", "Madison Heights flooded basement cleanup")
            + ". If wastewater rose from a basement floor drain, open "
            + a("/madison-heights-sewer-cleanup", "Madison Heights sewer backup cleanup")
            + ". County-wide drying details are on our "
            + a("/water-damage-restoration", "Oakland County water damage restoration hub") + "."
        ),
        callout(
            "Helpful details when calling about Madison Heights water damage",
            ul([
                "Whether the home has a full basement, crawlspace, or slab-on-grade construction.",
                "Which rooms took on water (kitchen cabinets, hallway hardwood, or finished basement).",
                "Whether the main water shutoff is closed and electrical circuits in wet rooms are off.",
                "Your nearest cross-streets (11 Mile, 12 Mile, 13 Mile, John R, or Dequindre).",
            ]),
        ),
        p(
            "Visit the " + a("/madison-heights", "Madison Heights overview")
            + " or nearby water restoration pages in "
            + a("/troy-water-damage-restoration", "Troy") + ", "
            + a("/royal-oak-water-damage-restoration", "Royal Oak") + ", and "
            + a("/clawson-water-damage-restoration", "Clawson") + "."
        ),
    ])


def _madison_heights_flood():
    return "\n".join([
        h2("Flooded basement water removal in Madison Heights"),
        p(
            "Because Madison Heights sits on flat, heavy clay soil adjacent to the Red Run Drain corridor, "
            "intense summer storms and rapid spring thaws frequently leave yards ponding right up against "
            "house foundations. Once surface water spills over window-well rims, seeps through aging block "
            "mortar, or overwhelms a sump pit during a power outage, inches of standing water accumulate "
            "around furnaces, water heaters, and basement storage."
        ),
        p(
            "Call " + phone_link()
            + " for 24/7 flooded basement cleanup in 48071. Dispatched local crews use high-volume pumps "
            "and weighted extraction wands to pull standing water from concrete slabs and carpeted rec rooms, "
            "followed by commercial air movers and dehumidifiers so damp block walls dry completely."
        ),
        h2("Why flat clay lots in 48071 flood during heavy rain"),
        ul([
            "Minimal lot slope between John R and Dequindre causes downspout runoff to pool along footings.",
            "Older block foundations develop hairline seepage along the floor-to-wall cove joint.",
            "Sump pumps fail from stuck floats, burned motors, or DTE storm outages without battery backups.",
            "Uncovered or debris-filled window wells funnel roof runoff straight through basement windows.",
        ]),
        h2("Checking the floor drain before starting storm cleanup"),
        p(
            "Madison Heights hosts the " + _GWK
            + " Retention Treatment Basin under I-75 at 12 Mile Road, and parts of the city connect to "
            "combined drainage lines. Always inspect the basement floor drain from dry stairs: if the drain "
            "stayed clear and water entered from a window well, wall seam, or sump pit, flooded basement "
            "extraction is the right scope. If sewage backed up through the drain, switch immediately to "
            + a("/madison-heights-sewer-cleanup", "Madison Heights sewer backup cleanup") + "."
        ),
        p(
            "For burst winter pipes or main-floor leaks, see "
            + a("/madison-heights-water-damage-restoration", "Madison Heights water damage restoration")
            + ". You can also check our county hubs for "
            + a("/flooded-basement-cleanup", "flooded basement cleanup")
            + " and " + a("/sump-pump-repair", "sump pump repair") + "."
        ),
        callout(
            "Before pumping starts in a Madison Heights basement",
            ol([
                "Keep everyone out of standing water if the furnace, breaker panel, or outlets are wet.",
                "Photograph the water line on block walls, paneling, and stored belongings.",
                "Avoid plugging a household extension cord into a basement outlet to run a portable pump.",
                "Use the " + _CHECKLIST + " to organize photos and insurer questions.",
            ]),
        ),
        p(
            "See " + a("/madison-heights", "Madison Heights overview")
            + " or nearby flooded basement pages for "
            + a("/royal-oak-flooded-basement", "Royal Oak") + ", "
            + a("/troy-flooded-basement", "Troy") + ", and "
            + a("/clawson-flooded-basement", "Clawson") + "."
        ),
    ])


def _madison_heights_sewer():
    return "\n".join([
        h2("Emergency raw sewage backup cleanup in Madison Heights"),
        p(
            "A floor-drain or basement toilet backup in Madison Heights introduces Category 3 raw sewage "
            "directly into utility and living spaces. Even when stormwater dilutes combined-sewer flow near "
            "the " + _GWK + " and Red Run Drain, that water carries hazardous bacteria and waste solids that "
            "require professional biohazard extraction and antimicrobial treatment. Call " + phone_link()
            + " for immediate containment and cleanup in 48071."
        ),
        h2("Full Category 3 extraction, removal, and sanitization"),
        p(
            "In 1950s and 1960s Madison Heights basements, the floor drain typically sits just feet from the "
            "furnace, water heater, and finished rec-room partition walls. Proper sewage remediation stops "
            "contamination from wicking into framing and HVAC ductwork."
        ),
        ul([
            "High-powered sewage extraction that removes blackwater and sludge into sealed holding tanks.",
            "Safe removal and disposal of contaminated carpet, pad, wood paneling, and lower drywall.",
            "Thorough washing and EPA-registered antimicrobial disinfection of concrete floors, block walls, and drains.",
            "HEPA air filtration and LGR dehumidification to eliminate lingering pathogens and odor.",
        ]),
        h2("Private lateral blockages vs. municipal main surcharges"),
        p(
            "Tree roots, shifted clay joints, or grease buildup in your private yard lateral can trigger a "
            "backup even on a dry afternoon. During severe cloudbursts, heavy regional inflow can also load "
            "public lines. Report suspected street-main issues through the City of Madison Heights online "
            "service portal, and remember that Michigan's MCL 691.1419 requires written notice within 45 days "
            "of discovery for any municipal sewage claim—detailed in our " + _CLAIM_GUIDE + "."
        ),
        p(
            "Learn more about county biohazard protocols on "
            + a("/sewer-backup-cleanup", "Oakland County sewer backup cleanup")
            + ", " + a("/sewage-extraction", "sewage extraction")
            + ", and " + a("/basement-sanitization", "basement sanitization")
            + ". If your floor drains did not overflow, see "
            + a("/madison-heights-flooded-basement", "Madison Heights flooded basement cleanup") + "."
        ),
        callout(
            "Immediate precautions during a Madison Heights sewer backup",
            ul([
                "Stop all household water use (toilets, showers, dishwashers, laundry) right away.",
                "Turn off central forced-air heat or AC if sewage is near the basement furnace or return ducts.",
                "Never use a household wet-dry vac on raw sewage; it sprays bacteria into the air.",
                "Photograph the water line and damaged items before any soaked materials are hauled out.",
            ]),
        ),
        p(
            "Back to " + a("/madison-heights", "Madison Heights services")
            + " or nearby sewer cleanup pages in "
            + a("/royal-oak-sewer-cleanup", "Royal Oak") + ", "
            + a("/clawson-sewer-cleanup", "Clawson") + ", and "
            + a("/troy-sewer-cleanup", "Troy") + "."
        ),
    ])


# ---------------------------------------------------------------------------
# FERNDALE (ZIP 48220)
# ---------------------------------------------------------------------------

def _ferndale_overview():
    return "\n".join([
        h2("Historic bungalows and combined sewers in Ferndale"),
        p(
            "Ferndale packs roughly 19,200 residents into ZIP code 48220 along Woodward Avenue, 9 Mile Road, "
            "Hilton Road, Livernois, and Pinecrest. Many blocks consist of 1920s through 1940s Craftsman "
            "bungalows, Tudors, and Cape Cods with original oak hardwood floors directly above low-clearance "
            "basements, plaster-and-lath walls, narrow driveways, and century-old clay sewer laterals."
        ),
        p(
            "Ferndale is part of the " + _GWK
            + ", meaning stormwater and sanitary wastewater share older combined pipes beneath residential "
            "streets. When intense rain hits 48220 or winter freezes split aging copper supply lines, quick "
            "restoration tailored to older timber-and-plaster homes protects irreplaceable woodwork. Call "
            + phone_link() + " for 24/7 private extraction, structural drying, or sewage cleanup."
        ),
        h2("Ferndale emergency restoration services"),
        ul([
            a("/ferndale-water-damage-restoration", "Water damage restoration in Ferndale")
            + " — burst frozen winter pipes, plaster and lath drying, cupping oak hardwood recovery, "
            "thermal moisture detection, and structural dehumidification.",
            a("/ferndale-flooded-basement", "Flooded basement cleanup in Ferndale")
            + " — standing storm water removal, low basement window-well leaks, block/stone wall seepage, "
            "and tight-access pumping for narrow Ferndale driveways.",
            a("/ferndale-sewer-cleanup", "Sewer backup cleanup in Ferndale")
            + " — Category 3 combined-sewer floor drain backups, root-intruded lateral overflows, biohazard "
            "extraction, and hospital-grade basement disinfection.",
        ]),
        h2("Municipal reporting and Michigan's 45-day sewer notice"),
        p(
            "Ferndale's Department of Public Works maintains the public sewer main in the street, while the "
            "property owner is responsible for the private lateral from the house to the main connection. "
            "Report suspected street-main issues through the City of Ferndale website. If you believe a "
            "municipal sewer event caused basement sewage damage, Michigan law (MCL 691.1419) sets a strict "
            "45-day deadline for written notice from discovery—review our " + _CLAIM_GUIDE
            + " and print the " + _CHECKLIST + " before storm season."
        ),
        callout(
            "What makes Ferndale water and sewage jobs unique",
            ul([
                "Narrow driveways and tight side yards require portable or long-reach extraction hoses.",
                "Short basement stairs sit right off kitchens or hallways, spreading humidity and odor upstairs fast.",
                "Original plaster walls and oak subfloors need measured drying rather than reckless demolition.",
                "Century-old clay laterals under mature street trees frequently need a plumber camera check after cleanup.",
            ]),
        ),
        note(
            "Looking for a neighboring city? Open "
            + a("/oak-park", "Oak Park") + ", "
            + a("/royal-oak", "Royal Oak") + ", "
            + a("/berkley", "Berkley") + ", or "
            + a("/madison-heights", "Madison Heights") + "."
        ),
    ])


def _ferndale_water():
    return "\n".join([
        h2("Protecting plaster walls and oak floors in Ferndale"),
        p(
            "Water damage restoration in Ferndale (48220) calls for a careful touch. In 1920s to 1940s "
            "bungalows and Tudors near Woodward, 9 Mile, and Hilton, water from a burst pipe, overflowing "
            "second-floor bath, or leaking radiator line doesn't just hit replaceable drywall—it saturates "
            "original plaster over wood lath, antique baseboards, and tongue-and-groove oak hardwood resting "
            "directly over basement floor joists."
        ),
        p(
            "Call " + phone_link()
            + " as soon as the water supply is shut off. Local restoration technicians use thermal imaging "
            "and non-invasive moisture meters to map wet plaster keys, joist bays, and subfloor planks, "
            "deploying low-grain refrigerant (LGR) dehumidifiers and targeted air movement to save historic "
            "finishes wherever possible."
        ),
        h2("Winter frozen and burst pipe emergencies in 1920s–40s homes"),
        p(
            "Older Ferndale homes frequently have plumbing routed through uninsulated exterior kitchen walls, "
            "back mudrooms, and second-story dormer bathrooms. During January and February arctic blasts, "
            "those lines freeze and rupture as soon as temperatures climb. Water cascades through plaster "
            "ceilings and pools across first-floor oak boards before dripping into the basement below."
        ),
        ul([
            "Hardwood floor drying mats draw trapped moisture upward through oak planks to minimize cupping.",
            "Joist-bay dehumidification dries the underside of first-floor subfloors from the basement.",
            "Controlled plaster drying avoids unnecessary gutting of intact lath-and-plaster walls.",
            "Moisture readings and photo documentation support sudden-discharge homeowner insurance claims.",
        ]),
        h2("Water restoration vs. basement storm flooding and sewage"),
        p(
            "This water damage restoration service covers clean or gray-water plumbing bursts, ceiling leaks, "
            "and structural drying of living spaces. If heavy rain flooded your basement floor through a "
            "window well or mortar seam, see "
            + a("/ferndale-flooded-basement", "Ferndale flooded basement cleanup")
            + ". If sewage backed up out of a floor drain, go straight to "
            + a("/ferndale-sewer-cleanup", "Ferndale sewer backup cleanup")
            + ". County-wide restoration details are on "
            + a("/water-damage-restoration", "Oakland County water damage restoration") + "."
        ),
        callout(
            "Tell the Ferndale crew these details when you call",
            ul([
                "Whether the home has plaster-and-lath walls or modern drywall.",
                "If original oak hardwood floors or basement ceiling joists are wet.",
                "Whether the leak came from a frozen exterior pipe, upstairs bath, or water heater.",
                "Driveway width and street parking conditions near Woodward, 9 Mile, or Hilton.",
            ]),
        ),
        p(
            "Return to the " + a("/ferndale", "Ferndale city overview")
            + " or check nearby restoration pages for "
            + a("/oak-park-water-damage-restoration", "Oak Park") + ", "
            + a("/royal-oak-water-damage-restoration", "Royal Oak") + ", and "
            + a("/berkley-water-damage-restoration", "Berkley") + "."
        ),
    ])


def _ferndale_flood():
    return "\n".join([
        h2("Standing basement water removal for Ferndale bungalows"),
        p(
            "Ferndale's dense residential blocks along Woodward, 9 Mile, Livernois, and Hilton feature "
            "1920s–40s basements with low-grade windows, aging block or stone mortar joints, and tight side "
            "yards where roof runoff collects quickly. When a heavy downpour overwhelms gutters or a sump "
            "pump quits during a DTE outage, standing rainwater spreads across the basement floor and drives "
            "heavy humidity straight up into first-floor oak floorboards."
        ),
        p(
            "Call " + phone_link()
            + " for 24/7 flooded basement cleanup in 48220. Local extraction teams bring long-reach hoses "
            "suited for narrow Ferndale driveways, pump standing water down to bare concrete, haul out "
            "saturated storage or carpet pad, and run commercial dehumidifiers to protect exposed wooden "
            "floor joists overhead."
        ),
        h2("Frequent storm-water entry points in 48220"),
        ul([
            "Ground-level basement windows and shallow window wells taking on roof downspout splashback.",
            "Hydrostatic seepage through century-old concrete block mortar joints and floor cracks.",
            "Exterior stairwell drains clogged with leaves during autumn and spring cloudbursts.",
            "Sump pit overflows triggered by stuck float switches or storm power failures.",
        ]),
        h2("Storm water vs. Ferndale combined-sewer backups"),
        p(
            "Because Ferndale is served by the " + _GWK
            + " combined sewer system, always confirm whether your floor drain overflowed before assuming "
            "basement water is clean rain. Quiet drains with window-well or wall seepage call for flooded "
            "basement extraction and drying. Any drain backup or sewage odor requires Category 3 remediation "
            "on " + a("/ferndale-sewer-cleanup", "Ferndale sewer backup cleanup") + "."
        ),
        p(
            "For burst winter pipes or wet plaster and hardwood upstairs, open "
            + a("/ferndale-water-damage-restoration", "Ferndale water damage restoration")
            + ". You can also review county hubs for "
            + a("/flooded-basement-cleanup", "flooded basement cleanup")
            + " and " + a("/sump-pump-repair", "sump pump repair") + "."
        ),
        callout(
            "First steps when rainwater floods a Ferndale basement",
            ol([
                "Stay on the stairs if standing water reaches the furnace, water heater, or electrical outlets.",
                "Photograph the high-water mark and the window well or wall seam where water entered.",
                "Open upstairs ventilation only if outdoor air is drier; otherwise wait for commercial dehumidifiers.",
                "Follow our " + _CHECKLIST + " to document contents and drying scope for your insurer.",
            ]),
        ),
        p(
            "See " + a("/ferndale", "Ferndale overview")
            + " or nearby flooded basement pages for "
            + a("/oak-park-flooded-basement", "Oak Park") + ", "
            + a("/royal-oak-flooded-basement", "Royal Oak") + ", and "
            + a("/berkley-flooded-basement", "Berkley") + "."
        ),
    ])


def _ferndale_sewer():
    return "\n".join([
        h2("Combined-sewer backup cleanup in Ferndale (48220)"),
        p(
            "In Ferndale's 1920s–40s neighborhoods, vintage floor drains and basement utility tubs sit at "
            "the lowest point of combined sewer lines. When heavy regional rain surcharges the street main "
            "or mature tree roots choke an 80-year-old clay lateral, Category 3 raw sewage pushes into the "
            "basement. Call " + phone_link()
            + " for immediate biohazard extraction, contaminated material removal, and hospital-grade "
            "antimicrobial disinfection."
        ),
        h2("Containing sewage in tight Ferndale basements"),
        p(
            "Because many Ferndale bungalows have a short, open basement stair directly off the kitchen or "
            "side entry, sewage odors and aerosolized bacteria travel upstairs rapidly if handled carelessly. "
            "Certified restoration crews isolate the work zone, extract blackwater with dedicated wastewater "
            "pumps, and treat every affected structural surface."
        ),
        ul([
            "Sealed vacuum extraction of standing sewage and debris without spraying joists or stairs.",
            "Bagged removal of sewage-soaked rugs, carpet pad, cardboard boxes, and porous wall finishes.",
            "Deep cleaning and EPA-registered antimicrobial sanitization of concrete slabs, block walls, and floor drains.",
            "HEPA air scrubbing and commercial drying to protect the wood joists beneath first-floor hardwood.",
        ]),
        h2("George W. Kuhn district context and the 45-day claim deadline"),
        p(
            "Ferndale drains through the " + _GWK
            + ", where wet-weather flow in shared pipes is typically more than 93 percent stormwater—diluted, "
            "yet still Category 3 sewage. Notify Ferndale Public Works through the city website if you "
            "suspect a public main surcharge, and consult our " + _CLAIM_GUIDE
            + " regarding Michigan's strict 45-day written notice deadline under MCL 691.1419."
        ),
        p(
            "For county-wide biohazard details, see "
            + a("/sewer-backup-cleanup", "Oakland County sewer backup cleanup")
            + ", " + a("/sewage-extraction", "sewage extraction")
            + ", and " + a("/basement-sanitization", "basement sanitization")
            + ". If drains stayed quiet and only rain came through a window well, visit "
            + a("/ferndale-flooded-basement", "Ferndale flooded basement cleanup") + "."
        ),
        callout(
            "Safety checklist during a Ferndale sewer backup",
            ul([
                "Pause all sinks, toilets, showers, and laundry until the blockage or surcharge clears.",
                "Keep family members and pets off the basement stairs and away from contaminated footwear.",
                "Do not run a household shop-vac or leave sewage-soaked carpet pad to dry in place.",
                "Ask the crew for proof of license, insurance, and an itemized Category 3 scope before work starts.",
            ]),
        ),
        p(
            "Back to " + a("/ferndale", "Ferndale overview")
            + " or nearby sewage cleanup pages for "
            + a("/oak-park-sewer-cleanup", "Oak Park") + ", "
            + a("/royal-oak-sewer-cleanup", "Royal Oak") + ", and "
            + a("/berkley-sewer-cleanup", "Berkley") + "."
        ),
    ])


# ---------------------------------------------------------------------------
# EXPORTS: CITY_OVERVIEWS (4 pages) & SERVICE_PAGES (12 pages)
# ---------------------------------------------------------------------------

CITY_OVERVIEWS = {
    "southfield": {
        "city_title": "24/7 Southfield MI Water Damage & Sewer Cleanup | Local Help",
        "city_h1": "Southfield Water Damage, Flooded Basement & Sewer Backup Help",
        "city_desc": (
            "Call (248) 825-8312 for 24/7 water damage restoration, flooded basement pumping & sewer "
            "backup cleanup in Southfield, MI. Fast local dispatch."
        ),
        "city_hero": (
            "Serving Southfield homeowners across 48033, 48034, 48075, and 48076 from Telegraph and "
            "Evergreen to 12 Mile and I-696. Connect directly with a local restoration crew for burst "
            "pipes, Rouge River storm flooding, or basement sewage backups."
        ),
        "city_article": _southfield_overview,
        "city_faqs": [
            (
                "Which Southfield ZIP codes are covered for emergency water and sewer cleanup?",
                "Local restoration crews respond across all Southfield ZIP codes—48033, 48034, 48075, and 48076—including neighborhoods along Telegraph, Evergreen, 12 Mile, Lahser, and I-696. Call (248) 825-8312.",
            ),
            (
                "Why do Southfield basements near the Rouge River flood during heavy rain?",
                "Clay-rich soils across the Rouge River watershed and Evans Ditch corridor drain slowly during intense storms, creating hydrostatic pressure against 1950s–70s block foundations, footing drains, and low window wells.",
            ),
            (
                "Who owns the sewer lateral from a Southfield house to the street?",
                "In Southfield, the homeowner is responsible for the private lateral from the house to the public sewer main, while the city maintains the main in the street or easement. Report suspected main surcharges through the City of Southfield website, and call (248) 825-8312 for private interior cleanup.",
            ),
            (
                "How do I choose between water damage restoration and flooded basement cleanup in Southfield?",
                "Choose water damage restoration for burst winter pipes, appliance leaks, wet hardwood, and wall drying. Choose flooded basement cleanup for standing storm runoff, window-well leaks, or sump overflows. Choose sewer backup cleanup whenever wastewater rises from a drain.",
            ),
            (
                "Does Michigan's 45-day sewer claim rule apply in Southfield?",
                "Yes. Under MCL 691.1419, homeowners who believe a municipal sewage disposal event caused basement damage must send written notice to the responsible agency within 45 days of discovery. Interior cleanup does not pause that deadline."
                + cite("Michigan Legislature, MCL 691.1419", MCL1419),
            ),
        ],
    },
    "oak-park": {
        "city_title": "24/7 Oak Park MI Water Damage & Sewer Cleanup | Local Help",
        "city_h1": "Oak Park Water Damage, Flooded Basement & Sewer Backup Help",
        "city_desc": (
            "Call (248) 825-8312 for 24/7 water damage restoration, flooded basement pumping & sewer "
            "backup cleanup in Oak Park, MI. Rapid 48237 dispatch."
        ),
        "city_hero": (
            "Local water extraction, structural drying, and combined-sewer backup cleanup for Oak Park's "
            "post-war brick homes in 48237 along 9 Mile, Coolidge, Greenfield, and I-696. Reach a crew "
            "around the clock."
        ),
        "city_article": _oak_park_overview,
        "city_faqs": [
            (
                "Is Oak Park part of the George W. Kuhn Drainage District?",
                "Yes. Oak Park is one of 14 southeastern Oakland County communities served by the George W. Kuhn Drainage District combined sewer system, where wet-weather flow is typically more than 93 percent stormwater."
                + cite("Oakland County Water Resources Commissioner, George W. Kuhn Retention Treatment Basin", WRC_GWK),
            ),
            (
                "Why do Oak Park basements back up during heavy summer thunderstorms?",
                "Because stormwater and sanitary sewage share combined pipes in much of 48237, rapid cloudbursts can surcharge mains and push diluted sewage up basement floor drains—especially if tree roots also restrict the private yard lateral.",
            ),
            (
                "How do I report a street sewer main issue vs. book interior cleanup in Oak Park?",
                "Notify Oak Park Public Works through the city's official website to log a suspected street-main surcharge, and call (248) 825-8312 for immediate private basement extraction, structural drying, or sewage sanitization.",
            ),
            (
                "What cleanup service fits a burst winter pipe in an Oak Park brick ranch?",
                "Request water damage restoration. Technicians map moisture behind plaster or drywall, protect oak hardwood and joists, and run commercial dehumidifiers rather than simply pumping a floor.",
            ),
            (
                "How long do Oak Park residents have to file a municipal sewer backup notice?",
                "Michigan law (MCL 691.1419) requires written notice within 45 days of discovering sewage backup damage if you intend to pursue a claim against a governmental agency. Photograph the water line before cleanup begins."
                + cite("Michigan Legislature, MCL 691.1419", MCL1419),
            ),
        ],
    },
    "madison-heights": {
        "city_title": "24/7 Madison Heights MI Water Damage & Sewer Cleanup Help",
        "city_h1": "Madison Heights Water Damage, Flooded Basement & Sewer Help",
        "city_desc": (
            "Call (248) 825-8312 for 24/7 water damage restoration, flooded basement pumping & sewer "
            "backup cleanup in Madison Heights, MI. Fast local help."
        ),
        "city_hero": (
            "Emergency water extraction, structural drying, and Category 3 sewage cleanup across Madison "
            "Heights (48071) from John R and Dequindre to 11–14 Mile, I-75, and the Red Run Drain corridor."
        ),
        "city_article": _madison_heights_overview,
        "city_faqs": [
            (
                "Where is the George W. Kuhn Retention Treatment Basin located?",
                "The 150-million-gallon George W. Kuhn Retention Treatment Basin sits directly under the I-75 overpass at 12 Mile Road in Madison Heights, treating combined wet-weather flow before discharging to the Red Run Drain."
                + cite("Oakland County Water Resources Commissioner, George W. Kuhn Retention Treatment Basin", WRC_GWK),
            ),
            (
                "Why do flat clay lots in Madison Heights get standing basement water?",
                "Heavy clay soil and minimal lot grade between John R and Dequindre cause storm runoff to pool along foundations, forcing water into window wells, cove joints, and overworked sump pits.",
            ),
            (
                "Who handles private basement cleanup vs. street mains in Madison Heights?",
                "Madison Heights Department of Public Services inspects public sewer mains in the street. For immediate private basement extraction, drying, or sewage cleanup inside your 48071 home, call (248) 825-8312.",
            ),
            (
                "Can a restoration crew handle burst pipes in Madison Heights crawlspaces and ranches?",
                "Yes. Water damage restoration crews inspect crawlspaces, utility rooms, and subfloors with moisture meters, extract standing water, and run commercial dehumidifiers to stop mold growth.",
            ),
            (
                "Does Madison Heights follow Michigan's 45-day written notice rule for sewer claims?",
                "Yes. Under MCL 691.1419, written notice must be delivered within 45 days of discovering damage if you believe a public sewer system defect caused a sewage backup."
                + cite("Michigan Legislature, MCL 691.1419", MCL1419),
            ),
        ],
    },
    "ferndale": {
        "city_title": "24/7 Ferndale MI Water Damage & Sewer Backup Cleanup Help",
        "city_h1": "Ferndale Water Damage, Flooded Basement & Sewer Backup Help",
        "city_desc": (
            "Call (248) 825-8312 for 24/7 water damage restoration, flooded basement pumping & sewer "
            "backup cleanup in Ferndale, MI. Rapid 48220 dispatch."
        ),
        "city_hero": (
            "Specialized emergency extraction, structural drying, and combined-sewer cleanup for Ferndale's "
            "1920s–40s bungalows and Tudors in 48220 along Woodward, 9 Mile, Hilton, and Livernois."
        ),
        "city_article": _ferndale_overview,
        "city_faqs": [
            (
                "Why are Ferndale's 1920s–40s bungalows prone to basement backups?",
                "Ferndale's older neighborhoods connect to the George W. Kuhn combined sewer system, and many houses still have original clay laterals beneath mature street trees. Heavy storms or root intrusion can push sewage up vintage basement floor drains."
                + cite("Oakland County Water Resources Commissioner, George W. Kuhn Retention Treatment Basin", WRC_GWK),
            ),
            (
                "Can restoration crews dry Ferndale plaster walls and oak floors without full demolition?",
                "Often yes, when clean pipe water is caught quickly. Technicians use thermal imaging, floor drying mats, and low-grain refrigerant dehumidifiers to dry plaster keys and oak subfloors before warping sets in.",
            ),
            (
                "How do crews pump basements on narrow Ferndale driveways?",
                "Local restoration trucks carry extended extraction hose runs and compact portable extractors designed for tight 48220 driveways and short bungalow basement stairs.",
            ),
            (
                "Who do I contact for a street main vs. interior cleanup in Ferndale?",
                "Report suspected public sewer main issues through the City of Ferndale Public Works website, and call (248) 825-8312 for immediate private extraction, drying, or sewage sanitization inside the house.",
            ),
            (
                "What is the deadline to notify Ferndale of a suspected public sewage event?",
                "Michigan law (MCL 691.1419) requires written notice within 45 days of discovery to preserve any potential municipal claim. Keep photos of the water line before damaged materials are removed."
                + cite("Michigan Legislature, MCL 691.1419", MCL1419),
            ),
        ],
    },
}


SERVICE_PAGES = {
    # ---------------- SOUTHFIELD ----------------
    ("southfield", "water-damage-restoration"): {
        "title": "24/7 Water Damage Restoration Southfield MI | Burst Pipes",
        "h1": "24/7 Water Damage Restoration & Structural Drying in Southfield, MI",
        "desc": (
            "Call (248) 825-8312 for 24/7 water damage restoration in Southfield, MI. Burst pipe "
            "cleanup, thermal moisture detection, drying & insurance billing."
        ),
        "hero": (
            "Burst winter pipes, leaking water heaters, and ceiling or hardwood saturation in Southfield "
            "(48033, 48034, 48075, 48076) require more than surface mopping. Connect with local technicians "
            "for thermal moisture mapping, structural drying, and itemized insurance documentation."
        ),
        "alt": "Structural drying equipment and moisture inspection inside a Southfield residential lower level",
        "article": _southfield_water,
        "faqs": [
            (
                "What does water damage restoration cover in Southfield?",
                "It covers shutting down active moisture spread, extracting water from carpet, hardwood, and wall cavities, thermal moisture detection, and commercial structural drying until framing tests dry.",
            ),
            (
                "Do Southfield crews handle frozen and burst winter pipes?",
                "Yes. Technicians extract water from burst copper or PEX lines in attached garages, crawlspaces, and exterior walls, then dry wet drywall and subfloors. A licensed plumber repairs the split pipe itself. Call (248) 825-8312.",
            ),
            (
                "How long does structural drying take in a finished Southfield tri-level?",
                "Most clean-water losses dry in 3 to 5 days using LGR dehumidifiers and air movers, depending on whether wood paneling, carpet pad, or oak hardwood absorbed water. Daily meter readings confirm completion.",
            ),
            (
                "Will homeowner's insurance cover a burst pipe in Southfield?",
                "Sudden and accidental pipe bursts are commonly covered under standard homeowner policies, unlike gradual leaks or unendorsed sewer backups. Ask the crew for moisture logs and photos to support your claim.",
            ),
            (
                "When should I call for sewer cleanup instead of water damage restoration?",
                "If water came up through a basement floor drain, toilet, or laundry standpipe, it is Category 3 sewage. Open Southfield sewer backup cleanup because porous materials must be removed and disinfected.",
            ),
        ],
    },
    ("southfield", "flooded-basement"): {
        "title": "24/7 Flooded Basement Cleanup Southfield MI | Water Removal",
        "h1": "24/7 Flooded Basement Cleanup & Water Removal in Southfield, MI",
        "desc": (
            "Call (248) 825-8312 for 24/7 flooded basement cleanup in Southfield, MI. Fast storm "
            "water extraction, sump overflow pumping & structural drying."
        ),
        "hero": (
            "Standing rainwater from Rouge River storms, overflowing window wells, or a failed sump pump "
            "in Southfield demands fast pumping before water ruins finished lower levels. Call now for "
            "truck-mounted basement extraction and verified drying."
        ),
        "alt": "Standing storm water being extracted from a flooded basement in Southfield, Michigan",
        "article": _southfield_flood,
        "faqs": [
            (
                "How fast should standing storm water be pumped from a Southfield basement?",
                "Immediately. Within 24 to 48 hours, standing water wicks into drywall, paneling, and carpet pad and triggers mold growth across 1950s–70s finished lower levels. Call (248) 825-8312.",
            ),
            (
                "Can wet carpet and pad be saved after a Southfield basement flood?",
                "Carpet pad almost always traps silt and storm runoff and is removed so the slab can dry. Clean-water carpet can sometimes be salvaged if extracted rapidly, whereas sewage-touched carpet must be discarded.",
            ),
            (
                "Is it safe to enter a flooded Southfield basement before crews arrive?",
                "No, if water is near the electrical panel, furnace, water heater, or floor outlets. Stay on dry stairs, photograph the high-water mark, and wait for technicians to verify electrical safety.",
            ),
            (
                "What if my sump pump failed during a Southfield DTE storm outage?",
                "Extraction crews pump out the standing basement water and dry the room, while sump pump repair or battery-backup installation prevents the pit from overflowing again on the next storm.",
            ),
            (
                "Did Oakland County experience federally declared flood disasters?",
                "Yes. FEMA-4195-DR was declared September 25, 2014 for Oakland, Macomb, and Wayne counties after extreme August storms dropped 4 to 6.5 inches across parts of the metro area."
                + cite("Federal Register, FEMA-4195-DR", FEMA_2014),
            ),
        ],
    },
    ("southfield", "sewer-cleanup"): {
        "title": "24/7 Sewer Backup Cleanup Southfield MI | Sewage Removal",
        "h1": "24/7 Sewer Backup Cleanup & Sewage Removal in Southfield, MI",
        "desc": (
            "Call (248) 825-8312 for 24/7 sewer backup cleanup in Southfield, MI. Emergency raw "
            "sewage extraction, biohazard removal & antimicrobial drying."
        ),
        "hero": (
            "Raw sewage backing up through a Southfield basement floor drain or lower-level shower is a "
            "Category 3 biohazard. Reach trained local cleanup crews for safe wastewater pumping, "
            "contaminated tear-out, and EPA-registered disinfection."
        ),
        "alt": "Biohazard containment and sewage cleanup equipment in a Southfield basement",
        "article": _southfield_sewer,
        "faqs": [
            (
                "Why is a Southfield floor-drain backup treated as Category 3 biohazard?",
                "Floor-drain wastewater carries sewage bacteria, viruses, and solids. Unlike clean pipe water, porous materials such as carpet pad, insulation, and lower drywall that absorb sewage must be removed and disposed of safely.",
            ),
            (
                "Can I clean up a small Southfield sewage backup with bleach and a shop-vac?",
                "No. A household wet-vac aerosolizes pathogens across stairs and joists, and surface bleach does not sanitize porous concrete pores or soaked tack strips. Call (248) 825-8312 for proper extraction.",
            ),
            (
                "Does sewage cleanup also clear the tree roots in my Southfield lateral?",
                "No. Restoration crews pump out sewage, remove ruined porous materials, disinfect, and dry the basement. A licensed plumber with a sewer cable or camera clears and inspects the pipe blockage.",
            ),
            (
                "How do I protect a potential municipal sewer claim in Southfield?",
                "Photograph the water line and drain before cleanup, report suspected street-main issues to Southfield Public Works, and send written notice within 45 days of discovery under Michigan law (MCL 691.1419)."
                + cite("Michigan Legislature, MCL 691.1419", MCL1419),
            ),
            (
                "Will homeowner's insurance pay for Southfield sewer backup cleanup?",
                "Only if your policy carries a water or sewer backup endorsement. Ask your insurer for your exact endorsement limit and request an itemized Category 3 scope from the cleanup crew.",
            ),
        ],
    },

    # ---------------- OAK PARK ----------------
    ("oak-park", "water-damage-restoration"): {
        "title": "24/7 Water Damage Restoration Oak Park MI | Burst Pipes",
        "h1": "24/7 Water Damage Restoration & Structural Drying in Oak Park, MI",
        "desc": (
            "Call (248) 825-8312 for 24/7 water damage restoration in Oak Park, MI. Frozen pipe "
            "cleanup, moisture mapping, structural drying & insurance help."
        ),
        "hero": (
            "Frozen exterior-wall pipes, burst water heaters, and upstairs plumbing leaks in Oak Park "
            "(48237) soak subfloors and wood joists fast. Connect with local crews for thermal moisture "
            "detection, extraction, and controlled structural drying."
        ),
        "alt": "Moisture inspection and structural drying fans in an Oak Park brick home",
        "article": _oak_park_water,
        "faqs": [
            (
                "Why do pipes burst in Oak Park's post-war brick ranches?",
                "Many 1940s–50s Oak Park homes have copper or galvanized lines running close to uninsulated brick rim joists and exterior spigots. Sub-zero winter snaps freeze those sections and split pipes during thaw.",
            ),
            (
                "How do technicians find hidden water behind Oak Park basement paneling?",
                "Restoration crews use infrared thermal imaging cameras and pinless moisture meters to trace wet studs, insulation, and sill plates behind paneling before deciding what must be opened.",
            ),
            (
                "Can wet oak hardwood floors be dried after a kitchen or bath leak?",
                "Often yes, if extraction starts quickly. Hardwood drying mats and basement joist-bay dehumidification pull moisture out of planks before permanent buckling occurs. Call (248) 825-8312.",
            ),
            (
                "Is water damage restoration the same as flooded basement cleanup in Oak Park?",
                "No. Water damage restoration targets pressurized pipe bursts, appliance leaks, and structural drying of walls and floors, whereas flooded basement cleanup focuses on standing storm runoff and sump overflows.",
            ),
            (
                "Do Oak Park restoration crews provide documentation for insurance?",
                "Yes. Ask the crew on site for daily moisture logs, photos of affected materials, and a written scope to submit to your homeowner's insurance carrier.",
            ),
        ],
    },
    ("oak-park", "flooded-basement"): {
        "title": "24/7 Flooded Basement Cleanup Oak Park MI | Water Removal",
        "h1": "24/7 Flooded Basement Cleanup & Water Removal in Oak Park, MI",
        "desc": (
            "Call (248) 825-8312 for 24/7 flooded basement cleanup in Oak Park, MI. Rapid storm "
            "water pumping, wet carpet removal & basement drying in 48237."
        ),
        "hero": (
            "Heavy rain pooling between Oak Park's narrow side yards can overwhelm window wells, block "
            "foundations, and sump pits in minutes. Reach local crews for rapid standing water removal "
            "and commercial basement drying in 48237."
        ),
        "alt": "Basement water extraction setup inside a flooded Oak Park home",
        "article": _oak_park_flood,
        "faqs": [
            (
                "Why do Oak Park basements flood during heavy rainstorms?",
                "Compact 1950s lots leave narrow side yards where roof downspouts pool against block walls, feeding window-well leaks, cove-joint seepage, and overworked sump pits.",
            ),
            (
                "How can I tell if Oak Park basement water is storm runoff or a sewer backup?",
                "Check the floor drain and laundry tub from dry stairs. Clear water entering a window well or wall seam with quiet drains is storm flooding; dark or foul water rising from a drain is Category 3 sewage.",
            ),
            (
                "How long does it take to pump and dry a flooded Oak Park basement?",
                "Bulk pumping usually finishes within hours, while commercial air movers and dehumidifiers typically run 3 to 4 days so block walls and framing dry below mold thresholds. Call (248) 825-8312.",
            ),
            (
                "Should I run my basement furnace to help dry out floodwater?",
                "No. Never run a furnace whose base or controls touched standing water, and avoid blowing damp basement air through household ducts before extraction and sanitization are complete.",
            ),
            (
                "Does Oak Park's combined sewer mean every wet basement is sewage?",
                "Not automatically. While Oak Park is in the George W. Kuhn combined district, a window-well leak or dead sump pump can flood a basement even when the floor drain never backs up."
                + cite("Oakland County Water Resources Commissioner, George W. Kuhn Retention Treatment Basin", WRC_GWK),
            ),
        ],
    },
    ("oak-park", "sewer-cleanup"): {
        "title": "24/7 Sewer Backup Cleanup Oak Park MI | Sewage Removal",
        "h1": "24/7 Sewer Backup Cleanup & Sewage Removal in Oak Park, MI",
        "desc": (
            "Call (248) 825-8312 for 24/7 sewer backup cleanup in Oak Park, MI. Fast combined-sewer "
            "extraction, biohazard removal & disinfection in 48237."
        ),
        "hero": (
            "Combined-sewer backups in Oak Park's 48237 neighborhoods push hazardous Category 3 blackwater "
            "through basement floor drains and laundry tubs. Call now for safe sewage pumping, porous "
            "material removal, and antimicrobial disinfection."
        ),
        "alt": "Certified sewage extraction and antimicrobial disinfection in an Oak Park basement",
        "article": _oak_park_sewer,
        "faqs": [
            (
                "Is rainwater mixed with Oak Park combined-sewer flow still sewage?",
                "Yes. Even though wet-weather flow in the George W. Kuhn district is typically over 93 percent stormwater, any water backing up through a floor drain is Category 3 sewage requiring full disinfection."
                + cite("Oakland County Water Resources Commissioner, George W. Kuhn Retention Treatment Basin", WRC_GWK),
            ),
            (
                "What porous items have to be removed after an Oak Park sewer backup?",
                "Carpet pad, soaked rugs, cardboard boxes, fiberglass insulation, and swollen drywall or wood paneling that absorbed sewage typically must be bagged and discarded rather than dried in place.",
            ),
            (
                "Can I use a household shop-vac while waiting for Oak Park sewage cleanup?",
                "No. Shop vacuums aerosolize contaminated wastewater onto basement joists and stairs. Shut off household water use, stay clear of the basement, and call (248) 825-8312.",
            ),
            (
                "What is the 45-day deadline for an Oak Park municipal sewer claim?",
                "Under Michigan's MCL 691.1419, written notice must be submitted within 45 days of discovering damage if you believe a public sewer system defect caused the backup."
                + cite("Michigan Legislature, MCL 691.1419", MCL1419),
            ),
            (
                "Does sewage cleanup fix the blocked pipe in my Oak Park yard?",
                "No. Biohazard crews extract sewage, remove ruined materials, disinfect, and dry the basement. A licensed plumber inspects and clears roots or breaks in the private lateral.",
            ),
        ],
    },

    # ---------------- MADISON HEIGHTS ----------------
    ("madison-heights", "water-damage-restoration"): {
        "title": "24/7 Water Damage Restoration Madison Heights MI | Drying",
        "h1": "24/7 Water Damage Restoration & Structural Drying in Madison Heights, MI",
        "desc": (
            "Call (248) 825-8312 for 24/7 water damage restoration in Madison Heights, MI. Burst "
            "pipes, thermal moisture detection, drying & insurance help."
        ),
        "hero": (
            "Frozen pipes, ruptured water heaters, and appliance leaks in Madison Heights (48071) quickly "
            "soak ranch subfloors, drywall, and kitchen cabinets. Reach local technicians for infrared "
            "moisture mapping, extraction, and verified structural drying."
        ),
        "alt": "Commercial dehumidifiers and air movers drying a Madison Heights ranch interior",
        "article": _madison_heights_water,
        "faqs": [
            (
                "What causes most non-storm water damage in Madison Heights homes?",
                "Frozen winter supply lines in unheated crawlspaces or exterior walls, aging tank water heaters, burst washing machine hoses, and leaking kitchen or bath plumbing.",
            ),
            (
                "Do crews dry crawlspaces and slab-on-grade homes in 48071?",
                "Yes. Technicians inspect crawlspace joists, slab perimeters, and wall cavities with moisture meters and place targeted LGR dehumidifiers and air movers to stop mold and wood rot. Call (248) 825-8312.",
            ),
            (
                "How do I know when wet drywall can be dried vs. cut out?",
                "Clean supply-line water caught quickly can often be dried through baseboard removal and cavity airflow. Swollen gypsum, wet insulation, or any sewage-contaminated drywall is cut out cleanly.",
            ),
            (
                "How is water damage restoration different from basement flood pumping?",
                "Water damage restoration focuses on burst pipes, ceiling or cabinet leaks, and drying building assemblies. Flooded basement cleanup handles standing storm water and failed sump pits.",
            ),
            (
                "Will the restoration team document moisture readings for my insurer?",
                "Yes. Ask for a written drying plan, initial and final moisture logs, and before-and-after photos so your homeowner's insurance claim moves smoothly.",
            ),
        ],
    },
    ("madison-heights", "flooded-basement"): {
        "title": "24/7 Flooded Basement Cleanup Madison Heights MI | Pumping",
        "h1": "24/7 Flooded Basement Cleanup & Water Removal in Madison Heights, MI",
        "desc": (
            "Call (248) 825-8312 for 24/7 flooded basement cleanup in Madison Heights, MI. Fast "
            "standing water pumping, storm extraction & basement drying."
        ),
        "hero": (
            "Flat clay lots along John R, Dequindre, and the Red Run Drain corridor leave Madison Heights "
            "basements vulnerable to storm runoff, window-well leaks, and sump failures. Call now for "
            "rapid water pumping and complete drying in 48071."
        ),
        "alt": "High-capacity pumping removing standing storm water from a Madison Heights basement",
        "article": _madison_heights_flood,
        "faqs": [
            (
                "Why do Madison Heights basements flood so fast during summer downpours?",
                "Flat terrain and heavy clay soils across 48071 slow surface drainage, sending roof and yard runoff against block walls, into window wells, and into sump crocks.",
            ),
            (
                "What should I do first when storm water enters my Madison Heights basement?",
                "Stay out of standing water if electrical outlets, the breaker box, or the furnace base are wet. Photograph the water line from dry stairs and call (248) 825-8312 for extraction.",
            ),
            (
                "Can a flooded Madison Heights basement be dried without tearing out everything?",
                "If the water is clear storm runoff and drains stayed quiet, bare concrete and framing can be pumped and dried in place, though saturated carpet pad and wet cardboard usually come out.",
            ),
            (
                "How does the George W. Kuhn basin at I-75 and 12 Mile relate to basement flooding?",
                "The 150-million-gallon basin treats regional combined wet-weather flow for 14 communities before discharging to the Red Run Drain, but it does not stop window-well leaks or failed private sump pumps."
                + cite("Oakland County Water Resources Commissioner, George W. Kuhn Retention Treatment Basin", WRC_GWK),
            ),
            (
                "When does a flooded basement become a sewer backup job?",
                "Whenever water rises up through a floor drain or basement toilet or carries a sewage odor. That water is Category 3 biohazard and requires Madison Heights sewer backup cleanup.",
            ),
        ],
    },
    ("madison-heights", "sewer-cleanup"): {
        "title": "24/7 Sewer Backup Cleanup Madison Heights MI | Biohazard",
        "h1": "24/7 Sewer Backup Cleanup & Sewage Removal in Madison Heights, MI",
        "desc": (
            "Call (248) 825-8312 for 24/7 sewer backup cleanup in Madison Heights, MI. Emergency "
            "raw sewage extraction, biohazard removal & drying in 48071."
        ),
        "hero": (
            "Raw sewage backing up through a floor drain in Madison Heights (48071) contaminates utility "
            "rooms and finished basements fast. Dispatch certified local crews for biohazard extraction, "
            "ruined material disposal, and antimicrobial sanitization."
        ),
        "alt": "Biohazard sewage extraction and antimicrobial treatment in a Madison Heights basement",
        "article": _madison_heights_sewer,
        "faqs": [
            (
                "What makes a Madison Heights floor-drain backup a Category 3 emergency?",
                "Wastewater from a floor drain or basement toilet contains raw sewage pathogens. Porous materials that absorb it must be safely removed, and hard structural surfaces must be disinfected with EPA-registered antimicrobials.",
            ),
            (
                "Should I turn off my furnace during a Madison Heights sewage backup?",
                "Yes, especially if sewage sits near the furnace base or return vents. Running the blower can circulate sewage odor and airborne contaminants throughout the house.",
            ),
            (
                "Who reports street main surcharges in Madison Heights?",
                "Homeowners report suspected public main issues through the City of Madison Heights Department of Public Services portal, while calling (248) 825-8312 for immediate private basement cleanup.",
            ),
            (
                "How long do I have to send a written sewer backup notice under Michigan law?",
                "Michigan's MCL 691.1419 requires written notice within 45 days of discovering damage if you believe a public sewer system defect contributed to the backup."
                + cite("Michigan Legislature, MCL 691.1419", MCL1419),
            ),
            (
                "Does sewage extraction also clear tree roots from my lateral?",
                "No. Cleanup crews remove sewage, discard contaminated porous items, disinfect, and dry the basement. A plumber snakes or hydro-jets the private lateral to clear roots or grease.",
            ),
        ],
    },

    # ---------------- FERNDALE ----------------
    ("ferndale", "water-damage-restoration"): {
        "title": "24/7 Water Damage Restoration Ferndale MI | Burst Pipes",
        "h1": "24/7 Water Damage Restoration & Structural Drying in Ferndale, MI",
        "desc": (
            "Call (248) 825-8312 for 24/7 water damage restoration in Ferndale, MI. Burst pipes, "
            "plaster & oak floor drying, moisture mapping & claim help."
        ),
        "hero": (
            "Burst winter pipes and plumbing leaks in Ferndale's 1920s–40s bungalows (48220) threaten "
            "original plaster walls and oak hardwood floors. Connect with local technicians for thermal "
            "moisture mapping, floor mat drying, and structural dehumidification."
        ),
        "alt": "Precision structural drying for plaster walls and oak flooring in a Ferndale bungalow",
        "article": _ferndale_water,
        "faqs": [
            (
                "Can Ferndale's original plaster-and-lath walls be dried after a pipe burst?",
                "Often yes, when clean supply-line water is addressed promptly. Technicians measure moisture behind the plaster and run controlled LGR dehumidification instead of automatically gutting intact walls.",
            ),
            (
                "How do crews save wet oak hardwood floors in 1920s–40s Ferndale homes?",
                "By extracting surface water immediately, placing vacuum floor-drying mats on top of the oak planks, and drying exposed floor joists from the basement underneath. Call (248) 825-8312.",
            ),
            (
                "Where do winter pipes most often freeze in Ferndale bungalows?",
                "Uninsulated exterior kitchen walls, back mudrooms, second-story dormer bathrooms, and basement rim-joist hose bibbs along Woodward, 9 Mile, and Hilton.",
            ),
            (
                "How is water damage restoration different from Ferndale basement flood cleanup?",
                "Water damage restoration handles pressurized pipe bursts, ceiling leaks, and drying plaster or wood assemblies. Flooded basement cleanup covers standing storm water, window wells, and sump overflows.",
            ),
            (
                "Will the restoration crew provide moisture logs for my insurance adjuster?",
                "Yes. Ask for written initial and daily moisture readings, thermal photos, and an itemized scope before work begins.",
            ),
        ],
    },
    ("ferndale", "flooded-basement"): {
        "title": "24/7 Flooded Basement Cleanup Ferndale MI | Water Removal",
        "h1": "24/7 Flooded Basement Cleanup & Water Removal in Ferndale, MI",
        "desc": (
            "Call (248) 825-8312 for 24/7 flooded basement cleanup in Ferndale, MI. Fast storm "
            "pumping, narrow-driveway access & basement drying in 48220."
        ),
        "hero": (
            "Storm runoff through low bungalow windows, aging block mortar, or failed sump pits floods "
            "Ferndale basements fast and drives humidity into upstairs oak floors. Call now for tight-access "
            "pumping and commercial drying in 48220."
        ),
        "alt": "Standing storm water extraction inside a flooded Ferndale bungalow basement",
        "article": _ferndale_flood,
        "faqs": [
            (
                "Can extraction crews reach basements on narrow Ferndale driveways?",
                "Yes. Local crews use extended truck-mounted hose runs and portable commercial extractors built for tight 48220 driveways and short bungalow basement stairs. Call (248) 825-8312.",
            ),
            (
                "Why does a flooded Ferndale basement affect the oak floors upstairs?",
                "Many 1920s–40s Ferndale basements have uninsulated, exposed floor joists directly beneath first-floor oak hardwood. Standing water pushes high humidity straight into those boards, causing cupping.",
            ),
            (
                "How do I tell storm seepage apart from a Ferndale combined-sewer backup?",
                "Inspect the floor drain from dry stairs. Water entering through a window well or wall seam while drains stay quiet is storm flooding; dark or smelly water rising from a drain is Category 3 sewage.",
            ),
            (
                "How long does drying take after pumping out a Ferndale basement?",
                "Pumping finishes within hours, and commercial dehumidifiers usually run 3 to 4 days to dry masonry walls and overhead floor joists safely.",
            ),
            (
                "Is it safe to step into a flooded Ferndale basement to unplug a sump pump?",
                "No. Never wade into standing water near electrical cords, outlets, or the breaker panel. Wait for a technician to confirm power is isolated safely.",
            ),
        ],
    },
    ("ferndale", "sewer-cleanup"): {
        "title": "24/7 Sewer Backup Cleanup Ferndale MI | Sewage Removal",
        "h1": "24/7 Sewer Backup Cleanup & Sewage Removal in Ferndale, MI",
        "desc": (
            "Call (248) 825-8312 for 24/7 sewer backup cleanup in Ferndale, MI. Combined-sewer "
            "extraction, biohazard disposal & disinfection across 48220."
        ),
        "hero": (
            "Combined-sewer surges and root-blocked clay laterals push Category 3 raw sewage up vintage "
            "Ferndale floor drains. Call for immediate containment, biohazard pumping, porous material "
            "removal, and antimicrobial sanitization in 48220."
        ),
        "alt": "Category 3 sewage backup extraction and antimicrobial disinfection in a Ferndale basement",
        "article": _ferndale_sewer,
        "faqs": [
            (
                "Why do Ferndale floor drains back up during heavy rainstorms?",
                "Ferndale connects to the George W. Kuhn combined sewer system, where stormwater and sewage share pipes. Heavy cloudbursts or tree roots in century-old clay laterals can force diluted sewage up basement drains."
                + cite("Oakland County Water Resources Commissioner, George W. Kuhn Retention Treatment Basin", WRC_GWK),
            ),
            (
                "How do crews stop sewage odors from reaching Ferndale bungalow living rooms?",
                "Because bungalow stairs often open right off the kitchen, crews isolate the basement, extract all blackwater with sealed pumps, remove soaked porous items, disinfect concrete, and run HEPA air scrubbers.",
            ),
            (
                "Can sewage-soaked rugs or drywall in a Ferndale basement be saved?",
                "No. Category 3 sewage contaminates porous materials like carpet pad, rugs, cardboard, and lower drywall beyond safe cleaning; they must be bagged and discarded.",
            ),
            (
                "What is the 45-day claim notice rule for Ferndale sewer backups?",
                "Under Michigan's MCL 691.1419, homeowners who believe a municipal sewer system defect caused sewage backup damage must send written notice within 45 days of discovery."
                + cite("Michigan Legislature, MCL 691.1419", MCL1419),
            ),
            (
                "Should I call a plumber or a sewage cleanup crew first in Ferndale?",
                "Call (248) 825-8312 right away to stop biohazard spread and extract standing sewage, and schedule a licensed plumber to cable or camera-inspect your clay lateral so the blockage does not return.",
            ),
        ],
    },
}
