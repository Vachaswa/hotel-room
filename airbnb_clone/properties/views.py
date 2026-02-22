from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Property
from datetime import date
from django.db.models import Q

def home(request):
    from bookings.models import Booking
    
    city = request.GET.get('city', '').strip()
    
    # Get all properties excluding booked ones (any future or ongoing bookings)
    today = date.today()
    booked_property_ids = Booking.objects.filter(
        check_out__gt=today
    ).values_list('property_id', flat=True)
    
    all_properties = Property.objects.exclude(id__in=booked_property_ids)
    
    # Group properties by location
    properties_dict = {}
    
    if city:
        # Search for city - show exact matches first, then partial
        exact_match = all_properties.filter(city__iexact=city)
        partial_match = all_properties.filter(city__icontains=city).exclude(city__iexact=city)
        
        if exact_match.exists():
            properties_dict['Your Search: ' + city] = list(exact_match)
        
        if partial_match.exists():
            properties_dict['Similar Locations'] = list(partial_match)
        
        # Show all other cities
        other_properties = all_properties.exclude(city__icontains=city)
        if other_properties.exists():
            # Group by city
            all_cities = other_properties.values_list('city', flat=True).distinct().order_by('city')
            for c in all_cities:
                properties_dict[f'📍 {c}'] = list(other_properties.filter(city=c))
    else:
        # No search - group by city
        all_cities = all_properties.values_list('city', flat=True).distinct().order_by('city')
        for c in all_cities:
            city_props = all_properties.filter(city=c)
            properties_dict[f'📍 {c}'] = list(city_props)
    
    return render(request, 'home.html', {
        'properties_dict': properties_dict,
        'searched_city': city,
        'has_properties': any(properties_dict.values())
    })

@login_required
def add_property(request):
    if request.user.user_type != 'owner':
        return redirect('home')

    if request.method == 'POST':
        Property.objects.create(
            owner=request.user,
            title=request.POST['title'],
            city=request.POST['city'],
            price=request.POST['price'],
            description=request.POST['description'],
            image=request.FILES['image'],
            no_of_rooms=request.POST.get('no_of_rooms', 1),
            ac=request.POST.get('ac') == 'on',
            freezer=request.POST.get('freezer') == 'on',
            oven=request.POST.get('oven') == 'on',
            washing_machine=request.POST.get('washing_machine') == 'on',
            geyser=request.POST.get('geyser') == 'on',
            amenities=request.POST.get('amenities', '')
        )
        return redirect('owner_dashboard')

    return render(request, 'add_property.html')