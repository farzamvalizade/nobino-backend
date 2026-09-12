from django.utils import timezone
from django.db import models

# Create your models here.


class Bread(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام")
    slug = models.SlugField(unique=True, verbose_name="آدرس")

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Bakery(models.Model):
    name = models.CharField(max_length=200, verbose_name="نام")

    owner = models.ForeignKey(
        "users.User",
        on_delete=models.PROTECT,
        related_name="owned_bakeries",
        verbose_name="صاحب نانوایی",
    )

    province = models.CharField(max_length=100, verbose_name="استان")
    city = models.CharField(max_length=100, verbose_name="شهر")
    neighborhood = models.CharField(max_length=100, verbose_name="محله")

    address = models.TextField()

    latitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        null=True,
        blank=True,
        verbose_name="عرض جغرافیایی",
    )

    longitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        null=True,
        blank=True,
        verbose_name="طول جغرافیایی",
    )

    is_active = models.BooleanField(default=True, verbose_name="فعال/غیرفعال")

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")
    updated_at = models.DateTimeField(
        auto_now=True, verbose_name="تاریخ آخرین به روز رسانی"
    )

    def __str__(self):
        return self.name

    @property
    def is_open(self):
        now = timezone.localtime()

        current_weekday = now.weekday()
        current_time = now.time()

        return self.working_hours.filter(
            weekday=current_weekday,
            start_time__lte=current_time,
            end_time__gte=current_time,
            is_active=True,
        ).exists()


class BakeryImage(models.Model):
    bakery = models.ForeignKey(
        Bakery,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="نانوایی",
    )

    image = models.ImageField(
        upload_to="bakeries/",
        verbose_name="تصویر",
    )

    order = models.PositiveIntegerField(default=0, verbose_name="ترتیب")

    is_active = models.BooleanField(default=True, verbose_name="فعال/غیرفعال")

    class Meta:
        ordering = ["order", "id"]


class BakeryBread(models.Model):
    bakery = models.ForeignKey(
        Bakery,
        on_delete=models.CASCADE,
        related_name="bread_configs",
        verbose_name="نانوایی",
    )

    bread = models.ForeignKey(
        Bread,
        on_delete=models.PROTECT,
        related_name="bakery_configs",
        verbose_name="نان",
    )

    price = models.PositiveIntegerField(default=5000, verbose_name="قیمت")

    daily_capacity = models.PositiveIntegerField(verbose_name="ظرفیت روزانه")

    is_available = models.BooleanField(default=True, verbose_name="موجود؟")

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["bakery", "bread"],
                name="unique_bakery_bread",
            )
        ]

    def __str__(self):
        return f"{self.bakery} - {self.bread}"


class Oven(models.Model):
    bakery = models.ForeignKey(
        Bakery, on_delete=models.CASCADE, related_name="ovens", verbose_name="نانوایی"
    )

    duration_minutes = models.PositiveIntegerField(verbose_name="مدت زمان هر فر")

    capacity = models.PositiveIntegerField(verbose_name="ظرفیت هر فر")

    is_active = models.BooleanField(default=True, verbose_name="فعال/غیرفعال")

    def __str__(self):
        return f"{self.bakery.name}"


class OvenBread(models.Model):
    oven = models.ForeignKey(
        Oven, on_delete=models.CASCADE, related_name="bread_configs", verbose_name="فر"
    )

    bread = models.ForeignKey(
        Bread,
        on_delete=models.CASCADE,
        related_name="oven_configs",
        verbose_name="نانوایی",
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["oven", "bread"],
                name="unique_oven_bread",
            )
        ]


class WorkingHour(models.Model):
    bakery = models.ForeignKey(
        Bakery,
        on_delete=models.CASCADE,
        related_name="working_hours",
        verbose_name="نانوایی",
    )

    weekday = models.PositiveSmallIntegerField(
        choices=[
            (0, "Monday"),
            (1, "Tuesday"),
            (2, "Wednesday"),
            (3, "Thursday"),
            (4, "Friday"),
            (5, "Saturday"),
            (6, "Sunday"),
        ],
        verbose_name="روزهای هفته",
    )

    start_time = models.TimeField(verbose_name="زمان شروع")
    end_time = models.TimeField(verbose_name="زمان پایان")

    is_active = models.BooleanField(default=True, verbose_name="فعال/غیرفعال")

    class Meta:
        ordering = ["weekday", "start_time"]
