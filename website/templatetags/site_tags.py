from urllib.parse import quote

from django import template
from django.conf import settings

register = template.Library()


@register.simple_tag
def whatsapp_url(message=""):
    """wa.me link with a pre-written, translated message."""
    url = f"https://wa.me/{settings.WHATSAPP_NUMBER}"
    return f"{url}?text={quote(str(message))}" if message else url
