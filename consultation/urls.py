from django.urls import path
from .views import craete_con,get_con

urlpatterns=[
    path('create',craete_con,name='craete_con'),
    path('fetched',get_con,name='get_con')
]