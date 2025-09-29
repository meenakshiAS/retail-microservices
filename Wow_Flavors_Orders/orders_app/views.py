from .models import Order
from .serializers import OrderSerializer

from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet


class OrderViewSet(ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

