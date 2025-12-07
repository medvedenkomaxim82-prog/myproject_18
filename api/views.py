from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.http import HttpResponse

# Головна сторінка
def home(request):
    return HttpResponse("Main page OK")

# API endpoint
@api_view(['GET'])
def hello(request):
    return Response({"message": "Hello from Django API!"})
