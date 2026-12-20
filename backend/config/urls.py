from django.contrib import admin
from django.urls import path
from inquiries import views

urlpatterns=[
 path('admin/',admin.site.urls),
 path('api/health/',views.health),
 path('api/inquiries/',views.create_inquiry),
 path('api/inquiries/manage/',views.manage_inquiries),
 path('api/inquiries/manage/<int:pk>/',views.update_inquiry),
 path('api/customers/',views.customers),
 path('api/customers/<int:pk>/',views.update_customer),
 path('api/projects/',views.projects),
 path('api/projects/<int:pk>/',views.update_project),
 path('api/proposals/',views.proposals),
 path('api/proposals/<int:pk>/',views.update_proposal),
]
