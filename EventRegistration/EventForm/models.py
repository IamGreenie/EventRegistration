from django.db import models

# Create your models here.
SESSION_CHOICES = [
    ('morning', 'Morning Session'),
    ('afternoon', 'Afternoon Session'),
    ('evening', 'Evening Session'),
]
DIETARY_CHOICES = [
    ('none', 'No Dietary Restrictions'),
    ('vegetarian', 'Vegetarian'),
    ('vegan', 'Vegan'),
    ('gluten_free', 'Gluten Free'),
    ('halal', 'Halal'),
    ('kosher', 'Kosher'),
    ]
class Attendee(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)
    session = models.CharField(max_length=20, choices=SESSION_CHOICES)
    dietary_restrictions = models.CharField(max_length=20, choices=DIETARY_CHOICES, default='none')

    def __str__(self):
        return self.full_name