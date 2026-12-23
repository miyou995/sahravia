# Graph Report - sahravia  (2026-12-19)

## Corpus Check
- 26 files · ~245,509 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 181 nodes · 251 edges · 28 communities (23 shown, 5 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.65)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `66a4c320`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- [[_COMMUNITY_views.py|views.py]]
- [[_COMMUNITY_fill_po.py|fill_po.py]]
- [[_COMMUNITY_EnquiryTests|EnquiryTests]]
- [[_COMMUNITY_EnquiryForm|EnquiryForm]]
- [[_COMMUNITY_SAHRAVIA Algerian desert experiences|SAHRAVIA: Algerian desert experiences]]
- [[_COMMUNITY_PageTests|PageTests]]
- [[_COMMUNITY_1200|1200]]
- [[_COMMUNITY_480|480]]
- [[_COMMUNITY_960|960]]
- [[_COMMUNITY_1600|1600]]
- [[_COMMUNITY_optimize_images.py|optimize_images.py]]
- [[_COMMUNITY_ContentSecurityPolicyMiddleware|ContentSecurityPolicyMiddleware]]
- [[_COMMUNITY_manifest.json|manifest.json]]
- [[_COMMUNITY_files|files]]
- [[_COMMUNITY_files|files]]
- [[_COMMUNITY_files|files]]
- [[_COMMUNITY_files|files]]
- [[_COMMUNITY_files|files]]
- [[_COMMUNITY_files|files]]
- [[_COMMUNITY_WebsiteConfig|WebsiteConfig]]
- [[_COMMUNITY_settings.py|settings.py]]
- [[_COMMUNITY_passenger_wsgi.py|passenger_wsgi.py]]
- [[_COMMUNITY_imagesway-trek.jpg|images/way-trek.jpg]]

## God Nodes (most connected - your core abstractions)
1. `EnquiryTests` - 13 edges
2. `480` - 12 edges
3. `960` - 11 edges
4. `valid_post()` - 11 edges
5. `1200` - 10 edges
6. `EnquiryForm` - 10 edges
7. `1600` - 9 edges
8. `PageTests` - 9 edges
9. `SAHRAVIA: Algerian desert experiences` - 9 edges
10. `wait_for_email_threads()` - 7 edges

## Surprising Connections (you probably didn't know these)
- `whatsapp_url()` --calls--> `quote()`  [INFERRED]
  website/templatetags/site_tags.py → locale/fill_po.py
- `enquire()` --calls--> `EnquiryForm`  [EXTRACTED]
  website/views.py → website/forms.py
- `enquire()` --calls--> `over_rate_limit()`  [EXTRACTED]
  website/views.py → website/services.py
- `enquire()` --calls--> `turnstile_enabled()`  [EXTRACTED]
  website/views.py → website/services.py
- `enquire()` --calls--> `turnstile_ok()`  [EXTRACTED]
  website/views.py → website/services.py

## Import Cycles
- None detected.

## Communities (28 total, 5 thin omitted)

### Community 0 - "views.py"
Cohesion: 0.08
Nodes (22): Sitemap, Site content. No database: every journey, way and stay lives here.  Strings are, Values every page needs: contact details, nav journeys, language links., site(), client_ip(), over_rate_limit(), Email sending and anti-abuse checks for the enquiry form., Count enquiries per IP per hour. True once the limit is passed. (+14 more)

### Community 1 - "fill_po.py"
Cohesion: 0.17
Nodes (12): fill(), quote(), Copy translations from locale/translations.py into the French and Spanish .po fi, unquote(), French and Spanish translations, keyed by the English source string.  Run `pytho, _manifest(), photo(), preload_photo() (+4 more)

### Community 2 - "EnquiryTests"
Cohesion: 0.29
Nodes (3): EnquiryTests, valid_post(), wait_for_email_threads()

### Community 3 - "EnquiryForm"
Cohesion: 0.18
Nodes (4): EnquiryForm, Readable lines for the email, in English for the owner., True when the honeypot is filled or the form came back too fast or too late., signed_timestamp()

### Community 4 - "SAHRAVIA: Algerian desert experiences"
Cohesion: 0.20
Nodes (9): Deploy on cPanel, Editing content, Layout, Pages, Photos, Run locally, SAHRAVIA: Algerian desert experiences, Spam protection (+1 more)

### Community 6 - "1200"
Cohesion: 0.29
Nodes (7): 1200, 1536, files, images/stay-bivouac.jpg, files, height, width

### Community 7 - "480"
Cohesion: 0.29
Nodes (7): 480, 720, images/tadrart-rouge.jpg, files, height, width, files

### Community 8 - "960"
Cohesion: 0.33
Nodes (6): 1086, 960, images/stay-camp.jpg, files, height, width

### Community 9 - "1600"
Cohesion: 0.40
Nodes (5): 1600, images/algiers-casbah.jpg, files, height, width

### Community 10 - "optimize_images.py"
Cohesion: 0.50
Nodes (4): main(), make_logos(), Make small WebP copies of every photo for responsive <img srcset>.  Run on your, Small logo files: shown at most 70px (icon) and 30px (text) tall, saved at 2x fo

### Community 12 - "manifest.json"
Cohesion: 0.50
Nodes (3): images/guide-bouhediane.jpg, height, width

### Community 13 - "files"
Cohesion: 0.50
Nodes (4): images/hero-dunes.jpg, files, height, width

### Community 14 - "files"
Cohesion: 0.50
Nodes (4): images/sefar.jpg, files, height, width

### Community 15 - "files"
Cohesion: 0.50
Nodes (4): images/story-nomad.jpg, files, height, width

### Community 16 - "files"
Cohesion: 0.50
Nodes (4): images/tikoubaouine.jpg, files, height, width

### Community 17 - "files"
Cohesion: 0.50
Nodes (4): images/way-4x4.jpg, files, height, width

### Community 18 - "files"
Cohesion: 0.50
Nodes (4): images/way-camel.jpg, files, height, width

### Community 22 - "images/way-trek.jpg"
Cohesion: 0.67
Nodes (3): images/way-trek.jpg, height, width

## Knowledge Gaps
- **35 isolated node(s):** `height`, `width`, `1536`, `height`, `width` (+30 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `EnquiryForm` connect `EnquiryForm` to `views.py`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Why does `PageTests` connect `PageTests` to `EnquiryTests`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Why does `EnquiryTests` connect `EnquiryTests` to `PageTests`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **What connects `Settings for the SAHRAVIA website.  Every secret and host-specific value is read`, `Copy translations from locale/translations.py into the French and Spanish .po fi`, `French and Spanish translations, keyed by the English source string.  Run `pytho` to the rest of the system?**
  _54 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `views.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07692307692307693 - nodes in this community are weakly interconnected._