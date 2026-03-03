from django.urls import path

from .views import *

urlpatterns = [
    path('hello/', HelloView, name='hello'),
    path('hello/<username>', HelloNameView, name='hello name')
]