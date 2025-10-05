from django.db import models
from django.contrib.auth.models import User

# Company / Job Posting
class Company(models.Model):
    user = models.OneToOneField(User, null=True, on_delete=models.CASCADE)
    name = models.CharField(max_length=200, null=True)
    position = models.CharField(max_length=200, null=True)
    description = models.TextField(null=True)
    salary = models.IntegerField(null=True)
    experience = models.IntegerField(null=True)
    location = models.CharField(max_length=200, null=True)

    def __str__(self):
        return f"{self.name} - {self.position}"

# Candidate (keep as is; optional: link to user if you want)
class Candidate(models.Model):
    GENDER_CHOICES = (
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    )
    name = models.CharField(max_length=200, null=True)
    dob = models.DateField(null=True)
    gender = models.CharField(max_length=20, choices=GENDER_CHOICES, null=True)
    mobile = models.CharField(max_length=20, null=True)
    email = models.EmailField(max_length=200, null=True)
    resume = models.FileField(upload_to='resumes/', null=True, blank=True)
    company = models.ManyToManyField(Company, blank=True)

    def __str__(self):
        return self.name

# NEW: Application model
class Application(models.Model):
    job = models.ForeignKey(Company, on_delete=models.CASCADE)
    applicant = models.ForeignKey(User, on_delete=models.CASCADE)
    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.applicant.username} applied to {self.job.position}"
