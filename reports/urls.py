from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('', views.report_list, name='report_list'),
    path('report/new/', views.report_create, name='report_issue'),
    path('report/<int:pk>/', views.report_detail, name='report_detail'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('data/', views.report_data, name='report_data'),
         
]
