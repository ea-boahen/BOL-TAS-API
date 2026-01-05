@echo off
echo ========================================
echo BOL-TAS API Server Starter
echo ========================================
echo.
echo Starting Django development server...
echo Server will be available at: http://localhost:8000
echo API Base URL: http://localhost:8000/v1/
echo Admin Panel: http://localhost:8000/admin/
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python manage.py runserver --noreload

pause

