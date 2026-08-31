from django.urls import path
from . import views


urlpatterns = [
    path(
        "",
        views.accueil,
        name="accueil"
    ),

    path(
        "section/<path:section_name>/",
        views.section,
        name="section"
    ),

    path(
        "video/<path:section_name>/<path:video_name>/",
        views.video,
        name="video"
    ),


]