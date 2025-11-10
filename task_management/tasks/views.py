from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("<h1>welocome toe th enew heaing </h1>")

def showtask(request):
    return HttpResponse("hello new path")
