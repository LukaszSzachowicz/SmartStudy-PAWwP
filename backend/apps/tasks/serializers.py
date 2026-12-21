from django.utils import timezone
from rest_framework import serializers

from .models import Subject, Task


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = ('id', 'name', 'description', 'color_hex', 'semester', 'created_at')
        read_only_fields = ('id', 'created_at')

    def validate_name(self, value):
        if not value.strip():
            raise serializers.ValidationError('Nazwa przedmiotu nie może być pusta.')
        return value.strip()


class TaskSerializer(serializers.ModelSerializer):
    subject_name = serializers.CharField(source='subject.name', read_only=True)

    class Meta:
        model = Task
        fields = (
            'id',
            'subject',
            'subject_name',
            'title',
            'description',
            'due_date',
            'priority',
            'status',
            'estimated_minutes',
            'actual_minutes',
            'completed_at',
            'created_at',
            'updated_at',
        )
        read_only_fields = ('id', 'actual_minutes', 'completed_at', 'created_at', 'updated_at')

    def validate_subject(self, value):
        request = self.context.get('request')
        if value and request and value.user != request.user:
            raise serializers.ValidationError('Wybrany przedmiot nie należy do zalogowanego użytkownika.')
        return value

    def validate_estimated_minutes(self, value):
        if value is not None and value <= 0:
            raise serializers.ValidationError('Szacowany czas musi być większy niż 0 minut.')
        return value

    def create(self, validated_data):
        if validated_data.get('status') == Task.Status.DONE:
            validated_data['completed_at'] = timezone.now()
        return super().create(validated_data)

    def update(self, instance, validated_data):
        new_status = validated_data.get('status', instance.status)
        if new_status == Task.Status.DONE and instance.completed_at is None:
            validated_data['completed_at'] = timezone.now()
        elif new_status != Task.Status.DONE:
            validated_data['completed_at'] = None
        return super().update(instance, validated_data)