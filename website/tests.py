import threading
import time

from django.core import mail, signing
from django.core.cache import cache
from django.test import SimpleTestCase, override_settings
from django.urls import reverse
from django.utils import translation

from .content import JOURNEYS
from .forms import TIMESTAMP_SALT

PAGES = ["home", "journeys", "ways_and_stays", "algiers", "our_story", "travel_guide", "enquire", "enquiry_sent", "legal"]


def wait_for_email_threads():
    for thread in threading.enumerate():
        if thread is not threading.main_thread():
            thread.join(timeout=5)


def valid_post(**overrides):
    data = {
        "journey": "sefar",
        "way": "trek",
        "stay": "bivouac",
        "duration": "9",
        "month": "2027-02",
        "travellers": "2",
        "algiers": "on",
        "name": "Ana García",
        "email": "ana@example.com",
        "phone": "+34 600 000 000",
        "notes": "We like long walks.",
        "consent": "on",
        "website": "",
        "ts": signing.dumps(int(time.time()) - 30, salt=TIMESTAMP_SALT),
    }
    data.update(overrides)
    return data


@override_settings(CONTACT_EMAIL="owner@example.com", TURNSTILE_SITE_KEY="", TURNSTILE_SECRET_KEY="")
class PageTests(SimpleTestCase):
    def test_every_page_renders_in_every_language(self):
        for lang in ["en", "fr", "es"]:
            with translation.override(lang):
                urls = [reverse(f"website:{name}") for name in PAGES]
                urls += [reverse("website:journey", args=[j["slug"]]) for j in JOURNEYS]
            for url in urls:
                with self.subTest(url=url):
                    response = self.client.get(url)
                    self.assertEqual(response.status_code, 200)
                    self.assertContains(response, f'<html lang="{lang}">')

    def test_translations_are_used(self):
        self.assertContains(self.client.get("/fr/"), "Voir les voyages")
        self.assertContains(self.client.get("/es/"), "Ver los viajes")

    def test_root_redirects_to_a_language(self):
        response = self.client.get("/", HTTP_ACCEPT_LANGUAGE="es")
        self.assertRedirects(response, "/es/", fetch_redirect_response=False)

    def test_unknown_journey_is_404(self):
        self.assertEqual(self.client.get("/en/journeys/atlantis/").status_code, 404)

    def test_language_switcher_keeps_the_page(self):
        self.assertContains(self.client.get("/en/journeys/sefar/"), 'href="/fr/journeys/sefar/"')

    def test_enquire_prefills_from_query(self):
        response = self.client.get("/en/enquire/?journey=sefar&duration=9&algiers=1")
        form = response.context["form"]
        self.assertEqual(form.initial["journey"], "sefar")
        self.assertEqual(form.initial["way"], "trek")
        self.assertEqual(form.initial["duration"], "9")
        self.assertTrue(form.initial["algiers"])

    def test_sitemap_and_robots(self):
        self.assertContains(self.client.get("/sitemap.xml"), "/es/journeys/sefar/")
        self.assertContains(self.client.get("/robots.txt"), "Sitemap:")


@override_settings(CONTACT_EMAIL="owner@example.com", TURNSTILE_SITE_KEY="", TURNSTILE_SECRET_KEY="")
class EnquiryTests(SimpleTestCase):
    url = "/en/enquire/"

    def setUp(self):
        cache.clear()

    def test_valid_enquiry_sends_one_email_to_the_owner(self):
        response = self.client.post(self.url, valid_post())
        self.assertRedirects(response, "/en/enquire/sent/")
        wait_for_email_threads()
        self.assertEqual(len(mail.outbox), 1)
        message = mail.outbox[0]
        self.assertEqual(message.to, ["owner@example.com"])
        self.assertEqual(message.reply_to, ["ana@example.com"])
        self.assertIn("Journey: Sefar", message.body)
        self.assertIn("Algiers extension: Yes", message.body)

    def test_nine_days_only_for_sefar(self):
        response = self.client.post(self.url, valid_post(journey="tadrart-rouge", way="4x4", duration="9"))
        self.assertEqual(response.status_code, 200)
        self.assertIn("duration", response.context["form"].errors)

    def test_way_must_fit_the_journey(self):
        response = self.client.post(self.url, valid_post(journey="tadrart-rouge", way="camel", duration="5"))
        self.assertIn("way", response.context["form"].errors)

    def test_links_in_notes_are_rejected(self):
        response = self.client.post(self.url, valid_post(notes="cheap pills at https://spam.example"))
        self.assertIn("notes", response.context["form"].errors)

    def test_consent_is_required(self):
        data = valid_post()
        del data["consent"]
        response = self.client.post(self.url, data)
        self.assertIn("consent", response.context["form"].errors)

    def test_honeypot_looks_like_success_but_sends_nothing(self):
        response = self.client.post(self.url, valid_post(website="http://bot.example"))
        self.assertRedirects(response, "/en/enquire/sent/")
        wait_for_email_threads()
        self.assertEqual(len(mail.outbox), 0)

    def test_too_fast_submission_sends_nothing(self):
        response = self.client.post(self.url, valid_post(ts=signing.dumps(int(time.time()), salt=TIMESTAMP_SALT)))
        self.assertRedirects(response, "/en/enquire/sent/")
        wait_for_email_threads()
        self.assertEqual(len(mail.outbox), 0)

    def test_forged_timestamp_sends_nothing(self):
        self.client.post(self.url, valid_post(ts="forged"))
        wait_for_email_threads()
        self.assertEqual(len(mail.outbox), 0)

    @override_settings(ENQUIRY_MAX_PER_HOUR=2)
    def test_rate_limit_per_ip(self):
        for _ in range(4):
            self.client.post(self.url, valid_post())
        wait_for_email_threads()
        self.assertEqual(len(mail.outbox), 2)

    def test_line_breaks_in_name_cannot_reach_the_subject(self):
        self.client.post(self.url, valid_post(name="Ana\nBcc: victim@example.com"))
        wait_for_email_threads()
        self.assertEqual(len(mail.outbox), 1)
        self.assertNotIn("\n", mail.outbox[0].subject)
