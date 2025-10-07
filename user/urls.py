from django.urls import path
from rest_framework.authtoken import views
from .views import (
    UsersView, 
    UserView, 
    MeView,
    AdminJuryView,
    AdminJuryDetailView,
    AdminOndutyView,
    AdminOndutyDetailView
    )

urlpatterns = [
    path('', UsersView.as_view(), name="UsersView"),
    path('me/', MeView.as_view(), name="MeView"),
    path('<int:id>/', UserView.as_view(), name="UserView"),
]

urlpatterns += [
    path('login/', views.ObtainAuthToken.as_view(), name="LoginView")
]

urlpatterns += [
    path('jury', AdminJuryView.as_view(), name="AdminJuryView"),
    path('jury/<int:id>', AdminJuryDetailView.as_view(), name="AdminJuryDetailView"),    
    path('onduty/', AdminOndutyView.as_view(), name="AdminOndutyView"),
    path('onduty/<int:id>', AdminOndutyDetailView.as_view(), name="AdminOndutyDetailView")
]

