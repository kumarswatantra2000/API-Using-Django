from django.urls import path
from .import views

urlpatterns = [
    path('show/',views.show,name='show'),
    path('register/',views.register,name='register'),
    path('individual/<str:pk>/',views.individual,name='individual'),
    path('update/<str:pk>/',views.update,name='update'),
    path('delete/<str:pk>/',views.delete,name='delete'),
]
