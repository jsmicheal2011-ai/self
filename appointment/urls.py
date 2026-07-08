from django.urls import path
from .views import fil_doc,book_app,fil_pat,get_app,put_pat

urlpatterns=[
    path('create',book_app,name='book_app'),
    path('fetched',get_app,name='get_app'),
    path('fildoc/',fil_doc,name='fil_doc'),
    path('filpat/',fil_pat,name='fil_pat'),
    path('put/<int:pk>/',put_pat,name='put_pat'),
]