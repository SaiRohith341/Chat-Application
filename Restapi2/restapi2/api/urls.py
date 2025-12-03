from django.urls import path # type: ignore
from . import views



urlpatterns = [
     path('profile/create/', views.create_user_profile),
    path('chat/onetoone/', views.create_one_to_one_chat),
    path('chat/onetomany/', views.create_one_to_many_chat),
    path('chatroom/create/', views.create_chat_room),
    path('chatroom/add-member/', views.add_chat_room_member),
]

