from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Patients
from .serializer import PatientsSerializer

@api_view(['POST'])
def create_pa(request):
    serializer=PatientsSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'data created sucessfully','data':serializer.data},status=status.HTTP_201_CREATED)
    return Response({'message':serializer.errors},status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_pa(request):
    value=Patients.objects.all()
    serializer=PatientsSerializer(value,many=True)
    return Response({'message':'data fetched sucessfully','data':serializer.data},status=status.HTTP_200_OK)

@api_view(['GET'])
def get_pa_sep(request,pk):
    value=Patients.objects.get(pk=pk)
    serializer=PatientsSerializer(value)
    return Response({'message':'data fetched sucessfullly','data':serializer.data},status=status.HTTP_200_OK)

@api_view(['DELETE'])
def del_pa(request,pk):
    value=Patients.objects.get(pk=pk)
    value.delete()
    return Response({'message':'data deleted sucessfully'},status=status.HTTP_204_NO_CONTENT)

@api_view(['PUT'])
def put_pa(request,pk):
    value=Patients.objects.get(pk=pk)
    serializer=PatientsSerializer(value,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'data updated sucessfully','data':serializer.data},status=status.HTTP_201_CREATED)
    return Response({'message':serializer.errors},status=status.HTTP_400_BAD_REQUEST)
