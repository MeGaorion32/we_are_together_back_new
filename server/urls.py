"""server URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf.urls import include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/users/', include('user.urls')),
    path('api/v1/chat/', include('chat.urls')),
    path('api/v1/competition/', include('competition.urls')),
    path('api/v1/works/', include('competitionrequests.urls')),
    path('api/v1/document/', include('document.urls')),
    path('api/v1/rate/', include('rate.urls')),    
    path('api/v1/info/', include('info.urls')),
    path('api/v1/support/', include('support.urls')),
    path('api/v1/news/', include('news.urls')),
    path('api/v1/comments/', include('comments.urls')),
    path('api/v1/admin/', include('adminrequests.urls')),
    path('api/v1/onduty/', include('ondutyrequests.urls')),
    path('api/v1/jury/', include('juryrequests.urls')),
    path('api/v1/about/', include('about.urls')),
    path('api/v1/novgorod/', include('novgorod.urls')),
    path('api/v1/contacts/', include('contacts.urls')),
    path('api/v1/upload/', include('uploadrequests.urls')),

] 

urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)
urlpatterns += static(settings.STATIC_URL,
                          document_root=settings.STATIC_ROOT)
