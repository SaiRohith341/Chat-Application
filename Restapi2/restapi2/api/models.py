from django.db import models 
from django.contrib.auth.models import User 


class UserProfile(models.Model):
        user=models.OneToOneField(User,on_delete=models.CASCADE)
        Username=models.CharField(max_length=100)
        fname=models.CharField(max_length=100)
        lname=models.CharField(max_length=100)
        gender_choices = [
    ('Male', 'Male'),
    ('Female', 'Female'),
    ('Other', 'Other'),]
        gender=models.CharField(max_length=10,choices=gender_choices)
        dob=models.DateField()
        
        def __str__(self):
                return f"{self.fname}-{self.lname}"
        
class OnetoOneChat(models.Model):
       user1=models.OneToOneField(UserProfile,on_delete=models.CASCADE,related_name="chat_user1")
       user2=models.OneToOneField(UserProfile,on_delete=models.CASCADE,related_name="chat_user2")
       created_at=models.DateTimeField(auto_now_add=True)
       
       def __str__(self):
               return f"{self.user1} {self.user2}"

class OnetoManyChat(models.Model):
       owner=models.ForeignKey(UserProfile,on_delete=models.CASCADE,related_name="owner_chat")
       member=models.ForeignKey(UserProfile,on_delete=models.CASCADE,related_name="joined_chat")
       created_at=models.DateTimeField(auto_now_add=True)
       
class ChatRoom(models.Model):
        name=models.CharField(max_length=100)
        created_by=models.ForeignKey(UserProfile,on_delete=models.CASCADE)
        created_at=models.DateTimeField(auto_now_add=True)

class ChatRoomMembers(models.Model):
        room=models.ForeignKey(ChatRoom,on_delete=models.CASCADE)
        member=models.ForeignKey(UserProfile,on_delete=models.CASCADE)
        joined_at=models.DateTimeField(auto_now_add=True)
        
        
        

        

       
        