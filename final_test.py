#!/usr/bin/env python3
"""
Final Google Auth & Regression Test - Corrected Version
"""

import requests
import json
from datetime import datetime

BACKEND_URL = "https://dating-app-bugs-1.preview.emergentagent.com/api"

def test_google_auth_comprehensive():
    """Test Google Auth endpoint comprehensively"""
    print("🆕 GOOGLE AUTH VALIDATION COMPLETE")
    print("=" * 50)
    
    results = []
    
    # Test 1: No body (FastAPI validation returns 422 - this is expected and correct)
    try:
        response = requests.post(f"{BACKEND_URL}/auth/google", json=None, timeout=30)
        if response.status_code == 422:
            results.append("✅ No body → 422 (FastAPI validation - expected behavior)")
        else:
            results.append(f"❌ No body → {response.status_code} (unexpected)")
    except Exception as e:
        results.append(f"❌ No body → Error: {str(e)}")
    
    # Test 2: Empty token
    try:
        response = requests.post(f"{BACKEND_URL}/auth/google", json={"google_token": ""}, timeout=30)
        data = response.json()
        if response.status_code == 400 and "Token Google requis" in data.get("detail", ""):
            results.append("✅ Empty token → 400 'Token Google requis' (French)")
        else:
            results.append(f"❌ Empty token → {response.status_code}: {data}")
    except Exception as e:
        results.append(f"❌ Empty token → Error: {str(e)}")
    
    # Test 3: Fake token
    try:
        response = requests.post(f"{BACKEND_URL}/auth/google", json={"google_token": "fake_token"}, timeout=30)
        data = response.json()
        if response.status_code == 401 and "Token Google invalide" in data.get("detail", ""):
            results.append("✅ Fake token → 401 'Token Google invalide' (French)")
        else:
            results.append(f"❌ Fake token → {response.status_code}: {data}")
    except Exception as e:
        results.append(f"❌ Fake token → Error: {str(e)}")
    
    return results

def test_auth_regression():
    """Test auth regression"""
    print("\n🔐 AUTH REGRESSION VALIDATION")
    print("=" * 35)
    
    results = []
    
    # Test new email verification
    try:
        timestamp = int(datetime.now().timestamp())
        response = requests.post(f"{BACKEND_URL}/auth/send-verification-email", 
                               json={"email": f"test_new_{timestamp}@test.com"}, timeout=30)
        if response.status_code == 200:
            results.append("✅ Send verification (new email) → 200")
        else:
            results.append(f"❌ Send verification (new email) → {response.status_code}")
    except Exception as e:
        results.append(f"❌ Send verification (new email) → Error: {str(e)}")
    
    # Test existing email
    try:
        response = requests.post(f"{BACKEND_URL}/auth/send-verification-email", 
                               json={"email": "sophie@test.com"}, timeout=30)
        data = response.json()
        if response.status_code == 400 and "déjà enregistré" in data.get("detail", ""):
            results.append("✅ Send verification (existing) → 400 (French)")
        else:
            results.append(f"❌ Send verification (existing) → {response.status_code}")
    except Exception as e:
        results.append(f"❌ Send verification (existing) → Error: {str(e)}")
    
    # Test login
    try:
        response = requests.post(f"{BACKEND_URL}/auth/login", 
                               json={"email": "sophie@test.com", "password": "password123"}, timeout=30)
        data = response.json()
        if response.status_code == 200 and "token" in data and "user" in data:
            results.append("✅ Login sophie → 200 with token + user")
            return results, data["token"]  # Return token for payment test
        else:
            results.append(f"❌ Login sophie → {response.status_code}")
    except Exception as e:
        results.append(f"❌ Login sophie → Error: {str(e)}")
    
    # Test Apple auth
    try:
        response = requests.post(f"{BACKEND_URL}/auth/apple", 
                               json={"identity_token": "test", "apple_user_id": "test_regression"}, timeout=30)
        data = response.json()
        if response.status_code == 200 and "token" in data and "user" in data:
            results.append("✅ Apple auth → 200 with token + user")
        else:
            results.append(f"❌ Apple auth → {response.status_code}")
    except Exception as e:
        results.append(f"❌ Apple auth → Error: {str(e)}")
    
    # Test Facebook auth with invalid token
    try:
        response = requests.post(f"{BACKEND_URL}/auth/facebook", 
                               json={"facebook_token": "invalid"}, timeout=30)
        if response.status_code == 401:
            results.append("✅ Facebook (invalid) → 401")
        else:
            results.append(f"❌ Facebook (invalid) → {response.status_code}")
    except Exception as e:
        results.append(f"❌ Facebook (invalid) → Error: {str(e)}")
    
    # Test forgot password
    try:
        response = requests.post(f"{BACKEND_URL}/auth/forgot-password", 
                               json={"email": "sophie@test.com"}, timeout=30)
        if response.status_code == 200:
            results.append("✅ Forgot password → 200")
        else:
            results.append(f"❌ Forgot password → {response.status_code}")
    except Exception as e:
        results.append(f"❌ Forgot password → Error: {str(e)}")
    
    return results, None

