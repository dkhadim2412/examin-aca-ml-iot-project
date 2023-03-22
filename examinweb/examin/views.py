from django.shortcuts import render, redirect, get_object_or_404
from django.http.response import StreamingHttpResponse, JsonResponse
from django.contrib.auth.decorators import user_passes_test, login_required
from .camera import VideoCamera
from .models import Exam, Question, PassExam, Tracking
from django.contrib import messages
from django.contrib.auth.models import User
from threading import Thread
from .audio import speech_recognition_view
from django.http import JsonResponse


def check_if_user_is_candidat(user):
    try:
        if user.candidat is not None:
            return True
    except:
        return False

def check_if_user_is_organisateur(user):
    try:
        if user.organisateur is not None:
            return True
    except:
        return False


@login_required
@user_passes_test(check_if_user_is_candidat)
def home_candidat(request):
    exams = Exam.objects.filter(candidats__in=[request.user.candidat], published=True)
    if hasattr(request, 'stop_thread'):
        request.stop_thread = True
        
    context = {
        'exams': exams
    }
    return render(request, 'examin/home-candidat.html', context=context)


@login_required
@user_passes_test(check_if_user_is_organisateur)
def home_organisateur(request):
    exams = Exam.objects.filter(organisateur = request.user.organisateur)
    context = {
        'exams': exams
    }
    return render(request, 'examin/home-org.html', context=context)


@login_required
@user_passes_test(check_if_user_is_organisateur)
def new_exam(request):
    if request.method == "POST":
        try:
            title          = request.POST["title"]
            description    = request.POST["description"]
            questionNumber = request.POST["questionNumber"]
            totalMarks     = request.POST["totalMarks"]
            timeLimitMin   = request.POST["timeLimitMin"]
            organisateur   = request.user.organisateur
            
            exam = Exam()
            exam.title = title
            exam.description = description
            exam.questionNumber = questionNumber
            exam.totalMarks = totalMarks
            exam.timeLimitMin = timeLimitMin
            exam.organisateur = organisateur
            
            exam.save()
            
            messages.success(request, "Vous avez mis en ligne avec succès un nouvel examen !")
            return redirect("add_question", id_exam=exam.pk)
            
        except Exception as e:
            print(e)
            messages.error(request, "Une erreur s'est produite. Veuillez réessayer s'il vous plait !")
        
    return render(request, 'examin/new-exam.html')


@login_required
@user_passes_test(check_if_user_is_organisateur)
def addQuestion(request, id_exam):
    exam = get_object_or_404(Exam, pk=id_exam)
    questions = Question.objects.filter(exam=exam)
    if request.method == "POST":
        questionContent    = request.POST["question"]
        option1     = request.POST["option1"]
        option2     = request.POST["option2"]
        option3     = request.POST["option3"]
        option4     = request.POST["option4"]
        response    = request.POST["response"]
        marks       = request.POST["marks"]
        
        if len(questions) < exam.questionNumber:
            question = Question()
            question.exam             =  exam
            question.questionContent  =  questionContent
            question.option1          =  option1
            question.option2          =  option2
            question.option3          =  option3
            question.option4          =  option4
            question.response         =  response
            question.marks            =  marks  
            
            question.save()

            messages.success(request, "Vous venez d'ajouter une nouvelle question avec succès !")
        else:
            messages.error(request, "Vous ne pouvez plus ajouter une nouvelle question !")
            
        return redirect("add_question", id_exam=id_exam)
    
    context = {
        'exam': exam,
        'questions': len(questions)
    }
    return render(request, "examin/add-question.html", context=context)

@login_required
@user_passes_test(check_if_user_is_candidat)
def start_exam(request, id_exam):
    exam = get_object_or_404(Exam, pk=id_exam)
    startedExam = {}
    
    try:
        startedExam = PassExam.objects.get(exam=exam, candidat=request.user.candidat)
        if startedExam.done:
            return redirect('result', id_pass_exam=startedExam.id)
        else:
            messages.info(request, "Vous avez une fois commencé l'examen. Veuillez continuer !")
    except PassExam.DoesNotExist:
        passingExam = PassExam()
        passingExam.exam = exam
        passingExam.candidat = request.user.candidat
        passingExam.save()
        messages.info(request, "Veuillez configurer votre environnement pour commencer l'examen !")
        startedExam = passingExam
    
    t = Thread(target=speech_recognition_view, args=(request, startedExam))
    t.start()
    request.stop_thread = False
    
    context = {
        'exam': exam,
        'startedExam': startedExam
    }
    response = render(request, 'examin/examing.html', context=context)
    response.set_cookie('id_exam', exam.id)
    return response

@login_required
def loadQuestion(request):
    if request.COOKIES.get('id_exam') is not None:
        id_exam = request.COOKIES.get('id_exam')
        questions = Question.objects.order_by('?').filter(exam__id=id_exam)
        all_questions = []
        for q in questions: 
            all_questions.append({
                'id': q.id,  
                'question': str(q.questionContent),
                'choices': [q.option1, q.option2, q.option3, q.option4]
            })
        context = {
            'questions': all_questions
        }
        return JsonResponse(context)

