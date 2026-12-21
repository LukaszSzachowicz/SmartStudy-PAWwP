from collections import defaultdict
from django.db.models import Q
from django.utils import timezone
from django.utils.dateparse import parse_date, parse_datetime
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Subject, Task
from .serializers import SubjectSerializer, TaskSerializer


class SubjectViewSet(viewsets.ModelViewSet):
    serializer_class = SubjectSerializer
    http_method_names = ['get', 'post', 'patch', 'delete', 'head', 'options']

    def get_queryset(self):
        return Subject.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    http_method_names = ['get', 'post', 'patch', 'delete', 'head', 'options']

    def get_queryset(self):
        queryset = Task.objects.filter(user=self.request.user).select_related('subject')
        params = self.request.query_params

        search = params.get('search')
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) | Q(description__icontains=search)
            )

        subject_id = params.get('subject')
        if subject_id and subject_id.isdigit():
            queryset = queryset.filter(subject_id=int(subject_id))

        task_status = params.get('status')
        if task_status:
            queryset = queryset.filter(status=task_status)

        priority = params.get('priority')
        if priority:
            queryset = queryset.filter(priority=priority)

        due_after = params.get('due_after')
        if due_after:
            dt = parse_datetime(due_after) or parse_date(due_after)
            if dt:
                queryset = queryset.filter(due_date__gte=dt)

        due_before = params.get('due_before')
        if due_before:
            dt = parse_datetime(due_before) or parse_date(due_before)
            if dt:
                queryset = queryset.filter(due_date__lte=dt)

        overdue = params.get('overdue')
        if overdue and overdue.lower() == 'true':
            queryset = queryset.filter(
                due_date__lt=timezone.now()
            ).exclude(status=Task.Status.DONE)

        return queryset

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'], url_path='summary')
    def summary(self, request):
        tasks = Task.objects.filter(user=request.user)
        now = timezone.now()

        total = tasks.count()
        completed = tasks.filter(status=Task.Status.DONE).count()
        overdue = tasks.filter(due_date__lt=now).exclude(status=Task.Status.DONE).count()
        pending = total - completed - overdue
        completion_rate = round((completed / total) * 100, 2) if total > 0 else 0.0

        return Response(
            {
                'total': total,
                'completed': completed,
                'pending': pending,
                'overdue': overdue,
                'completion_rate': completion_rate,
            },
            status=status.HTTP_200_OK,
        )

    @action(detail=False, methods=['get'], url_path='calendar')
    def calendar(self, request):
        month_param = request.query_params.get('month')  # np. 2026-12
        tasks = Task.objects.filter(
            user=request.user,
            due_date__isnull=False,
        ).select_related('subject')

        if month_param:
            try:
                year, month = map(int, month_param.split('-'))
                tasks = tasks.filter(due_date__year=year, due_date__month=month)
            except ValueError:
                return Response(
                    {'detail': 'Nieprawidłowy format parametru month. Użyj YYYY-MM.'},
                    status=status.HTTP_400_BAD_REQUEST,
                )

        grouped = defaultdict(list)
        for task in tasks:
            day_key = timezone.localtime(task.due_date).strftime('%Y-%m-%d')
            grouped[day_key].append(TaskSerializer(task, context={'request': request}).data)

        return Response(
            {
                'month': month_param or 'all',
                'days': dict(sorted(grouped.items())),
            },
            status=status.HTTP_200_OK,
        )