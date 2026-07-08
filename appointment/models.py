from django.db import models
from doctors.models import Doctors
from patients.models import Patients
# Create your models here.
class Appointment(models.Model):
    doctors=models.ForeignKey(Doctors,on_delete=models.CASCADE,related_name='appointment')
    patients=models.ForeignKey(Patients,on_delete=models.CASCADE,related_name='appointment')
    Appointment_Type=(
        ("Pending","Pending"),
        ("Confirmed","Confirmed"),
        ("Cancelled","Cancelled"),
        ("Completed","Completed")
    )
    appointment_type=models.CharField(max_length=100,choices=Appointment_Type,default='Pending')
    appointment_date=models.DateField()
    appointment_time=models.TimeField()


    def __str__(self):
        return self.appointment_type

