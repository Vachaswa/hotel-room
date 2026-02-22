from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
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
    
    # Prepare coordinates list for map (only properties with coords)
    properties_with_coords = []
    for p in Property.objects.exclude(id__in=booked_property_ids).exclude(latitude__isnull=True).exclude(longitude__isnull=True):
        if p.latitude and p.longitude:
            properties_with_coords.append({
                'id': p.id,
                'title': p.title,
                'city': p.city,
                'price': str(p.price),
                'latitude': float(p.latitude),
                'longitude': float(p.longitude),
                'image': p.image.url if p.image else None,
                'url': f"/book/{p.id}/",
            })

    return render(request, 'home.html', {
        'properties_dict': properties_dict,
        'searched_city': city,
        'has_properties': any(properties_dict.values()),
        'properties_with_coords': properties_with_coords,
    })


def nearby_properties(request):
    """Return JSON list of properties near provided lat/lon (radius in km)."""
    import json
    from math import radians, cos, sin, asin, sqrt

    try:
        lat = float(request.GET.get('lat'))
        lon = float(request.GET.get('lon'))
    except (TypeError, ValueError):
        return JsonResponse({'error': 'lat and lon required'}, status=400)

    radius_km = float(request.GET.get('radius', 50))

    # Exclude properties with future bookings
    from bookings.models import Booking
    today = date.today()
    booked_property_ids = Booking.objects.filter(check_out__gt=today).values_list('property_id', flat=True)

    def haversine(lat1, lon1, lat2, lon2):
        # convert decimal degrees to radians
        lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
        dlon = lon2 - lon1
        dlat = lat2 - lat1
        a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
        c = 2 * asin(sqrt(a))
        km = 6371 * c
        return km

    props = Property.objects.exclude(id__in=booked_property_ids).exclude(latitude__isnull=True).exclude(longitude__isnull=True)
    result = []
    for p in props:
        try:
            dist = haversine(lat, lon, float(p.latitude), float(p.longitude))
        except Exception:
            continue
        if dist <= radius_km:
            result.append({
                'id': p.id,
                'title': p.title,
                'city': p.city,
                'price': str(p.price),
                'latitude': float(p.latitude),
                'longitude': float(p.longitude),
                'distance_km': round(dist, 2),
                'image': p.image.url if p.image else None,
            })

    return JsonResponse({'properties': result})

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