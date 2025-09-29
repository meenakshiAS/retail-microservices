from .models import StockItem
from .serializers import StockItemSerializer

from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet


class StockItemViewSet(ModelViewSet):
    queryset = StockItem.objects.all()
    serializer_class = StockItemSerializer