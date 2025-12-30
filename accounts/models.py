from django.db import models

# Create your models here.

class registerations(models.Model):
    fullname = models.CharField(max_length=100)
    email = models.EmailField(max_length=20,primary_key=True)
    password = models.CharField(max_length=20)
    confirm_password = models.CharField(max_length=20)
    
    class Meta:
        db_table = "registeration"
    
    
    
    
