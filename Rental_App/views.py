from django.shortcuts import render, redirect
from django.contrib import messages
from . models import *
from django.core.paginator import Paginator

# Create your views here.

def index(request):
    vehicles = Vehicles.objects.all()
    return render(request, 'index.html', {'vehicles':vehicles})

def about(request):
    return render(request, 'about.html')

def companyregister(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm')
        image = request.FILES['image']

        if password != confirm:
            messages.error(request, "Passwords do not match!")
            return redirect('register')  # replace with your actual URL name

       
        # Check if user already exists
        if Company.objects.filter(email=email).exists():
            messages.error(request, "Email is already registered.")
            return redirect('companyregister')

        Company.objects.create(
            full_name=full_name,
            email=email,
            phone=phone,
            address=address,
            password=password,
            profile=image

        ).save()
        messages.success(request, "Registration successful!")
        return redirect('login')  # replace with your login page

    return render(request, 'companyregister.html')

def customerregister(request):
    if request.method == 'POST':
        full_name = request.POST.get('customer_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm')

        if password != confirm:
            messages.error(request, "Passwords do not match!")
            return redirect('customerregister')  # replace with your actual URL name

        # Check if user already exists
        if UserModel.objects.filter(email=email).exists():
            messages.error(request, "Email is already registered.")
            return redirect('customerregister')

        UserModel.objects.create(
            full_name=full_name,
            email=email,
            phone=phone,
            address=address,
            password=password
        ).save()
        messages.success(request, "Registration successful!")
        return redirect('login')  # replace with your login page

    return render(request, 'customerregister.html')


def login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        if Company.objects.filter(email=email, password=password).exists():
            request.session['email'] = email
            request.session['login'] = 'Company'
            return redirect("home")
        elif UserModel.objects.filter(email=email, password=password).exists():
            request.session['email'] = email
            request.session['login'] = 'User'
            return redirect("home")
        else:
            messages.error(request, "Invalid Email or Password")
            return redirect('login')
        
    return render(request, 'login.html')


def home(request):
    login = request.session['login']
    
    vehicles = Vehicles.objects.all()
    return render(request, 'home.html', {'login':login,'vehicles':vehicles})

def logout(request):
    del request.session['login']
    del request.session['email']
    return redirect('index')


def addvehicles(request):
    login = request.session['login']
    email = request.session['email']
    company = Company.objects.get(email=email)
    if request.method == "POST":
        vehicle_number = request.POST.get("vehicleNumber")
        vehicle_type = request.POST.get("vehicleType")
        vehicle_name = request.POST.get("vehicleName")
        rent = request.POST.get("rentPerHour")
        image = request.FILES['vehicleImage']
        Vehicles.objects.create(
            company=company,
            vehicle_number=vehicle_number,
            vehicletype=vehicle_type,
            vehiclename=vehicle_name,
            rent=rent,
            image=image
        ).save()
        messages.success(request, 'Vehicles Added Successfully!')
        return redirect('addvehicles')
           
    return render(request, 'addvehicles.html',{'login':login})


def vehicles(request):
    login = request.session['login']
    email = request.session['email']
    if login == 'Company':
        vehicles = Vehicles.objects.filter(company__email=email)
    else:
        vehicles = Vehicles.objects.filter(status='Available')
    return render(request, 'vehicles.html',{'login':login,'vehicles':vehicles})
from django.core.mail import send_mail
from django.conf import settings

def bookvehicle(request, id):
    login = request.session['login']
    email = request.session['email']
    vehicles = Vehicles.objects.filter(id=id)

    if request.method == "POST":
        customer = UserModel.objects.get(email=email)
        vehicle = Vehicles.objects.get(id=id)

        total = request.POST['total']
        bookhrs = request.POST['bookhrs']

        booking = VehicleBooking.objects.create(
            customer=customer,
            vehicle=vehicle,
            total=total,
            bookhrs=bookhrs  
        )
        booking.save()

        # Using the exact column names
        vehiclename = vehicle.vehiclename
        vehicletype = vehicle.vehicletype
        vehicle_number = vehicle.vehicle_number

        # Sending email to the Customer
        send_mail(
            subject='Vehicle Booking Request Sent',
            message=(
                f'Hello {customer.full_name},\n\n'
                f'Your vehicle booking request has been sent successfully! Please wait for updates.\n\n'
                f'Booking Details:\n'
                f'Vehicle Name: {vehiclename}\n'
                f'Vehicle Type: {vehicletype}\n'
                f'Vehicle Number: {vehicle_number}\n'
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
            fail_silently=False,
        )

        # Sending email to the Vehicle Owner
        owner_email = vehicle.company.email
        send_mail(
            subject='New Vehicle Booking Request',
            message=(
                f'Hello {vehicle.company.full_name},\n\n'
                f'A new booking request has been made for your vehicle.\n\n'
                f'Booking Details:\n'
                f'Vehicle Name: {vehiclename}\n'
                f'Vehicle Type: {vehicletype}\n'
                f'Vehicle Number: {vehicle_number}\n'
                f'Please check your dashboard for more information.'
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[owner_email],
            fail_silently=False,
        )

        messages.success(request, 'Vehicle Book Request sent successfully!')
        return redirect('bookvehicle', id)

    return render(request, 'bookvehicle.html', {'id': id, 'login': login, 'vehicles': vehicles})


def mybookings(request):
    login = request.session['login']
    email = request.session['email']
    bookings = VehicleBooking.objects.filter(customer__email=email)
    paginator = Paginator(bookings, 4)  
    page_number = request.GET.get('page')  
    page_obj = paginator.get_page(page_number)  
    return render(request, 'mybookings.html', {'data':page_obj, 'login':login})

def bookings(request):
    login = request.session['login']
    email = request.session['email']
    bookings = VehicleBooking.objects.filter(vehicle__company__email=email)
    paginator = Paginator(bookings, 4)  
    page_number = request.GET.get('page')  
    page_obj = paginator.get_page(page_number)  
    return render(request, 'mybookings.html', {'data':page_obj, 'login':login})



def acceptbooking(request, id):
    booking = VehicleBooking.objects.get(id=id)
    booking.status = 'Accepted'
    booking.save()

    # Vehicle details
    vehicle = booking.vehicle
    vehiclename = vehicle.vehiclename
    vehicletype = vehicle.vehicletype
    vehicle_number = vehicle.vehicle_number

    # Send email to customer
    customer_email = booking.customer.email
    customer_name = booking.customer.full_name

    send_mail(
        subject='Vehicle Booking Accepted',
        message=(
            f'Hello {customer_name},\n\n'
            f'Your vehicle booking request has been accepted!\n\n'
            f'Booking Details:\n'
            f'Vehicle Name: {vehiclename}\n'
            f'Vehicle Type: {vehicletype}\n'
            f'Vehicle Number: {vehicle_number}\n\n'
            f'Please complete your payment to confirm your booking.'
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[customer_email],
        fail_silently=False,
    )

    messages.success(request, 'Booking Accepted Successfully!')
    return redirect('bookings')



def rejectbooking(request, id):
    booking = VehicleBooking.objects.get(id=id)
    booking.status = 'Rejected'
    booking.save()

    # Vehicle details
    vehicle = booking.vehicle
    vehiclename = vehicle.vehiclename
    vehicletype = vehicle.vehicletype
    vehicle_number = vehicle.vehicle_number

    # Send email to customer
    customer_email = booking.customer.email
    customer_name = booking.customer.full_name

    send_mail(
        subject='Vehicle Booking Rejected',
        message=(
            f'Hello {customer_name},\n\n'
            f'We regret to inform you that your vehicle booking request has been rejected.\n\n'
            f'Booking Details:\n'
            f'Vehicle Name: {vehiclename}\n'
            f'Vehicle Type: {vehicletype}\n'
            f'Vehicle Number: {vehicle_number}\n\n'
            f'For more details, please contact our support team.'
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[customer_email],
        fail_silently=False,
    )

    messages.success(request, 'Booking Rejected Successfully!')
    return redirect('bookings')

from django.shortcuts import render, redirect
from django.contrib import messages
from .models import VehicleBooking  # adjust based on your project
from django.core.mail import send_mail
from django.conf import settings

def makepayment(request, id):
    if 'login' not in request.session:
        return redirect('login')

    login = request.session['login']
    email = request.session['email']
    booking = VehicleBooking.objects.get(id=id)
    vehicle = booking.vehicle
    hours = booking.bookhrs
    total = vehicle.rent * hours

    if request.method == 'POST':
        card_number = request.POST.get('cardNumber')
        card_holder = request.POST.get('cardHolder')
        expiry = request.POST.get('expiry')
        cvv = request.POST.get('cvv')

        if not (card_number and card_holder and expiry and cvv):
            messages.error(request, "Please fill in all card details.")
            return redirect('makepayment', id=id)

        pay = Payments.objects.create(
            cardnumber=card_number,
            cardholder=card_holder,
            booking=booking
        )
        pay.save()

        data = Vehicles.objects.get(id=booking.vehicle.id)
        data.status = 'Not Available'
        data.save()

        booking.pid = pay.id
        booking.pay_status = "Paid"
        booking.save()

        # Vehicle details
        vehiclename = vehicle.vehiclename
        vehicletype = vehicle.vehicletype
        vehicle_number = vehicle.vehicle_number

        # Send Email to Customer
        customer_name = booking.customer.full_name
        customer_email = booking.customer.email
        send_mail(
            subject='Payment Successful',
            message=(
                f'Hello {customer_name},\n\n'
                f'Your payment of ₹{total} for the vehicle {vehiclename} has been successful. Thank you for choosing us!\n\n'
                f'Booking Details:\n'
                f'Vehicle Name: {vehiclename}\n'
                f'Vehicle Type: {vehicletype}\n'
                f'Vehicle Number: {vehicle_number}'
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[customer_email],
            fail_silently=False,
        )

        # Send Email to Owner
        owner_name = vehicle.company.full_name
        owner_email = vehicle.company.email
        send_mail(
            subject='Vehicle Payment Received',
            message=(
                f'Hello {owner_name},\n\n'
                f'Payment for your vehicle {vehiclename} has been received successfully. Please prepare the vehicle for the customer.\n\n'
                f'Booking Details:\n'
                f'Vehicle Name: {vehiclename}\n'
                f'Vehicle Type: {vehicletype}\n'
                f'Vehicle Number: {vehicle_number}'
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[owner_email],
            fail_silently=False,
        )

        messages.success(request, f"Payment of ₹{total} successful!")
        return redirect('mybookings')

    context = {
        'login': login,
        'email': email,
        'id': id,
        'vehicle': vehicle,
        'hours': hours,
        'total': total
    }
    return render(request, 'makepayment.html', context)


from django.core.mail import send_mail
from django.conf import settings

def pickup(request, id):
    booking = VehicleBooking.objects.get(id=id)
    booking.status = 'Vehicle Pickuped'
    booking.save()

    # Vehicle details
    vehicle = booking.vehicle
    vehiclename = vehicle.vehiclename
    vehicletype = vehicle.vehicletype
    vehicle_number = vehicle.vehicle_number

    # Customer details
    customer_name = booking.customer.full_name
    customer_email = booking.customer.email

    # Owner details
    owner_name = booking.vehicle.company.full_name
    owner_email = booking.vehicle.company.email

    # Send Email to Customer
    send_mail(
        subject='Vehicle Pickup Confirmation',
        message=(
            f'Hello {customer_name},\n\n'
            f'You have successfully picked up your vehicle {vehiclename}. Enjoy your ride and drive safely!\n\n'
            f'Booking Details:\n'
            f'Vehicle Name: {vehiclename}\n'
            f'Vehicle Type: {vehicletype}\n'
            f'Vehicle Number: {vehicle_number}'
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[customer_email],
        fail_silently=False,
    )

    # Send Email to Owner
    send_mail(
        subject='Vehicle Pickup Notification',
        message=(
            f'Hello {owner_name},\n\n'
            f'The customer {customer_name} has picked up your vehicle {vehiclename}.\n\n'
            f'Booking Details:\n'
            f'Vehicle Name: {vehiclename}\n'
            f'Vehicle Type: {vehicletype}\n'
            f'Vehicle Number: {vehicle_number}'
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[owner_email],
        fail_silently=False,
    )

    messages.success(request, 'Vehicle Pickuped Successfully!')
    return redirect('mybookings')


def returnvehicle(request, id):
    booking = VehicleBooking.objects.get(id=id)
    booking.status = 'Complete Trip'
    booking.save()

    data = Vehicles.objects.get(id=booking.vehicle.id)
    data.status = 'Not Available'
    data.save()

    # Send Email to Customer
    customer_name = booking.customer.full_name
    customer_email = booking.customer.email
    vehicle_name = booking.vehicle.vehiclename
    vehicle_type = booking.vehicle.vehicletype
    vehicle_number = booking.vehicle.vehicle_number

    send_mail(
        subject='Trip Completed Successfully',
        message=(
            f'Hello {customer_name},\n\n'
            f'Thank you for completing your trip with the vehicle {vehicle_name}.\n\n'
            f'Booking Details:\n'
            f'Vehicle Name: {vehicle_name}\n'
            f'Vehicle Type: {vehicle_type}\n'
            f'Vehicle Number: {vehicle_number}\n\n'
            f'We hope you had a great experience!'
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[customer_email],
        fail_silently=False,
    )

    # Send Email to Owner
    owner_name = booking.vehicle.company.full_name
    owner_email = booking.vehicle.company.email

    send_mail(
        subject='Vehicle Returned',
        message=(
            f'Hello {owner_name},\n\n'
            f'The vehicle {vehicle_name} has been successfully returned by the customer.\n\n'
            f'Booking Details:\n'
            f'Vehicle Name: {vehicle_name}\n'
            f'Vehicle Type: {vehicle_type}\n'
            f'Vehicle Number: {vehicle_number}\n\n'
            f'Please check the vehicle status and prepare it for the next booking!'
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[owner_email],
        fail_silently=False,
    )

    messages.success(request, 'Trip Completed Successfully!')
    return redirect('mybookings')



def updatevehicle(request, id):
    login = request.session['login']
    vehicle = Vehicles.objects.filter(id=id)

    if request.method == 'POST':
        vehicle = Vehicles.objects.get(id=id)

        vehicle.vehiclename = request.POST['vehicleName']
        vehicle.vehicletype = request.POST['vehicleType']
        vehicle.vehicle_number = request.POST['vehicleNumber']
        vehicle.rent = request.POST['rentPerHour']
        vehicle.status = request.POST['status']

        if 'vehicleImage' in request.FILES:
            vehicle.image = request.FILES['vehicleImage']

        vehicle.save()
        messages.success(request, 'Vehicle Updated Successfully!')
        return redirect('vehicles')

    return render(request, 'updatevehicle.html', {'id':id,'login':login,'vehicles': vehicle})



def deletevehicle(request, id):
    vehicle = Vehicles.objects.get(id=id)
    vehicle.delete()
    messages.success(request, 'Vehicle Deleted Successfully!')
    return redirect('vehicles')


