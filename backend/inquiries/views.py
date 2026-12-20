from django.shortcuts import get_object_or_404
from django.http import HttpResponse
import csv
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response
from rest_framework import status
from .models import Inquiry, Customer, Project, Proposal, Employee, Task
from .serializers import InquirySerializer, CustomerSerializer, ProjectSerializer, ProposalSerializer, EmployeeSerializer, TaskSerializer

@api_view(['GET'])
@permission_classes([AllowAny])
def health(request):
    return Response({'status':'ok','service':'CavSoft enquiry API'})

@api_view(['POST'])
@permission_classes([AllowAny])
def create_inquiry(request):
    serializer=InquirySerializer(data=request.data)
    if serializer.is_valid():
        inquiry=serializer.save()
        return Response({'id':inquiry.pk,'status':'received','message':'Your enquiry has been recorded.'},status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAdminUser])
def manage_inquiries(request):
    return Response(InquirySerializer(Inquiry.objects.all()[:200],many=True).data)

@api_view(['PATCH'])
@permission_classes([IsAdminUser])
def update_inquiry(request,pk):
    inquiry=get_object_or_404(Inquiry,pk=pk)
    new_status=request.data.get('status')
    if new_status not in {choice[0] for choice in Inquiry.STATUS_CHOICES}:
        return Response({'status':['Choose a valid status.']},status=status.HTTP_400_BAD_REQUEST)
    inquiry.status=new_status
    inquiry.save(update_fields=['status'])
    return Response({'id':inquiry.pk,'status':inquiry.status})

def _collection(request, model, serializer_class):
    if request.method=='GET':
        return Response(serializer_class(model.objects.all()[:200],many=True).data)
    serializer=serializer_class(data=request.data)
    if serializer.is_valid():
        item=serializer.save()
        return Response(serializer_class(item).data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','POST'])
@permission_classes([IsAdminUser])
def customers(request): return _collection(request,Customer,CustomerSerializer)

@api_view(['GET','POST'])
@permission_classes([IsAdminUser])
def projects(request): return _collection(request,Project,ProjectSerializer)

@api_view(['GET','POST'])
@permission_classes([IsAdminUser])
def proposals(request): return _collection(request,Proposal,ProposalSerializer)

def _update_record(request, pk, model, serializer_class):
    item=get_object_or_404(model,pk=pk)
    serializer=serializer_class(item,data=request.data,partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['PATCH'])
@permission_classes([IsAdminUser])
def update_customer(request,pk): return _update_record(request,pk,Customer,CustomerSerializer)

@api_view(['PATCH'])
@permission_classes([IsAdminUser])
def update_project(request,pk): return _update_record(request,pk,Project,ProjectSerializer)

@api_view(['PATCH'])
@permission_classes([IsAdminUser])
def update_proposal(request,pk): return _update_record(request,pk,Proposal,ProposalSerializer)


@api_view(['GET'])
@permission_classes([IsAdminUser])
def export_records(request, resource):
    configs = {
        'customers': (Customer.objects.all(), ['id','name','company','email','phone','created_at']),
        'projects': (Project.objects.select_related('customer').all(), ['id','name','customer_id','status','start_date','due_date','created_at']),
        'proposals': (Proposal.objects.select_related('customer').all(), ['id','reference','customer_id','title','amount','currency','status','valid_until','created_at']),
        'inquiries': (Inquiry.objects.all(), ['id','name','email','company','service','status','created_at']),
        'employees': (Employee.objects.all(), ['id','name','work_email','job_title','department','is_active','start_date']),
        'tasks': (Task.objects.select_related('project','assignee').all(), ['id','title','project_id','assignee_id','status','priority','due_date']),
    }
    if resource not in configs:
        return Response({'detail':'Unknown export resource.'},status=status.HTTP_404_NOT_FOUND)
    queryset, fields = configs[resource]
    response=HttpResponse(content_type='text/csv; charset=utf-8')
    response['Content-Disposition']=f'attachment; filename="cavsoft-{resource}.csv"'
    response.write('\\ufeff')
    writer=csv.writer(response)
    writer.writerow(fields)
    for item in queryset.iterator():
        row=[]
        for field in fields:
            value=getattr(item,field,'')
            value='' if value is None else str(value)
            if value.startswith(('=','+','-','@','\\t','\\r')):
                value="'"+value
            row.append(value)
        writer.writerow(row)
    return response

@api_view(['GET','POST'])
@permission_classes([IsAdminUser])
def employees(request): return _collection(request,Employee,EmployeeSerializer)

@api_view(['PATCH'])
@permission_classes([IsAdminUser])
def update_employee(request,pk): return _update_record(request,pk,Employee,EmployeeSerializer)

@api_view(['GET','POST'])
@permission_classes([IsAdminUser])
def tasks(request): return _collection(request,Task,TaskSerializer)

@api_view(['PATCH'])
@permission_classes([IsAdminUser])
def update_task(request,pk): return _update_record(request,pk,Task,TaskSerializer)

from .models import FinanceEntry
from .serializers import FinanceEntrySerializer

@api_view(['GET','POST'])
@permission_classes([IsAdminUser])
def finance(request): return _collection(request,FinanceEntry,FinanceEntrySerializer)

@api_view(['PATCH'])
@permission_classes([IsAdminUser])
def update_finance(request,pk): return _update_record(request,pk,FinanceEntry,FinanceEntrySerializer)
