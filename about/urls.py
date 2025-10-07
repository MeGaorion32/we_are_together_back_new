from django.urls import path

from about.views import AboutView, PostAbout, ChangeAbout, AboutViewById


urlpatterns = [
    path("", AboutView.as_view(), name="AboutView"),
    path("<int:id>/detail", AboutViewById.as_view(), name="AboutViewById"), 
    path("create/", PostAbout.as_view(), name="PostAbout"),
    path("<int:id>/", ChangeAbout.as_view(), name="ChangeAbout"), 
]

