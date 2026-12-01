from django.contrib.auth.models import AbstractUser
from django.db import models


from account.managers import CustomUserManager
from django.core.exceptions import ValidationError
def validate_image_extension(value):
    import os
    from django.core.exceptions import ValidationError

    ext = os.path.splitext(value.name)[1]  # Get the file extension
    valid_extensions = ['.jpg', '.jpeg', '.png']

    if not ext.lower() in valid_extensions:
        raise ValidationError('Only JPG and PNG files are allowed for the image.')

JOB_TYPE = (
    ('M', "Male"),
    ('F', "Female"),

)

ROLE = (
    ('employer', "Employer"),
    ('employee', "Employee"),
)

class User(AbstractUser):
    username = None
    email = models.EmailField(unique=True, blank=False,
                              error_messages={
                                  'unique': "A user with that email already exists.",
                              })
    role = models.CharField(choices=ROLE,  max_length=10)
    gender = models.CharField(choices=JOB_TYPE, max_length=1)
    image = models.ImageField(upload_to='profile_images/', blank=True, null=True,validators=[validate_image_extension])
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)


    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.email

    def get_full_name(self):
        return self.first_name+ ' ' + self.last_name
    objects = CustomUserManager()
