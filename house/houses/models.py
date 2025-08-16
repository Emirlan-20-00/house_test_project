from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
from django.core.validators import MaxValueValidator, MinValueValidator


USER_ROLE = (
    ('buyer', 'Buyer'),
    ('seller', 'Seller')
)


class Profile(AbstractUser):
    phone_number = PhoneNumberField(region='KG', null=True, blank=True)
    role = models.CharField(max_length=15, choices=USER_ROLE, default='seller')

    def __str__(self):
        return self.username


class Property(models.Model):

    PROPERTY_TYPES = (
        ('apartment', 'Apartment'),
        ('house', 'House'),
        ('land', 'Land'),
        ('commercial', 'Commercial')
    )

    title = models.CharField(max_length=35)
    types = models.CharField(max_length=25, choices=PROPERTY_TYPES, default='apartment')
    description = models.TextField()
    region = models.CharField(max_length=45, null=True, blank=True, verbose_name='Область')
    city = models.CharField(max_length=45, null=True, blank=True)
    address = models.CharField(max_length=45, null=True, blank=True)
    area = models.CharField(max_length=20, null=True, blank=True, verbose_name='Аянты')
    price = models.DecimalField(max_digits=15, decimal_places=0)
    rooms = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 8)], null=True, blank=True)
    floor = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 29)])
    total_floor = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 29)])
    documents = models.BooleanField(default=True)
    created_date = models.DateField(auto_now_add=True, null=True, blank=True)
    seller = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='properties')

    def __str__(self):
        return self.title


class PropertyPhotos(models.Model):
    property_ph = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='Property_Images/')


class Review(models.Model):
    author = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='review_author')
    seller = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='seller_review', null=True, blank=True)
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)], null=True, blank=True)
    comment = models.TextField(null=True, blank=True)
