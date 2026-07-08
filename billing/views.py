from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response
from .models import Billing
from .serializer import BillingSerializer

@api_view(['POST'])
def create_bill(request):
    serializer=BillingSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'data created sucessfully','data':serializer.data},status=status.HTTP_201_CREATED)
    return Response({'message':serializer.errors},status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_bill(request):
    value=Billing.objects.all()
    serializer=BillingSerializer(value,many=True)
    return Response({'message':'data fetched sucessfully','data':serializer.data},status=status.HTTP_200_OK)

@api_view(['GET'])
def fil_status(request):
    value=Billing.objects.filter(payment_status='Pending')
    serializer=BillingSerializer(value,many=True)
    return Response({'message':'data fetched sucessfully','data':serializer.data},status=status.HTTP_200_OK)

