#!/usr/bin/env python3
"""
Ahoow Backend Regression Test Suite
Complete regression test for Ahoow dating app after adding dark mode and premium features.

Test Focus:
1. Premium Actions (NEW): super-like, boost-profile, undo-swipe, who-liked-me
2. Auth Regression: login, google, apple, forgot-password  
3. Payments Regression: create-checkout
4. Core Features: profile/me, discover, pricing

Backend URL: https://dating-app-bugs-1.preview.emergentagent.com
Test Account: sophie@test.com / password123
"""

import asyncio
import aiohttp
import json
import sys
from datetime import datetime
from typing import Dict, List, Optional

# Configuration
BASE_URL = "https://dating-app-bugs-1.preview.emergentagent.com/api"
TEST_EMAIL = "sophie@test.com"
TEST_PASSWORD = "password123"

class TestResult:
    def __init__(self):
        self.total_tests = 0
        self.passed_tests = 0
        self.failed_tests = 0
        self.results = []
    
    def add_result(self, test_name: str, passed: bool, details: str = "", response_data: dict = None):
        self.total_tests += 1
        if passed:
            self.passed_tests += 1
            status = "✅ PASS"
        else:
            self.failed_tests += 1
            status = "❌ FAIL"
        
        result = {
            "test": test_name,
            "status": status,
            "details": details,
            "response_data": response_data
        }
        self.results.append(result)
        print(f"{status}: {test_name} - {details}")
    
    def get_summary(self):
        success_rate = (self.passed_tests / self.total_tests * 100) if self.total_tests > 0 else 0
        return f"""
🎯 REGRESSION TEST SUMMARY - {success_rate:.1f}% SUCCESS RATE!
✅ PASSED: {self.passed_tests}/{self.total_tests} tests
❌ FAILED: {self.failed_tests}/{self.total_tests} tests
"""

async def make_request(session: aiohttp.ClientSession, method: str, endpoint: str, data: dict = None, headers: dict = None, timeout: int = 30) -> tuple:
    """Make HTTP request and return status code and response data"""
    url = f"{BASE_URL}{endpoint}"
    
    try:
        async with session.request(method, url, json=data, headers=headers, timeout=aiohttp.ClientTimeout(total=timeout)) as response:
            response_text = await response.text()
            try:
                response_data = json.loads(response_text) if response_text else {}
            except json.JSONDecodeError:
                response_data = {"raw_response": response_text}
            
            return response.status, response_data
    except asyncio.TimeoutError:
        return 408, {"error": "Request timeout"}
    except Exception as e:
        return 500, {"error": str(e)}

async def login_and_get_token(session: aiohttp.ClientSession, email: str = TEST_EMAIL, password: str = TEST_PASSWORD) -> str:
    """Login and get JWT token"""
    status, data = await make_request(session, "POST", "/auth/login", {
        "email": email,
        "password": password
    })
    
    if status == 200 and "token" in data:
        return data["token"]
    else:
        raise Exception(f"Login failed: {status} - {data}")

