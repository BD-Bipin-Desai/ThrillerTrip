from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):

    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('TOURIST', 'Tourist'),
        ('TOUR_OPERATOR', 'Tour Operator'),
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='TOURIST'
    )

    def __str__(self):
        return self.user.username