from django.urls import path
from examin import views
from .consumers import ConsumerAccelerometer, ConsumerCameraSmartphone

urlpatterns = [
    path('home', views.home_candidat, name='home_candidat'),
    path('exams', views.home_organisateur, name='home_organisateur'),
    path('exams/<int:id_exam>', views.exam_details, name='exam_details'),
    path('examing/<int:id_exam>', views.start_exam, name='examing'),
    path('new+exam', views.new_exam, name='new_exam'),
    path('new+exam/exam/<int:id_exam>', views.addQuestion, name='add_question'),
    path('publish/<int:id_exam>', views.publish_exam, name='publish_exam'),
    path('add+candidat/<int:id_exam>', views.add_candidat, name='add_candidat'),
    path('delete+exam/<int:id_exam>', views.delete_exam, name='delete_exam'),
    path('tracking', views.get_latest_trackings, name='all_trackings'),
    path('check+environment', views.check_environment_exam, name='check_environment'),
    path('camera1/<int:id_exam>', views.video_feed, name='camera1'),
    path('questions', views.loadQuestion, name="questions"),
    path('sending+exam', views.endExam, name="finish_exam"),
    path('exam/prev/<int:id_exam>', views.exam_candidats, name='exam_candidats'),
    path('exam/result/<int:id_pass_exam>', views.showResult, name='result'),
    path('exam/tracks/<int:id_pass_exam>', views.getAllTracks, name='details_tracks'),
    
    # -- REST
    path('accelerometer', ConsumerAccelerometer.as_view()),
    path('camera2', ConsumerCameraSmartphone.as_view())
]
