from django.contrib import admin
from .models import (
    User, Disease, Assessment, Consultation, PatientProfile, 
    AssessmentResult, UserActivity, WaterSource, Notification, DiseaseReport, DiseaseStatistics
)


# =========================
# User Admin
# =========================
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role', 'is_staff', 'is_active')
    list_filter = ('role', 'is_staff', 'is_active', 'date_joined')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal Info', {'fields': ('first_name', 'last_name', 'email', 'phone', 'address')}),
        ('Role Info', {'fields': ('role', 'specialization', 'license_number', 'is_verified')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )


# =========================
# Disease Admin
# =========================
@admin.register(Disease)
class DiseaseAdmin(admin.ModelAdmin):
    list_display = ('name', 'severity')
    list_filter = ('severity',)
    search_fields = ('name',)


# =========================
# Water Source Admin
# =========================
@admin.register(WaterSource)
class WaterSourceAdmin(admin.ModelAdmin):
    list_display = ('name', 'risk_level')
    list_filter = ('risk_level',)


# =========================
# Assessment Admin
# =========================
@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'water_source', 'risk_level', 'created_at')
    list_filter = ('risk_level', 'created_at', 'water_source')
    search_fields = ('patient__username', 'symptoms')
    readonly_fields = ('created_at', 'updated_at')


# =========================
# Consultation Admin
# =========================
@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'status', 'priority', 'requested_at')
    list_filter = ('status', 'priority', 'requested_at')
    search_fields = ('patient__username', 'doctor__username')


# =========================
# Patient Profile Admin
# =========================
@admin.register(PatientProfile)
class PatientProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'age', 'gender', 'blood_type')
    list_filter = ('gender', 'blood_type')
    search_fields = ('user__username', 'user__email')


# =========================
# Assessment Result Admin
# =========================
@admin.register(AssessmentResult)
class AssessmentResultAdmin(admin.ModelAdmin):
    list_display = ('user', 'predicted_disease', 'risk_level', 'created_at')
    list_filter = ('risk_level', 'created_at')
    search_fields = ('predicted_disease', 'user__username')


# =========================
# User Activity Admin
# =========================
@admin.register(UserActivity)
class UserActivityAdmin(admin.ModelAdmin):
    list_display = ('user', 'activity_type', 'created_at')
    list_filter = ('activity_type', 'created_at')
    search_fields = ('user__username', 'activity_type')


# =========================
# Notification Admin
# =========================
@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('user', 'title', 'is_read', 'created_at')
    list_filter = ('is_read', 'created_at', 'notification_type')
    search_fields = ('user__username', 'title')


# =========================
# Disease Report Admin
# =========================
@admin.register(DiseaseReport)
class DiseaseReportAdmin(admin.ModelAdmin):
    list_display = ('disease_type', 'city', 'state', 'severity_level', 'is_verified', 'created_at')
    list_filter = ('disease_type', 'severity_level', 'is_verified', 'created_at')
    search_fields = ('city', 'state', 'description', 'reporter__username')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Report Information', {'fields': ('reporter', 'disease_type', 'severity_level', 'is_verified')}),
        ('Location', {'fields': ('city', 'state', 'latitude', 'longitude')}),
        ('Details', {'fields': ('description', 'photo', 'affected_count')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )


# =========================
# Disease Statistics Admin
# =========================
@admin.register(DiseaseStatistics)
class DiseaseStatisticsAdmin(admin.ModelAdmin):
    list_display = ('disease', 'city', 'state', 'report_count', 'affected_population')
    list_filter = ('disease', 'city', 'state', 'last_updated')
    search_fields = ('disease', 'city', 'state')
    readonly_fields = ('last_updated',)

