from django.contrib.auth.models import User
from rest_framework import serializers
from .models import MenuItem, Booking
class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model=MenuItem
        fields=["id","title","price","inventory"]
class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model=Booking
        fields=["id","name","no_of_guests","booking_date","booking_slot"]
class RegistrationSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True,min_length=8)
    class Meta:
        model=User
        fields=["id","username","email","password"]
    def create(self,validated_data): return User.objects.create_user(**validated_data)
