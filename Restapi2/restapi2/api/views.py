from django.shortcuts import render
from django.core import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from api.forms import Register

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


def formdata(request):
    if request.method=='POST':
        fm=Register(request.POST)
        if fm.is_valid():
            print("posted the form")
            name=fm.cleaned_data['name']
            res=fm.cleaned_data
            print(name,res)
            fm=Register()
    else: 
        fm=Register()
        print("get the form")
    return render(request,'course/index.html',{'form':fm})        
         


