from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse, JsonResponse

def HelloView(request):
    return JsonResponse({"message": "Hello, World!"})

def HelloNameView(request, username):
    return JsonResponse({"message": "Hello, {}!".format(username)})