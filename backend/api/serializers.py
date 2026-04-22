from rest_framework import serializers
from .models import Students

class StudentsSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=50)
    roll = serializers.IntegerField()
    city = serializers.CharField(max_length=50)

    def create(self,validated_data):
        return Students.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.roll = validated_data.get('roll', instance.roll)
        instance.city = validated_data.get('city', instance.city)
        instance.save()
        return instance    

# Field Validation
    def validate_roll(self, value):
        if value >=200:
            raise serializers.ValidationError('Seat full')
        return value        