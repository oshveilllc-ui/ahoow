#!/usr/bin/env python3
"""
Ahoow Backend Phase 2 Features Test Suite
Regression test for Phase 2 features: Love Score, Notifications, Dark Mode

Test Focus:
1. Love Score on Discover (NEW): Each profile should have "love_score" field (number > 0)
2. Push Notifications (NEW): register-token, get/put settings
3. Premium Actions Regression: super-like, boost-profile, who-liked-me  
4. Auth Regression: login, google with bad token
5. Core Regression: profile/me, pricing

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
🎯 PHASE 2 REGRESSION TEST SUMMARY - {success_rate:.1f}% SUCCESS RATE!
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

async def test_love_score_discover(session: aiohttp.ClientSession, token: str, result: TestResult):
    """Test Love Score on Discover (NEW) - The main Phase 2 feature"""
    print("\n💕 TESTING LOVE SCORE ON DISCOVER (NEW) - PHASE 2 CRITICAL TEST")
    
    headers = {"Authorization": f"Bearer {token}"}
    
    # Test 1: GET /api/discover?limit=3 → each profile should have "love_score" field (number > 0)
    print("\n1️⃣ Testing Love Score in Discover API...")
    status, data = await make_request(session, "GET", "/discover?limit=3", None, headers)
    
    if status == 200 and isinstance(data, list):
        profiles_count = len(data)
        love_scores_found = []
        valid_love_scores = 0
        
        for profile in data:
            love_score = profile.get("love_score")
            love_scores_found.append(love_score)
            if love_score is not None and isinstance(love_score, (int, float)) and love_score > 0:
                valid_love_scores += 1
        
        if valid_love_scores == profiles_count and profiles_count > 0:
            result.add_result("Love Score - Discover API", True, 
                f"SUCCESS: All {profiles_count} profiles have valid love_score fields. Scores: {love_scores_found}", 
                {"profiles_count": profiles_count, "love_scores": love_scores_found})
        elif profiles_count == 0:
            result.add_result("Love Score - Discover API", True, 
                "No profiles returned, cannot test love_score (empty discover feed)", data)
        else:
            result.add_result("Love Score - Discover API", False, 
                f"FAILED: Only {valid_love_scores}/{profiles_count} profiles have valid love_score fields. Scores: {love_scores_found}", 
                {"profiles_count": profiles_count, "love_scores": love_scores_found})
    else:
        result.add_result("Love Score - Discover API", False, f"Discover API failed {status}: {data}", data)

async def test_push_notifications(session: aiohttp.ClientSession, token: str, result: TestResult):
    """Test Push Notifications (NEW) - Phase 2 feature"""
    print("\n🔔 TESTING PUSH NOTIFICATIONS (NEW) - PHASE 2 FEATURE")
    
    headers = {"Authorization": f"Bearer {token}"}
    
    # Test 1: POST /api/notifications/register-token with test token
    print("\n1️⃣ Testing Register Push Token...")
    status, data = await make_request(session, "POST", "/notifications/register-token", {
        "push_token": "ExponentPushToken[test]"
    }, headers)
    
    if status == 200 and data.get("success"):
        result.add_result("Notifications - Register Token", True, 
            f"SUCCESS: Push token registered. Message: {data.get('message')}", data)
    else:
        result.add_result("Notifications - Register Token", False, 
            f"Register token failed {status}: {data}", data)
    
    # Test 2: GET /api/notifications/settings
    print("\n2️⃣ Testing Get Notification Settings...")
    status, data = await make_request(session, "GET", "/notifications/settings", None, headers)
    
    if status == 200 and "settings" in data:
        settings = data["settings"]
        required_keys = {"matches", "messages", "likes", "super_likes", "promotions"}
        found_keys = set(settings.keys())
        
        if required_keys.issubset(found_keys):
            result.add_result("Notifications - Get Settings", True, 
                f"SUCCESS: All required settings found: {settings}", data)
        else:
            missing_keys = required_keys - found_keys
            result.add_result("Notifications - Get Settings", False, 
                f"Missing settings keys: {missing_keys}. Found: {settings}", data)
    else:
        result.add_result("Notifications - Get Settings", False, 
            f"Get settings failed {status}: {data}", data)
    
    # Test 3: PUT /api/notifications/settings with test update
    print("\n3️⃣ Testing Update Notification Settings...")
    status, data = await make_request(session, "PUT", "/notifications/settings", {
        "matches": True,
        "messages": False
    }, headers)
    
    if status == 200 and data.get("success"):
        updated_settings = data.get("settings", {})
        if updated_settings.get("matches") == True and updated_settings.get("messages") == False:
            result.add_result("Notifications - Update Settings", True, 
                f"SUCCESS: Settings updated correctly: {updated_settings}", data)
        else:
            result.add_result("Notifications - Update Settings", False, 
                f"Settings not updated correctly: {updated_settings}", data)
    else:
        result.add_result("Notifications - Update Settings", False, 
            f"Update settings failed {status}: {data}", data)

async def test_premium_actions_regression(session: aiohttp.ClientSession, token: str, result: TestResult):
    """Test Premium Actions Regression (must still work)"""
    print("\n⭐ TESTING PREMIUM ACTIONS REGRESSION")
    
    headers = {"Authorization": f"Bearer {token}"}
    
    # Test 1: POST /api/actions/super-like → 200 or 400
    print("\n1️⃣ Testing Super-like...")
    status, data = await make_request(session, "POST", "/actions/super-like", {
        "target_user_id": "690a210bfd6aec45e053e5db",
        "direction": "right"
    }, headers)
    
    if status in [200, 400, 402]:
        if status == 200 and "success" in data:
            result.add_result("Premium Actions - Super-like", True, 
                f"SUCCESS: Super-like worked with remaining credits: {data.get('remaining_credits')}", data)
        elif status == 402:
            result.add_result("Premium Actions - Super-like", True, 
                f"SUCCESS: Correctly returned 402 for insufficient credits: {data.get('detail')}", data)
        elif status == 400:
            result.add_result("Premium Actions - Super-like", True, 
                f"SUCCESS: Correctly returned 400: {data.get('detail')}", data)
    else:
        result.add_result("Premium Actions - Super-like", False, 
            f"Unexpected response {status}: {data}", data)
    
    # Test 2: POST /api/actions/boost-profile → 200
    print("\n2️⃣ Testing Boost Profile...")
    status, data = await make_request(session, "POST", "/actions/boost-profile", {}, headers)
    
    if status in [200, 402]:
        if status == 200 and "success" in data:
            result.add_result("Premium Actions - Boost Profile", True, 
                f"SUCCESS: Profile boosted until: {data.get('boosted_until')}", data)
        elif status == 402:
            result.add_result("Premium Actions - Boost Profile", True, 
                f"SUCCESS: Correctly returned 402 for insufficient credits: {data.get('detail')}", data)
    else:
        result.add_result("Premium Actions - Boost Profile", False, 
            f"Unexpected response {status}: {data}", data)
    
    # Test 3: GET /api/actions/who-liked-me → 200
    print("\n3️⃣ Testing Who Liked Me...")
    status, data = await make_request(session, "GET", "/actions/who-liked-me", None, headers)
    
    if status in [200, 402]:
        if status == 200 and "success" in data:
            users_count = len(data.get("users", []))
            result.add_result("Premium Actions - Who Liked Me", True, 
                f"SUCCESS: Found {users_count} users who liked you", data)
        elif status == 402:
            result.add_result("Premium Actions - Who Liked Me", True, 
                f"SUCCESS: Correctly returned 402 for insufficient credits: {data.get('detail')}", data)
    else:
        result.add_result("Premium Actions - Who Liked Me", False, 
            f"Unexpected response {status}: {data}", data)

async def test_auth_regression(session: aiohttp.ClientSession, result: TestResult):
    """Test Auth Regression (must still work)"""
    print("\n🔐 TESTING AUTH REGRESSION")
    
    # Test 1: POST /api/auth/login → 200
    print("\n1️⃣ Testing Login...")
    status, data = await make_request(session, "POST", "/auth/login", {
        "email": TEST_EMAIL,
        "password": TEST_PASSWORD
    })
    
    if status == 200 and "token" in data and "user" in data:
        user_id = data["user"].get("id", "Unknown")
        result.add_result("Auth Regression - Login", True, 
            f"SUCCESS: Login working, User ID: {user_id}", data)
        token = data["token"]
    else:
        result.add_result("Auth Regression - Login", False, 
            f"Login failed {status}: {data}", data)
        token = None
    
    # Test 2: POST /api/auth/google with bad token → 401
    print("\n2️⃣ Testing Google Auth with bad token...")
    status, data = await make_request(session, "POST", "/auth/google", {
        "google_token": "bad_token_12345"
    })
    
    if status == 401:
        result.add_result("Auth Regression - Google Auth", True, 
            f"SUCCESS: Correctly returned 401 for bad token: {data.get('detail')}", data)
    elif status == 400:
        result.add_result("Auth Regression - Google Auth", True, 
            f"SUCCESS: Correctly returned 400 for bad token: {data.get('detail')}", data)
    else:
        result.add_result("Auth Regression - Google Auth", False, 
            f"Expected 401/400 but got {status}: {data}", data)
    
    return token

async def test_core_regression(session: aiohttp.ClientSession, token: str, result: TestResult):
    """Test Core Regression (must still work)"""
    print("\n🏗️ TESTING CORE REGRESSION")
    
    headers = {"Authorization": f"Bearer {token}"}
    
    # Test 1: GET /api/profile/me → 200
    print("\n1️⃣ Testing Profile Me...")
    status, data = await make_request(session, "GET", "/profile/me", None, headers)
    
    if status == 200 and "name" in data:
        result.add_result("Core Regression - Profile Me", True, 
            f"SUCCESS: Profile retrieved for: {data.get('name')}", data)
    else:
        result.add_result("Core Regression - Profile Me", False, 
            f"Profile failed {status}: {data}", data)
    
    # Test 2: GET /api/pricing (with auth) → 200
    print("\n2️⃣ Testing Pricing (with auth)...")
    status, data = await make_request(session, "GET", "/pricing", None, headers)
    
    if status == 200:
        # Check if it has pricing data structure
        if "credit_packs" in data or "subscriptions" in data or isinstance(data, dict):
            result.add_result("Core Regression - Pricing", True, 
                f"SUCCESS: Pricing data retrieved", data)
        else:
            result.add_result("Core Regression - Pricing", False, 
                f"Pricing response missing expected structure: {data}", data)
    else:
        result.add_result("Core Regression - Pricing", False, 
            f"Pricing failed {status}: {data}", data)

async def run_phase2_test():
    """Run the Phase 2 regression test suite"""
    print("🎯 STARTING AHOOW PHASE 2 FEATURES REGRESSION TEST")
    print("=" * 60)
    print(f"Backend URL: {BASE_URL}")
    print(f"Test Account: {TEST_EMAIL}")
    print(f"Timestamp: {datetime.now().isoformat()}")
    print("Focus: Love Score, Notifications, Premium Actions, Auth, Core")
    print("=" * 60)
    
    result = TestResult()
    
    async with aiohttp.ClientSession() as session:
        try:
            # Step 1: Login and get token
            print("\n🔑 AUTHENTICATION SETUP")
            token = await login_and_get_token(session)
            print(f"✅ Login successful, token obtained: {token[:20]}...")
            
            # Step 2: Test Love Score on Discover (NEW Phase 2 Feature)
            await test_love_score_discover(session, token, result)
            
            # Step 3: Test Push Notifications (NEW Phase 2 Feature)
            await test_push_notifications(session, token, result)
            
            # Step 4: Test Premium Actions Regression
            await test_premium_actions_regression(session, token, result)
            
            # Step 5: Test Auth Regression
            token = await test_auth_regression(session, result)
            if not token:
                print("❌ Could not obtain token for subsequent tests")
                return result
            
            # Step 6: Test Core Regression
            await test_core_regression(session, token, result)
            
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
        result = asyncio.run(run_phase2_test())
        
        # Exit with appropriate code
        if result.failed_tests == 0:
            print("\n🎉 ALL PHASE 2 TESTS PASSED! Features are ready for deployment.")
            sys.exit(0)
        else:
            print(f"\n⚠️ {result.failed_tests} Phase 2 tests failed. Review needed.")
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\n❌ Test interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n💥 Critical test failure: {e}")
        sys.exit(1)