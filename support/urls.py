from rest_framework.urls import path
from support.views import SupportView, SupportDetailView




urlpatterns = [    
    path('', SupportView.as_view(), name="SupportView"),
    path('<int:id>', SupportDetailView.as_view(), name="SupportDetailView"),
    
    
    
]
