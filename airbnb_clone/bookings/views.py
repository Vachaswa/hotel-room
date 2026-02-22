from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Booking
from properties.models import Property
from datetime import datetime

@login_required
def book_property(request, pk):
    property = get_object_or_404(Property, pk=pk)
    booked_dates = Booking.objects.filter(property=property)

    if request.method == 'POST':
        check_in = datetime.strptime(request.POST['check_in'], "%Y-%m-%d").date()
        check_out = datetime.strptime(request.POST['check_out'], "%Y-%m-%d").date()

        # Check if property is already booked during this period
        existing_bookings = Booking.objects.filter(
            property=property,
            check_in__lt=check_out,
            check_out__gt=check_in
        )

        if existing_bookings.exists():
            return render(request, 'book_property.html', {
                'property': property,
                'booked_dates': booked_dates,
                'error': 'Property is already booked for the selected dates. Please choose different dates.'
            })

        # Check if check_out is after check_in
        if check_out <= check_in:
            return render(request, 'book_property.html', {
                'property': property,
                'booked_dates': booked_dates,
                'error': 'Check-out date must be after check-in date.'
            })

        days = (check_out - check_in).days
        total = days * property.price

        Booking.objects.create(
            guest=request.user,
            property=property,
            check_in=check_in,
            check_out=check_out,
            total_price=total
        )
        return redirect('my_bookings')

    return render(request, 'book_property.html', {
        'property': property,
        'booked_dates': booked_dates
    })

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(guest=request.user)
    return render(request, 'my_bookings.html', {'bookings': bookings})