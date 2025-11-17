from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.decorators import api_view
# Create your views here.
from rest_framework.response import Response
from .models import *
from .serializers import *

@api_view(['GET'])
def show(request):
    data=Salesforce.objects.all()
    serializer=selseforceSerializer(data,many=True)
    return Response(serializer.data)

@api_view(['GET'])
def individual(request,pk):
    data=Salesforce.objects.get(id=pk)
    serializer=selseforceSerializer(data,many=False)
    return Response(serializer.data)

@api_view(['POST'])
def register(request):
    serializer=selseforceSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data)

@api_view(['POST'])
def update(request,pk):
    data=Salesforce.objects.get(id=pk)
    serializer=selseforceSerializer(instance=data,data=request.data)
    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data)

@api_view(['DELETE'])
def delete(request,pk):
    data=Salesforce.objects.get(id=pk)
    data.delete()
    return Response("Item deleted successfully")


