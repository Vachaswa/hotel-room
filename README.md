# 🏨 Airbnb Clone - Django Application

A fully functional Airbnb-like property rental platform built with Django, featuring user authentication, property listings, booking management, and modern UI.

## ✨ Features

- **User Authentication**: Register, login, logout with custom User model
- **User Roles**: Guest and Owner account types
- **Property Management**: Owners can add, edit properties with detailed amenities
- **Booking System**: Guests can book properties with real-time price calculation
- **Conflict Prevention**: Automatic detection of booking conflicts
- **Property Availability**: Hidden booked properties from home page
- **Admin Dashboard**: System statistics and management tools
- **Owner Dashboard**: Track property listings and earnings
- **Modern UI**: Responsive design with gradient backgrounds and smooth animations
- **Location-Based Discovery**: Properties grouped by city for easy browsing

## 🛠️ Tech Stack

- **Backend**: Django 5.2.11
- **Database**: PostgreSQL (Supabase)
- **Python**: 3.11.3
- **Frontend**: HTML5, CSS3, JavaScript
- **Image Handling**: Pillow
- **Production Server**: Gunicorn
- **Static Files**: WhiteNoise

## 📦 Installation & Setup

### Prerequisites
- Python 3.11.3 or higher
- PostgreSQL database (or Supabase)
- pip package manager

### 1. Clone & Setup Local Environment

```bash
git clone <your-repo-url>
cd hotel-room
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the root directory with the following:

```env
# Database Configuration
DB_ENGINE=django.db.backends.postgresql
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=your_supabase_password
DB_HOST=your_supabase_host
DB_PORT=5432

# Django Settings
DEBUG=True  # Set to False in production
SECRET_KEY=your-django-secret-key
ALLOWED_HOSTS=localhost,127.0.0.1
```

### 4. Apply Migrations

```bash
cd airbnb_clone
python manage.py migrate
```

### 5. Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

### 6. Collect Static Files (Production)

```bash
python manage.py collectstatic --noinput
```

### 7. Run Development Server

```bash
python manage.py runserver
```

Visit `http://localhost:8000` in your browser.

## 🚀 Deployment to Heroku

### Prerequisites
- Heroku account
- Heroku CLI installed

### Steps

1. **Create Heroku App**
   ```bash
   heroku create your-app-name
   ```

2. **Set Environment Variables**
   ```bash
   heroku config:set DB_ENGINE=django.db.backends.postgresql
   heroku config:set DB_NAME=postgres
   heroku config:set DB_USER=postgres
   heroku config:set DB_PASSWORD=your_password
   heroku config:set DB_HOST=your_host
   heroku config:set DB_PORT=5432
   heroku config:set DEBUG=False
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set ALLOWED_HOSTS=your-app-name.herokuapp.com
   ```

3. **Deploy**
   ```bash
   git push heroku main
   ```

4. **Run Migrations on Heroku**
   ```bash
   heroku run python manage.py migrate
   heroku run python manage.py createsuperuser
   ```

5. **Collect Static Files**
   ```bash
   heroku run python manage.py collectstatic --noinput
   ```

## 📂 Project Structure

```
airbnb_clone/
├── accounts/               # User authentication & profiles
│   ├── models.py          # Custom User model
│   ├── views.py           # Auth views
│   └── urls.py            # Auth routes
├── properties/            # Property listings
│   ├── models.py          # Property model with amenities
│   ├── views.py           # Property views
│   └── urls.py            # Property routes
├── bookings/              # Booking management
│   ├── models.py          # Booking model
│   ├── views.py           # Booking logic with conflict detection
│   └── urls.py            # Booking routes
├── templates/             # HTML templates
│   ├── base.html          # Base template with navigation
│   ├── home.html          # Property listings
│   ├── book_property.html # Booking form
│   ├── add_property.html  # Add property form
│   ├── register.html      # Registration form
│   ├── login.html         # Login form
│   ├── my_bookings.html   # Guest's bookings
│   ├── owner_dashboard.html # Owner's dashboard
│   └── admin_dashboard.html # Admin dashboard
└── static/                # CSS, JavaScript, Images
```

## 🔑 Key Models

### User (Custom)
- Email-based authentication
- `user_type`: 'guest' or 'owner'
- Profile information

### Property
- Owner (FK to User)
- Title, city, price, description
- Image support
- Amenities: rooms, AC, freezer, oven, washing machine, geyser
- Custom amenities text field

### Booking
- Guest (FK to User)
- Property (FK to Property)
- Check-in & Check-out dates
- Total price calculation

## 🎨 UI Features

- **Modern Gradient Design**: Primary colors #667eea → #764ba2 → #ff385c
- **Responsive Layout**: Works on mobile, tablet, and desktop
- **Smooth Animations**: 0.3s transitions on interactive elements
- **Emoji Icons**: Enhanced visual appeal and navigation
- **Location-Based Grouping**: Properties organized by city
- **Real-time Price Calculation**: Instant booking price updates

## 🔒 Security Features

- CSRF protection
- Secure password hashing
- User authentication required for bookings
- SQL injection prevention
- XSS protection
- SSL/TLS ready
- Environment variable protection

## 📝 Database Schema

### Supabase PostgreSQL Connection
- Host: `db.xviewcbkdtogorfyuawe.supabase.co`
- Port: `5432`
- Database: `postgres`
- User: `postgres`

**Tables:**
- `accounts_user` - User accounts
- `properties_property` - Property listings
- `bookings_booking` - Reservations
- `django_migrations` - Migration history
- `auth_*` - Django auth tables
- `django_*` - Django system tables

## 🧪 Testing

```bash
python manage.py test
```

## 📚 API Endpoints

### Authentication
- `POST /register/` - Register new user
- `POST /login/` - Login user
- `POST /logout/` - Logout user

### Properties
- `GET /` - Home page (list all properties)
- `POST /add-property/` - Add new property (owner only)
- `GET /property/<id>/book/` - Book property page

### Bookings
- `POST /property/<id>/book/` - Create booking
- `GET /my-bookings/` - View guest's bookings

### Admin
- `GET /admin/` - Django admin panel
- `GET /admin-dashboard/` - Admin statistics
- `GET /owner-dashboard/` - Owner statistics (owner only)

## 🐛 Troubleshooting

### Database Connection Issues
```bash
# Test database connection
python manage.py dbshell

# View migration history
python manage.py showmigrations
```

### Static Files Not Loading
```bash
python manage.py collectstatic --clear --noinput
```

### Missing Environment Variables
```bash
# Check current env vars
python manage.py shell
>>> import os
>>> print(os.getenv('DB_NAME'))
```

## 📞 Support & Contact

For issues or questions:
1. Check the Django logs: `python manage.py runserver 0.0.0.0:8000`
2. Review environment variables: Ensure .env file exists and is properly configured
3. Verify database connection: `python manage.py migrate --plan`

## 📄 License

This project is open source and available under the MIT License.

## 🚀 Future Enhancements

- [ ] Email notifications for bookings
- [ ] Payment gateway integration (Stripe/Razorpay)
- [ ] Property ratings and reviews
- [ ] Advanced search filters
- [ ] Chat messaging between guests and owners
- [ ] API endpoints for mobile app
- [ ] Automated testing suite
- [ ] CI/CD pipeline

---

**Made with ❤️ - Happy Hosting!**
