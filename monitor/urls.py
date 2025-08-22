from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/processes/', views.receive_process_data, name='receive_processes'),
    path('api/processes/latest/', views.get_latest_processes, name='latest_processes'),
    path('api/hostnames/', views.get_hostnames, name='hostnames'),
]
