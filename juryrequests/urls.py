from django.urls import path
from .views import CompetitionsView, NominationsView, NominationDetailView, WorkDetailView, WorkCriterions, WorkRateView, JuryWorksView

urlpatterns = [
    path('competitions', CompetitionsView.as_view(), name="CompetitionsView"),
    path('nominations/<int:id>', NominationsView.as_view(), name="NominationsView"),
    path('works/<int:id>', JuryWorksView.as_view(), name="JuryWorksView"),
    path('nomination/<int:id>', NominationDetailView.as_view(), name="NominationDetailView"),
    path('work/<int:id>', WorkDetailView.as_view(), name="WorkDetailView"),
    path('work/<int:id>/criterions', WorkCriterions.as_view(), name="WorkCriterions"),
    path('rate-work', WorkRateView.as_view(), name="WorkRateView")

]