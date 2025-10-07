from django.urls import path
from .views import (
    CompetitionsView, 
    UsersView, 
    CompetitionView, 
    NominationView, 
    CriterionView, 
    AdminCompetitionsView, 
    JuryFile,
    UserFiles,
    GetComments,
    PatchComment,
    AdminWorksView,
    AdminWorksDownload,
    AdminWorksDownloadWithOther,
    CompetitionRatingsView,
    AllJuriesView,
    CompetitionJuriesView
    )

urlpatterns = [
    path('competitions', CompetitionsView.as_view(), name="Все конкурсы"),
    path('competitions/detail', AdminCompetitionsView.as_view(), name="Список конкурсов админа"),
    path('competitions/<int:id>', CompetitionView.as_view(), name="Конкурс по id"),
    path('users', UsersView.as_view(), name="Юзеры по ролям"),
    path('nominations/<int:id>', NominationView.as_view(), name="Номинация по id"),
    path('criterions/<int:id>', CriterionView.as_view(), name="Критерий по id"),
    path('jurydocs', JuryFile.as_view(), name="JuryFile"),
    path('userdocs', UserFiles.as_view(), name="UserFiles"),
    path('comments', GetComments.as_view(), name="GetComments"),
    path('comments/<int:id>', PatchComment.as_view(), name="PatchComment"),
    path('workreestr', AdminWorksView.as_view(), name="AdminWorksView"),
    path('worksdownload', AdminWorksDownload.as_view(), name="AdminWorksDownload"),
    path('worksdownloadother', AdminWorksDownloadWithOther.as_view(), name="AdminWorksDownloadWithOther"),
    path('competition/rating/download/<int:id>', CompetitionRatingsView.as_view(), name="CompetitionRatingsView"), 
    path('juries', AllJuriesView.as_view(), name="AllJuriesView"), 
    path('competition/juries/<int:id>', CompetitionJuriesView.as_view(), name="CompetitionJuriesView"),    

]
