from django.db import models
# Create your models here.
class House(models.Model):
    title = models.CharField(max_length=50)
    address = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    rooms = models.IntegerField()
    area = models.DecimalField(max_digits=8, decimal_places=2)
    floor = models.IntegerField()
    color = models.CharField(max_length=20)
    desc = models.TextField(blank=True, null=True)
    year = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=False)





