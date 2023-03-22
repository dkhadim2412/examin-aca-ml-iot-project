from django.contrib import admin
from .models import Exam, Question, PassExam, Tracking


class ExamAdmin(admin.ModelAdmin):
    pass

class QuestionAdmin(admin.ModelAdmin):
    pass

class PassExamAdmin(admin.ModelAdmin):
    pass

class TrackingAdmin(admin.ModelAdmin):
    pass


admin.site.register(Exam, ExamAdmin)
admin.site.register(Question, QuestionAdmin)
admin.site.register(PassExam, PassExamAdmin)
admin.site.register(Tracking, TrackingAdmin)
