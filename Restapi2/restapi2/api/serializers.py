from rest_framework import serializers
from api.models import UserProfile,OnetoOneChat,OnetoManyChat,ChatRoom,ChatRoomMembers

# class ProfileSerializers(serializers.ModelSerializer):
#     class Meta:
#         model=UserProfile
#         fileds=['username','fname','lname','gender','dob']
        
# class OnetoOneChatSerializer(serializers.ModelSerializer):
#     user1=ProfileSerializers(read_only=True)
#     user2=ProfileSerializers(read_only=True)
    
#     class Meta:
#         model=OnetoOneChat
#         fields=['user1','user2','created_at']
    
# class OnetoManyChatSerializer(serializers.ModelSerializer):
#     owner=ProfileSerializers(read_only=True)
#     member=ProfileSerializers(read_only=True)
    
#     class Meta:
#         model=OnetoManyChat
#         fields=['owner','member','created_at']
    
# class ChatRoomMembersSerializer(serializers.ModelSerializer):
#     member=ProfileSerializers(read_only=True)
    
    
#     class Meta:
#         model=ChatRoomMembers
#         fields=['member','joined_at']
        
# class ChatRoomSerializer(serializers.ModelSerializer):
#     created_by=ProfileSerializers(read_only=True)
#     members=serializers.SerializerMethodField()
    
    
#     class Meta:
#         model=ChatRoom
#         fields=['name','created_by','created_at','members']

#     def get_members(self,room):
#         members=ChatRoomMembers.objects.filter(room=room)
#         return ChatRoomMembersSerializer(members,many=True).data
class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class OneToOneChatSerializer(serializers.ModelSerializer):
    class Meta:
        model = OnetoOneChat
        fields = '__all__'


class OneToManyChatSerializer(serializers.ModelSerializer):
    class Meta:
        model = OnetoManyChat
        fields = '__all__'


class ChatRoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatRoom
        fields = '__all__'


class ChatRoomMembersSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatRoomMembers
        fields = '__all__'