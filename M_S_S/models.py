from django.db import models
from django.contrib.auth.models import AbstractUser , Group , Permission

class User(AbstractUser):
    user_num = models.CharField(max_length=20,unique=True)
    location = models.CharField(max_length=100)
    image = models.ImageField(upload_to='images/',null=True)

    pass

class Doctor(User):
    part = models.CharField(max_length=100)
    address = models.CharField(max_length=100,null=True)

    def __str__(self):
        return self.username
    
    class Meta:
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'
    
class Patient(User):
    def __str__(self):
        return self.username

    class Meta:
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'

class Pharma(User):
    rate = models.CharField(max_length=10,default='2.5')
    rate_counter = models.CharField(max_length=1000,default='1')
    rate_sum = models.CharField(max_length=100000,null=True,default='2.5')
    address = models.CharField(max_length=100,null=True)
    

    def __str__(self):
        return self.username
    
    class Meta:
        verbose_name = 'Pharma'
        verbose_name_plural = 'Pharmas'

class Appointment(models.Model):
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE,null=True)
    patient = models.ForeignKey(Patient,on_delete=models.CASCADE,null=True)
    date = models.DateTimeField(null=True)
    state = models.CharField(max_length=10,default='red')

class Order(models.Model):
    pharma = models.ForeignKey(Pharma,on_delete=models.CASCADE,null=True)
    patient = models.ForeignKey(Patient,on_delete=models.CASCADE,null=True)
    order = models.CharField(max_length=5000)
    start_time = models.DateTimeField(null=True)
    end_time = models.DateTimeField(null=True)
    price = models.CharField(max_length=50,null=True)
    state = models.CharField(max_length=10,default='red')
    rated = models.BooleanField(default=False)

    
