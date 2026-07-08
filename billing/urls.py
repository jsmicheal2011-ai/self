from django.urls import path
from .views import create_bill,get_bill,fil_status

urlpatterns=[
    path('create',create_bill,name='create_bill'),
    path('fetched',get_bill,name='get_bill'),
    path('filter',fil_status,name='fil_status')

]