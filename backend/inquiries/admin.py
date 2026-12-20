from django.contrib import admin
from .models import Inquiry, Customer, Project, Proposal

@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display=('id','name','email','service','status','created_at')
    list_filter=('status','service','created_at')
    search_fields=('name','email','company','message')
    readonly_fields=('created_at',)
    list_editable=('status',)

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display=('id','name','company','email','phone','created_at')
    search_fields=('name','company','email')
    readonly_fields=('created_at',)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display=('name','customer','status','start_date','due_date')
    list_filter=('status',)
    search_fields=('name','customer__name','customer__company')

@admin.register(Proposal)
class ProposalAdmin(admin.ModelAdmin):
    list_display=('reference','title','customer','amount','currency','status','valid_until')
    list_filter=('status','currency')
    search_fields=('reference','title','customer__name','customer__company')
