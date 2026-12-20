from django.http import JsonResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from .serializers import InquirySerializer
@api_view(['GET'])
@permission_classes([AllowAny])
def health(request): return Response({'status':'ok','service':'CavSoft enquiry API'})
@api_view(['POST'])
@permission_classes([AllowAny])
def create_inquiry(request):
    serializer=InquirySerializer(data=request.data)
    if serializer.is_valid():
        inquiry=serializer.save()
        return Response({'id':inquiry.pk,'status':'received','message':'Your enquiry has been recorded.'},status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
