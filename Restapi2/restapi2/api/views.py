from django.shortcuts import render
from django.core import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response # type: ignore
from rest_framework import status
from api.models import (UserProfile,OnetoManyChat,OnetoOneChat,ChatRoomMembers,ChatRoom)
from api.serializers import(UserProfileSerializer,OneToManyChatSerializer,OneToOneChatSerializer,ChatRoomSerializer,ChatRoomMembersSerializer)

# @api_view(['POST'])
# def submit_form(request):
#     data = request.data   
#     print("Received:", data)

#     return Response({
#         "status": "success",
#         "received": data
#     })

# @api_view(['GET'])
# def show_data(request):
#     username = request.GET.get("username")
#     fname = request.GET.get("fname")
#     lname = request.GET.get("lname")
#     gender = request.GET.get("gender")
#     dob = request.GET.get("dob")

#     return Response({
#         "message": "React form data received!",
#          "username": username,
#         "fname": fname,
#         "lname": lname,
#         "gender": gender,
#         "dob": dob
#     })


# def formdata(request):
#     if request.method=='POST':
#         fm=Register(request.POST)
#         if fm.is_valid():
#             print("posted the form")
#             name=fm.cleaned_data['name']
#             res=fm.cleaned_data
#             print(name,res)
#             fm=Register()
#     else: 
#         fm=Register()
#         print("get the form")
#     return render(request,'course/index.html',{'form':fm})   
@api_view(['POST'])
def create_user_profile(request):
    print("React sent formData:", request.data)  # VERIFY DATA COMING FROM REACT
    serializer = UserProfileSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"status": "UserProfile created", "data": serializer.data}, status=201)
    else:
        print("not founded data")
        return Response(serializer.errors, status=400)
@api_view(['POST'])
def create_one_to_one_chat(request):
    print("React sent:", request.data)

    serializer = OneToOneChatSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({"status": "One-to-One Chat created", "data": serializer.data}, status=201)
    return Response(serializer.errors, status=400)

@api_view(['POST'])
def create_one_to_many_chat(request):
    print("FormData from React:", request.data)

    serializer = OneToManyChatSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({"status": "One-to-Many Chat created", "data": serializer.data}, status=201)
    return Response(serializer.errors, status=400)

@api_view(['POST'])
def create_chat_room(request):
    print("Incoming React data:", request.data)
    serializer = ChatRoomSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"status": "Chat Room created", "data": serializer.data}, status=201)
    return Response(serializer.errors, status=400)
@api_view(['POST'])
def add_chat_room_member(request):
    print("React Member Data:", request.data)

    serializer = ChatRoomMembersSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({"status": "Member added", "data": serializer.data}, status=201)
    return Response(serializer.errors, status=400)

         


