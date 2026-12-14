from django.shortcuts import render
from rest_framework import generics, viewsets, status
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from .models import MenuItem, Booking
from .serializers import MenuItemSerializer, BookingSerializer, RegistrationSerializer
def home(request): return render(request,"restaurant/index.html")
class MenuItemViewSet(viewsets.ModelViewSet):
    queryset=MenuItem.objects.all().order_by("id")
    serializer_class=MenuItemSerializer
    permission_classes=[IsAuthenticatedOrReadOnly]
class BookingViewSet(viewsets.ModelViewSet):
    queryset=Booking.objects.all()
    serializer_class=BookingSerializer
    permission_classes=[IsAuthenticated]
class RegisterView(generics.CreateAPIView):
    serializer_class=RegistrationSerializer
    permission_classes=[AllowAny]
    def create(self,request,*args,**kwargs):
        serializer=self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user=serializer.save()
        token,_=Token.objects.get_or_create(user=user)
        return Response({"id":user.id,"username":user.username,"email":user.email,"token":token.key},status=status.HTTP_201_CREATED)
