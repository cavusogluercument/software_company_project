from rest_framework import serializers
from .models import Inquiry
class InquirySerializer(serializers.ModelSerializer):
    class Meta:
        model=Inquiry
        fields=['id','name','email','company','service','message','created_at']
        read_only_fields=['id','created_at']
    def validate_name(self,value):
        value=value.strip()
        if len(value)<2: raise serializers.ValidationError('Please enter your full name.')
        return value
    def validate_message(self,value):
        value=value.strip()
        if len(value)<10: raise serializers.ValidationError('Please provide at least 10 characters.')
        return value
