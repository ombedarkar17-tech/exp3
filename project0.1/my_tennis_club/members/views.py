from django.shortcuts import render
from django.http import HttpResponse

def members(request):
    return HttpResponse("Hello, this is the members page.")
# Create your views here.
