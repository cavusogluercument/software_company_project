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
