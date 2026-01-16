from django.db import models
# Create your models here.
class Motorcycle(models.Model):
    model = models.CharField(max_length=20)
    brand = models.CharField(max_length=23)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    color = models.CharField(max_length=20)
    desc = models.TextField(blank=True, null=True)
    year = models.IntegerField()
    engine_cc = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=False)

