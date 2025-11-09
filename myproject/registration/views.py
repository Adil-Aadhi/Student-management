from django.shortcuts import render,redirect
from .forms import UserRegistrationFForm,LoginForm
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from .models import CustomUser


# Create your views here.
def home(request):
    return render(request, 'home.html')


def register(request):
    if request.method=='POST':
        form = UserRegistrationFForm(request.POST,request.FILES)
        if form.is_valid ():
            user=form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request,'Resgistration succesfully')
            return redirect('login')
    else:
        form =UserRegistrationFForm()
    return render(request,'register.html',{'form':form})

def login_user(request):
    form =LoginForm()
    if request.method == 'POST':
        username=request.POST.get('username')
        password=request.POST.get('password')

        user_qs=CustomUser.objects.filter(username=username)
        if user_qs.exists() and not user_qs.first().is_active:
            messages.error(request, "Your account is disabled")
            return redirect('login')

        user=authenticate(request,username=username,password=password)
            
        if user:
            login(request,user)
            messages.success(request,'logged succesfully')
            if user.is_staff:
                return redirect('admin')
            else:
                return redirect('student')
        else:
            messages.error(request,'Username or Password is wrong')

    return render(request,'login.html',{'form':form})

def logout_user(request):
    logout(request)
    messages.info(request,'Logged-out Succesfully')
    return redirect('login')