from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Consultation
from .serializer import ConsultationSerializer

@api_view(['POST'])
def craete_con(request):
    serializer=ConsultationSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'data crested sucessfully','data':serializer.data},status=status.HTTP_201_CREATED)
    return Response({'message':serializer.errors},status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_con(request):
    value=Consultation.objects.all()
    serializer=ConsultationSerializer(value,many=True)
    return Response({'message':'data fetched sucessfully','data':serializer.data},status=status.HTTP_200_OK)
