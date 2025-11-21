from django.shortcuts import render
from .models import School
from .serializers import SchoolSerializers
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.views.decorators.csrf import csrf_exempt




@api_view(['POST'])
def submit_form(request):
    data = request.data   
    print("Received:", data)

    return Response({
        "status": "success",
        "received": data
    })

@api_view(['GET'])
def show_data(request):
    username = request.GET.get("username")
    fname = request.GET.get("fname")
    lname = request.GET.get("lname")
    gender = request.GET.get("gender")
    dob = request.GET.get("dob")

    return Response({
        "message": "React form data received!",
         "username": username,
        "fname": fname,
        "lname": lname,
        "gender": gender,
        "dob": dob
    })


@api_view(['GET'])
def add_children(request):
    children=School.objects.all()
    serializer=SchoolSerializers(children,many=True)
    return Response(serializer.data)


@api_view(['POST'])
def show_children(request):
     serializer=SchoolSerializers(data=request.data)
     if serializer.is_valid():
          serializer.save()
          return Response({"msg:new id created"},status=status.HTTP_201_CREATED)
     else:
          return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT','PATCH'])
def update_children(request,pk):
     try:
        child=School.objects.get(id=pk)
     except School.DoesNotExist:
         return Response({"msg:not found id"},status=status.HTTP_404_NOT_FOUND)
     
     if request.method=='PATCH':
         serializer=SchoolSerializers(child,data=request.data,partial=True)
     else:
          serializer=SchoolSerializers(child,data=request.data)
     if serializer.is_valid():
              serializer.save()
              return Response({"msg:updated id"},status=status.HTTP_200_OK)
     return(serializer.errors)


@api_view(['DELETE'])
def delete_child(request,pk):
     try:
        child=School.objects.get(id=pk)
     except School.DoesNotExist:
         return Response({"msg:not found id"},status=status.HTTP_404_NOT_FOUND)
     child.delete()
     return Response({"msg:delted succesfully"},status=status.HTTP_204_NO_CONTENT)
        
         
         
         

