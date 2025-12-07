from rest_framework import serializers
from M_S_S.models import Doctor , Appointment , Patient , Pharma , Order

class Doctor_Seria(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = ['username', 'password', 'image', 'user_num','location','part', 'address']


class Appoint_Seria(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ['id' ,'doctor', 'patient' ,'date','state']

        depth = 1

class Patient_Seria(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = ['username', 'password','image' , 'user_num', 'location']

class Pharma_Seria(serializers.ModelSerializer):
    class Meta:
        model = Pharma
        fields = ['username', 'password','image' , 'user_num', 'location','address' ,'rate']

class Order_Seria(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['id' ,'pharma', 'patient','order', 'price' ,'start_time','end_time','rated','state']

        depth = 1