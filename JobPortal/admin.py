from django.contrib import admin
from .models import Company, Candidate, Application

admin.site.register(Company)
admin.site.register(Candidate)
admin.site.register(Application)
