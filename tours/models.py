from django.db import models
from django.contrib.auth.models import User


class TourPackage(models.Model):

    operator = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=200)

    location = models.CharField(max_length=200)

    description = models.TextField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    duration = models.CharField(max_length=100)

    available_seats = models.PositiveIntegerField(
    default=10
)

    image = models.ImageField(
        upload_to='tour_images/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.title