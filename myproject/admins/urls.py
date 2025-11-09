from django.urls import path
from . import views 

urlpatterns = [
    path('admin-dashboard/', views.admin_dashboard, name='admin'), 
    path('Course-list/', views.Course_list, name='courses'), 
    path('Student-list/', views.Student_list, name='Students'), 
    path('student/<int:id>/', views.Student_details, name='student_details'), 
    path('student/<int:id>/edit', views.Edit_student, name='edit_student'), 
    path('student/<int:id>/toggle_status', views.Toggle_status, name='toggle_status'), 
    path('student/<int:id>/delete_student', views.Delete_student, name='delete_student'), 
    path('student/<int:student_id>/assign_course', views.Asssgn_subject, name='assign_course'), 
    path('course/<int:id>/edit/', views.edit_course, name='edit_course'), 
    path('course/<int:id>/delete/', views.Delete_course, name='delete_course'), 
    path('enrolled-course/', views.Enrolled_course, name='admin_enrolled_course'), 
    path('Toggle-status/<int:id>/<int:c_id>/<str:data>/', views.Toggle_status_course, name='toggle_status'), 
]
