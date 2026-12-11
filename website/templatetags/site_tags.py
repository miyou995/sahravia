import json
from functools import cache
from urllib.parse import quote

from django import template
from django.conf import settings
from django.templatetags.static import static
from django.utils.html import format_html
from django.utils.safestring import mark_safe

register = template.Library()

# How wide each kind of photo is on screen, so the browser downloads the
# smallest file that still looks sharp.
SIZES = {
    "full": "100vw",
    "card": "(max-width: 720px) 88vw, (max-width: 1000px) 44vw, 400px",
    "thumb": "(max-width: 720px) 88vw, 220px",
    "stay": "(max-width: 720px) 88vw, (max-width: 1000px) 37vw, 260px",
    "half": "(max-width: 1000px) 88vw, 580px",
    "row": "(max-width: 1000px) 88vw, 620px",
}


@cache
def _manifest():
    path = settings.BASE_DIR / "static" / "images" / "opt" / "manifest.json"
    try:
        return json.loads(path.read_text())
    except FileNotFoundError:
        return {}


@register.simple_tag
def whatsapp_url(message=""):
    """wa.me link with a pre-written, translated message."""
    url = f"https://wa.me/{settings.WHATSAPP_NUMBER}"
    return f"{url}?text={quote(str(message))}" if message else url


@register.simple_tag
def photo(src, alt="", size="card", css_class="", priority=False):
    """Responsive <img>: WebP in several widths, with width and height set.

    Falls back to the original file when tools/optimize_images.py has not
    produced variants for it.
    """
    entry = _manifest().get(src)
    loading = 'fetchpriority="high"' if priority else 'loading="lazy" decoding="async"'  # constant, safe
    if not entry:
        return format_html('<img src="{}" alt="{}" class="{}" {}>', static(src), alt, css_class, mark_safe(loading))
    files = {int(w): f for w, f in entry["files"].items()}
    srcset = ", ".join(f"{static(f)} {w}w" for w, f in sorted(files.items()))
    default = files.get(960) or files[max(files)]
    return format_html(
        '<img src="{}" srcset="{}" sizes="{}" width="{}" height="{}" alt="{}" class="{}" {}>',
        static(default), srcset, SIZES.get(size, size), entry["width"], entry["height"], alt, css_class, mark_safe(loading),
    )


@register.simple_tag
def preload_photo(src, size="full"):
    """<link rel="preload"> for the hero photo, so it starts downloading before the CSS is parsed."""
    entry = _manifest().get(src)
    if not entry:
        return format_html('<link rel="preload" as="image" href="{}" fetchpriority="high">', static(src))
    srcset = ", ".join(f"{static(f)} {w}w" for w, f in sorted((int(w), f) for w, f in entry["files"].items()))
    return format_html(
        '<link rel="preload" as="image" imagesrcset="{}" imagesizes="{}" fetchpriority="high">',
        srcset, SIZES.get(size, size),
    )
