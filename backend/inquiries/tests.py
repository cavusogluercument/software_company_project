from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Inquiry

class InquiryApiTests(APITestCase):
    def test_health_endpoint(self):
        response = self.client.get('/api/health/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'ok')

    def test_public_can_submit_valid_inquiry(self):
        response = self.client.post('/api/inquiries/', {
            'name': 'Example Customer',
            'email': 'customer@example.com',
            'company': 'Example Ltd',
            'service': 'Custom software',
            'message': 'I would like to discuss a project.'
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Inquiry.objects.count(), 1)

    def test_invalid_inquiry_is_rejected(self):
        response = self.client.post('/api/inquiries/', {
            'name': 'X', 'email': 'not-an-email', 'message': 'short'
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Inquiry.objects.count(), 0)

    def test_public_cannot_read_management_inquiries(self):
        Inquiry.objects.create(name='Private Customer', email='private@example.com', message='A private enquiry message.')
        response = self.client.get('/api/inquiries/manage/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_staff_can_list_and_update_inquiry_status(self):
        user = get_user_model().objects.create_user(username='staff', password='safe-test-password', is_staff=True)
        inquiry = Inquiry.objects.create(name='Example Customer', email='customer@example.com', message='A project enquiry message.')
        self.client.force_authenticate(user=user)
        response = self.client.get('/api/inquiries/manage/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        update = self.client.patch(f'/api/inquiries/manage/{inquiry.pk}/', {'status': 'in_progress'}, format='json')
        self.assertEqual(update.status_code, status.HTTP_200_OK)
        inquiry.refresh_from_db()
        self.assertEqual(inquiry.status, 'in_progress')
