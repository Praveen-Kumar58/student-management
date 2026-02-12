from django.contrib import admin

from .models import Student, Course, Enrollment,Counsellor

admin.site.register(Student)
admin.site.register(Course)
admin.site.register(Enrollment)


@admin.register(Counsellor)
class CounsellorAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'department', 'experience_years')
