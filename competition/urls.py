from django.urls import path
from competition.views import (
    CompetitionsView,
    CompetitionView,
    CompetitionWorksView,
    WorksView,
    WorkView,
    WorkImgsView,
    WorkVideosView,
    WorkTextsView,
    WorkDocsView,
    WorkOtherUsersView,
    UserWorkView,
    FiltersView,
    WorkRateView,
    CompetitionAllInfoView,
    CompetitionNominationsView,
    SendEmail

)


urlpatterns = [
    path('', CompetitionsView.as_view(), name="Список конкурсов"),    
    # path('', CompetitionsView.as_view(), name="Список конкурсов"),
    path('imgs', WorkImgsView.as_view(), name="WorkImgsView"),  
    path('videos', WorkVideosView.as_view(), name="WorkVideosView"),
    path('otheruser', WorkOtherUsersView.as_view(), name="WorkOtherUsersView"),  
    path('docs', WorkDocsView.as_view(), name="WorkDocsView"),  
    path('texts', WorkTextsView.as_view(), name="WorkTextsView"),    
    path('<int:id>', CompetitionView.as_view(), name="Конкурс по id"),
    path('works/<int:id>', CompetitionWorksView.as_view(), name="Работы конкурса"),
    path('sendemail', SendEmail.as_view(), name="Отправка письмо пользователю"),
    path('nominations/<int:id>', CompetitionNominationsView.as_view(), name="Номинации конкурса"),
    path('allinfo/<int:id>', CompetitionAllInfoView.as_view(), name="Полная информация о конкурсе"),
    path('works', WorksView.as_view(), name="Список работ"),
    path('work/<int:id>', WorkView.as_view(), name="Работа по id"),
    path('work/user', UserWorkView.as_view(), name="Работа пользователя по id"),
    path('filters', FiltersView.as_view(), name="FiltersView"),
    path('rate', WorkRateView.as_view(), name='WorkRateView')
]
