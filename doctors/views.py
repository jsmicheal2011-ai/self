from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializer import DoctorSerializer
from .models import Doctors

@api_view(['POST'])
def craete_do(request):
    serializer=DoctorSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'data created sucsssfully','data':serializer.data},status=status.HTTP_201_CREATED)
    return Response({'message':serializer.errors},status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_do(request):
    value=Doctors.objects.all()
    serializer=DoctorSerializer(value,many=True)
    return Response({'message':'data fetched sucessfully','data':serializer.data},status=status.HTTP_200_OK)

@api_view(['GET'])
def get_do_sep(request,pk):
    value=Doctors.objects.get(pk=pk)
    serializer=DoctorSerializer(value)
    return Response({'message':'data fetched suessfully','data':serializer.data},status=status.HTTP_200_OK)

@api_view(['DELETE'])
def del_do(request,pk):
    value=Doctors.objects.get(pk=pk)
    value.delete()
    return Response({'message':'data deleted sucessfully'},status=status.HTTP_204_NO_CONTENT)

@api_view(['PUT'])
def put_do(request,pk):
    value=Doctors.objects.get(pk=pk)
    serializer=DoctorSerializer(value,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'data updated sucessfully','data':serializer.data},status=status.HTTP_201_CREATED)
    return Response({'message':serializer.errors},status=status.HTTP_400_BAD_REQUEST)


