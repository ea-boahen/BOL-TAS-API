from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    # Public & Teen Endpoints
    TeenRegistrationView,
    TeenRecoverView,
    
    # Usher & Check-In Endpoints
    UsherLoginView,
    CheckInView,
    TeenSearchView,
    TeenDetailView,
    
    # Administrative Dashboard Endpoints
    DashboardSummaryView,
    DashboardTrendsView,
    DashboardDistributionView,
    DashboardMissingView,
    DashboardUshersView,
    DashboardDemographicsView,
    
    # Data Export & Management
    ExportExcelView,
    UsherManageView,
)

urlpatterns = [
    # Public & Teen Endpoints (No Auth Required)
    path('teens/register/', TeenRegistrationView.as_view(), name='teen-register'),
    path('teens/recover/', TeenRecoverView.as_view(), name='teen-recover'),
    
    # Usher & Check-In Endpoints (Usher/Admin Only)
    path('auth/login/', UsherLoginView.as_view(), name='usher-login'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    path('attendance/check-in/', CheckInView.as_view(), name='check-in'),
    path('teens/search/', TeenSearchView.as_view(), name='teen-search'),
    path('teens/<uuid:pk>/', TeenDetailView.as_view(), name='teen-detail'),
    
    # Administrative Dashboard (Admin Only)
    path('dashboard/summary/', DashboardSummaryView.as_view(), name='dashboard-summary'),
    path('dashboard/trends/', DashboardTrendsView.as_view(), name='dashboard-trends'),
    path('dashboard/distro/', DashboardDistributionView.as_view(), name='dashboard-distribution'),
    path('dashboard/missing/', DashboardMissingView.as_view(), name='dashboard-missing'),
    path('dashboard/ushers/', DashboardUshersView.as_view(), name='dashboard-ushers'),
    path('dashboard/demo/', DashboardDemographicsView.as_view(), name='dashboard-demographics'),
    
    # Data Export & Management (Admin Only)
    path('reports/excel/', ExportExcelView.as_view(), name='export-excel'),
    path('ushers/manage/', UsherManageView.as_view(), name='usher-manage'),
]

