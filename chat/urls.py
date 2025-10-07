from django.urls import path
from .views import RoomsView
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('rooms/', RoomsView.as_view(), name="RoomsView"),
    path('<str:room_name>/', views.room, name='room'),
]