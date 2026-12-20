from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Inquiry, Customer, Project, Proposal

class InquiryApiTests(APITestCase):
 def test_staff_can_obtain_jwt_pair(self):
  user=get_user_model().objects.create_user(username='jwtstaff',password='Strong-Test-Password-123!',is_staff=True)
  response=self.client.post('/api/auth/token/',{'username':'jwtstaff','password':'Strong-Test-Password-123!'},format='json')
  self.assertEqual(response.status_code,status.HTTP_200_OK)
  self.assertIn('access',response.data)
  self.assertIn('refresh',response.data)
 def test_non_staff_cannot_obtain_jwt_pair(self):
  get_user_model().objects.create_user(username='regular',password='Strong-Test-Password-123!')
  response=self.client.post('/api/auth/token/',{'username':'regular','password':'Strong-Test-Password-123!'},format='json')
  self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)

 def test_csv_export_requires_staff(self):
  self.assertEqual(self.client.get('/api/export/customers/').status_code,status.HTTP_401_UNAUTHORIZED)
 def test_staff_can_export_customer_csv(self):
  user=get_user_model().objects.create_user(username='exportstaff',password='Strong-Test-Password-123!',is_staff=True)
  Customer.objects.create(name='CSV Customer',email='csv@example.com')
  self.client.force_authenticate(user=user)
  response=self.client.get('/api/export/customers/')
  self.assertEqual(response.status_code,status.HTTP_200_OK)
  self.assertIn('text/csv',response['Content-Type'])
  self.assertIn(b'CSV Customer',response.content)
 def test_unknown_export_resource_is_not_found(self):
  user=get_user_model().objects.create_user(username='exportstaff2',password='Strong-Test-Password-123!',is_staff=True)
  self.client.force_authenticate(user=user)
  self.assertEqual(self.client.get('/api/export/unknown/').status_code,status.HTTP_404_NOT_FOUND)

 def test_staff_can_manage_employee_and_task(self):
  user=get_user_model().objects.create_user(username='hrmanager',password='Strong-Test-Password-123!',is_staff=True)
  self.client.force_authenticate(user=user)
  employee=self.client.post('/api/employees/',{'name':'Alex Morgan','work_email':'alex@cavsoft.example','job_title':'Software Engineer','department':'Engineering'},format='json')
  self.assertEqual(employee.status_code,status.HTTP_201_CREATED)
  task=self.client.post('/api/tasks/',{'title':'Prepare release checklist','assignee':employee.data['id'],'status':'todo','priority':'high'},format='json')
  self.assertEqual(task.status_code,status.HTTP_201_CREATED)
  update=self.client.patch(f"/api/tasks/{task.data['id']}/",{'status':'in_progress'},format='json')
  self.assertEqual(update.status_code,status.HTTP_200_OK)
  self.assertEqual(update.data['status'],'in_progress')
  from .models import Task
  self.assertEqual(Task.objects.get(pk=task.data['id']).status,'in_progress')
 def test_staff_can_export_employee_and_task_csv(self):
  user=get_user_model().objects.create_user(username='ops-export',password='Strong-Test-Password-123!',is_staff=True)
  self.client.force_authenticate(user=user)
  self.assertEqual(self.client.get('/api/export/employees/').status_code,status.HTTP_200_OK)
  self.assertEqual(self.client.get('/api/export/tasks/').status_code,status.HTTP_200_OK)
 def test_hr_and_tasks_are_staff_only(self):
  self.assertEqual(self.client.get('/api/employees/').status_code,status.HTTP_401_UNAUTHORIZED)
  self.assertEqual(self.client.get('/api/tasks/').status_code,status.HTTP_401_UNAUTHORIZED)

 def test_health_endpoint(self):
  response=self.client.get('/api/health/')
  self.assertEqual(response.status_code,status.HTTP_200_OK)
  self.assertEqual(response.data['status'],'ok')
 def test_public_can_submit_valid_inquiry(self):
  response=self.client.post('/api/inquiries/',{'name':'Example Customer','email':'customer@example.com','company':'Example Ltd','service':'Custom software','message':'I would like to discuss a project.'},format='json')
  self.assertEqual(response.status_code,status.HTTP_201_CREATED)
  self.assertEqual(Inquiry.objects.count(),1)
 def test_invalid_inquiry_is_rejected(self):
  response=self.client.post('/api/inquiries/',{'name':'X','email':'not-an-email','message':'short'},format='json')
  self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)
  self.assertEqual(Inquiry.objects.count(),0)
 def test_public_cannot_read_management_inquiries(self):
  Inquiry.objects.create(name='Private Customer',email='private@example.com',message='A private enquiry message.')
  self.assertEqual(self.client.get('/api/inquiries/manage/').status_code,status.HTTP_401_UNAUTHORIZED)
 def test_staff_can_list_and_update_inquiry_status(self):
  user=get_user_model().objects.create_user(username='staff',password='safe-test-password',is_staff=True)
  inquiry=Inquiry.objects.create(name='Example Customer',email='customer@example.com',message='A project enquiry message.')
  self.client.force_authenticate(user=user)
  self.assertEqual(self.client.get('/api/inquiries/manage/').status_code,status.HTTP_200_OK)
  update=self.client.patch(f'/api/inquiries/manage/{inquiry.pk}/',{'status':'in_progress'},format='json')
  self.assertEqual(update.status_code,status.HTTP_200_OK)
  inquiry.refresh_from_db()
  self.assertEqual(inquiry.status,'in_progress')
 def test_staff_can_create_customer_project_and_proposal(self):
  user=get_user_model().objects.create_user(username='manager',password='safe-test-password',is_staff=True)
  self.client.force_authenticate(user=user)
  customer=self.client.post('/api/customers/',{'name':'Jamie Parker','company':'Northstar Digital','email':'jamie@example.com'},format='json')
  self.assertEqual(customer.status_code,status.HTTP_201_CREATED)
  customer_id=customer.data['id']
  project=self.client.post('/api/projects/',{'name':'Corporate portal','customer':customer_id,'status':'planned'},format='json')
  self.assertEqual(project.status_code,status.HTTP_201_CREATED)
  proposal=self.client.post('/api/proposals/',{'reference':'PROP-TEST-001','customer':customer_id,'title':'Portal development','amount':'12500.00','currency':'TRY'},format='json')
  self.assertEqual(proposal.status_code,status.HTTP_201_CREATED)
  self.assertEqual(Customer.objects.count(),1)
  self.assertEqual(Project.objects.count(),1)
  self.assertEqual(Proposal.objects.count(),1)
 def test_proposal_amount_must_be_positive(self):
  user=get_user_model().objects.create_user(username='manager2',password='safe-test-password',is_staff=True)
  self.client.force_authenticate(user=user)
  customer=Customer.objects.create(name='Jamie Parker',email='jamie@example.com')
  response=self.client.post('/api/proposals/',{'reference':'PROP-TEST-002','customer':customer.pk,'title':'Invalid proposal','amount':'0.00'},format='json')
  self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)
 def test_staff_only_customer_api(self):
  self.assertEqual(self.client.get('/api/customers/').status_code,status.HTTP_401_UNAUTHORIZED)

 def test_finance_staff_only_and_positive_amount(self):
  self.assertEqual(self.client.get('/api/finance/').status_code,status.HTTP_401_UNAUTHORIZED)
  user=get_user_model().objects.create_user(username='finance',password='Strong-Test-Password-123!',is_staff=True)
  self.client.force_authenticate(user=user)
  payload={'reference':'FIN-001','title':'Service revenue','kind':'income','amount':'100.00'}
  response=self.client.post('/api/finance/',payload,format='json')
  self.assertEqual(response.status_code,status.HTTP_201_CREATED)
  update=self.client.patch(f"/api/finance/{response.data['id']}/",{'status':'settled'},format='json')
  self.assertEqual(update.data['status'],'settled')
  payload.update(reference='FIN-002',amount='-1.00')
  self.assertEqual(self.client.post('/api/finance/',payload,format='json').status_code,status.HTTP_400_BAD_REQUEST)
