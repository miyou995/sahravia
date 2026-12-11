from django.http import Http404, HttpResponse
from django.shortcuts import redirect, render
from django.utils.translation import get_language, gettext
from django.views.decorators.http import require_GET

from . import content
from .forms import EnquiryForm
from .services import over_rate_limit, send_enquiry_email, turnstile_enabled, turnstile_ok


def _journey_context(journey):
    return {
        **journey,
        "ways_list": [content.WAYS[w] for w in journey["ways"]],
        "stays_list": [content.STAYS[s] for s in journey["stays"]],
    }


def home(request):
    return render(request, "pages/home.html", {
        "journeys": content.JOURNEYS,
        "ways": content.WAYS.values(),
    })


def journeys(request):
    return render(request, "pages/journeys.html", {
        "journeys": [_journey_context(j) for j in content.JOURNEYS],
        "season": content.SEASON,
    })


def journey_detail(request, slug):
    journey = content.JOURNEYS_BY_SLUG.get(slug)
    if journey is None:
        raise Http404
    return render(request, "pages/journey_detail.html", {
        "journey": _journey_context(journey),
        "others": [j for j in content.JOURNEYS if j["slug"] != slug],
        "season": content.SEASON,
        "included": content.INCLUDED,
        "excluded": content.EXCLUDED,
        "faq": content.FAQ[1:4],
    })


def ways_and_stays(request):
    usage = {key: [j for j in content.JOURNEYS if key in j["ways"]] for key in content.WAYS}
    return render(request, "pages/ways_and_stays.html", {
        "ways": [{**w, "journeys": usage[k]} for k, w in content.WAYS.items()],
        "stays": content.STAYS.values(),
    })


def algiers(request):
    return render(request, "pages/algiers.html")


def our_story(request):
    return render(request, "pages/our_story.html", {"steps": content.BOOKING_STEPS})


def travel_guide(request):
    return render(request, "pages/travel_guide.html", {
        "faq": content.FAQ,
        "season": content.SEASON,
        "included": content.INCLUDED,
        "excluded": content.EXCLUDED,
        "steps": content.BOOKING_STEPS,
    })


def _initial_from_query(params):
    """Pre-fill the form from links such as ?journey=sefar&algiers=1."""
    journey = content.JOURNEYS_BY_SLUG.get(params.get("journey"), content.JOURNEYS[0])
    way = params.get("way")
    duration = params.get("duration")
    return {
        "journey": journey["slug"],
        "way": way if way in journey["ways"] else journey["ways"][0],
        "stay": journey["stays"][0],
        "duration": duration if duration in journey["durations"] else journey["durations"][0],
        "algiers": params.get("algiers") == "1",
    }


def enquire(request):
    if request.method == "POST":
        form = EnquiryForm(request.POST)
        if form.is_valid():
            if form.is_spam() or over_rate_limit(request):
                return redirect("website:enquiry_sent")
            if turnstile_ok(request):
                send_enquiry_email(form, get_language())
                return redirect("website:enquiry_sent")
            form.add_error(None, gettext("Please confirm you are not a robot and send the form again."))
    else:
        form = EnquiryForm(initial=_initial_from_query(request.GET))
    return render(request, "pages/enquire.html", {
        "form": form,
        "journeys": content.JOURNEYS,
        "turnstile": turnstile_enabled(),
        "rules": {j["slug"]: {"ways": j["ways"], "durations": j["durations"]} for j in content.JOURNEYS},
    })


def enquiry_sent(request):
    return render(request, "pages/enquiry_sent.html")


def legal(request):
    return render(request, "pages/legal.html")


@require_GET
def robots_txt(request):
    sitemap = request.build_absolute_uri("/sitemap.xml")
    return HttpResponse(f"User-agent: *\nAllow: /\n\nSitemap: {sitemap}\n", content_type="text/plain")
