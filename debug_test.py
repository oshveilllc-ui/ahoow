#!/usr/bin/env python3
"""
Debug specific issues found in comprehensive testing
"""

import requests
import json
import time

BASE_URL = "https://dating-app-bugs-1.preview.emergentagent.com/api"

def test_chat_objectid_validation():
    """Test the specific ObjectId validation issues"""
    print("🔍 Testing Chat ObjectId Validation Issues...")
    
    # Login as Sophie
    login_response = requests.post(f"{BASE_URL}/auth/login", json={
        "email": "sophie@test.com",
        "password": "password123"
    })
    
    if login_response.status_code != 200:
        print("❌ Failed to login")
        return
    
    token = login_response.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Test 1: Send message with invalid ObjectId
    print("\n1. Testing POST /chat/send with invalid ObjectId...")
    response = requests.post(f"{BASE_URL}/chat/send", 
        json={"match_id": "invalid_id_123", "text": "Test"}, 
        headers=headers, 
        timeout=15
    )
    
    print(f"   Status: {response.status_code}")
    if response.status_code == 400:
        print("   ✅ CORRECT: Returns 400 Bad Request")
        print(f"   Response: {response.json()}")
    elif response.status_code == 500:
        print("   ❌ PROBLEM: Returns 500 Internal Server Error")
    else:
        print(f"   ⚠️  UNEXPECTED: Returns {response.status_code}")
    
    # Test 2: Get messages with invalid ObjectId
    print("\n2. Testing GET /chat/messages/invalid_id_123...")
    response = requests.get(f"{BASE_URL}/chat/messages/invalid_id_123", 
        headers=headers, 
        timeout=15
    )
    
    print(f"   Status: {response.status_code}")
    if response.status_code == 400:
        print("   ✅ CORRECT: Returns 400 Bad Request")
        print(f"   Response: {response.json()}")
    elif response.status_code == 500:
        print("   ❌ PROBLEM: Returns 500 Internal Server Error")
    else:
        print(f"   ⚠️  UNEXPECTED: Returns {response.status_code}")

def test_stripe_error_handling():
    """Test Stripe error handling"""
    print("\n🔍 Testing Stripe Error Handling...")
    
    # Login as Sophie
    login_response = requests.post(f"{BASE_URL}/auth/login", json={
        "email": "sophie@test.com",
        "password": "password123"
    })
    
    if login_response.status_code != 200:
        print("❌ Failed to login")
        return
    
    token = login_response.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Test invalid payment type
    print("\n1. Testing invalid payment type...")
    response = requests.post(f"{BASE_URL}/payments/create-checkout", 
        json={"payment_type": "invalid_type"}, 
        headers=headers, 
        timeout=15
    )
    
    print(f"   Status: {response.status_code}")
    if response.status_code == 400:
        print("   ✅ CORRECT: Returns 400 Bad Request")
        print(f"   Response: {response.json()}")
    else:
        print(f"   ⚠️  UNEXPECTED: Returns {response.status_code}")
        if response.content:
            print(f"   Response: {response.text}")

def test_admin_access_control():
    """Test admin access control"""
    print("\n🔍 Testing Admin Access Control...")
    
    # Login as Sophie (regular user)
    login_response = requests.post(f"{BASE_URL}/auth/login", json={
        "email": "sophie@test.com",
        "password": "password123"
    })
    
    if login_response.status_code != 200:
        print("❌ Failed to login as Sophie")
        return
    
    token = login_response.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Test admin stats access
    print("\n1. Testing regular user access to admin stats...")
    response = requests.get(f"{BASE_URL}/admin/stats", 
        headers=headers, 
        timeout=15
    )
    
    print(f"   Status: {response.status_code}")
    if response.status_code == 403:
        print("   ✅ CORRECT: Returns 403 Forbidden")
        print(f"   Response: {response.json()}")
    else:
        print(f"   ⚠️  UNEXPECTED: Returns {response.status_code}")
        if response.content:
            print(f"   Response: {response.text}")

if __name__ == "__main__":
    print("🚀 DEBUGGING SPECIFIC ISSUES FROM COMPREHENSIVE TEST")
    print("=" * 60)
    
    try:
        test_chat_objectid_validation()
        test_stripe_error_handling()
        test_admin_access_control()
    except Exception as e:
        print(f"❌ Error during testing: {e}")
    
    print("\n✅ Debug testing complete")