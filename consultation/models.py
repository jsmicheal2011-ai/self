from django.db import models
from appointment.models import Appointment
# Create your models here.
class Consultation(models.Model):
    appointment=models.ForeignKey(Appointment,on_delete=models.CASCADE,related_name='consultation')
    diagnostics=models.CharField(max_length=50)
    prescription=models.CharField(max_length=50)
    notes=models.CharField(max_length=50)
    consultation_time=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.diagnostics