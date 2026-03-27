"""
URL configuration for alumni_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from alumni import views
from alumni.views import delete_alumni
from alumni.views import edit_alumni
from django.conf import settings
from django.conf.urls.static import static

          

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home),
    path('register/', views.register),
    path('login/', views.login),
    path('alumni/', views.alumni),
    path('delete/<int:id>/', delete_alumni),
    path('edit/<int:id>/', edit_alumni),
    path('login/', views.login),
    path('profile/<int:id>/', views.profile),
    path('inbox/',views.inbox),
    path('chat/<str:name>/',views.chat),
    path('working/', views.working),
    
    

]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
