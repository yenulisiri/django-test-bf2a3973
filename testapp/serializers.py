from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'num1', 'num2', 'operation', 'result']
        read_only_fields = ['result']

    def validate(self, data):
        """
        Check that num2 is not zero when operation is divide.
        """
        if data['operation'] == 'divide' and data['num2'] == 0:
            raise serializers.ValidationError("Division by zero is not allowed.")
        return data

    def create(self, validated_data):
        calculation = Calculation(**validated_data)
        try:
            calculation.calculate()
        except ValueError as e:
            raise serializers.ValidationError(str(e))
        return calculation