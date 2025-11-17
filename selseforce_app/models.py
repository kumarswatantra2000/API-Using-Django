from django.db import models

# Create your models here.

class Salesforce(models.Model):
    name=models.CharField(max_length=255)
    email=models.EmailField(unique=True)
    phone=models.CharField(max_length=20, blank=True, null=True)
    address=models.TextField(blank=True, null=True)
    salary=models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)


    def __str__(self):
        return self.name
