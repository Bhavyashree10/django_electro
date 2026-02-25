from django.shortcuts import render, redirect, get_object_or_404
from .models import Appointment
from django.contrib import messages
from .models import ContactMessage
from .models import Review
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User


# ---------- BASIC PAGES ----------
def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def gallery(request):
    return render(request, 'gallery.html')

def services(request):
    return render(request, 'services.html')

def book(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        city = request.POST.get('city')
        state = request.POST.get('state')
        pin = request.POST.get('pin')
        service = request.POST.get('service')
        description = request.POST.get('description')
        appointment_date = request.POST.get('appointment_date')

        

        Appointment.objects.create(
            name=name,
            email=email,
            phone_number=phone,
            address=address,
            city=city,
            state=state,
            pin_code=pin,
            request_type=service,
            description=description,
            appointment_date=appointment_date
        )
        return redirect('appointment')

    return render(request, 'book.html')


def appointment(request):
    appointments = Appointment.objects.all().order_by('-created_at')
    return render(request, 'appointment.html', {'appointments': appointments})


def view_appointment(request, id):
    appointment = get_object_or_404(Appointment, id=id)
    return render(request, 'view_appointment.html', {'appointment': appointment})

def delete_appointment(request, id):
    appointment = get_object_or_404(Appointment, id=id)
    appointment.delete()
    return redirect('appointment')


# ---------------- CONTACT FORM ----------------
def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        ContactMessage.objects.create(
            name=name,
            phone=phone,
            email=email,
            subject=subject,
            message=message
        )
        messages.success(request, "Message sent successfully!")
        return redirect('view_contact')
    return render(request, 'contact.html')


# ---------------- VIEW CONTACTS ----------------
def view_contact(request):
    contacts = ContactMessage.objects.all()
    return render(request, 'view_contact.html', {'contacts': contacts})


# ---------------- UPDATE CONTACT ----------------
def update_contact(request, pk):
    contact = get_object_or_404(ContactMessage, pk=pk)
    if request.method == 'POST':
        contact.name = request.POST.get('name')
        contact.phone = request.POST.get('phone')
        contact.email = request.POST.get('email')
        contact.subject = request.POST.get('subject')
        contact.message = request.POST.get('message')
        contact.save()
        messages.success(request, "Contact updated successfully!")
        return redirect('view_contact')
    return render(request, 'update_contact.html', {'contact': contact})


# ---------------- DELETE CONTACT ----------------
def delete_contact(request, pk):
    contact = get_object_or_404(ContactMessage, pk=pk)
    contact.delete()
    messages.success(request, "Contact deleted successfully!")
    return redirect('view_contact')


def reviews(request):
    # POST: create new review, then redirect to same page (so new review appears)
    if request.method == 'POST':
        name = request.POST.get('name') or 'Anonymous'
        message = request.POST.get('message', '').strip()
        if message:
            Review.objects.create(name=name, message=message)
            # optional success message
            messages.success(request, "Thanks — your review is posted!")
        else:
            messages.error(request, "Please type a message before sending.")
        return redirect('reviews')   # make sure the url name is 'reviews'

    # GET: show all reviews (newest first)
    all_reviews = Review.objects.all().order_by('-created_at')
    return render(request, 'reviews.html', {'reviews': all_reviews})

def register_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('register_user')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('register_user')

        user = User.objects.create_user(
            username=username,
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=password
        )
        user.save()
        messages.success(request, "Registration successful! You can now log in.")
        return redirect('login_user')
    
    return render(request, 'RegisterUser.html')


def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            from django.contrib.auth.models import User
            if User.objects.filter(username=username).exists():
                messages.error(request, "Wrong password! Please try again.")
            else:
                messages.error(request, "Invalid username.")
            return redirect('login_user')
    
    return render(request, 'LoginUser.html')