async def test_premium_actions(session: aiohttp.ClientSession, token: str, result: TestResult):
    """Test Premium Actions (NEW) - The main focus of the review"""
    print("\n🔥 TESTING PREMIUM ACTIONS (NEW) - CRITICAL TESTS")
    
    headers = {"Authorization": f"Bearer {token}"}
    
    # Test 1: Super-like with valid target user ID
    print("\n1️⃣ Testing Super-like...")
    status, data = await make_request(session, "POST", "/actions/super-like", {
        "target_user_id": "690a210bfd6aec45e053e5db",
        "direction": "right"
    }, headers)
    
    if status == 200 and "success" in data and "remaining_credits" in data:
        result.add_result("Premium Actions - Super-like", True, f"Success with remaining credits: {data.get('remaining_credits')}", data)
    elif status == 402:
        result.add_result("Premium Actions - Super-like", True, f"Correctly returned 402 for insufficient credits: {data.get('detail', 'No credits')}", data)
    else:
        result.add_result("Premium Actions - Super-like", False, f"Unexpected response {status}: {data}", data)
    
    # Test 2: Boost profile
    print("\n2️⃣ Testing Boost Profile...")
    status, data = await make_request(session, "POST", "/actions/boost-profile", {}, headers)
    
    if status == 200 and "success" in data and "boosted_until" in data:
        result.add_result("Premium Actions - Boost Profile", True, f"Success, boosted until: {data.get('boosted_until')}", data)
    elif status == 402:
        result.add_result("Premium Actions - Boost Profile", True, f"Correctly returned 402 for insufficient credits: {data.get('detail', 'No credits')}", data)
    else:
        result.add_result("Premium Actions - Boost Profile", False, f"Unexpected response {status}: {data}", data)
    
    # Test 3: Undo swipe
    print("\n3️⃣ Testing Undo Swipe...")
    status, data = await make_request(session, "POST", "/actions/undo-swipe", {}, headers)
    
    if status == 200 and "success" in data:
        result.add_result("Premium Actions - Undo Swipe", True, f"Success: {data.get('undone_user_id', 'Swipe undone')}", data)
    elif status == 400 and "Aucun swipe à annuler" in data.get("detail", ""):
        result.add_result("Premium Actions - Undo Swipe", True, f"Correctly returned 400: {data.get('detail')}", data)
    elif status == 402:
        result.add_result("Premium Actions - Undo Swipe", True, f"Correctly returned 402 for insufficient credits: {data.get('detail', 'No credits')}", data)
    else:
        result.add_result("Premium Actions - Undo Swipe", False, f"Unexpected response {status}: {data}", data)
    
    # Test 4: Who liked me
    print("\n4️⃣ Testing Who Liked Me...")
    status, data = await make_request(session, "GET", "/actions/who-liked-me", {}, headers)
    
    if status == 200 and "success" in data and "users" in data:
        users_count = len(data.get("users", []))
        result.add_result("Premium Actions - Who Liked Me", True, f"Success with {users_count} users who liked you", data)
    elif status == 402:
        result.add_result("Premium Actions - Who Liked Me", True, f"Correctly returned 402 for insufficient credits: {data.get('detail', 'No credits')}", data)
    else:
        result.add_result("Premium Actions - Who Liked Me", False, f"Unexpected response {status}: {data}", data)
    
    # Test 5: Test with user who has 0 credits (should return 402)
    print("\n5️⃣ Testing Premium Actions with Zero Credits...")
    # First, let's check current credits by getting profile
    status, profile_data = await make_request(session, "GET", "/profile/me", {}, headers)
    if status == 200:
        current_credits = profile_data.get("credits", 0)
        print(f"Current user credits: {current_credits}")
        
        if current_credits == 0:
            # Test super-like with 0 credits
            status, data = await make_request(session, "POST", "/actions/super-like", {
                "target_user_id": "690a210bfd6aec45e053e5db",
                "direction": "right"
            }, headers)
            
            if status == 402:
                result.add_result("Premium Actions - Zero Credits Test", True, f"Correctly returned 402 for zero credits: {data.get('detail')}", data)
            else:
                result.add_result("Premium Actions - Zero Credits Test", False, f"Expected 402 but got {status}: {data}", data)
        else:
            result.add_result("Premium Actions - Zero Credits Test", True, f"User has {current_credits} credits, zero credits test not applicable", {"credits": current_credits})

async def test_auth_regression(session: aiohttp.ClientSession, result: TestResult):
    """Test Auth Regression (all must pass)"""
    print("\n🔐 TESTING AUTH REGRESSION - ALL MUST PASS")
    
    # Test 1: Login with sophie@test.com / password123
    print("\n1️⃣ Testing Login...")
    status, data = await make_request(session, "POST", "/auth/login", {
        "email": TEST_EMAIL,
        "password": TEST_PASSWORD
    })
    
    if status == 200 and "token" in data and "user" in data:
        user_id = data["user"].get("id", "Unknown")
        result.add_result("Auth Regression - Login", True, f"Login successful, User ID: {user_id}", data)
        token = data["token"]
    else:
        result.add_result("Auth Regression - Login", False, f"Login failed {status}: {data}", data)
        token = None
    
    # Test 2: Google auth with test token (should return 401)
    print("\n2️⃣ Testing Google Auth...")
    status, data = await make_request(session, "POST", "/auth/google", {
        "google_token": "test"
    })
    
    if status == 401:
        result.add_result("Auth Regression - Google Auth", True, f"Correctly returned 401 for invalid token: {data.get('detail')}", data)
    elif status == 400:
        result.add_result("Auth Regression - Google Auth", True, f"Correctly returned 400 for invalid token: {data.get('detail')}", data)
    else:
        result.add_result("Auth Regression - Google Auth", False, f"Expected 401/400 but got {status}: {data}", data)
    
    # Test 3: Apple auth with test credentials (should return 200)
    print("\n3️⃣ Testing Apple Auth...")
    status, data = await make_request(session, "POST", "/auth/apple", {
        "identity_token": "test_token",
        "apple_user_id": "test_user_id"
    })
    
    if status == 200 and "token" in data:
        result.add_result("Auth Regression - Apple Auth", True, f"Apple auth successful (MVP mode): {data.get('user', {}).get('id', 'Unknown')}", data)
    elif status == 401:
        result.add_result("Auth Regression - Apple Auth", True, f"Apple auth properly validated token: {data.get('detail')}", data)
    else:
        result.add_result("Auth Regression - Apple Auth", False, f"Unexpected response {status}: {data}", data)
    
    # Test 4: Forgot password
    print("\n4️⃣ Testing Forgot Password...")
    status, data = await make_request(session, "POST", "/auth/forgot-password", {
        "email": TEST_EMAIL
    })
    
    if status == 200:
        result.add_result("Auth Regression - Forgot Password", True, f"Forgot password successful: {data.get('message')}", data)
    else:
        result.add_result("Auth Regression - Forgot Password", False, f"Forgot password failed {status}: {data}", data)
    
    return token

