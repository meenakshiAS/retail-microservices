from . import views

from django.urls import path

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('customers/', views.customers_list, name='customers_list'),
    path("customers/add/", views.add_customer, name="add_customer"),
    path("customers/edit/<int:customer_id>/", views.edit_customer, name="edit_customer"),
    path("customers/delete/<int:customer_id>/", views.delete_customer, name="delete_customer"),
    path('orders/', views.orders_list, name='orders_list'),
    path("orders/add/", views.add_order, name="add_order"),
    path("orders/edit/<int:order_id>/", views.edit_order, name="edit_order"),
    path("orders/delete/<int:order_id>/", views.delete_order, name="delete_order"),
    path('stock/', views.stock_list, name='stock_list'),
    path("stock/add/", views.add_stock, name="add_stock"),
    path("stock/edit/<int:stock_id>/", views.edit_stock, name="edit_stock"),
    path("stock/delete/<int:stock_id>/", views.delete_stock, name="delete_stock"),
]

