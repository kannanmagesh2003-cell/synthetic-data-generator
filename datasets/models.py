from django.db import models
from django.conf import settings
from projects.models import Project


class Dataset(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="datasets"
    )

    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to="datasets/")
    created_at = models.DateTimeField(auto_now_add=True)

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="datasets"
    )
    row_count = models.IntegerField(default=0)
    column_count = models.IntegerField(default=0)

    def __str__(self):
        return self.name