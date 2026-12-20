from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies=[('inquiries','0003_hr_tasks')]
    operations=[migrations.CreateModel(name='FinanceEntry',fields=[
        ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
        ('reference',models.CharField(max_length=40,unique=True)),
        ('title',models.CharField(max_length=180)),
        ('kind',models.CharField(choices=[('income','Income'),('expense','Expense')],max_length=10)),
        ('amount',models.DecimalField(decimal_places=2,max_digits=12)),
        ('currency',models.CharField(default='TRY',max_length=3)),
        ('status',models.CharField(choices=[('pending','Pending'),('settled','Settled')],default='pending',max_length=10)),
        ('due_date',models.DateField(blank=True,null=True)),
        ('created_at',models.DateTimeField(auto_now_add=True)),
    ],options={'ordering':['-created_at']})]
