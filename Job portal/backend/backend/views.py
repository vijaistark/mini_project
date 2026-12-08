from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .serializers import registerserializer
from django.contrib.auth.models import User

@api_view(['GET'])

def hello_api(request):
    return Response({"message":"Hello from job"})

@api_view(['POST'])
def register_user(request):
    serializer = registerserializer(data=request.data)
    
    if serializer.is_valid():
        serializer.save()       
        return Response({"message":"User register successfully"},status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
@api_view(['POST'])
def basic_login(request):
    username = request.data.get('username')
    password = request.data.get('password')
    
    try:
        User.objects.get(username=username,password = password)
        return Response({"message": "login successful"},status=status.HTTP_200_OK)
    
    except User.DoesNotExist:
        return Response({"message":"invalid detail"},status=status.HTTP_400_BAD_REQUEST)
    
    