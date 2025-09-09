from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
import json

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user) # Authenticate if needed for permission checks. Remove if the views are anonymous

    def test_calculation_list_get(self):
        Calculation.objects.create(num1=10, num2=5, operation='add')
        Calculation.objects.create(num1=20, num2=10, operation='subtract')

        url = reverse('calculation-list')
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_calculation_create_post(self):
        url = reverse('calculation-list')
        data = {
            'num1': 10,
            'num2': 5,
            'operation': 'add'
        }
        response = self.client.post(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        self.assertEqual(Calculation.objects.get().result, 15)

    def test_calculation_create_post_divide_by_zero(self):
        url = reverse('calculation-list')
        data = {
            'num1': 10,
            'num2': 0,
            'operation': 'divide'
        }
        response = self.client.post(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)

    def test_calculation_detail_get(self):
        calculation = Calculation.objects.create(num1=10, num2=5, operation='add')
        url = reverse('calculation-detail', args=[calculation.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 10)

    def test_calculation_detail_put(self):
        calculation = Calculation.objects.create(num1=10, num2=5, operation='add')
        url = reverse('calculation-detail', args=[calculation.pk])
        data = {
            'num1': 20,
            'num2': 10,
            'operation': 'subtract'
        }
        response = self.client.put(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Calculation.objects.get(pk=calculation.pk).result, 10) #Check that the 'put' action worked.

    def test_calculation_detail_put_invalid_data(self):
        calculation = Calculation.objects.create(num1=10, num2=5, operation='add')
        url = reverse('calculation-detail', args=[calculation.pk])
        data = {
            'num1': 20,
            'num2': 0,
            'operation': 'divide'
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_calculation_detail_delete(self):
        calculation = Calculation.objects.create(num1=10, num2=5, operation='add')
        url = reverse('calculation-detail', args=[calculation.pk])
        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculation_detail_get_not_found(self):
        url = reverse('calculation-detail', args=[999])  # Non-existent PK
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)