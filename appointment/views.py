from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Appointment,Patients,Doctors
from .serializer import AppointmentSerializer,DocSerializer,PatSerializer

@api_view(['POST'])
def book_app(request):
    serializer=AppointmentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'data created sucessfully','data':serializer.data},status=status.HTTP_201_CREATED)
    return Response({'message':serializer.errors},status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_app(request):
    appointment_date=request.query_params.get('appointment_date')
    appointment_time=request.query_params.get('appointment_time')
    value=Appointment.objects.all()
    if appointment_date:
        value=value.filter(appointment_date=appointment_date)
    if appointment_time:
        value=value.filter(appointment_time=appointment_time)
    serializer=AppointmentSerializer(value,many=True)
    return Response({'message':'data created sucessfully','data':serializer.data},status=status.HTTP_200_OK)

@api_view(['GET'])
def fil_doc(request):
    value=Appointment.objects.filter(doctors__name="Dr.Shanuka")
    serializer=DocSerializer(value,many=True)
    return Response({'message':'data fetched sucessfully','data':serializer.data},status=status.HTTP_200_OK)

@api_view(['GET'])
def fil_pat(request,patients):
    value=Appointment.objects.filter(Patients__patients=patients)
    serializer=PatSerializer(value,many=True)
    return Response({'message':'data fetched sucessfully','data':serializer.data},status=status.HTTP_200_OK)

@api_view(['PUT'])
def put_pat(request,pk):
    value=Appointment.objects.get(pk=pk)
    serializer=AppointmentSerializer(value,data=request.data,partial=True)
    if value.appointment_type=="confirmed":
        return Response({'message':'Confirmed appointment cannot be modified'},status=status.HTTP_400_BAD_REQUEST)
    if value.appointment_type=="Completed":
        return Response({'message':"completed appointment cannot be modified"},status=status.HTTP_400_BAD_REQUEST)
    if value.appointment_type=="Cancelled":
        return Response({'message':"Cancelled appointment cannot be modified"},status=status.HTTP_400_BAD_REQUEST)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'data updated sucessfully','data':serializer.data},status=status.HTTP_201_CREATED)
    return Response({'message':serializer.data},status=status.HTTP_400_BAD_REQUEST)

