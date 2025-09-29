from .models import Customer
from .serializers import CustomerSerializer

from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet


class CustomerViewSet(ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    
