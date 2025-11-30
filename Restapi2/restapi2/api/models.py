from django.db import models # type: ignore
from django.contrib.auth.models import User # type: ignore
from django.db import models
import uuid 

# class Profiles(models.Model):
#     User=models.OneToOneField(User,on_delete=models.CASCADE)
#     name=models.CharField(max_length=50)
#     email=models.CharField(max_length=50)
    




    
# class Books(models.Model):
#     title = models.CharField(max_length = 100)
#     desc = models.TextField(max_length = 300)
 

# class Author(models.Model):
#     name = models.CharField(max_length = 100)
#     desc = models.TextField(max_length = 300)
#     Books = models.ManyToManyField(Books)
    
# def __str__(self):
#     return self.name

# Many to one
# class Classroom(models.Model):
#      classname=models.CharField(max_length=50)
#      capacity=models.IntegerField()
     
# class Student(models.Model):
#     Stuname=models.CharField(max_length=50)
#     clsname=models.ForeignKey(Classroom,on_delete=models.CASCADE)    


class Group(models.Model):
        name=models.CharField(max_length=100)
            
def __str__(self):
    return {self.name}

class Customers(models.Model):
        Unique_id=models.UUIDField(default=uuid.uuid4,unique=True,primary_key=True,editable=False)
        name=models.CharField(max_length=100)
        email=models.EmailField(max_length=50)
        chatapp=models.ManyToManyField(Group)
        
def __str__(self):
    return f'{self.email}'
