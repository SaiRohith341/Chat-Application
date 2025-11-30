from django.contrib import admin # type: ignore
from api.models import Group,Customers

# @admin.register(Profiles)
# class SchoolAdmin(admin.ModelAdmin):
# class_list=('name','email')
    
# @admin.register(Author)
# class AuthorAdmin(admin.ModelAdmin):
#     Author_List=('nam','desc')

# @admin.register(Books)
# class BookAdmin(admin.ModelAdmin):
#     Book_list=('title','desc','authors')
    
@admin.register(Group)
class ChatAdmin(admin.ModelAdmin):
    Chat_list=('name')
    
@admin.register(Customers)
class CustomerAdmin(admin.ModelAdmin):
    Chat_list=('Unique_id','name','email','chatapp')

# @admin.register(Student)
# class StudentAdmin(admin.ModelAdmin):
#     Student_list=('Stu','clsname')

# @admin.register(Classroom)
# class ClassroomAdmin(admin.ModelAdmin):
#     Book_list=('classname','capacity')


# @admin.register(Car)
# class ClassroomAdmin(admin.ModelAdmin):
#     Book_list=('Vehicle','Car Model')


