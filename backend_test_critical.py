#!/usr/bin/env python3
"""
AHOOW Backend Critical Endpoints Test - Based on Review Request
Tests all critical endpoints mentioned in the review request
"""

import requests
import json
import time
from datetime import datetime

# Configuration from review request
BACKEND_URL = "https://dating-app-bugs-1.preview.emergentagent.com/api"

class CriticalAPITester:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'User-Agent': 'AhoowCriticalTest/1.0'
        })
        self.test_results = []
        
    def log_test(self, test_name, success, details="", response_code=None):
        """Log test result"""
        status = "✅ PASS" if success else "❌ FAIL"
        result = {
            'test': test_name,
            'success': success,
            'details': details,
            'response_code': response_code,
            'timestamp': datetime.now().isoformat()
        }
        self.test_results.append(result)
        print(f"{status} - {test_name}")
        if details:
            print(f"    Details: {details}")
        if response_code:
            print(f"    Response Code: {response_code}")
        print()
    
    def make_request(self, method, endpoint, data=None, headers=None, timeout=30):
        """Make HTTP request with error handling"""
        url = f"{BACKEND_URL}{endpoint}"
        request_headers = self.session.headers.copy()
        if headers:
            request_headers.update(headers)
        
        try:
            if method.upper() == 'GET':
                response = requests.get(url, headers=request_headers, timeout=timeout)
            elif method.upper() == 'POST':
                response = requests.post(url, json=data, headers=request_headers, timeout=timeout)
            elif method.upper() == 'PUT':
                response = requests.put(url, json=data, headers=request_headers, timeout=timeout)
            else:
                raise ValueError(f"Unsupported method: {method}")
            
            return response
        except requests.exceptions.Timeout:
            print(f"⚠️  Timeout on {method} {endpoint}")
            return None
        except requests.exceptions.RequestException as e:
            print(f"⚠️  Request error on {method} {endpoint}: {str(e)}")
            return None

    def test_critical_auth_system(self):
        """Test 1. AUTHENTICATION SYSTEM (CRITICAL) - from review request"""
        print("🔍 Testing Critical Authentication System...")
        
        # Test with new email for verification
        new_email = f"testcritical{int(time.time())}@test.com"
        
        # Test 1a: POST /api/auth/send-verification-email - with new email (should 200)
        verify_data = {"email": new_email}
        response = self.make_request('POST', '/auth/send-verification-email', verify_data)
        if response and response.status_code == 200:
            data = response.json()
            self.log_test("Send Verification Email (New)", True, f"Code sent successfully", 200)
        else:
            code = response.status_code if response else "No Response"
            self.log_test("Send Verification Email (New)", False, "Failed to send verification code", code)
        
        # Test 1b: POST /api/auth/send-verification-email - with existing email (should 400 with French error)
        existing_data = {"email": "sophie@test.com"}  # Known existing email
        response = self.make_request('POST', '/auth/send-verification-email', existing_data)
        if response and response.status_code == 400:
            data = response.json()
            self.log_test("Send Verification Email (Existing)", True, "Correctly rejected existing email", 400)
        else:
            code = response.status_code if response else "No Response"
            self.log_test("Send Verification Email (Existing)", False, "Should return 400 for existing email", code)
        
        # Test 1c: POST /api/auth/verify-email - with incorrect code
        verify_code_data = {"email": new_email, "code": "000000"}
        response = self.make_request('POST', '/auth/verify-email', verify_code_data)
        if response and response.status_code in [400, 401]:
            self.log_test("Verify Email (Incorrect Code)", True, "Correctly rejected invalid code", response.status_code)
        else:
            code = response.status_code if response else "No Response"
            self.log_test("Verify Email (Incorrect Code)", False, "Should reject invalid code", code)
        
        # Test 1d: Login with test account credentials
        login_data = {"email": "sophie@test.com", "password": "password123"}
        response = self.make_request('POST', '/auth/login', login_data)
        auth_token = None
        if response and response.status_code == 200:
            data = response.json()
            if 'token' in data and 'user' in data:
                auth_token = data['token']
                self.log_test("Login Test Account", True, f"Login successful for {data['user'].get('name', 'User')}", 200)
            else:
                self.log_test("Login Test Account", False, "Missing token or user in response", 200)
        else:
            code = response.status_code if response else "No Response"
            self.log_test("Login Test Account", False, "Login failed", code)
        
        # Test 1e: POST /api/auth/forgot-password - should always return 200
        forgot_data = {"email": "sophie@test.com"}
        response = self.make_request('POST', '/auth/forgot-password', forgot_data)
        if response and response.status_code == 200:
            self.log_test("Forgot Password", True, "Forgot password request processed", 200)
        else:
            code = response.status_code if response else "No Response"
            self.log_test("Forgot Password", False, "Forgot password failed", code)
        
        return auth_token

    def test_social_auth_critical(self):
        """Test 2. SOCIAL AUTH (CRITICAL - recently fixed) - from review request"""
        print("🔍 Testing Social Auth (Critical)...")
        
        # Test 2a: POST /api/auth/apple - with identity_token and apple_user_id
        apple_data = {
            "identity_token": "fake_apple_identity_token_for_testing",
            "apple_user_id": "test_apple_user_12345"
        }
        response = self.make_request('POST', '/auth/apple', apple_data)
        if response and response.status_code == 200:
            data = response.json()
            if 'token' in data and 'user' in data:
                self.log_test("Apple Sign-In", True, f"User created/logged in, ID: {data['user'].get('id')}", 200)
            else:
                self.log_test("Apple Sign-In", False, "Missing token or user in response", 200)
        else:
            code = response.status_code if response else "No Response"
            self.log_test("Apple Sign-In", False, "Apple Sign-In failed", code)
        
        # Test 2b: POST /api/auth/facebook - with facebook_token (should return 401 for invalid token, not 500)
        facebook_data = {"facebook_token": "fake_facebook_token_for_testing"}
        response = self.make_request('POST', '/auth/facebook', facebook_data)
        if response and response.status_code == 401:
            self.log_test("Facebook OAuth", True, "Correctly returned 401 for invalid token (not 500)", 401)
        elif response and response.status_code == 400:
            self.log_test("Facebook OAuth", True, "Endpoint validates properly", 400)
        else:
            code = response.status_code if response else "No Response"
            self.log_test("Facebook OAuth", False, "Should return 401/400 for invalid token, not 500", code)

    def test_core_features(self, auth_token):
        """Test 3. Core Features - from review request"""
        print("🔍 Testing Core Features...")
        
        if not auth_token:
            self.log_test("Core Features", False, "No authentication token available")
            return
        
        headers = {'Authorization': f'Bearer {auth_token}'}
        
        # Test 3a: GET /api/profile/me (with auth token)
        response = self.make_request('GET', '/profile/me', headers=headers)
        if response and response.status_code == 200:
            data = response.json()
            self.log_test("Get Profile", True, f"Profile retrieved: {data.get('name', 'Unknown')}", 200)
        else:
            code = response.status_code if response else "No Response"
            self.log_test("Get Profile", False, "Failed to get profile", code)
        
        # Test 3b: GET /api/discover (with auth token)
        response = self.make_request('GET', '/discover', headers=headers)
        if response and response.status_code == 200:
            data = response.json()
            if isinstance(data, list):
                self.log_test("Discover", True, f"Retrieved {len(data)} profiles", 200)
            else:
                self.log_test("Discover", False, "Invalid discover response format", 200)
        else:
            code = response.status_code if response else "No Response"
            self.log_test("Discover", False, "Failed to get discover profiles", code)
        
        # Test 3c: GET /api/matches (with auth token)
        response = self.make_request('GET', '/matches', headers=headers)
        if response and response.status_code == 200:
            data = response.json()
            if isinstance(data, list):
                self.log_test("Get Matches", True, f"Retrieved {len(data)} matches", 200)
            else:
                self.log_test("Get Matches", False, "Invalid matches response format", 200)
        else:
            code = response.status_code if response else "No Response"
            self.log_test("Get Matches", False, "Failed to get matches", code)
        
        # Test 3d: Chat endpoints - GET /api/chat/conversations
        response = self.make_request('GET', '/chat/conversations', headers=headers)
        if response and response.status_code == 200:
            data = response.json()
            if isinstance(data, list):
                self.log_test("Chat Conversations", True, f"Retrieved {len(data)} conversations", 200)
            else:
                self.log_test("Chat Conversations", False, "Invalid conversations format", 200)
        else:
            code = response.status_code if response else "No Response"
            self.log_test("Chat Conversations", False, "Failed to get conversations", code)

    def test_stripe_live_payments(self, auth_token):
        """Test 4. STRIPE LIVE Payments - from review request"""
        print("🔍 Testing Stripe LIVE Payments...")
        
        if not auth_token:
            self.log_test("Stripe LIVE Payments", False, "No authentication token available")
            return
        
        headers = {'Authorization': f'Bearer {auth_token}'}
        
        # Test all payment products mentioned in review
        payment_tests = [
            ("starter", "credits"),
            ("standard", "credits"),
            ("premium", "credits"),
            ("elite", "credits"),
            ("plus", "subscription"),
            ("gold", "subscription"),
            ("diamond", "subscription"),
            ("ambassador", "ambassador")
        ]
        
        for product, payment_type in payment_tests:
            if payment_type == "ambassador":
                data = {"payment_type": "ambassador"}
            elif payment_type == "subscription":
                data = {"payment_type": "subscription", "tier": product}
            else:
                data = {"payment_type": "credits", "pack_name": product}
            
            response = self.make_request('POST', '/payments/create-checkout', data, headers=headers)
            if response and response.status_code == 200:
                response_data = response.json()
                checkout_url = response_data.get('checkout_url', response_data.get('session_id', ''))
                if 'cs_live_' in str(checkout_url):
                    self.log_test(f"Stripe {product.capitalize()}", True, f"LIVE checkout URL generated", 200)
                else:
                    self.log_test(f"Stripe {product.capitalize()}", False, "Not LIVE mode checkout URL", 200)
            else:
                code = response.status_code if response else "No Response"
                self.log_test(f"Stripe {product.capitalize()}", False, f"Failed to create checkout", code)
        
        # Test webhook endpoint exists
        response = self.make_request('POST', '/payments/webhook', {}, headers=headers)
        if response and response.status_code in [200, 400, 405]:  # Various valid responses
            self.log_test("Stripe Webhook", True, "Webhook endpoint exists", response.status_code)
        else:
            code = response.status_code if response else "No Response"
            self.log_test("Stripe Webhook", False, "Webhook endpoint failed", code)

    def test_admin_system(self):
        """Test 5. Admin System - from review request"""
        print("🔍 Testing Admin System...")
        
        # Login as admin: support@ahoow.com / @@aaEE7610
        admin_login_data = {
            "email": "support@ahoow.com",
            "password": "@@aaEE7610"
        }
        
        response = self.make_request('POST', '/auth/login', admin_login_data)
        admin_token = None
        if response and response.status_code == 200:
            data = response.json()
            if 'token' in data and 'user' in data:
                admin_token = data['token']
                is_admin = data['user'].get('is_admin', False)
                if is_admin:
                    self.log_test("Admin Login", True, f"Admin login successful, is_admin: {is_admin}", 200)
                else:
                    self.log_test("Admin Login", False, "User is not admin", 200)
            else:
                self.log_test("Admin Login", False, "Missing token or user in response", 200)
        else:
            code = response.status_code if response else "No Response"
            self.log_test("Admin Login", False, "Admin login failed", code)
            return
        
        if not admin_token:
            return
        
        admin_headers = {'Authorization': f'Bearer {admin_token}'}
        
        # Test admin endpoints
        # GET /api/admin/stats
        response = self.make_request('GET', '/admin/stats', headers=admin_headers)
        if response and response.status_code == 200:
            data = response.json()
            if 'users' in data and 'revenue' in data:
                users_count = data.get('users', 0)
                revenue = data.get('revenue', 0)
                self.log_test("Admin Stats", True, f"Stats: {users_count} users, €{revenue} revenue", 200)
            else:
                self.log_test("Admin Stats", False, "Invalid stats response format", 200)
        else:
            code = response.status_code if response else "No Response"
            self.log_test("Admin Stats", False, "Failed to get admin stats", code)
        
        # GET /api/admin/users
        response = self.make_request('GET', '/admin/users', headers=admin_headers)
        if response and response.status_code == 200:
            data = response.json()
            if isinstance(data, list) or 'users' in data:
                user_count = len(data) if isinstance(data, list) else len(data.get('users', []))
                self.log_test("Admin Users", True, f"Retrieved {user_count} users", 200)
            else:
                self.log_test("Admin Users", False, "Invalid users response format", 200)
        else:
            code = response.status_code if response else "No Response"
            self.log_test("Admin Users", False, "Failed to get admin users", code)

    def run_critical_tests(self):
        """Run all critical tests from review request"""
        print("🚀 Starting AHOOW Backend Critical Tests - Per Review Request")
        print("=" * 80)
        print(f"Backend URL: {BACKEND_URL}")
        print(f"Test Time: {datetime.now().isoformat()}")
        print("Test Accounts:")
        print("  - sophie@test.com / password123")
        print("  - marc@test.com / password123")
        print("  - Admin: support@ahoow.com / @@aaEE7610")
        print("=" * 80)
        print()
        
        # Run tests in order from review request
        auth_token = self.test_critical_auth_system()
        self.test_social_auth_critical()
        self.test_core_features(auth_token)
        self.test_stripe_live_payments(auth_token)
        self.test_admin_system()
        
        # Generate summary
        self.generate_summary()
    
    def generate_summary(self):
        """Generate test summary"""
        print("\n" + "=" * 80)
        print("🎯 CRITICAL TESTS SUMMARY - Per Review Request")
        print("=" * 80)
        
        total_tests = len(self.test_results)
        passed_tests = sum(1 for result in self.test_results if result['success'])
        failed_tests = total_tests - passed_tests
        success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
        
        print(f"Total Critical Tests: {total_tests}")
        print(f"Passed: {passed_tests} ✅")
        print(f"Failed: {failed_tests} ❌")
        print(f"Success Rate: {success_rate:.1f}%")
        print()
        
        # Group by test areas
        auth_tests = [r for r in self.test_results if any(keyword in r['test'] for keyword in ['Login', 'Email', 'Apple', 'Facebook', 'Forgot'])]
        stripe_tests = [r for r in self.test_results if 'Stripe' in r['test']]
        admin_tests = [r for r in self.test_results if 'Admin' in r['test']]
        core_tests = [r for r in self.test_results if any(keyword in r['test'] for keyword in ['Profile', 'Discover', 'Matches', 'Chat'])]
        
        print("📊 RESULTS BY CRITICAL AREA:")
        for area_name, area_tests in [
            ("Authentication System", auth_tests),
            ("Core Features", core_tests),
            ("Stripe LIVE Payments", stripe_tests),
            ("Admin System", admin_tests)
        ]:
            if area_tests:
                area_passed = sum(1 for r in area_tests if r['success'])
                area_total = len(area_tests)
                area_rate = (area_passed / area_total * 100) if area_total > 0 else 0
                status_emoji = "✅" if area_rate == 100 else "⚠️" if area_rate >= 80 else "❌"
                print(f"  {status_emoji} {area_name}: {area_passed}/{area_total} ({area_rate:.0f}%)")
        
        print()
        
        if failed_tests > 0:
            print("❌ FAILED CRITICAL TESTS:")
            for result in self.test_results:
                if not result['success']:
                    print(f"  - {result['test']}: {result['details']} (Code: {result['response_code']})")
            print()
        
        print("✅ PASSED CRITICAL TESTS:")
        for result in self.test_results:
            if result['success']:
                print(f"  - {result['test']}")
        
        print("\n" + "=" * 80)
        
        # Critical deployment assessment
        critical_areas = {
            "Authentication": len([r for r in auth_tests if r['success']]) / len(auth_tests) * 100 if auth_tests else 0,
            "Stripe LIVE": len([r for r in stripe_tests if r['success']]) / len(stripe_tests) * 100 if stripe_tests else 0,
            "Admin System": len([r for r in admin_tests if r['success']]) / len(admin_tests) * 100 if admin_tests else 0,
            "Core Features": len([r for r in core_tests if r['success']]) / len(core_tests) * 100 if core_tests else 0
        }
        
        critical_failures = [area for area, rate in critical_areas.items() if rate < 90]
        
        if not critical_failures and success_rate >= 90:
            print("🟢 CRITICAL ASSESSMENT: ALL SYSTEMS OPERATIONAL")
            print("   All critical areas from review request working properly.")
            print("   Authentication, Social Auth, Core Features, Stripe LIVE, Admin - ALL FUNCTIONAL")
        elif len(critical_failures) <= 1 and success_rate >= 80:
            print("🟡 CRITICAL ASSESSMENT: MOSTLY OPERATIONAL")
            print(f"   Critical issues in: {', '.join(critical_failures)}")
            print("   Most systems working but review failed areas before deployment.")
        else:
            print("🔴 CRITICAL ASSESSMENT: MAJOR ISSUES")
            print(f"   Critical failures in: {', '.join(critical_failures)}")
            print("   Address critical issues before deployment.")
        
        print("=" * 80)

if __name__ == "__main__":
    tester = CriticalAPITester()
    tester.run_critical_tests()