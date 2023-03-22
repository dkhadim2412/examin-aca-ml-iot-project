from django.urls import path
from presentations import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about', views.about, name='about'),
    path('tutoriel', views.tutoriel, name='tutoriel')
]