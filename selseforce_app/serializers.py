from rest_framework import serializers
from .models import *
class selseforceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Salesforce
        fields = '__all__'