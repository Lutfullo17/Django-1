from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


def into(request):
    return HttpResponse('Salomlar')

def info(request):
    return HttpResponse('salom')