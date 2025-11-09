from django.urls import path
from . import views 

urlpatterns = [
    path('student-dashboard/', views.student_dasboard, name='student'), 
    path('student-profile/', views.student_profile, name='profile'), 
    path('student-profile/<int:id>/edit', views.Edit_profile, name='edit_profile'), 
    path('change-password/', views.Change_password, name='change_password'), 
    path('student-course/', views.student_course, name='course'), 
    path('student-enrolled_course/', views.student_enrolled_course, name='enrolled_course_student'), 
    path('course/<int:id>/', views.Course_details, name='course_details'), 
]