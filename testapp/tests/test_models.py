from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_creation(self):
        calculation = Calculation.objects.create(
            num1=10,
            num2=5,
            operation='add'
        )
        self.assertEqual(calculation.num1, 10)
        self.assertEqual(calculation.num2, 5)
        self.assertEqual(calculation.operation, 'add')
        self.assertIsNone(calculation.result)

    def test_calculation_add(self):
        calculation = Calculation(num1=10, num2=5, operation='add')
        calculation.calculate()
        self.assertEqual(calculation.result, 15)

    def test_calculation_subtract(self):
        calculation = Calculation(num1=10, num2=5, operation='subtract')
        calculation.calculate()
        self.assertEqual(calculation.result, 5)

    def test_calculation_multiply(self):
        calculation = Calculation(num1=10, num2=5, operation='multiply')
        calculation.calculate()
        self.assertEqual(calculation.result, 50)

    def test_calculation_divide(self):
        calculation = Calculation(num1=10, num2=5, operation='divide')
        calculation.calculate()
        self.assertEqual(calculation.result, 2)

    def test_calculation_divide_by_zero(self):
        calculation = Calculation(num1=10, num2=0, operation='divide')
        with self.assertRaises(ValueError) as context:
            calculation.calculate()
        self.assertEqual(str(context.exception), "Cannot divide by zero.")

    def test_calculation_invalid_operation(self):
        calculation = Calculation(num1=10, num2=5, operation='invalid')
        with self.assertRaises(ValueError) as context:
            calculation.calculate()
        self.assertEqual(str(context.exception), "Invalid operation.")