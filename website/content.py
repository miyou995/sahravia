"""Site content. No database: every journey, way and stay lives here.

Strings are wrapped in gettext_lazy so `makemessages` picks them up and each
page renders in the visitor's language.
"""

from django.utils.translation import gettext_lazy as _

SEASON = _("Mid-September to mid-April")

WAYS = {
    "4x4": {
        "key": "4x4",
        "numeral": "i.",
        "name": _("4×4 expedition"),
        "image": "images/way-4x4.jpg",
        "alt": _("A 4×4 vehicle in the Tikoubaouine desert near Djanet"),
        "text": _("Reach remote sites by 4×4, with walks along the way and a mobile camp each night."),
        "effort": _("Easy, with short walks each day."),
    },
    "camel": {
        "key": "camel",
        "numeral": "ii.",
        "name": _("Camel trek"),
        "image": "images/way-camel.jpg",
        "alt": _("A camel caravan crossing Saharan dunes"),
        "text": _("Travel at the pace of a dromedary caravan. Walking and riding options depend on the route."),
        "effort": _("Moderate, with several hours of walking or riding each day."),
    },
    "trek": {
        "key": "trek",
        "numeral": "iii.",
        "name": _("Deep trek"),
        "image": "images/way-trek.jpg",
        "alt": _("Hikers and pack donkeys on a desert trail among sandstone peaks"),
        "text": _("Hike for several days on the Tassili plateau. Pack donkeys carry the equipment."),
        "effort": _("Demanding, for fit and experienced walkers."),
    },
}

STAYS = {
    "bivouac": {
        "key": "bivouac",
        "tag": _("Immersive"),
        "name": _("Wild bivouac"),
        "image": "images/stay-bivouac.jpg",
        "alt": _("Sandstone towers of Tassili n’Ajjer under the night sky"),
        "text": _("You sleep in mobile tents, eat around the campfire and camp far from any village."),
    },
    "camp": {
        "key": "camp",
        "tag": _("More comfort"),
        "name": _("Desert base camp"),
        "image": "images/stay-camp.jpg",
        "alt": _("Fixed tents of a desert base camp between sandstone cliffs"),
        "text": _("The camp has fixed tents with shared toilets and showers. It suits families with children."),
    },
}

JOURNEYS = [
    {
        "slug": "tadrart-rouge",
        "num": "01",
        "region": "Tadrart Rouge",
        "title": _("The Red Sahara"),
        "image": "images/tadrart-rouge.jpg",
        "alt": _("Orange sands of Tadrart Rouge framed by a rock arch"),
        "hero": "images/hero-dunes.jpg",
        "hero_alt": _("Sand dunes at Moul N’Aga, Tadrart Rouge"),
        "summary": _("Tadrart Rouge has red dunes, carved sandstone, natural arches and rock art. You explore by 4×4, with walks and wild bivouacs."),
        "body": [
            _("Tadrart Rouge lies south-east of Djanet, in the Tassili n’Ajjer national park. Its orange and red dunes pile up against black sandstone cliffs."),
            _("You travel by 4×4 between sites and walk at each stop: to rock arches, to engravings left by herders thousands of years ago, and up the dunes of Moul N’Aga at sunset."),
        ],
        "duration": _("5 exploration days, 6 nights"),
        "durations": ["5"],
        "ways": ["4x4"],
        "stays": ["bivouac", "camp"],
    },
    {
        "slug": "tikoubaouine",
        "num": "02",
        "region": "Tikoubaouine",
        "title": _("The Hidden Sahara"),
        "image": "images/tikoubaouine.jpg",
        "alt": _("A Tuareg traveller beneath a sandstone arch at Tikoubaouine"),
        "hero": "images/tikoubaouine.jpg",
        "hero_alt": _("A Tuareg traveller beneath a sandstone arch at Tikoubaouine"),
        "summary": _("Tikoubaouine has natural arches, quiet valleys and few other travellers. Go by 4×4, or on a camel-assisted trek where the route allows."),
        "body": [
            _("Tikoubaouine is a maze of sandstone towers and arches near Djanet. Wind has carved the rock into these shapes."),
            _("Choose the 4×4 for more ground in less time, or join a camel-assisted trek and cross the valleys on foot at the caravan’s pace."),
        ],
        "duration": _("5 exploration days, 6 nights"),
        "durations": ["5"],
        "ways": ["4x4", "camel"],
        "stays": ["bivouac", "camp"],
    },
    {
        "slug": "sefar",
        "num": "03",
        "region": "Sefar",
        "title": _("The Lost World"),
        "image": "images/sefar.jpg",
        "alt": _("Pack animals among the sandstone cliffs of Tassili n’Ajjer"),
        "hero": "images/sefar.jpg",
        "hero_alt": _("Pack animals among the sandstone cliffs of Tassili n’Ajjer"),
        "summary": _("Walk into the sandstone labyrinth of Tassili n’Ajjer with local guides. Pack donkeys carry the expedition equipment."),
        "body": [
            _("Sefar is on the Tassili n’Ajjer plateau, a UNESCO World Heritage site. Its sandstone corridors hold some of the oldest rock paintings in the Sahara."),
            _("The plateau has no road. You climb up on foot with local guides, and pack donkeys carry the camp. Choose 5 days to see the main sites, or 9 days to reach more remote ones."),
        ],
        "duration": _("5 exploration days, 6 nights, or 9 exploration days, 10 nights"),
        "durations": ["5", "9"],
        "ways": ["trek"],
        "stays": ["bivouac"],
    },
]

JOURNEYS_BY_SLUG = {j["slug"]: j for j in JOURNEYS}

DURATIONS = {
    "5": _("5 exploration days, 6 nights"),
    "9": _("9 exploration days, 10 nights"),
}

INCLUDED = [
    {
        "icon": "plane",
        "title": _("Travel"),
        "text": _("Return domestic flights between Algiers and Djanet, airport transfers and transport on the route."),
    },
    {
        "icon": "tent",
        "title": _("Stay and eat"),
        "text": _("Accommodation on the programme, camping equipment, full-board meals and drinking water."),
    },
    {
        "icon": "compass",
        "title": _("Explore"),
        "text": _("Local guides, expedition logistics, permits and site fees."),
    },
]

EXCLUDED = _(
    "Not included unless the operator’s quote says so: international flights, visas, personal and "
    "evacuation insurance, tips and the Algiers extension."
)

FAQ = [
    {
        "q": _("Departure calendar"),
        "a": _("Departures run from mid-September to mid-April. Ask us for the next dates on the route you like."),
    },
    {
        "q": _("Best time to visit"),
        "a": _("From mid-September to mid-April, the Sahara has warm days and cool, clear nights under the stars."),
    },
    {
        "q": _("Fitness and equipment"),
        "a": _("Choose between gentle desert exploration and multi-day treks. You get practical advice and an equipment list before departure."),
    },
    {
        "q": _("Visa and entry requirements"),
        "a": _("Eligible travellers can use a simplified visa-on-arrival procedure, subject to prior approval. Your visa is issued when you land in Algiers. Visa fees apply."),
    },
    {
        "q": _("Planning your journey"),
        "a": _("Confirm your journey at least one month before departure. The entry authorisations and travel arrangements need that time."),
    },
]

BOOKING_STEPS = [
    {"title": _("You write to us"), "text": _("Send the enquiry form or a WhatsApp message with your route, dates and group size.")},
    {"title": _("We reply"), "text": _("We answer your questions and shape the trip with you.")},
    {"title": _("A licensed partner confirms"), "text": _("A licensed Algerian operator sends the final programme, the price and the contract.")},
]
