from django.urls import path
from .views import listar_pessoas

urlpatterns = [
    path('listar/', listar_pessoas, name = 'listar_pessoas'),
]