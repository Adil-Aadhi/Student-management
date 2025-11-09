from django.contrib import messages
from django.shortcuts import render ,redirect
from admins.models import Course_Enrollement
from registration.models import Courses,CustomUser
from django.contrib.auth.decorators import login_required
from admins.forms import Edit_studentform
from django.contrib.auth import update_session_auth_hash


# Create your views here.
@login_required
def student_dasboard(request):
    user=request.user
    course=Course_Enrollement.objects.filter(student=user.id)
    total=course.count()
    completed=course.filter(status='completed').count()
    ongoing=course.filter(status='ongoing').count()
    return render(request, 'student_dashboard.html',{'total':total,'completed':completed,'ongoing':ongoing})

@login_required
def student_profile(request):
    user=request.user
    users=CustomUser.objects.get(id=user.id)
    form = Edit_studentform(instance=users)
    return render(request, 'student_profile.html',{'users':users,'form':form})

@login_required
def student_course(request):
    courses=Courses.objects.all()
    return render(request, 'course_list.html',{'courses':courses})

@login_required
def student_enrolled_course(request):
    user=request.user
    courses=Course_Enrollement.objects.filter(student=user.id).select_related('course')
    return render(request,'enrolled_courses.html',{'courses':courses})

def Course_details(request,id):
    course=Courses.objects.get(id=id)
    return render(request,'course_details.html',{'course':course})

def Edit_profile(request,id):
    student=CustomUser.objects.get(id=id)
    if request.method == 'POST':
        form=Edit_studentform(request.POST,request.FILES,instance=student)
        if form.is_valid():
            form.save()
            messages.success(request,'Succesfully Edited')
            return redirect('profile')
    return redirect('profile')

def Change_password(request):
    if request.method == 'POST':
        user=request.user
        old_pas=request.POST.get('old_password')
        new_pas=request.POST.get('new_password')
        if user.check_password(old_pas):
            user.set_password(new_pas)
            user.save()
            update_session_auth_hash(request, user)
            messages.success(request,'Password is Succesfully changed')
            return redirect('profile')
        else:
            messages.error(request,'Old Password is incorrect')
            return redirect('profile')
    return redirect('profile')