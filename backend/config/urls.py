from django.contrib import admin
from django.urls import path
from inquiries.views import health, create_inquiry
urlpatterns=[path('admin/',admin.site.urls),path('api/health/',health),path('api/inquiries/',create_inquiry)]
