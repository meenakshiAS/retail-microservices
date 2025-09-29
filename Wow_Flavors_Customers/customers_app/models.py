from django.db import models


class Customer(models.Model):
    customer_name = models.CharField(max_length=120)
    mobile = models.CharField(max_length=20)

    def __str__(self):
        return self.customer_name