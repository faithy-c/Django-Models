from django.contrib import admin
from .models import Student
from .models import Teachers

# Register your models here.
admin.site.register(Student)
admin.site.register(Teachers)