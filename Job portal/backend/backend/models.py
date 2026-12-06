from django.db import models
from django.contrib.auth.models import User

class Job(models.Model):
    title=models.CharField(max_length=200)
    description = models.TextField()
    company = models.CharField(max_length=100)
    salary_range = models.CharField(max_length=50,blank=True)
    location= models.CharField(max_length=100)
    posted_on = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)    
    
class Application(models.Model):
    
    status_choices = (('pending','pending')
                      ,('shortlisted','shortlisted')
                      ,('rejected','rejected'),
                      ('hired','hired'))
    job=models.ForeignKey(Job,on_delete=models.CASCADE)
    Applicant = models.ForeignKey(User,on_delete=models.CASCADE)
    status = models.CharField(max_length=20,choices=status_choices,default='pending')
    applied_on = models.DateTimeField(auto_now_add=True)