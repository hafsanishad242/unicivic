from django.contrib import admin
from .models import IssueReport

@admin.register(IssueReport)
class IssueReportAdmin(admin.ModelAdmin):
    list_display = ('id', 'category', 'latitude', 'longitude', 'reported_at', 'status')
    search_fields = ('category', 'description')
    list_filter = ('category', 'status', 'reported_at')
