from django.db import models
import uuid
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser, PermissionsMixin




class UserManager(BaseUserManager):

    def create_user(self, email, password= None, **extra_fields):

        if not email:
            raise ValueError('Email Must be Required!')
        
        email = self.normalize_email(email)
        user = self.model(email = email, **extra_fields)
        user.set_password(password)
        user.save(using = self.db)
        return user
    

    def create_superuser(self, email, password = None, **extra_fields):

        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser',True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('role', 'admin')
        extra_fields.setdefault('invite_accepted', True)
        return self.create_user(email, password, **extra_fields)
    



class Role(models.TextChoices):
        
        ADMIN = 'admin', 'Admin'
        MANAGER = 'manager', 'Manager'
        USER = 'user', 'User'




class User(AbstractBaseUser, PermissionsMixin):
     
    id = models.UUIDField(primary_key = True, default = uuid.uuid4)
    email = models.EmailField(unique = True)
    role = models.CharField(max_length = 20, choices = Role.choices, default = Role.USER)
    invite_token = models.UUIDField(default = uuid.uuid4, null = True, blank = True )
    invite_accepted = models.BooleanField(default = False)

    is_staff = models.BooleanField(default = False)
    is_active = models.BooleanField(default = True)
    created_at = models.DateTimeField(auto_now_add = True)
    updated_at = models.DateTimeField(auto_now = True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = UserManager()


    def __str__(self):
         return self.email



    @property
    def is_admin(self):
         return self.role == Role.ADMIN
    


    @property
    def is_manager(self):
         return self.role == Role.MANAGER
    
