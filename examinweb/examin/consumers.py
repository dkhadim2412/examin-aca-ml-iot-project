from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Tracking, PassExam, Exam
from django.contrib.auth.models import User


class ConsumerAccelerometer(APIView):
    def post(self, request, format=None):
        username = request.data['username']
        idExam   = request.data['idExam']
        x        = request.data['x']
        y        = request.data['y']
        z        = request.data['z']
        exam = Exam.objects.get(id=idExam)
        user = User.objects.get(username=username)
        passExam = PassExam.objects.get(exam=exam, candidat=user.candidat)
        passExam.device2 = True
        passExam.save()
        
        # Traitement des donnees accelerometres 
        # Utilisons d'un modele Machine Learning Dump with Pickle
        
        # ICI
        
        # Testons un exemple
        if x+y+z >= 10 or x+y+z <= -10:
            Tracking.objects.create(trackType="Déplacement", message="Mouvement des bras suspect a été détecté", examing=passExam)
        
        return Response({'message': 'OK'}, status=status.HTTP_200_OK)
    

class ConsumerCameraSmartphone(APIView):
    def post(self, request, format=None):
        username = request.data['username']
        idExam   = request.data['idExam']
        
        exam = Exam.objects.get(id=idExam)
        user = User.objects.get(username=username)
        passExam = PassExam.objects.get(exam=exam, candidat=user.candidat)
        passExam.device3 = True
        passExam.save()
        
        # Traitement des donnees de la camera ici
        
        
        return Response({'message': 'OK'}, status=status.HTTP_200_OK)