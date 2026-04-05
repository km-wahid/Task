from rest_framework import serializers
from oparation.models import Task

class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'created_at', 'is_complete']
        read_only_fields = ['id', 'created_at']


    # 🔹 Field-level validation
    def validate_title(self, value):
        if len(value) < 5:
            raise serializers.ValidationError("Title must be at least 5 characters long")
        return value


    # 🔹 Object-level validation
    def validate(self, data):
        if not data.get('description'):
            raise serializers.ValidationError("Description cannot be empty")
        return data
