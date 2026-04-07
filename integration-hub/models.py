from django.db import models

class IntegrationLog(models.Model):
    student_id = models.CharField(max_length=10)
    endpoint = models.CharField(max_length=100)
    status = models.CharField(max_length=20, default="SUCCESS")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_id} - {self.endpoint} - {self.status}"