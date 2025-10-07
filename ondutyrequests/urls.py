from django.urls import path
from ondutyrequests.views import (
    CompetitionsView,
    CompetitionView,
    NominationsView,
    WorkChange,
    OndutyJuryView,
    JuryFile,
    NominationFile,
    WorksView
)


urlpatterns = [    
    path('competitions', CompetitionsView.as_view(), name="CompetitionsView"),
    path('nominations/<int:id>/', NominationsView.as_view(), name="NominationsView"),
    path('works/<int:id>/', WorksView.as_view(), name="WorksView"),
    path('competition/<int:id>/', CompetitionView.as_view(), name="CompetitionView"),
    path('work/<int:id>/', WorkChange.as_view(), name="WorkChange"),
    path('juries/<int:id>/', OndutyJuryView.as_view(), name="OndutyJuryView"),
    path('jurydocs', JuryFile.as_view(), name="JuryFile"),
    path('nominationdocs', NominationFile.as_view(), name="NominationFile")

    
]