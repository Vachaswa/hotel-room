from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from properties.views import home, add_property
from bookings.views import book_property, my_bookings
from accounts.views import admin_dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('add-property/', add_property, name='add_property'),
    path('book/<int:pk>/', book_property, name='book_property'),
    path('my-bookings/', my_bookings, name='my_bookings'),
    path('', include('properties.urls')),
    path('', include('accounts.urls')),
    path('', include('bookings.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)