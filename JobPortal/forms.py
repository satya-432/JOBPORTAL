from django.forms import ModelForm
from .models import Candidate

class ApplyForm(ModelForm):
    class Meta:
        model = Candidate
        fields = "__all__"
