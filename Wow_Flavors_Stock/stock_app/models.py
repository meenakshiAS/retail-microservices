from django.db import models


class StockItem(models.Model):
    item_name = models.CharField(max_length=120)
    quantity = models.IntegerField(default=0)
    price = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return f"{self.item_name} ({self.quantity})"