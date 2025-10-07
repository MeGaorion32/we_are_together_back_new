from django.urls import path
from info.views import InfoView, InfoPatch

urlpatterns = [
    path("", InfoView.as_view(), name="InfoView"),
    path("<int:id>", InfoPatch.as_view(), name="InfoPatch")
]
