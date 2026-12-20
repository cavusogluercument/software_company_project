from django.db import models

class Inquiry(models.Model):
    STATUS_CHOICES=[('new','New'),('in_progress','In progress'),('closed','Closed')]
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=254)
    company=models.CharField(max_length=150,blank=True)
    service=models.CharField(max_length=80,blank=True)
    message=models.TextField(max_length=3000)
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='new',db_index=True)
    created_at=models.DateTimeField(auto_now_add=True,db_index=True)
    class Meta: ordering=['-created_at']
    def __str__(self): return f'{self.name} — {self.created_at:%Y-%m-%d}'

class Customer(models.Model):
    name=models.CharField(max_length=160)
    company=models.CharField(max_length=160,blank=True)
    email=models.EmailField()
    phone=models.CharField(max_length=40,blank=True)
    notes=models.TextField(max_length=2000,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=['name']
    def __str__(self): return self.company or self.name

class Project(models.Model):
    STATUS_CHOICES=[('planned','Planned'),('in_progress','In progress'),('on_hold','On hold'),('completed','Completed')]
    name=models.CharField(max_length=180)
    customer=models.ForeignKey(Customer,on_delete=models.PROTECT,related_name='projects',null=True,blank=True)
    description=models.TextField(max_length=3000,blank=True)
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='planned',db_index=True)
    start_date=models.DateField(null=True,blank=True)
    due_date=models.DateField(null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=['-created_at']
    def __str__(self): return self.name

class Proposal(models.Model):
    STATUS_CHOICES=[('draft','Draft'),('sent','Sent'),('accepted','Accepted'),('rejected','Rejected')]
    reference=models.CharField(max_length=40,unique=True)
    customer=models.ForeignKey(Customer,on_delete=models.PROTECT,related_name='proposals')
    title=models.CharField(max_length=180)
    description=models.TextField(max_length=3000,blank=True)
    amount=models.DecimalField(max_digits=12,decimal_places=2)
    currency=models.CharField(max_length=3,default='TRY')
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='draft',db_index=True)
    valid_until=models.DateField(null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=['-created_at']
    def __str__(self): return self.reference
