from django.conf import settings
from django.db import models


class ProgressReport(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='progress_reports',
    )
    period_start = models.DateField()
    period_end = models.DateField()
    total_study_minutes = models.PositiveIntegerField(default=0)
    tasks_completed = models.PositiveIntegerField(default=0)
    tasks_overdue = models.PositiveIntegerField(default=0)
    productivity_score = models.FloatField(null=True, blank=True)
    summary_payload = models.JSONField(null=True, blank=True)
    generated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'progress_reports'
        ordering = ['-generated_at']

    def __str__(self):
        return f"Raport {self.user.username}: {self.period_start} - {self.period_end}"