"""Test API endpoints"""
import requests
import time
import sys

API_URL = "http://localhost:5001"

print("=" * 60)
print("API ENDPOINT TESTS")
print("=" * 60)
print("\nMake sure API is running: python src/api/flask_api.py")
print("Waiting 3 seconds...")
time.sleep(3)

# Test 1: Health check
print("\n[TEST 1] Health Check")
try:
    response = requests.get(f"{API_URL}/health", timeout=5)
    print(f"  Status: {response.status_code}")
    print(f"  Response: {response.json()}")
except Exception as e:
    print(f"  [ERROR] {e}")
    print("\n  Please start the API first: python src/api/flask_api.py")
    sys.exit(1)

# Test 2: Get alerts
print("\n[TEST 2] Get Alerts (threshold=0.5)")
try:
    response = requests.get(f"{API_URL}/get_alerts?threshold=0.5", timeout=5)
    data = response.json()
    print(f"  Status: {response.status_code}")
    print(f"  Alert count: {data.get('alert_count', 0)}")
    if 'alerts' in data and len(data['alerts']) > 0:
        print(f"  First alert: {data['alerts'][0]}")
except Exception as e:
    print(f"  [ERROR] {e}")

# Test 3: Employee profile
print("\n[TEST 3] Employee Profile (10.0.5.17)")
try:
    response = requests.get(f"{API_URL}/employee_profile?employee_id=10.0.5.17", timeout=5)
    data = response.json()
    print(f"  Status: {response.status_code}")
    print(f"  Records: {data.get('records', 0)}")
    print(f"  Avg Risk Score: {data.get('avg_risk_score', 0):.3f}")
    print(f"  Max Risk Score: {data.get('max_risk_score', 0):.3f}")
except Exception as e:
    print(f"  [ERROR] {e}")

print("\n" + "=" * 60)
print("[SUCCESS] API tests completed!")
print("=" * 60)
