from django.db import models
from accounts.models import Candidat, Organisateur
import qrcode
from PIL import Image
from qrcode.image.pil import PilImage
from io import BytesIO
from django.core.files import File
import json
import random


class Exam(models.Model):
    title          = models.CharField(max_length=300, null=False, unique=True)
    description    = models.TextField()
    questionNumber = models.PositiveIntegerField()
    totalMarks     = models.PositiveIntegerField()
    created        = models.DateTimeField(auto_now_add=True)
    updated        = models.DateTimeField(auto_now=True)
    timeLimitMin   = models.PositiveIntegerField(default=90)
    organisateur   = models.ForeignKey(Organisateur, on_delete=models.CASCADE)
    candidats      = models.ManyToManyField(Candidat)
    published      = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title
    
    def getTotalCandidats(self):
        return self.candidats.count()
    

class Question(models.Model):
    options = (
        ('Option1', 'Option1'),
        ('Option2', 'Option2'),
        ('Option3', 'Option3'),
        ('Option4', 'Option4')
    )
    exam            = models.ForeignKey(Exam, on_delete=models.CASCADE)
    questionContent = models.TextField()
    marks           = models.PositiveIntegerField()
    option1         = models.CharField(max_length=300)
    option2         = models.CharField(max_length=300)
    option3         = models.CharField(max_length=300)
    option4         = models.CharField(max_length=300)
    response        = models.CharField(max_length=300, choices=options)
    
    def __str__(self) -> str:
        return self.questionContent
    
    def get_correct_answer(self):
        if self.response == 'Option1':
            return self.option1
        elif self.response == 'Option2':
            return self.option2
        elif self.response == 'Option3':
            return self.option3
        elif self.response == 'Option4':
            return self.option4
        else:
            return None
    
class PassExam(models.Model):
    candidat    = models.ForeignKey(Candidat, on_delete=models.CASCADE)
    exam        = models.ForeignKey(Exam, on_delete=models.CASCADE)
    inited      = models.DateTimeField(auto_now_add=True)
    completed   = models.DateTimeField(auto_now=True)
    device1     = models.BooleanField(default=False)
    device2     = models.BooleanField(default=False)
    device3     = models.BooleanField(default=False)
    score       = models.PositiveIntegerField(blank=True, default=0)
    qrcode      = models.ImageField(upload_to='exams/', blank=True)
    done        = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.candidat.user.first_name} {self.candidat.user.last_name} - {self.exam.title}"
 
    def isReady(self):
        if self.device1 and self.device2 and self.device3:
            return True
        else:
            return False
        
    def save(self, *args, **kwargs):
        info = {
            'username': self.candidat.user.username,
            'name': f"{self.candidat.user.first_name} {self.candidat.user.last_name}",
            'id_exam': str(self.exam.id),
            'exam': self.exam.title,
            'organisateur': self.exam.organisateur.name,
        }
        data = json.dumps(info)
        qr = qrcode.QRCode(box_size=10, border=4)
        qr.add_data(data)
        qr.make(fit=True)
        img = qr.make_image(fill_color='black', back_color='white', image_factory=PilImage)
        # Convert the white background to transparent
        img = img.convert('RGBA')
        datas = img.getdata()
        newData = []
        for item in datas:
            if item[0] == 255 and item[1] == 255 and item[2] == 255:
                newData.append((255, 255, 255, 0))
            else:
                newData.append(item)
        img.putdata(newData)
        img = img.resize((310, 310), resample=Image.LANCZOS)
        buffer = BytesIO()
        img.save(buffer, "PNG")
        self.qrcode.save(f'image{random.randint(0, 9999)}', File(buffer), save=False)
        super().save(*args, **kwargs) 
        

   
class Tracking(models.Model):
    trackType   = models.CharField(max_length=200)
    message     = models.CharField(max_length=300)
    content     = models.TextField(blank=True)
    file        = models.FileField(upload_to="tracks/", blank=True)
    examing     = models.ForeignKey(PassExam, on_delete=models.CASCADE)
    added       = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.trackType
        
    
    