import re
import time

from django import forms
from django.conf import settings
from django.core import signing
from django.utils.translation import gettext_lazy as _

from .content import DURATIONS, JOURNEYS, JOURNEYS_BY_SLUG, STAYS, WAYS

TIMESTAMP_SALT = "website.enquiry.ts"
LINK_RE = re.compile(r"https?://|www\.|\[url", re.IGNORECASE)


def signed_timestamp():
    return signing.dumps(int(time.time()), salt=TIMESTAMP_SALT)


class EnquiryForm(forms.Form):
    journey = forms.ChoiceField(label=_("Journey"), choices=[])
    way = forms.ChoiceField(label=_("How you travel"), choices=[])
    stay = forms.ChoiceField(label=_("Where you sleep"), choices=[])
    duration = forms.ChoiceField(label=_("Duration"), choices=[])
    month = forms.CharField(
        label=_("Preferred month"), required=False, max_length=7,
        widget=forms.DateInput(attrs={"type": "month"}),
    )
    travellers = forms.IntegerField(label=_("Travellers"), min_value=1, max_value=30, initial=2)
    algiers = forms.BooleanField(
        label=_("Add two days in Algiers"), required=False,
        help_text=_("The Casbah, the white city and Mediterranean food"),
    )
    name = forms.CharField(label=_("Your name"), max_length=100)
    email = forms.EmailField(label=_("Email"))
    phone = forms.CharField(
        label=_("Phone or WhatsApp"), max_length=30, required=False,
        widget=forms.TextInput(attrs={"type": "tel", "autocomplete": "tel"}),
    )
    notes = forms.CharField(
        label=_("Notes"), required=False, max_length=2000,
        widget=forms.Textarea(attrs={"rows": 4, "placeholder": _("Interests, pace, special requests…")}),
    )
    consent = forms.BooleanField(
        label=_("I agree that SAHRAVIA uses these details to answer my enquiry."),
    )

    # Spam traps. A person never sees "website"; a bot fills it in.
    website = forms.CharField(required=False, widget=forms.TextInput(attrs={"tabindex": "-1", "autocomplete": "off"}))
    ts = forms.CharField(widget=forms.HiddenInput)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["journey"].choices = [(j["slug"], f'{j["region"]}: {j["title"]}') for j in JOURNEYS]
        self.fields["way"].choices = [(k, w["name"]) for k, w in WAYS.items()]
        self.fields["stay"].choices = [(k, s["name"]) for k, s in STAYS.items()] + [
            ("both", _("A mix of both"))
        ]
        self.fields["duration"].choices = list(DURATIONS.items())
        self.fields["name"].widget.attrs["autocomplete"] = "name"
        self.fields["email"].widget.attrs["autocomplete"] = "email"
        if not self.is_bound:
            self.initial.setdefault("ts", signed_timestamp())

    def is_spam(self):
        """True when the honeypot is filled or the form came back too fast or too late.

        Call after is_valid(). Spam is answered with a normal "thank you" page
        so bots learn nothing, but no email is sent.
        """
        if self.data.get("website"):
            return True
        try:
            sent_at = signing.loads(self.data.get("ts", ""), salt=TIMESTAMP_SALT, max_age=60 * 60 * 6)
        except signing.BadSignature:
            return True
        return time.time() - sent_at < settings.ENQUIRY_MIN_SECONDS

    def clean_name(self):
        # The name goes into the email subject, which must stay on one line.
        return " ".join(self.cleaned_data["name"].split())

    def clean_notes(self):
        notes = self.cleaned_data["notes"]
        if LINK_RE.search(notes):
            raise forms.ValidationError(_("Please remove the links from your message."))
        return notes

    def clean_month(self):
        month = self.cleaned_data["month"]
        if month and not re.fullmatch(r"\d{4}-\d{2}", month):
            raise forms.ValidationError(_("Choose a month."))
        return month

    def clean(self):
        data = super().clean()
        journey = JOURNEYS_BY_SLUG.get(data.get("journey"))
        if not journey:
            return data
        if data.get("way") and data["way"] not in journey["ways"]:
            allowed = ", ".join(str(WAYS[w]["name"]) for w in journey["ways"])
            self.add_error("way", _("On this journey you can travel by: %(ways)s.") % {"ways": allowed})
        if data.get("duration") and data["duration"] not in journey["durations"]:
            self.add_error("duration", _("The 9-day trek is available for Sefar only."))
        return data

    def summary(self):
        """Readable lines for the email, in English for the owner."""
        d = self.cleaned_data
        journey = JOURNEYS_BY_SLUG[d["journey"]]
        stay = "Mix of both" if d["stay"] == "both" else STAYS[d["stay"]]["key"]
        return [
            ("Name", d["name"]),
            ("Email", d["email"]),
            ("Phone / WhatsApp", d["phone"] or "-"),
            ("Journey", journey["region"]),
            ("How", WAYS[d["way"]]["key"]),
            ("Stay", stay),
            ("Duration", f'{d["duration"]} exploration days'),
            ("Preferred month", d["month"] or "-"),
            ("Travellers", d["travellers"]),
            ("Algiers extension", "Yes" if d["algiers"] else "No"),
            ("Notes", d["notes"] or "-"),
        ]
