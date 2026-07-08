from django.urls import path
from .views import create_pa,get_pa,get_pa_sep,put_pa,del_pa

urlpatterns=[
    path('create',create_pa,name='create_pa'),
    path('fetched',get_pa,name='get_pa'),
    path('get/<int:pk>/',get_pa_sep,name='get_pa_sep'),
    path('del/<int:pk>/',del_pa,name='del_pa'),
    path('put/<int:pk>/',put_pa,name='put_pa')
]