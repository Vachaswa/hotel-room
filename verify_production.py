#!/usr/bin/env python
"""
Production Readiness Verification Script
Checks all critical components before deployment
"""

import os
import sys
import django
from pathlib import Path

# Setup Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "airbnb_clone.settings")
sys.path.insert(0, str(Path(__file__).parent / "airbnb_clone"))

try:
    django.setup()
    from django.db import connection
    from django.conf import settings
    print("✓ Django setup successful")
except Exception as e:
    print(f"✗ Django setup failed: {e}")
    sys.exit(1)

def check_database():
    """Check database connection and tables"""
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
        tables = connection.introspection.table_names()
        print(f"✓ Database connected: {len(tables)} tables found")
        required_tables = [
            'accounts_user', 'properties_property', 'bookings_booking'
        ]
        for table in required_tables:
            if table not in tables:
                print(f"✗ Missing table: {table}")
                return False
        print("✓ All required tables present")
        return True
    except Exception as e:
        print(f"✗ Database error: {e}")
        return False

def check_settings():
    """Verify production settings"""
    checks = {
        "DEBUG": settings.DEBUG is False,
        "ALLOWED_HOSTS": len(settings.ALLOWED_HOSTS) > 0,
        "DATABASES configured": 'default' in settings.DATABASES,
        "Database backend": settings.DATABASES['default']['ENGINE'] != '',
        "Static files": settings.STATIC_URL is not None,
        "Media files": settings.MEDIA_URL is not None,
    }
    
    all_pass = True
    for check, result in checks.items():
        if result:
            print(f"✓ {check}")
        else:
            print(f"✗ {check}")
            all_pass = False
    return all_pass

def check_dependencies():
    """Check critical dependencies"""
    dependencies = [
        ('psycopg2', 'PostgreSQL adapter'),
        ('gunicorn', 'Production server'),
        ('whitenoise', 'Static file serving'),
        ('django', 'Web framework'),
        ('PIL', 'Image processing'),
    ]
    
    all_installed = True
    for module, description in dependencies:
        try:
            __import__(module)
            print(f"✓ {description} ({module})")
        except ImportError:
            print(f"✗ {description} ({module}) - NOT INSTALLED")
            all_installed = False
    return all_installed

def check_static_files():
    """Check static files configuration"""
    try:
        from django.core.management import call_command
        # Don't actually collect, just verify settings
        if settings.STATIC_ROOT:
            print(f"✓ Static root configured: {settings.STATIC_ROOT}")
        else:
            print("✗ Static root not configured")
            return False
        return True
    except Exception as e:
        print(f"✗ Static files check failed: {e}")
        return False

def main():
    """Run all checks"""
    print("\n" + "="*50)
    print("🔍 PRODUCTION READINESS CHECK")
    print("="*50 + "\n")
    
    print("📊 DATABASE CHECK")
    print("-" * 50)
    db_ok = check_database()
    print()
    
    print("⚙️ SETTINGS CHECK")
    print("-" * 50)
    settings_ok = check_settings()
    print()
    
    print("📦 DEPENDENCIES CHECK")
    print("-" * 50)
    deps_ok = check_dependencies()
    print()
    
    print("📁 STATIC FILES CHECK")
    print("-" * 50)
    static_ok = check_static_files()
    print()
    
    print("="*50)
    if all([db_ok, settings_ok, deps_ok, static_ok]):
        print("✅ ALL CHECKS PASSED - READY FOR PRODUCTION!")
        print("="*50 + "\n")
        return 0
    else:
        print("❌ SOME CHECKS FAILED - REVIEW ABOVE")
        print("="*50 + "\n")
        return 1

if __name__ == "__main__":
    sys.exit(main())
