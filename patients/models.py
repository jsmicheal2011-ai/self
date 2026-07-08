from django.db import models

# Create your models here.
class Patients(models.Model):
    name=models.CharField(max_length=50)
    age=models.IntegerField()
    blood_group=models.CharField(max_length=10)
    number=models.CharField(max_length=100)

    def __str__(self):
        return self.name
    