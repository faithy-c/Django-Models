from django.db import models
# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=30)  
    contact= models.IntegerField()  
    age= models.IntegerField()
    email= models.EmailField(max_length=50)

    def __str__(self):
        return self.name
class Teachers(models.Model):
    name=models.CharField(max_length=30)  
    contact= models.IntegerField()  
    age= models.IntegerField()
    email= models.EmailField(max_length=50)

    def __str__(self):
        return self.name



