from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def gett_age(request):
    return HttpResponse('Salom')

def gett_salom(request):
    return HttpResponse('Qand')
