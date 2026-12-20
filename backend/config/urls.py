from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from inquiries.auth import StaffTokenObtainPairView
from inquiries import views

urlpatterns=[
 path('admin/',admin.site.urls),
 path('api/health/',views.health),
 path('api/export/<str:resource>/',views.export_records),
 path('api/auth/token/',StaffTokenObtainPairView.as_view(),name='token_obtain_pair'),
 path('api/auth/token/refresh/',TokenRefreshView.as_view(),name='token_refresh'),
 path('api/inquiries/',views.create_inquiry),
 path('api/inquiries/manage/',views.manage_inquiries),
 path('api/inquiries/manage/<int:pk>/',views.update_inquiry),
 path('api/customers/',views.customers),
 path('api/customers/<int:pk>/',views.update_customer),
 path('api/projects/',views.projects),
 path('api/projects/<int:pk>/',views.update_project),
 path('api/proposals/',views.proposals),
 path('api/proposals/<int:pk>/',views.update_proposal),
 path('api/employees/',views.employees),
 path('api/employees/<int:pk>/',views.update_employee),
 path('api/tasks/',views.tasks),
 path('api/tasks/<int:pk>/',views.update_task),
 path('api/finance/',views.finance),
 path('api/finance/<int:pk>/',views.update_finance),
]
