from django.contrib import messages
from django.db.models import Count ,Q
from django.shortcuts import render,redirect
from registration.models import Courses,CustomUser
from registration.forms import UserRegistrationFForm
from .forms import Edit_studentform,CourseForm
from .models import Course_Enrollement
from django.contrib.auth.decorators import login_required

# Create your views here.
def admin_dashboard(request):
    c_length=Courses.objects.aggregate(count=Count('id'))
    total = c_length['count']
    student_total=CustomUser.objects.filter(is_staff=False).count()
    active_enrollment=Course_Enrollement.objects.filter(status__in=['pending','ongoing']).count()
    return render(request, 'admin_dashboard.html',{'total':total,'student_total':student_total,'active_enrollment':active_enrollment})


def Course_list(request):
    if request.method =='POST':
        form=CourseForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request,'Succesfully added')
            return redirect('courses')
    else:
        form=CourseForm()

    courses=Courses.objects.all()
    course_length=courses.count()


    for c in courses:
        c.edit_form = CourseForm(instance=c)

    return render(request,'Course_list_admin.html',{'courses':courses,'course_length':course_length,'form':form})

def Student_list(request):
    if request.method=='POST':
        form=UserRegistrationFForm(request.POST,request.FILES)
        if form.is_valid():
            student=form.save(commit=False)
            student.set_password(form.cleaned_data['password'])
            student.save()
            messages.success(request,'Succesfully added')
            return redirect('Students')
    else:
        form=UserRegistrationFForm()

    search = request.GET.get('search', '') 

    if search:
        students=CustomUser.objects.filter(is_staff=False).filter(Q(username__icontains=search) |
            Q(email__icontains=search))
    else:
        students=CustomUser.objects.filter(is_staff=False)
    total=students.aggregate(count=Count('id'))
    return render(request,'student_list.html',{'students':students,'total':total,'form':form,'search':search})

def Student_details(request,id):
    student=CustomUser.objects.get(id=id)
    form=Edit_studentform(instance=student)
    courses= Courses.objects.all()
    assigned_course_ids=list(Course_Enrollement.objects
                    .filter(student=id)
                    .values_list('course_id', flat=True)
                    )
    assigned_course=Course_Enrollement.objects.filter(student=id)
    
    return render(request,'student_details.html',{'student':student,'form':form,'courses':courses,'assigned_course_ids':assigned_course_ids,'assigned_course':assigned_course})


def Edit_student(request,id):
    student=CustomUser.objects.get(id=id)
    if request.method=='POST':
        form=Edit_studentform(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request,'Succesfully Edited')
            return redirect('student_details',id=id)
    return redirect('student_details', id=id)

def Toggle_status(request,id):
    student=CustomUser.objects.get(id=id)

    student.is_active=not student.is_active

    student.save()
    messages.success(request,'Status Changed Succesfully')
    return redirect('student_details',id=id)

def Delete_student(request,id):
    student=CustomUser.objects.get(id=id)
    student.delete()
    messages.info(request,'Deleted Student Succesfully')
    return redirect('Students')

def edit_course(request,id):
    course=Courses.objects.get(id=id)
    if request.method=='POST':
        form=CourseForm(request.POST,request.FILES,instance=course)
        if form.is_valid():
            form.save()
            messages.success(request,'Course Edited Succesfully')
            return redirect('courses')
    return redirect('courses')

def Delete_course(request,id):
    course=Courses.objects.get(id=id)
    course.delete()
    messages.info(request,'Course Deleted Succesfully')
    return redirect('courses')


def Asssgn_subject(request, student_id):
    if request.method == 'POST':
        student = CustomUser.objects.get(id=student_id)
        selected_ids = request.POST.getlist('course_ids')
        selected_ids = [int(x) for x in selected_ids] 
        current_ids = list(Course_Enrollement.objects.filter(student=student).values_list('course_id', flat=True))
        to_add = set(selected_ids) - set(current_ids)
        to_remove = set(current_ids) - set(selected_ids)
        if to_remove:
            Course_Enrollement.objects.filter(student=student,course_id__in=to_remove).delete()
        for cid in to_add:
            Course_Enrollement.objects.create(student=student,course_id=cid,status='pending')
        messages.success(request, "Courses updated successfully!")
        return redirect('student_details', student_id)

    return redirect('student_details', student_id)


def Enrolled_course(request):
    courses=Courses.objects.all()
    selected_course = None
    students = None
    enrolled_row = None
    course_id = request.GET.get('course_id')
    if course_id:
        selected_course=Courses.objects.get(id=course_id)
        enrolled_row=Course_Enrollement.objects.filter(course_id=course_id)
        student_ids=enrolled_row.values_list('student',flat=True)
        students=CustomUser.objects.filter(id__in=student_ids)
    return render(request,'admin_enrolled_courses.html',{'courses':courses,'selected_course':selected_course,'students':students,'enrolled_row':enrolled_row})

def Toggle_status_course(request,id,c_id,data):
    enrolled_row=Course_Enrollement.objects.filter(student_id=id,course_id=c_id).first()
    if enrolled_row:
        enrolled_row.status=data
        enrolled_row.save()
        messages.success(request, "Courses Status updated!")
        return redirect(f'/enrolled-course?course_id={c_id}')
    return redirect('enrolled_course')

    