from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from apps.tasks.models import Subject, Task


class StudySession(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='study_sessions',
    )
    subject = models.ForeignKey(
        Subject,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='study_sessions',
    )
    task = models.ForeignKey(
        Task,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='study_sessions',
    )
    start_time = models.DateTimeField()
    end_time = models.DateTimeField(null=True, blank=True)
    duration_minutes = models.PositiveIntegerField()
    focus_rating = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )
    notes = models.TextField(blank=True, default='')

    class Meta:
        db_table = 'study_sessions'
        ordering = ['-start_time']

    def __str__(self):
        return f"Sesja {self.user.username} ({self.duration_minutes} min)"


class Goal(models.Model):
    class PeriodType(models.TextChoices):
        WEEKLY = 'weekly', 'Tygodniowy'
        MONTHLY = 'monthly', 'Miesięczny'

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='goals',
    )
    title = models.CharField(max_length=200)
    period_type = models.CharField(max_length=10, choices=PeriodType.choices)
    target_minutes = models.PositiveIntegerField(null=True, blank=True)
    target_tasks = models.PositiveIntegerField(null=True, blank=True)
    start_date = models.DateField()
    end_date = models.DateField()
    is_achieved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'goals'
        ordering = ['-start_date']

    def __str__(self):
        return self.title