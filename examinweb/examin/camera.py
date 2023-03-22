import face_recognition
import cv2
import numpy as np
from .models import PassExam, Tracking
import datetime
from PIL import Image
import os
from examinweb import settings
import datetime
from django.core.files import File
from django.contrib import messages

# Reference
# Code FROM : https://pypi.org/project/face-recognition/ 

class VideoCamera(object):
    def __init__(self, request, id_exam):
        self.video = cv2.VideoCapture(0)
        
        self.candidat_image         = face_recognition.load_image_file(request.user.candidat.photo)
        self.candidat_face_encoding = face_recognition.face_encodings(self.candidat_image)[0]
        self.known_face_encodings   = [self.candidat_face_encoding]
        self.known_face_names       = [f"{request.user.first_name} {request.user.last_name}"]
        
        self.face_locations     = []
        self.face_encodings     = []
        self.face_names         = []
        self.process_this_frame = True
        self.passingExam = PassExam.objects.get(candidat=request.user.candidat, exam__id=id_exam)
        self.last_unknown_detected = None
        
        # Updating passingExam
        self.passingExam.device1 = True
        self.passingExam.save()
    
        
    
    def __del__(self):
        self.video.release()
        

    
    def get_frames(self):
        while True:
            success, frame = self.video.read()

            if self.process_this_frame:
                small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)

                # Convert the image from BGR color (which OpenCV uses) to RGB color (which face_recognition uses)
                rgb_small_frame = small_frame[:, :, ::-1]
                
                # Find all the faces and face encodings in the current frame of video
                face_locations = face_recognition.face_locations(rgb_small_frame)
                face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

                face_names = []
                
                for face_encoding in face_encodings:
                    # See if the face is a match for the known face(s)
                    matches = face_recognition.compare_faces(self.known_face_encodings, face_encoding)
                    name = "Unknown"

                    # # If a match was found in known_face_encodings, just use the first one.
                    # if True in matches:
                    #     first_match_index = matches.index(True)
                    #     name = known_face_names[first_match_index]

                    # Or instead, use the known face with the smallest distance to the new face
                    face_distances = face_recognition.face_distance(self.known_face_encodings, face_encoding)
                    best_match_index = np.argmin(face_distances)
                    if matches[best_match_index]:
                        name = self.known_face_names[best_match_index]
                    
                    face_names.append(name)

                #self.process_this_frame = not self.process_this_frame
            
            # Display the results
            for (top, right, bottom, left), name in zip(face_locations, face_names):
                # Scale back up face locations since the frame we detected in was scaled to 1/4 size
                top *= 4
                right *= 4
                bottom *= 4
                left *= 4

                # Draw a box around the face
                cv2.rectangle(frame, (left, top), (right, bottom), (0, 0, 255), 2)

                # Draw a label with a name below the face
                cv2.rectangle(frame, (left, bottom - 35), (right, bottom), (0, 0, 255), cv2.FILLED)
                font = cv2.FONT_HERSHEY_DUPLEX
                cv2.putText(frame, name, (left + 6, bottom - 6), font, 1.0, (255, 255, 255), 1)
                
                
                if name == 'Unknown':
                    # si une personne inconnue est détectée
                    if self.last_unknown_detected is None or (datetime.datetime.now() - self.last_unknown_detected).seconds > 60:
                        # si c'est la première fois qu'on la détecte, ou si ça fait plus d'une minute depuis la dernière détection
                        self.last_unknown_detected = datetime.datetime.now()
                        # Capture and save the image
                        pil_image = Image.fromarray(frame)
                        image_name = f"{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.jpeg"
                        image_path = os.path.join(settings.MEDIA_ROOT, "tracks", image_name)
                        pil_image.save(image_path)

                        # Save the tracking information to the database
                        if self.passingExam.isReady:
                            tracking = Tracking(trackType="Inconnue", message="Une personne inconnnue detectée", examing=self.passingExam)
                            tracking.file.save(image_name, File(open(image_path, "rb")))
                            tracking.save()
                        

                    
            
            ret, buffer = cv2.imencode('.jpeg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                    b'Content-type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        
                    