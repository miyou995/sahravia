from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .content import JOURNEYS

STATIC_PAGES = ["home", "journeys", "ways_and_stays", "algiers", "our_story", "travel_guide", "enquire", "legal"]


class PageSitemap(Sitemap):
    i18n = True
    alternates = True
    x_default = True
    changefreq = "monthly"

    def items(self):
        return [(name, None) for name in STATIC_PAGES] + [("journey", j["slug"]) for j in JOURNEYS]

    def location(self, item):
        name, slug = item
        return reverse(f"website:{name}", args=[slug] if slug else None)
