from django.contrib.auth.base_user import BaseUserManager

class Usermanager(BaseUserManager):
    use_in_migrations = True

    def _create_user(self, email, password, **extra_feilds):   # email & password are important while creating user even if other feild is present


        if not email:     #if they did not put email
            raise ValueError("the given email must be set") #throw these error the given email must be set
        email = self.normalize_email(email)    #change everything to lowercase
        user = self.model(email=email, **extra_feilds)
        user.set_password(password) #it is encrypting what the user password into a form that is not human readable
        user.save(using=self._db)
        return user

# After these then save the user information
    
    
    def Create_user(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_superuser', False)
        return self._create_user(email, password, **extra_fields)
    

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_staff', True)


        if extra_fields.get('is_superuser') is not True:
            raise ValueError('superuser must have is_superuser=True,')
        
        return self._create_user(email, password, **extra_fields)