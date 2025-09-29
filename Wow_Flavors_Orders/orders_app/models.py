from django.db import models


class Order(models.Model):
    STATUS_OPTIONS = [
    ("pending", "Pending"),
    ("processing", "Processing"),
    ("completed", "Completed"),
    ("cancelled", "Cancelled"),
]

    customer_id = models.IntegerField()
    stock_id = models.IntegerField(null=True, blank=True)
    product_name = models.CharField(max_length=120)
    quantity = models.IntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=10,
        choices=STATUS_OPTIONS,
        default="pending"
    )


    def __str__(self):
        return f"Order {self.id} - {self.product_name} x {self.quantity} ({self.status})"