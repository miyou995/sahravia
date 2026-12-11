from django.urls import path

from . import views

app_name = "website"
urlpatterns = [
    path("", views.home, name="home"),
    path("journeys/", views.journeys, name="journeys"),
    path("journeys/<slug:slug>/", views.journey_detail, name="journey"),
    path("ways-and-stays/", views.ways_and_stays, name="ways_and_stays"),
    path("algiers/", views.algiers, name="algiers"),
    path("our-story/", views.our_story, name="our_story"),
    path("travel-guide/", views.travel_guide, name="travel_guide"),
    path("enquire/", views.enquire, name="enquire"),
    path("enquire/sent/", views.enquiry_sent, name="enquiry_sent"),
    path("legal/", views.legal, name="legal"),
]
