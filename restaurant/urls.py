from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from .views import home, MenuItemViewSet, BookingViewSet, RegisterView
router=DefaultRouter()
router.register("menu",MenuItemViewSet,basename="menu")
router.register("bookings",BookingViewSet,basename="booking")
urlpatterns=[path("",home,name="home"),path("api/",include(router.urls)),path("api/register/",RegisterView.as_view(),name="register"),path("api/token/",obtain_auth_token,name="api_token_auth")]
