from rest_framework import serializers
from .models import CalibrationEvent

class CalibrationEventSerializer(serializers.ModelSerializer):
    operator_name = serializers.CharField(source='opidno.name', read_only=True) #gets operator name
    is_trainer = serializers.CharField(source='opidno.status', read_only=True) #gets operator status
    class Meta:
        model = CalibrationEvent
        fields = '__all__'