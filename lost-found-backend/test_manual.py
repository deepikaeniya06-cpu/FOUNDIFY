# test_manual.py
import requests

def test_route(url):
    try:
        response = requests.get(url)
        print(f"🌐 {url}: Status {response.status_code}")
        print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ {url}: Error - {e}")

# Test routes
test_route("http://localhost:5000/")
test_route("http://localhost:5000/api/test")