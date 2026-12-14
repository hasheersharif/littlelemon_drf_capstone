from datetime import date,time,timedelta
from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from .models import MenuItem, Booking
class MenuAPITests(APITestCase):
    def test_menu_list_public(self):
        MenuItem.objects.create(title="Greek Salad",price="12.50",inventory=10)
        r=self.client.get("/api/menu/")
        self.assertEqual(r.status_code,status.HTTP_200_OK)
        self.assertEqual(len(r.data),1)
    def test_menu_create_requires_login(self):
        r=self.client.post("/api/menu/",{"title":"Bruschetta","price":"8.50","inventory":20},format="json")
        self.assertEqual(r.status_code,status.HTTP_401_UNAUTHORIZED)
class BookingAPITests(APITestCase):
    def setUp(self):
        self.user=User.objects.create_user(username="reviewer",password="StrongPass123")
        self.client.force_authenticate(user=self.user)
    def test_booking_create(self):
        r=self.client.post("/api/bookings/",{"name":"Guest","no_of_guests":2,"booking_date":(date.today()+timedelta(days=1)).isoformat(),"booking_slot":"18:00:00"},format="json")
        self.assertEqual(r.status_code,status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(),1)
    def test_booking_list(self):
        Booking.objects.create(name="Guest",no_of_guests=2,booking_date=date.today()+timedelta(days=1),booking_slot=time(18))
        r=self.client.get("/api/bookings/")
        self.assertEqual(r.status_code,status.HTTP_200_OK)
class RegistrationTests(APITestCase):
    def test_register_returns_token(self):
        r=self.client.post("/api/register/",{"username":"learner","email":"learner@example.com","password":"StrongPass123"},format="json")
        self.assertEqual(r.status_code,status.HTTP_201_CREATED)
        self.assertIn("token",r.data)
