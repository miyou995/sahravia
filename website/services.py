"""Email sending and anti-abuse checks for the enquiry form."""

import json
import logging
import threading
import urllib.parse
import urllib.request

from django.conf import settings
from django.core.cache import cache
from django.core.mail import EmailMessage

logger = logging.getLogger("website")


def client_ip(request):
    # cPanel/Passenger sits behind Apache, which sets REMOTE_ADDR to the visitor's IP.
    return request.META.get("REMOTE_ADDR", "")


def over_rate_limit(request):
    """Count enquiries per IP per hour. True once the limit is passed."""
    key = f"enquiry-rate:{client_ip(request)}"
    cache.add(key, 0, timeout=60 * 60)
    try:
        count = cache.incr(key)
    except ValueError:
        cache.set(key, 1, timeout=60 * 60)
        count = 1
    return count > settings.ENQUIRY_MAX_PER_HOUR


def turnstile_enabled():
    return bool(settings.TURNSTILE_SITE_KEY and settings.TURNSTILE_SECRET_KEY)


def turnstile_ok(request):
    """Check the Cloudflare Turnstile token on the server. Passes when Turnstile is off."""
    if not turnstile_enabled():
        return True
    token = request.POST.get("cf-turnstile-response", "")
    if not token:
        return False
    payload = urllib.parse.urlencode({
        "secret": settings.TURNSTILE_SECRET_KEY,
        "response": token,
        "remoteip": client_ip(request),
    }).encode()
    try:
        with urllib.request.urlopen(
            "https://challenges.cloudflare.com/turnstile/v0/siteverify", data=payload, timeout=10
        ) as response:
            result = json.load(response)
    except OSError:
        logger.exception("Turnstile check failed; accepting the enquiry")
        return True
    return bool(result.get("success"))


def _send(message, body):
    try:
        message.send()
        logger.info("Enquiry email sent: %s", message.subject)
    except Exception:
        # Keep the lead: the whole enquiry goes to logs/site.log.
        logger.exception("Enquiry email FAILED. Enquiry follows:\n%s", body)


def send_enquiry_email(form, language):
    """Send the enquiry to the owner in a background thread.

    The visitor gets the "thank you" page at once instead of waiting for the
    SMTP server. The email goes only to CONTACT_EMAIL, with Reply-To set to the
    visitor, so a bot cannot use the form to send mail to other people.
    """
    lines = form.summary() + [("Site language", language)]
    body = "\n".join(f"{label}: {value}" for label, value in lines)
    d = form.cleaned_data
    message = EmailMessage(
        subject=f'SAHRAVIA enquiry: {d["journey"]}, {d["travellers"]} traveller(s), {d["name"]}',
        body=body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[settings.CONTACT_EMAIL],
        reply_to=[d["email"]],
    )
    thread = threading.Thread(target=_send, args=(message, body), daemon=False)
    thread.start()
    return thread
