from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('student/add/', views.student_create, name='student_create'),
    path('student/edit/<int:pk>/', views.student_update, name='student_update'),
    path('student/delete/<int:pk>/', views.student_delete, name='student_delete'),

    path('courses/', views.course_list, name='course_list'),
    path('courses/add/', views.course_create, name='course_create'),

    path('enrollments/', views.enrollment_list, name='enrollment_list'),
    path('enrollments/add/', views.enrollment_create, name='enrollment_create'),
    path('enrollments/add/<int:pk>/', views.enrollment_create, name='enrollment_create'),
    
    path('counsellor/login/', views.counsellor_login, name='counsellor_login'),
    path('counsellor/dashboard/', views.counsellor_dashboard, name='counsellor_dashboard'),
    path('counsellor/register/', views.counsellor_register, name='counsellor_register'),
    path('counsellor/logout/', views.counsellor_logout, name='counsellor_logout'),
    ]
