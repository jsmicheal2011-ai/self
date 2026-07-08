from django.urls import path
from .views import craete_do,get_do,get_do_sep,put_do,del_do

urlpatterns=[
    path('create',craete_do,name='create_do'),
    path('fetched',get_do,name='get_do'),
    path('get/<int:pk>/',get_do_sep,name='get_do_sep'),
    path('del/<int:pk>/',del_do,name='del_do'),
    path('put/<int:pk>/',put_do,name='put_do')
]