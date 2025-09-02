from django.db import models
from django.core.mail import send_mail
from django.contrib.auth.models import PermissionsMixin
from django.contrib.auth.base_user import AbstractBaseUser
from microsoft.managers import Usermanager



class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(('email address'), unique=True)   #"Translation" these is how it will show on the database
    first_name = models.CharField(('first name'), max_length = 30, blank=True)
    last_name = models.CharField(('last name'), max_length = 30, blank=True)
    phone_number = models.CharField(max_length=11) 
    date_joined = models.DateTimeField(('date joined'), auto_now_add=True) 
    is_active = models.BooleanField(('active'), default=True) 
    is_staff = models.BooleanField(('saff status'), default=False) 
    is_superuser = models.BooleanField(('superuser status'), default=False) 
    avatar = models.ImageField(upload_to='avatars/', null= True, blank=True)

    objects = Usermanager()

    USERNAME_FIELD = 'email'    #these specify what you want to login user
    REQUIRED_FIELDS = []


    class Meta:
        verbose_name_plural = "User"



