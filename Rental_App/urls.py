from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name='index'),
    path('about/',views.about,name='about'),
    path('companyregister/',views.companyregister,name='companyregister'),
    path('customerregister/',views.customerregister,name='customerregister'),
    path('login/',views.login,name='login'),
    path('home/',views.home,name='home'),
    path('logout/',views.logout,name='logout'),
    path('addvehicles/',views.addvehicles,name='addvehicles'),
    path('vehicles/',views.vehicles,name='vehicles'),
    path('bookvehicle/<int:id>/',views.bookvehicle,name='bookvehicle'),
    path('mybookings/',views.mybookings,name='mybookings'),
    path('bookings/',views.bookings,name='bookings'),
    path('acceptbooking/<int:id>/',views.acceptbooking,name='acceptbooking'),
    path('rejectbooking/<int:id>/',views.rejectbooking,name='rejectbooking'),
    path('makepayment/<int:id>/',views.makepayment,name='makepayment'),
    path('pickup/<int:id>/',views.pickup,name='pickup'),
    path('returnvehicle/<int:id>/',views.returnvehicle,name='returnvehicle'),
    path('updatevehicle/<int:id>/',views.updatevehicle,name='updatevehicle'),
    path('deletevehicle/<int:id>/',views.deletevehicle,name='deletevehicle'),



]