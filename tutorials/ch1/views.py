from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):
    return HttpResponse("django Home")

def about(request):
    # return HttpResponse("django about")
    return render(request, 'index.html')

def contact(request):
    return HttpResponse("django contact")