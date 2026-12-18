from django.contrib.auth.models import AbstractUser
from django.db import models

class UserRole(models.TextChoices):
    Restorant = 'Restorant', 'Restorant'
    NGO = 'NGO', 'NGO'
    Volunteer = 'Volunteer', 'Volunteer'
    Admin = 'Admin', 'Admin'


class User(AbstractUser):
    role = models.CharField(
        max_length=20,
        choices=UserRole.choices,
        default=UserRole.Volunteer,
    )


    phone_number = models.CharField(max_length=15, blank=True, null=True)


    is_verified = models.BooleanField(default=False)


    created_at = models.DateField(auto_now =True)

    updated_at = models.DateField(auto_now_add=True)


