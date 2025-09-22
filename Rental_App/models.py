from django.db import models
import os
# Create your models here.
class Company(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    password = models.CharField(max_length=128)
    created_at = models.DateTimeField(auto_now_add=True)
    profile = models.FileField(upload_to=os.path.join('static', 'Company_Profiles'))


    def __str__(self):
        return self.full_name
    
    class Meta:
        db_table = 'Company'

class UserModel(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    password = models.CharField(max_length=128)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.full_name
    
    class Meta:
        db_table = 'UserModel'


class Vehicles(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    vehiclename = models.CharField(max_length=100)
    vehicletype = models.CharField(max_length=100)
    vehicle_number = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    image = models.FileField(upload_to=os.path.join('static', 'Vehicle_Images'))
    status = models.CharField(max_length=100, default='Available')
    rent = models.IntegerField()

    def __str__(self):
        return self.vehiclename
    
    class Meta:
        db_table = 'Vehicles'

class VehicleBooking(models.Model):
    vehicle = models.ForeignKey(Vehicles, on_delete=models.CASCADE)
    customer = models.ForeignKey(UserModel, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    total = models.IntegerField()
    status = models.CharField(max_length=100, default='Pending')
    pid  = models.IntegerField(null=True)
    pay_status = models.CharField(max_length=100, default='Pending')
    bookhrs = models.IntegerField(null=True)

    def __str__(self):
        return self.vehicle.vehiclename
    
    class Meta:
        db_table = 'VehicleBooking'


class Payments(models.Model):
    booking = models.ForeignKey(VehicleBooking, on_delete=models.CASCADE)
    cardnumber = models.IntegerField()
    cardholder = models.CharField(max_length=100)

    def __str__(self):
        return self.booking.vehicle.vehiclename
    
    class Meta:
        db_table = 'Payments'

