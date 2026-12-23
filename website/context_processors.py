from django.conf import settings
from django.urls import translate_url

from .content import JOURNEYS


def site(request):
    """Values every page needs: contact details, nav journeys, language links."""
    path = request.get_full_path()
    languages = [
        {"code": code, "name": name, "url": translate_url(path, code)}
        for code, name in settings.LANGUAGES
    ]
    return {
        "nav_journeys": JOURNEYS,
        "language_links": languages,
        "whatsapp_number": settings.WHATSAPP_NUMBER,
        "phone_display": settings.PHONE_DISPLAY,
        "phone_link": settings.PHONE_LINK,
        "instagram_username": settings.INSTAGRAM_USERNAME,
        "turnstile_site_key": settings.TURNSTILE_SITE_KEY,
    }
