from django.shortcuts import render
from django.http import HttpResponse

def geet_name(request):
    return HttpResponse('Salom')

def hame(request):
    return HttpResponse('salom')

