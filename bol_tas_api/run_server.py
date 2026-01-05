#!/usr/bin/env python
"""
Optimized server runner for BOL-TAS API
This script runs the development server with optimized settings to avoid memory issues
"""
import os
import sys

# Prevent bytecode generation to reduce memory usage
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'

# Set Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bol_tas_api.settings')

try:
    from django.core.management import execute_from_command_line
except ImportError as exc:
    raise ImportError(
        "Couldn't import Django. Are you sure it's installed and "
        "available on your PYTHONPATH environment variable? Did you "
        "forget to activate a virtual environment?"
    ) from exc

# Run server with noreload option to prevent file watching issues
if __name__ == '__main__':
    print("🚀 Starting BOL-TAS API Server...")
    print("📍 Server will be available at: http://localhost:8000")
    print("📍 API Base URL: http://localhost:8000/v1/")
    print("📍 Admin Panel: http://localhost:8000/admin/")
    print("\n⚠️  Running with --noreload to prevent memory issues")
    print("💡 You'll need to restart the server manually after code changes\n")
    
    # Run server without auto-reload
    execute_from_command_line(['manage.py', 'runserver', '--noreload'])

