# test_auth_simple.py
import requests

def test_route(url, method='GET', data=None):
    try:
        if method == 'GET':
            response = requests.get(url)
        else:
            response = requests.post(url, json=data)
        
        print(f"🌐 {method} {url}")
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print(f"   Response: {response.text}")
        return response
    except Exception as e:
        print(f"❌ Error: {e}")

# Test all routes
print("🔍 Testing all routes...")
test_route("http://localhost:5000/")
test_route("http://localhost:5000/api/test")
test_route("http://localhost:5000/api/auth/signup", "POST", {
    "name": "Test", "email": "test@test.com", "password": "123", "confirm_password": "123"
})
test_route("http://localhost:5000/api/auth/login", "POST", {
    "email": "test@test.com", "password": "123"
})