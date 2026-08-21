from django.contrib import admin
from nobino.orders.models import Order, OrderItem

# Register your models here.

admin.site.register(Order)
admin.site.register(OrderItem)
