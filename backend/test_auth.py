# test_auth.py
import requests
import json

# Test signup
url = "http://localhost:5000/api/auth/signup"
data = {
    "name": "Test User",
    "email": "test@example.com", 
    "password": "password123",
    "confirm_password": "password123"
}

try:
    response = requests.post(url, json=data)
    print("Status Code:", response.status_code)
    print("Response:", response.json())
except Exception as e:
    print("Error:", e)