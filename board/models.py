from django.db import models

class AnalogLog(models.Model):
    photo = models.ImageField(upload_to='photos/')
    description = models.CharField(max_length=100, blank=True, null=True) # 100자 이내 설명
    created_at = models.DateTimeField(auto_now_add=True)