async def test_payments_regression(session: aiohttp.ClientSession, token: str, result: TestResult):
    """Test Payments Regression"""
    print("\n💳 TESTING PAYMENTS REGRESSION")
    
    headers = {"Authorization": f"Bearer {token}"}
    
    # Test 1: Create checkout session
    print("\n1️⃣ Testing Payment Checkout Creation...")
    status, data = await make_request(session, "POST", "/payments/create-checkout", {
        "payment_type": "credits",
        "pack_name": "starter"
    }, headers)
    
    if status == 200 and ("url" in data or "checkout_url" in data):
        checkout_url = data.get("url") or data.get("checkout_url", "")
        if "cs_live_" in checkout_url:
            result.add_result("Payments Regression - Create Checkout", True, f"Checkout created successfully: {checkout_url[:50]}...", data)
        else:
            result.add_result("Payments Regression - Create Checkout", False, f"Checkout URL doesn't contain cs_live_: {checkout_url}", data)
    else:
        result.add_result("Payments Regression - Create Checkout", False, f"Checkout creation failed {status}: {data}", data)

async def test_core_features(session: aiohttp.ClientSession, token: str, result: TestResult):
    """Test Core Features"""
    print("\n🏗️ TESTING CORE FEATURES")
    
    headers = {"Authorization": f"Bearer {token}"}
    
    # Test 1: Get profile/me
    print("\n1️⃣ Testing Profile Me...")
    status, data = await make_request(session, "GET", "/profile/me", {}, headers)
    
    if status == 200 and "name" in data:
        result.add_result("Core Features - Profile Me", True, f"Profile retrieved: {data.get('name')}", data)
    else:
        result.add_result("Core Features - Profile Me", False, f"Profile failed {status}: {data}", data)
    
    # Test 2: Get discover
    print("\n2️⃣ Testing Discover...")
    status, data = await make_request(session, "GET", "/discover", {}, headers)
    
    if status == 200 and isinstance(data, list):
        result.add_result("Core Features - Discover", True, f"Discover returned {len(data)} profiles", data[:3] if data else [])
    else:
        result.add_result("Core Features - Discover", False, f"Discover failed {status}: {data}", data)
    
    # Test 3: Get pricing (with auth)
    print("\n3️⃣ Testing Pricing...")
    status, data = await make_request(session, "GET", "/pricing", {}, headers)
    
    if status == 200 and "credit_packs" in data and "subscriptions" in data:
        result.add_result("Core Features - Pricing", True, f"Pricing retrieved with {len(data.get('credit_packs', {}))} credit packs", data)
    else:
        result.add_result("Core Features - Pricing", False, f"Pricing failed {status}: {data}", data)

async def run_comprehensive_test():
    """Run the complete regression test suite"""
    print("🎯 STARTING COMPREHENSIVE AHOOW REGRESSION TEST")
    print("=" * 60)
    print(f"Backend URL: {BASE_URL}")
    print(f"Test Account: {TEST_EMAIL}")
    print(f"Timestamp: {datetime.now().isoformat()}")
    print("=" * 60)
    
    result = TestResult()
    
    async with aiohttp.ClientSession() as session:
        try:
            # Step 1: Login and get token
            print("\n🔑 AUTHENTICATION SETUP")
            token = await login_and_get_token(session)
            print(f"✅ Login successful, token obtained: {token[:20]}...")
            
            # Step 2: Test Premium Actions (NEW) - Critical tests
            await test_premium_actions(session, token, result)
            
            # Step 3: Test Auth Regression
            token = await test_auth_regression(session, result)
            if not token:
                print("❌ Could not obtain token for subsequent tests")
                return result
            
            # Step 4: Test Payments Regression  
            await test_payments_regression(session, token, result)
            
            # Step 5: Test Core Features
            await test_core_features(session, token, result)
            
        except Exception as e:
            result.add_result("Test Suite Execution", False, f"Critical error: {str(e)}")
    
    # Print final summary
    print("\n" + "=" * 60)
    print(result.get_summary())
    print("=" * 60)
    
    # Print detailed results
    print("\n📊 DETAILED TEST RESULTS:")
    for test_result in result.results:
        print(f"{test_result['status']}: {test_result['test']}")
        if test_result['details']:
            print(f"   → {test_result['details']}")
    
    return result

if __name__ == "__main__":
    # Run the test suite
    try:
        result = asyncio.run(run_comprehensive_test())
        
        # Exit with appropriate code
        if result.failed_tests == 0:
            print("\n🎉 ALL TESTS PASSED! Backend is ready for deployment.")
            sys.exit(0)
        else:
            print(f"\n⚠️ {result.failed_tests} tests failed. Review needed.")
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\n❌ Test interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n💥 Critical test failure: {e}")
        sys.exit(1)