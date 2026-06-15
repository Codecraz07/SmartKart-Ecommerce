from django.db import models
from django.contrib.auth.models import User


class Product(models.Model):

    name = models.CharField(max_length=200)

    price = models.IntegerField()

    description = models.TextField()

    image = models.ImageField(
        upload_to='products/'
    )

    stock = models.IntegerField(
        default=1
    )

    def __str__(self):
        return self.name


class Profile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    image = models.ImageField(
        upload_to='profile/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.user.username