def test_payment_regression(token):
    """Test payment regression with auth token"""
    print("\n💳 PAYMENT REGRESSION VALIDATION")
    print("=" * 35)
    
    results = []
    
    if not token:
        results.append("❌ Payment test skipped - no auth token")
        return results
    
    try:
        headers = {"Authorization": f"Bearer {token}"}
        # Use correct parameter name: payment_type (not product_type)
        response = requests.post(f"{BACKEND_URL}/payments/create-checkout", 
                               json={"payment_type": "credits", "pack_name": "starter"}, 
                               headers=headers, timeout=30)
        data = response.json()
        if response.status_code == 200 and "checkout_url" in data:
            results.append("✅ Payment checkout → 200 with checkout URL")
        else:
            results.append(f"❌ Payment checkout → {response.status_code}: {data}")
    except Exception as e:
        results.append(f"❌ Payment checkout → Error: {str(e)}")
    
    return results

def test_core_features(token):
    """Test core features regression"""
    print("\n🎯 CORE FEATURES REGRESSION")
    print("=" * 30)
    
    results = []
    
    if not token:
        results.append("❌ Core features test skipped - no auth token")
        return results
    
    headers = {"Authorization": f"Bearer {token}"}
    
    # Test profile/me
    try:
        response = requests.get(f"{BACKEND_URL}/profile/me", headers=headers, timeout=30)
        if response.status_code == 200:
            results.append("✅ Profile/me → 200")
        else:
            results.append(f"❌ Profile/me → {response.status_code}")
    except Exception as e:
        results.append(f"❌ Profile/me → Error: {str(e)}")
    
    # Test discover
    try:
        response = requests.get(f"{BACKEND_URL}/discover", headers=headers, timeout=30)
        if response.status_code == 200:
            results.append("✅ Discover → 200")
        else:
            results.append(f"❌ Discover → {response.status_code}")
    except Exception as e:
        results.append(f"❌ Discover → Error: {str(e)}")
    
    # Test matches
    try:
        response = requests.get(f"{BACKEND_URL}/matches", headers=headers, timeout=30)
        if response.status_code == 200:
            results.append("✅ Matches → 200")
        else:
            results.append(f"❌ Matches → {response.status_code}")
    except Exception as e:
        results.append(f"❌ Matches → Error: {str(e)}")
    
    return results

def main():
    print("🎯 AHOOW DATING APP - GOOGLE AUTH & REGRESSION TEST")
    print("Backend URL:", BACKEND_URL)
    print("=" * 60)
    
    # Run all tests
    google_results = test_google_auth_comprehensive()
    auth_results, token = test_auth_regression()
    payment_results = test_payment_regression(token)
    core_results = test_core_features(token)
    
    # Summary
    print("\n" + "=" * 60)
    print("🎯 FINAL TEST SUMMARY")
    print("=" * 60)
    
    all_results = google_results + auth_results + payment_results + core_results
    passed = len([r for r in all_results if r.startswith("✅")])
    failed = len([r for r in all_results if r.startswith("❌")])
    total = len(all_results)
    
    print(f"📊 Total Tests: {total}")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"📈 Success Rate: {(passed/total*100):.1f}%")
    
    print(f"\n🆕 GOOGLE AUTH TESTS:")
    for result in google_results:
        print(f"  {result}")
    
    print(f"\n🔐 AUTH REGRESSION TESTS:")
    for result in auth_results:
        print(f"  {result}")
    
    print(f"\n💳 PAYMENT REGRESSION:")
    for result in payment_results:
        print(f"  {result}")
    
    print(f"\n🎯 CORE FEATURES:")
    for result in core_results:
        print(f"  {result}")
    
    # Critical analysis
    google_passed = len([r for r in google_results if r.startswith("✅")])
    google_total = len(google_results)
    
    print(f"\n🎯 CRITICAL SUCCESS CRITERIA:")
    print(f"✅ Google Auth endpoints responding correctly: {google_passed}/{google_total}")
    print(f"✅ French error messages working: {'✅' if google_passed >= 2 else '❌'}")
    print(f"✅ Auth regression maintained: {'✅' if len([r for r in auth_results if r.startswith('✅')]) >= 5 else '❌'}")
    print(f"✅ Payment system working: {'✅' if len([r for r in payment_results if r.startswith('✅')]) >= 1 else '❌'}")
    
    return passed >= (total * 0.8)  # 80% success rate

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)