@login_required
@user_passes_test(check_if_user_is_candidat)
def endExam(request):
    if request.method == "POST":
        if request.COOKIES.get('id_exam') is not None:
            post_data = request.POST
            id_exam = request.COOKIES.get('id_exam')
            exam = Exam.objects.get(id=id_exam)
            passExam = PassExam.objects.get(exam=exam, candidat=request.user.candidat)
            score = 0
            for key in post_data.keys():
                if key.startswith("question_"):
                    question_id = int(key.split("_")[1])
                    reponse = post_data.get(key)
                    question = Question.objects.get(id=question_id)
                    if reponse == question.get_correct_answer():
                        score = score + question.marks
            
            passExam.score = score
            passExam.done = True
            passExam.save()
            
            return redirect('result', id_pass_exam=passExam.id)
                    
    return render(request, 'examin/examing.html')

@login_required
@user_passes_test(check_if_user_is_candidat)
def showResult(request, id_pass_exam):
    passExam = get_object_or_404(PassExam, id=id_pass_exam)
    context = {
        'passExam': passExam
    }
    return render(request, 'examin/result.html', context=context)
    
@login_required
@user_passes_test(check_if_user_is_organisateur)
def exam_candidats(request, id_exam):
    exam = Exam.objects.get(id=id_exam)
    pass_exams = PassExam.objects.filter(exam=exam, done=True)
    candidats = []
    for pass_exam in pass_exams:
        candidat = {
            'id': pass_exam.id,
            'first_name': pass_exam.candidat.user.first_name,
            'last_name': pass_exam.candidat.user.last_name,
            'score': pass_exam.score,
            'date': pass_exam.completed
        }
        candidats.append(candidat)
    context = {'candidats': candidats}
    return render(request, 'examin/prev-result.html', context)

@login_required
@user_passes_test(check_if_user_is_organisateur)
def getAllTracks(request, id_pass_exam):
    passExam = get_object_or_404(PassExam, id=id_pass_exam)
    tracks = Tracking.objects.filter(examing=passExam)
    context = {
        'passExam': passExam,
        'tracks': tracks
    }
    return render(request, 'examin/tracks.html', context=context)

@login_required
@user_passes_test(check_if_user_is_candidat)
def check_environment_exam(request):
    if request.COOKIES.get('id_exam') is not None:
        id_exam = request.COOKIES.get('id_exam')
        passExam = PassExam.objects.get(exam__id=id_exam, candidat=request.user.candidat)
        ready = passExam.isReady()
        devices = [
            {'name': 'device1', 'label': 'Ordinateur', 'connected': passExam.device1},
            {'name': 'device3', 'label': 'Smartphone 1 (Front)', 'connected': passExam.device3},
            {'name': 'device2', 'label': 'Smartphone 2 (Hand)', 'connected': passExam.device2}
        ]
        context = {
            'ready': ready,
            'devices': devices
        }
        return JsonResponse(context)


@login_required
@user_passes_test(check_if_user_is_candidat)
def get_latest_trackings(request):
    if request.COOKIES.get('id_exam') is not None:
        id_exam = request.COOKIES.get('id_exam')
        passExam = PassExam.objects.get(exam__id=id_exam, candidat=request.user.candidat)
        latest_trackings = Tracking.objects.filter(examing=passExam)
        data = {'trackings': []}
        for tracking in latest_trackings:
            data['trackings'].append({
                'trackType': tracking.trackType,
                'message': tracking.message,
                'added': tracking.added.strftime('%H:%M')
            })
        return JsonResponse(data)


@login_required 
@user_passes_test(check_if_user_is_organisateur)
def exam_details(request, id_exam):
    exam = get_object_or_404(Exam, pk=id_exam)
    questions = Question.objects.filter(exam=exam)
    context = {
        'exam': exam,
        'questions': questions
    }
    return render(request, "examin/exam-details.html", context=context)
     
     
@login_required     
@user_passes_test(check_if_user_is_organisateur)
def publish_exam(request, id_exam):
    exam =  get_object_or_404(Exam, pk=id_exam)
    questions = Question.objects.filter(exam=exam)
    if len(questions) != exam.questionNumber:
        messages.info(request, "L'examen n'est pas complet. Veuillez ajouter l'ensemble des questions !")
    else:
        exam.published = True
        exam.save()
        messages.success(request, "Vous avez mis en ligne avec succès l'examen ajouté !")
    return redirect("exam_details", id_exam=id_exam)


@login_required
@user_passes_test(check_if_user_is_organisateur)
def add_candidat(request, id_exam):
    print(id_exam)
    exam = get_object_or_404(Exam,id=id_exam)
    if request.method == "POST":
        email = request.POST["email"]
        try:
            user = User.objects.get(email = email)
            try:
                if user.candidat is not None:
                    candidat = user.candidat
                    if not exam.candidats.filter(id=candidat.id).exists():
                        exam.candidats.add(candidat)
                        exam.save()
                        messages.success(request, f"Vous avez ajouté le candidat {candidat.user.first_name} {candidat.user.first_name} avec succès !")
                    else:
                        messages.info(request, "Le candidat est déja ajouté pour l'examen !")
            except:
                messages.info(request, "L'utilisateur n'est pas un candidat. Veuillez ajouter des candidats uniquement !")
        except Exception as e:
            print(e)
            messages.info(request, "Le mail que vous n'avez mis ne correspond pas à aucun utilisateur !")
            
    return redirect("exam_details", id_exam=id_exam)


@login_required
@user_passes_test(check_if_user_is_organisateur)
def delete_exam(request, id_exam):
    exam = get_object_or_404(Exam, id=id_exam)
    exam.delete()
    messages.success(request, "Vous avez supprimé un examen avec succès !")
    return redirect("home_organisateur")
            

def video_feed(request, id_exam):
	return StreamingHttpResponse(VideoCamera(request, id_exam).get_frames(),
					content_type='multipart/x-mixed-replace; boundary=frame')
