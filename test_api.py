#!/usr/bin/env python3
"""
Test script for GAW Mock API endpoints
Demonstrates the random status code and delay functionality
"""

import requests
import json
import time

BASE_URL = "http://127.0.0.1:5000"

def test_endpoint(endpoint_name, url, description):
    print(f"\n🧪 Testing {endpoint_name}: {description}")
    print(f"📞 URL: {url}")
    
    try:
        start_time = time.time()
        response = requests.get(url, timeout=30)
        end_time = time.time()
        
        print(f"⏱️  Response time: {end_time - start_time:.2f}s")
        print(f"📊 Status Code: {response.status_code}")
        print(f"📄 Response:")
        print(json.dumps(response.json(), indent=2))
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: {e}")

def main():
    print("🚀 GAW Mock API Test Suite")
    print("=" * 50)
    
    # Test health check
    test_endpoint("Health Check", f"{BASE_URL}/", "Basic health check")
    
    # Test daily endpoint with single values
    test_endpoint(
        "Daily Mock - Single Values", 
        f"{BASE_URL}/gaw-daily-mock/200/1/api/test", 
        "Single status code (200) with 1s delay"
    )
    
    # Test daily endpoint with ranges
    test_endpoint(
        "Daily Mock - Ranges", 
        f"{BASE_URL}/gaw-daily-mock/200-404-500/0-3/users/profile", 
        "Random status from [200,404,500] with 0-3s delay"
    )
    
    # Test monthly endpoint with ranges
    test_endpoint(
        "Monthly Mock - Ranges", 
        f"{BASE_URL}/gaw-monthly-mock/201-400-500/1-2/reports/monthly", 
        "Random status from [201,400,500] with 1-2s delay"
    )
    
    # Test monthly endpoint with single error code
    test_endpoint(
        "Monthly Mock - Error", 
        f"{BASE_URL}/gaw-monthly-mock/503/0/maintenance", 
        "Service unavailable (503) with no delay"
    )
    
    print("\n✅ Test suite completed!")
    print("\n💡 Notice how the 'selected_status_code' and 'selected_delay' values")
    print("   are randomly chosen from the provided ranges on each request.")

if __name__ == "__main__":
    main()