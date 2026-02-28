from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    class Meta:
        db_table = 'store_customers'
        indexes = [
            models.Index(fields=['name']),
        ]
class Product(models.Model):
    member_choices = [
        ('B', 'Bronze'),
        ('S', 'Silver'),
        ('G', 'Gold')
    ]
    sku = models.CharField(max_length=100, primary_key=True)
    title = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    last_update = models.DateTimeField(auto_now=True)
    email = models.EmailField(unique=True)
    model = models.CharField(max_length=100, choices=member_choices)
    # customer = models.OneToOneField(Customer, on_delete=models.CASCADE)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)