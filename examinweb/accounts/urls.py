from django.urls import path
from accounts import views

urlpatterns = [
    path('signup', views.signup, name='signup'),
    path('signin', views.signin, name='signin'),
    path('signup_candidat', views.signup_candidat, name="signup_candidat"),
    path('signup_organisateur', views.signup_organisateur, name="signup_organisateur"),
    path('deconnexion', views.signout, name='deconnexion'),
    path('profile', views.profile, name='profile'),
    path('upload_photo', views.upload_image, name='upload_photo')
]
