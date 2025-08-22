from django.db import models
from django.utils import timezone

class ProcessSnapshot(models.Model):
    hostname = models.CharField(max_length=255)
    timestamp = models.DateTimeField(default=timezone.now)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-timestamp']

class Process(models.Model):
    snapshot = models.ForeignKey(ProcessSnapshot, on_delete=models.CASCADE, related_name='processes')
    pid = models.IntegerField()
    ppid = models.IntegerField(null=True, blank=True)
    name = models.CharField(max_length=255)
    cpu_percent = models.FloatField(default=0.0)
    memory_percent = models.FloatField(default=0.0)
    memory_info = models.BigIntegerField(default=0)
    status = models.CharField(max_length=50, default='running')
    create_time = models.FloatField(null=True, blank=True)
    
    class Meta:
        ordering = ['pid']

class APIKey(models.Model):
    key = models.CharField(max_length=255, unique=True)
    name = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
