from django.db import models

# Create your models here.

class Student(models.Model):
   name=models.CharField(max_length=255)
   roll=models.IntegerField()
   age=models.IntegerField()
   address=models.CharField(max_length=255)
   email=models.EmailField()
   password=models.CharField(max_length=233)

class Faculty(models.Model):
   name= models.CharField(max_length=255)
   roll=models.IntegerField(null=True, blank=True)
   age=models.IntegerField(null=True, blank=True)
   email=models.EmailField(null=True, blank=True)