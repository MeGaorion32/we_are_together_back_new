from django.urls import path

from novgorod.views import NovgorodView, NovgorodViewById, PostNovgorod, ChangeNovgorod


urlpatterns = [
    path("", NovgorodView.as_view(), name="NovgorodView"),
    path("<int:id>/detail", NovgorodViewById.as_view(), name="NovgorodViewById"), 
    path("create/", PostNovgorod.as_view(), name="PostNovgorod"),
    path("<int:id>/", ChangeNovgorod.as_view(), name="ChangeNovgorod"), 
]

