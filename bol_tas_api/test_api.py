#!/usr/bin/env python
"""
Script to test the BOL-TAS API endpoints
Run the development server first: python manage.py runserver
"""
import requests
import json

BASE_URL = "http://localhost:8000/v1"

def print_response(title, response):
    """Pretty print API response"""
    print(f"\n{'='*60}")
    print(f"{title}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except:
        print(f"Response: {response.text}")

def test_api():
    """Test all API endpoints"""
    
    # 1. Test Login (Get JWT Token)
    print("\n🔐 Testing Authentication...")
    login_data = {
        "email": "admin@breadoflife.org",
        "password": "admin123"
    }
    response = requests.post(f"{BASE_URL}/auth/login/", json=login_data)
    print_response("1. Admin Login", response)
    
    if response.status_code == 200:
        token = response.json()['access']
        headers = {"Authorization": f"Bearer {token}"}
    else:
        print("❌ Login failed! Cannot proceed with authenticated tests.")
        return
    
    # 2. Test Teen Registration (Public)
    print("\n👤 Testing Teen Registration...")
    teen_data = {
        "full_name": "Test Teen",
        "email": f"test.teen.{requests.utils.quote('test')}@example.com",
        "phone": "0241111111",
        "parent_name": "Test Parent",
        "parent_phone": "0242222222",
        "area": "Dansoman",
        "education_level": "JHS"
    }
    response = requests.post(f"{BASE_URL}/teens/register/", json=teen_data)
    print_response("2. Teen Registration", response)
    
    # 3. Test Teen Search
    print("\n🔍 Testing Teen Search...")
    response = requests.get(f"{BASE_URL}/teens/search/?q=Kofi", headers=headers)
    print_response("3. Teen Search", response)
    
    # 4. Test Check-In
    print("\n✅ Testing Check-In...")
    checkin_data = {
        "identifier": "26-001",
        "method": "bol_key",
        "service_type": "Sunday Service"
    }
    response = requests.post(f"{BASE_URL}/attendance/check-in/", json=checkin_data, headers=headers)
    print_response("4. Check-In", response)
    
    # 5. Test Dashboard Summary
    print("\n📊 Testing Dashboard Summary...")
    response = requests.get(f"{BASE_URL}/dashboard/summary/", headers=headers)
    print_response("5. Dashboard Summary", response)
    
    # 6. Test Dashboard Trends
    print("\n📈 Testing Dashboard Trends...")
    response = requests.get(f"{BASE_URL}/dashboard/trends/?weeks=4", headers=headers)
    print_response("6. Dashboard Trends", response)
    
    # 7. Test Area Distribution
    print("\n🥧 Testing Area Distribution...")
    response = requests.get(f"{BASE_URL}/dashboard/distro/", headers=headers)
    print_response("7. Area Distribution", response)
    
    # 8. Test Missing Members
    print("\n⚠️ Testing Missing Members...")
    response = requests.get(f"{BASE_URL}/dashboard/missing/", headers=headers)
    print_response("8. Missing Members", response)
    
    # 9. Test Demographics
    print("\n👥 Testing Demographics...")
    response = requests.get(f"{BASE_URL}/dashboard/demo/", headers=headers)
    print_response("9. Demographics", response)
    
    # 10. Test Usher Audit
    print("\n📋 Testing Usher Audit...")
    response = requests.get(f"{BASE_URL}/dashboard/ushers/?days=30", headers=headers)
    print_response("10. Usher Audit", response)
    
    # 11. Test Usher Management - List
    print("\n👮 Testing Usher Management (List)...")
    response = requests.get(f"{BASE_URL}/ushers/manage/", headers=headers)
    print_response("11. List Ushers", response)
    
    print("\n" + "="*60)
    print("✅ API Testing Complete!")
    print("="*60)
    print("\nNote: To test Excel export, visit:")
    print(f"  {BASE_URL}/reports/excel/")
    print("  (Include Authorization header with Bearer token)")

if __name__ == "__main__":
    print("🚀 Starting BOL-TAS API Tests...")
    print("Make sure the development server is running!")
    print("Run: python manage.py runserver")
    
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Could not connect to the API server.")
        print("Please make sure the development server is running:")
        print("  python manage.py runserver")
    except Exception as e:
        print(f"\n❌ Error: {e}")

