from django.db import models
from django.contrib.auth.models import AbstractUser
from datetime import date

# Create your models here.
class CustomUser(AbstractUser):

    username = models.CharField(max_length=150,unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    dob = models.DateField(null=True,blank=True)
    age = models.PositiveIntegerField(null=True, blank=True)
    place = models.CharField(max_length=100,null=True,blank=True)
    profile_image=models.ImageField(upload_to='profile_images/',null=True,blank=True)
    is_active=models.BooleanField(default=True)

    # def save(self, *args, **kwargs):
    #     # Auto-calculate age when DOB is provided
    #     if self.dob:
    #         today = date.today()
    #         self.age = today.year - self.dob.year - ((today.month, today.day) < (self.dob.month, self.dob.day))
    #     super().save(*args, **kwargs)


    def __str__(self):
        return self.username

class Courses(models.Model):
    name =models.CharField(max_length=150,unique=True)
    description=models.TextField(blank=True)
    duration=models.CharField(max_length=50)
    image=models.ImageField(upload_to='course_images/',null=True,blank=True)
    tutorial_video =models.FileField(upload_to='course_video/',null=True,blank=True)
    status=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name