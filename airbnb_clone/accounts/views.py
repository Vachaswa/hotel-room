from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.http import require_http_methods
from .models import User
from bookings.models import Booking
from properties.models import Property

@require_http_methods(["GET", "POST"])
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        user_type = request.POST.get('user_type', 'guest')
        
        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})
        
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            user_type=user_type
        )
        login(request, user)
        return redirect('home')
    
    return render(request, 'register.html')

@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def admin_dashboard(request):
    if not request.user.is_superuser:
        return redirect('home')

    total_users = User.objects.count()
    total_owners = User.objects.filter(user_type='owner').count()
    total_guests = User.objects.filter(user_type='guest').count()

    return render(request, 'admin_dashboard.html', {
        'total_users': total_users,
        'total_owners': total_owners,
        'total_guests': total_guests,
    })

@login_required
def owner_dashboard(request):
    if request.user.user_type != 'owner':
        return redirect('home')

    properties = Property.objects.filter(owner=request.user)
    bookings = Booking.objects.filter(property__owner=request.user)

    total_earning = sum(b.total_price for b in bookings)

    return render(request, 'owner_dashboard.html', {
        'properties': properties,
        'bookings': bookings,
        'total_earning': total_earning
    })