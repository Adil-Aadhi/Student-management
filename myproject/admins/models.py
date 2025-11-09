from django.db import models
from registration.models import CustomUser,Courses

# Create your models here.
class Course_Enrollement(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('ongoing', 'Ongoing'),
        ('completed', 'Completed'),
        ('dropped', 'Dropped'),
    ]

    student=models.ForeignKey(CustomUser, on_delete=models.CASCADE,related_name='course')
    course=models.ForeignKey(Courses, on_delete=models.CASCADE)
    status=models.CharField(max_length=20, choices=STATUS_CHOICES,default='pending')
    assigned_date=models.DateTimeField(auto_now_add=True)
    updated_date=models.DateTimeField(auto_now=True)