from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class Tarefas(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    user_created = models.ForeignKey(User, on_delete=models.CASCADE)
    checked = models.BooleanField(default=False)
    text = models.TextField()


    class Meta:
        ordering = ["created","checked"]