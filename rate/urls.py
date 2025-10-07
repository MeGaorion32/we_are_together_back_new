from django.urls import path
from rate.views import RateView, RatePatch

urlpatterns = [
    path("", RateView.as_view(), name="RateView"),
    path("<int:id>/", RatePatch.as_view(), name="RatePatch")
]
