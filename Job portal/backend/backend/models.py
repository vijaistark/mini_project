from django.db import models

class Job(models.model):
    title=models.CharField(max_length=200)
    description = models.TextField()
    company = models.CharField(max_length=100)
    location= models.CharField(max_length=100)
    