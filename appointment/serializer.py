from rest_framework import serializers
from .models import Appointment
from doctors.serializer import DoctorSerializer
from patients.serializer import PatientsSerializer
class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Appointment
        fields='__all__'


class DocSerializer(serializers.ModelSerializer):
    doctors=DoctorSerializer(read_only=True)
    class Meta:
        model=Appointment
        fields='__all__'

class PatSerializer(serializers.ModelSerializer):
    patients=PatientsSerializer(read_only=True)
    class Meta:
        model=Appointment
        fields='__all__'
