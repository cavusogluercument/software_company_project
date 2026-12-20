from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response
from rest_framework import status
from .models import Inquiry
from .serializers import InquirySerializer

@api_view(['GET'])
@permission_classes([AllowAny])
def health(request):
    return Response({'status': 'ok', 'service': 'CavSoft enquiry API'})

@api_view(['POST'])
@permission_classes([AllowAny])
def create_inquiry(request):
    serializer = InquirySerializer(data=request.data)
    if serializer.is_valid():
        inquiry = serializer.save()
        return Response({'id': inquiry.pk, 'status': 'received', 'message': 'Your enquiry has been recorded.'}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAdminUser])
def manage_inquiries(request):
    inquiries = Inquiry.objects.all()[:200]
    return Response(InquirySerializer(inquiries, many=True).data)

@api_view(['PATCH'])
@permission_classes([IsAdminUser])
def update_inquiry(request, pk):
    inquiry = get_object_or_404(Inquiry, pk=pk)
    new_status = request.data.get('status')
    allowed = {choice[0] for choice in Inquiry.STATUS_CHOICES}
    if new_status not in allowed:
        return Response({'status': ['Choose a valid status.']}, status=status.HTTP_400_BAD_REQUEST)
    inquiry.status = new_status
    inquiry.save(update_fields=['status'])
    return Response({'id': inquiry.pk, 'status': inquiry.status})
