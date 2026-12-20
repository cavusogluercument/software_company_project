from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    dependencies=[('inquiries','0001_initial')]
    operations=[
        migrations.CreateModel(name='Customer',fields=[
            ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
            ('name',models.CharField(max_length=160)),('company',models.CharField(blank=True,max_length=160)),
            ('email',models.EmailField(max_length=254)),('phone',models.CharField(blank=True,max_length=40)),
            ('notes',models.TextField(blank=True,max_length=2000)),('created_at',models.DateTimeField(auto_now_add=True)),
        ],options={'ordering':['name']}),
        migrations.CreateModel(name='Project',fields=[
            ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
            ('name',models.CharField(max_length=180)),('description',models.TextField(blank=True,max_length=3000)),
            ('status',models.CharField(choices=[('planned','Planned'),('in_progress','In progress'),('on_hold','On hold'),('completed','Completed')],db_index=True,default='planned',max_length=20)),
            ('start_date',models.DateField(blank=True,null=True)),('due_date',models.DateField(blank=True,null=True)),
            ('created_at',models.DateTimeField(auto_now_add=True)),
            ('customer',models.ForeignKey(blank=True,null=True,on_delete=django.db.models.deletion.PROTECT,related_name='projects',to='inquiries.customer')),
        ],options={'ordering':['-created_at']}),
        migrations.CreateModel(name='Proposal',fields=[
            ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
            ('reference',models.CharField(max_length=40,unique=True)),('title',models.CharField(max_length=180)),
            ('description',models.TextField(blank=True,max_length=3000)),('amount',models.DecimalField(decimal_places=2,max_digits=12)),
            ('currency',models.CharField(default='TRY',max_length=3)),
            ('status',models.CharField(choices=[('draft','Draft'),('sent','Sent'),('accepted','Accepted'),('rejected','Rejected')],db_index=True,default='draft',max_length=20)),
            ('valid_until',models.DateField(blank=True,null=True)),('created_at',models.DateTimeField(auto_now_add=True)),
            ('customer',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='proposals',to='inquiries.customer')),
        ],options={'ordering':['-created_at']}),
    ]
