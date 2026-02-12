from urllib import request
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from .models import *
from .forms import *
from django.contrib.auth.decorators import login_required


@login_required(login_url='counsellor_login')
def student_list(request):
    search_query = request.GET.get('search', '')

    students = Student.objects.all()

    if search_query:
        students = students.filter(
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(admission_no__icontains=search_query)
        )

    paginator = Paginator(students, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'student_list.html', {
        'page_obj': page_obj,
        'search_query': search_query
    })
    
    
@login_required(login_url='counsellor_login') 
def student_create(request):
    form = StudentForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('student_list')

    return render(request, 'student_form.html', {'form': form})

@login_required(login_url='counsellor_login')
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)

    if form.is_valid():
        form.save()
        return redirect('student_list')

    return render(request, 'student_form.html', {'form': form})

@login_required(login_url='counsellor_login')
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return redirect('student_list')


#course views
@login_required(login_url='counsellor_login')
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'course_list.html', {'courses': courses})

@login_required(login_url='counsellor_login')
def course_create(request):
    form = CourseForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('course_list')
    return render(request, 'course_form.html', {'form': form})

@login_required(login_url='counsellor_login')
def enrollment_list(request):
    enrollments = Enrollment.objects.select_related('student', 'course')
    return render(request, 'enrollment_list.html', {'enrollments': enrollments})

@login_required(login_url='counsellor_login')
def enrollment_create(request,pk=None):
    if pk:
        student = get_object_or_404(Student, pk=pk)
        form = EnrollmentForm(request.POST or None, initial={'student': student})
    else:
        form = EnrollmentForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('enrollment_list')
    return render(request, 'enrollment_form.html', {'form': form})


#councellor
from django.contrib.auth import authenticate, login,logout
from .models import Counsellor
from django.contrib.auth.models import User
from .forms import CounsellorRegisterForm


def counsellor_register(request):
    if request.method == "POST":
        form = CounsellorRegisterForm(request.POST)

        if form.is_valid():
            # Create User
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )

            # Create Counsellor Profile
            counsellor = form.save(commit=False)
            counsellor.user = user
            counsellor.save()
            error="Registration successful. Please log in."
            return redirect('counsellor_login')
    else:
        form = CounsellorRegisterForm()
        return render(request, "counsellor_register.html", {"form": form})


def counsellor_login(request):
    error = None

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            # Check if user is counsellor
            if Counsellor.objects.filter(user=user).exists():
                login(request, user)
                return redirect('counsellor_dashboard')
            else:
                error = "You are not authorized as counsellor."
        else:
            error = "Invalid username or password."

    return render(request, "counsellor_login.html", {"error": error})


def counsellor_dashboard(request):
    return render(request, "counsellor_dashboard.html")

@login_required
def counsellor_logout(request):
    logout(request)
    return redirect('counsellor_dashboard')
    
