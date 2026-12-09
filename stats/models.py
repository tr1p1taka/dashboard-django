from django.db import models

class Stat(models.Model):
    label = models.CharField(max_length=255)
    value = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.label} : {self.value}"