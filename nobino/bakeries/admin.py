from django.contrib import admin
from nobino.bakeries.models import (
    Bread,
    Bakery,
    BakeryImage,
    BakeryBread,
    Oven,
    OvenBread,
    WorkingHour,
)

# Register your models here.
admin.site.register(Bread)
admin.site.register(Bakery)
admin.site.register(BakeryImage)
admin.site.register(BakeryBread)
admin.site.register(Oven)
admin.site.register(OvenBread)
admin.site.register(WorkingHour)
