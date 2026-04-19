from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    # return HttpResponse("Django Main Home")
    return render(request, 'index.html')


def about(request):
    return HttpResponse("Django Main About")


def contact(request):
    return HttpResponse("Django Main Contact")
 

 