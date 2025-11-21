from django.contrib import admin
from .models import School

# Register your models here.
@admin.register(School)
class Schooladmin(admin.ModelAdmin):
     class_list=('first_name','last_name')