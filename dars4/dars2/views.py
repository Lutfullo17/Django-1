from django.shortcuts import render
from django.http import HttpResponse

def get_func(request):
    return HttpResponse('Salomlar')

def test_func(request):
    return HttpResponse('Qanday')
