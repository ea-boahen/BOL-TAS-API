from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import Usher, Teen, Attendance


@admin.register(Usher)
class UsherAdmin(BaseUserAdmin):
    list_display = ['email', 'full_name', 'role', 'is_active', 'date_joined']
    list_filter = ['role', 'is_active', 'date_joined']
    search_fields = ['email', 'full_name']
    ordering = ['-date_joined']

    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal Info', {'fields': ('full_name', 'role')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'full_name', 'role', 'password1', 'password2'),
        }),
    )


@admin.register(Teen)
class TeenAdmin(admin.ModelAdmin):
    list_display = ['bol_key', 'full_name', 'email', 'area', 'education_level', 'is_active', 'date_registered']
    list_filter = ['area', 'education_level', 'is_active', 'date_registered']
    search_fields = ['full_name', 'email', 'bol_key', 'phone']
    readonly_fields = ['bol_key', 'qr_code', 'date_registered']
    ordering = ['-date_registered']

    fieldsets = (
        ('Basic Information', {
            'fields': ('full_name', 'email', 'phone', 'bol_key', 'qr_code')
        }),
        ('Parent Information', {
            'fields': ('parent_name', 'parent_phone')
        }),
        ('Demographics', {
            'fields': ('area', 'education_level')
        }),
        ('Status', {
            'fields': ('is_active', 'date_registered')
        }),
    )


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['teen', 'service_type', 'date', 'check_in_time', 'usher', 'check_in_method']
    list_filter = ['service_type', 'date', 'check_in_method']
    search_fields = ['teen__full_name', 'teen__bol_key', 'usher__full_name']
    readonly_fields = ['check_in_time', 'date']
    ordering = ['-check_in_time']

    fieldsets = (
        ('Attendance Information', {
            'fields': ('teen', 'service_type', 'date', 'check_in_time')
        }),
        ('Check-in Details', {
            'fields': ('usher', 'check_in_method')
        }),
    )
