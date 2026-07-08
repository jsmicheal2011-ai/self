from django.db import models

# Create your models here.
class Doctors(models.Model):
    name=models.CharField(max_length=50)
    department=models.CharField(max_length=50)
    age=models.IntegerField()
    experience=models.IntegerField()

    def __str__(self):
        return self.name