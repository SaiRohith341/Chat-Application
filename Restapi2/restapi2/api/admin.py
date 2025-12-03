from django.contrib import admin # type: ignore
from api.models import UserProfile,OnetoOneChat,OnetoManyChat,ChatRoom,ChatRoomMembers

@admin.register(UserProfile)
class ProfileAdmin(admin.ModelAdmin):
    list_display=("user","Username","fname","lname","dob")
    
@admin.register(OnetoOneChat)
class OnetoOneChatAdmin(admin.ModelAdmin):
    list_display=("user1","user2","created_at")

@admin.register(OnetoManyChat)
class OnetoManyChatAdmin(admin.ModelAdmin):
    list_display=("owner","member","created_at")
    
@admin.register(ChatRoom)
class ChatRoomAdmin(admin.ModelAdmin):
    list_display=("name","created_by","created_at")
    
@admin.register(ChatRoomMembers)
class ChatRoomMembersAdmin(admin.ModelAdmin):
    list_display=("room","member","joined_at")



