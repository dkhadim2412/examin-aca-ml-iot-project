from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.core.exceptions import ObjectDoesNotExist
from django.contrib.auth import login,authenticate, logout
from django.contrib import messages
from .models import Candidat, Organisateur
from django.db import transaction
from django.contrib.auth.decorators import user_passes_test, login_required
from examin.views import check_if_user_is_candidat
import face_recognition


def signup(request):
    """
    Page pour l'inscription des utilisateurs
    """
    return render(request, 'accounts/signup.html')

@transaction.atomic
def signup_candidat(request):
    if request.method == "POST":
        firstName = request.POST["firstName"]
        lastName  = request.POST["lastName"]
        username  = request.POST["username"]
        email     = request.POST["email"] 
        password  = request.POST["password"]
        
        try:
            with transaction.atomic():
                user = User()
                user.first_name = firstName
                user.last_name  = lastName
                user.username   = username
                user.email      = email 
                user.set_password(password)
                user.save()
                
                candidat = Candidat()
                candidat.user = user
                candidat.save()
                
                messages.success(request, "Votre compte a été créé avec succès !")
                return redirect("signin")
        except Exception as e:
            print(e)
            messages.success(request, "Une erreur s'est produite. Veuillez réessayer s'il vous plaît !")
    return render(request, 'accounts/signup.html')


@transaction.atomic
def signup_organisateur(request):
    if request.method == "POST":
        username    = request.POST["username"]
        password    = request.POST["password"]
        description = request.POST["description"]
        name        = request.POST["name"]
        try:
            with transaction.atomic():
                user = User()
                user.username = username
                user.first_name = name
                user.set_password(password)
                user.save()
                
                org = Organisateur()
                org.name = name
                org.user = user
                org.description = description
                org.logo = request.FILES["logo"]
                org.save()
                
                messages.success(request, "Votre compte pour l'organisme a été créé avec succès !")
                return redirect("signin")
        except Exception as e:
            print(e)
            messages.error(request, "Une erreur s'est produite. Veuillez réessayer s'il vous plaît !")
    return render(request, 'accounts/signup.html')


def signin(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        try:
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.info(request,"Bienvenue ou bon retour sur EXAM'IN !")
                try:
                    if user.candidat is not None:
                        if user.candidat.identified: 
                            return redirect("home_candidat")
                        else:
                            messages.info(request, "Vous n'avez pas téléchargé une photo pour votre compte !")
                            return request("profile")
                except:
                    try:
                        if user.organisateur is not None:
                            return redirect("home_organisateur")
                    except:
                        return redirect("home")
            else:
                messages.error(request, "Le mot de passe saisi est incorrect. Veuillez réessayer !")
        except ObjectDoesNotExist:
            messages.error(request, "Nom d'utilisateur ou mot de passe incorrect !")  
              
    return render(request, 'accounts/signin.html')


def signout(request):
    logout(request)
    return redirect('home')

def upload_image(request):
    if request.method == "POST":
        try:
            photo = request.FILES["photo"]
            image = face_recognition.load_image_file(photo)
            face_locations = face_recognition.face_locations(image)
            print(face_locations)
            
            if len(face_locations) <= 0:
                messages.info(request, 'Il n\'y a pas de visage dans l\'image fournie, veuillez sélectionner une autre image.')  
            elif len(face_locations) > 1:
                messages.info(request, 'Il y a plusieurs visages dans l\'image fournie, veuillez sélectionner une autre image.')
            else:
                candidat = Candidat.objects.get(user=request.user)
                candidat.photo = photo
                candidat.identified = True
                candidat.save()
                messages.info(request, "C\'est une image parfaite et vous avez mis à jour votre profil avec succès !")
            
        except Exception as e:
            print(e)
            messages.error(request, "Une erreur s'est produite. Veuillez réessayer !")
    
    return redirect("profile")

@login_required
@user_passes_test(check_if_user_is_candidat)
def profile(request):
    if request.method == "POST":
        firstName = request.POST['firstName']
        lastName  = request.POST['lastName']
        email     = request.POST['email']
        
        user = request.user
        user.first_name = firstName
        user.last_name  = lastName
        user.email      = email
        
        user.save()
        
        messages.success(request, 'Vous avez mis à jour les informations de votre compte !')
    return render(request, 'accounts/profile.html')