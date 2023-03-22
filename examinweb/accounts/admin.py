from django.contrib import admin
from .models import Candidat, Organisateur

class CandidatAdmin(admin.ModelAdmin):
    pass

class OrganisateurAdmin(admin.ModelAdmin):
    pass


admin.site.register(Organisateur, OrganisateurAdmin)
admin.site.register(Candidat, CandidatAdmin)
