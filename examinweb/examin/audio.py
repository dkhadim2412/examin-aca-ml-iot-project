import speech_recognition as sr
from .models import Tracking

def speech_recognition_view(request, startedExam):
    r = sr.Recognizer()
    stop_thread = False
        
    while not stop_thread:
        
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source, duration=0.5)
            
            audio = r.listen(source)
        
            try:
                text = r.recognize_google(audio)
                print("You said: ", text)
                if text:
                    Tracking.objects.create(trackType="Parole", message="Son relatif à l'examen detecté", examing=startedExam, content=text)
            except sr.UnknownValueError:
                print("Could not understand audio")
            except sr.RequestError as e:
                print("Could not request results from Google Speech Recognition service; {0}".format(e))