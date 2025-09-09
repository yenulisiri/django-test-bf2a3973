from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_serializer_valid_data(self):
        data = {
            'num1': 10,
            'num2': 5,
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, 15)

    def test_serializer_invalid_data_divide_by_zero(self):
        data = {
            'num1': 10,
            'num2': 0,
            'operation': 'divide'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], "Division by zero is not allowed.")

    def test_serializer_invalid_operation(self):
        data = {
            'num1': 10,
            'num2': 5,
            'operation': 'invalid'
        }
        serializer = CalculationSerializer(data=data)
        with self.assertRaises(ValidationError) as context:
            serializer.is_valid(raise_exception=True) # Force the validation error
        self.assertIn('operation', serializer.errors)

    def test_serializer_missing_required_field(self):
        data = {
            'num1': 10,
            'operation': 'add'  # Missing num2
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num2', serializer.errors)