from django.db import models
class MenuItem(models.Model):
    title=models.CharField(max_length=100)
    price=models.DecimalField(max_digits=6,decimal_places=2)
    inventory=models.PositiveIntegerField(default=0)
    def __str__(self): return self.title
class Booking(models.Model):
    name=models.CharField(max_length=100)
    no_of_guests=models.PositiveSmallIntegerField(default=1)
    booking_date=models.DateField()
    booking_slot=models.TimeField()
    class Meta:
        ordering=["booking_date","booking_slot"]
        constraints=[models.UniqueConstraint(fields=["booking_date","booking_slot"],name="unique_booking_per_date_and_slot")]
    def __str__(self): return f"{self.name} - {self.booking_date} {self.booking_slot}"
