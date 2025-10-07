from django.urls import path
from news.views import NewsView, DetailNewsView, PatchNewsView

urlpatterns = [
    path("", NewsView.as_view(), name="NewsView"),
    path("<int:id>", PatchNewsView.as_view(), name="PatchNewsView"),
    path("detail/<int:id>", DetailNewsView.as_view(), name="DetailNewsView")
]
