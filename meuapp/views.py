from django.shortcuts import render
from .models import Pessoa

def listar_pessoas(request):
    pessoas = Pessoa.objects.all()
    return render(request, 'meuapp/list.html'), ('pessoas': pessoas)