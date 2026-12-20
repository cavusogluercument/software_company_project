from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response
from rest_framework import status
from .models import Inquiry, Customer, Project, Proposal
from .serializers import InquirySerializer, CustomerSerializer, ProjectSerializer, ProposalSerializer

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
