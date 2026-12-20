from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    dependencies=[('inquiries','0002_crm_models')]
    operations=[
        migrations.CreateModel(name='Employee',fields=[
            ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
            ('name',models.CharField(max_length=160)),('work_email',models.EmailField(max_length=254,unique=True)),
            ('job_title',models.CharField(max_length=120)),('department',models.CharField(blank=True,max_length=100)),
            ('is_active',models.BooleanField(db_index=True,default=True)),('start_date',models.DateField(blank=True,null=True)),
            ('created_at',models.DateTimeField(auto_now_add=True)),
        ],options={'ordering':['name']}),
        migrations.CreateModel(name='Task',fields=[
            ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
            ('title',models.CharField(max_length=180)),('description',models.TextField(blank=True,max_length=3000)),
            ('status',models.CharField(choices=[('todo','To do'),('in_progress','In progress'),('blocked','Blocked'),('done','Done')],db_index=True,default='todo',max_length=20)),
            ('priority',models.CharField(choices=[('low','Low'),('normal','Normal'),('high','High'),('urgent','Urgent')],db_index=True,default='normal',max_length=20)),
            ('due_date',models.DateField(blank=True,null=True)),('created_at',models.DateTimeField(auto_now_add=True)),
            ('assignee',models.ForeignKey(blank=True,null=True,on_delete=django.db.models.deletion.PROTECT,related_name='tasks',to='inquiries.employee')),
            ('project',models.ForeignKey(blank=True,null=True,on_delete=django.db.models.deletion.PROTECT,related_name='tasks',to='inquiries.project')),
        ],options={'ordering':['due_date','-created_at']}),
    ]
