from django.db import models


# Create your models here.
class Message(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=150, blank=False)
    email = models.EmailField(max_length=150, blank=False)
    Message = models.TextField(max_length=500, blank=False)

    def __str__(self):
        return self.name
