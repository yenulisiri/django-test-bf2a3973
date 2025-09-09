from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

class Calculation(models.Model):
    num1 = models.FloatField()
    num2 = models.FloatField()
    operation = models.CharField(max_length=10, choices=[
        ('add', 'Addition'),
        ('subtract', 'Subtraction'),
        ('multiply', 'Multiplication'),
        ('divide', 'Division'),
    ])
    result = models.FloatField(blank=True, null=True)

    def calculate(self):
        if self.operation == 'add':
            self.result = self.num1 + self.num2
        elif self.operation == 'subtract':
            self.result = self.num1 - self.num2
        elif self.operation == 'multiply':
            self.result = self.num1 * self.num2
        elif self.operation == 'divide':
            if self.num2 == 0:
                raise ValueError("Cannot divide by zero.")
            self.result = self.num1 / self.num2
        else:
            raise ValueError("Invalid operation.")
        self.save()