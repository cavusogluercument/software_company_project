from rest_framework import serializers
from .models import Inquiry, Customer, Project, Proposal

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

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model=Customer
        fields=['id','name','company','email','phone','notes','created_at']
        read_only_fields=['id','created_at']
    def validate_name(self,value):
        value=value.strip()
        if len(value)<2: raise serializers.ValidationError('Name must contain at least 2 characters.')
        return value

class ProjectSerializer(serializers.ModelSerializer):
    customer_name=serializers.CharField(source='customer.name',read_only=True)
    class Meta:
        model=Project
        fields=['id','name','customer','customer_name','description','status','start_date','due_date','created_at']
        read_only_fields=['id','created_at','customer_name']
    def validate(self,attrs):
        start=attrs.get('start_date',getattr(self.instance,'start_date',None))
        due=attrs.get('due_date',getattr(self.instance,'due_date',None))
        if start and due and due<start:
            raise serializers.ValidationError({'due_date':'Due date cannot be before start date.'})
        return attrs

class ProposalSerializer(serializers.ModelSerializer):
    customer_name=serializers.CharField(source='customer.name',read_only=True)
    class Meta:
        model=Proposal
        fields=['id','reference','customer','customer_name','title','description','amount','currency','status','valid_until','created_at']
        read_only_fields=['id','created_at','customer_name']
    def validate_amount(self,value):
        if value<=0: raise serializers.ValidationError('Amount must be greater than zero.')
        return value
    def validate_currency(self,value):
        value=value.upper()
        if value not in {'TRY','USD','EUR','GBP'}: raise serializers.ValidationError('Unsupported currency.')
        return value
