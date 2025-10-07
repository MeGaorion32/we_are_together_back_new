from django.urls import path, include
from competitionrequests.views import CompetitionRequestsView, PatchCompetitionRequestView, CompetitionRequestDetailView

urlpatterns = [
    path("", CompetitionRequestsView.as_view(), name="CompetitionRequestsView"),
    path("<int:id>", CompetitionRequestDetailView.as_view(), name="CompetitionRequestDetailView"),
    path("change/<int:id>/", PatchCompetitionRequestView.as_view(), name="PatchCompetitionRequestView"),
    path('rate/', include('rate.urls'))
]
