#!/usr/bin/env python3
"""
TEST MESSAGERIE COMPLÈTE - Validation 100%
==========================================

OBJECTIF: Tester que la messagerie entre matches fonctionne PARFAITEMENT

TESTS À EFFECTUER:
1. Test Chargement Messages (PRIORITÉ) - GET `/chat/messages/{match_id}` avec un match_id valide
2. Test Envoi Message - POST `/chat/send` avec match_id et text valides  
3. Test Marquer Comme Lu (NOUVEAU) - POST `/chat/mark-read` avec match_id
4. Test Conversations - GET `/chat/conversations`
5. Test Validation ObjectId - POST `/chat/send` avec match_id invalide → 400

COMPTES DE TEST:
- Sophie: sophie@test.com / password123
- Julien: julien@test.com / password123
- Match ID existant: 69079328de4c15dbdff96ce6 (vu dans les logs)

CRITÈRES DE SUCCÈS:
✅ GET /chat/messages/{match_id} → 200 OK
✅ POST /chat/send → 200 OK
✅ POST /chat/mark-read → 200 OK
✅ GET /chat/conversations → 200 OK
✅ Validation ObjectId → 400 Bad Request
"""

import requests
import json
import time
from datetime import datetime

# Configuration
BASE_URL = "https://dating-app-bugs-1.preview.emergentagent.com/api"
TIMEOUT = 30
MAX_RETRIES = 3

# Test accounts from review request
TEST_ACCOUNTS = {
    "sophie": {"email": "sophie@test.com", "password": "password123"},
    "marc": {"email": "marc@test.com", "password": "password123"}
}

# Known match ID from logs (use the working one from backend_test.py)
KNOWN_MATCH_ID = "69039372d6383cc69a1432eb"

def make_request(method: str, endpoint: str, headers: dict = None, data: dict = None) -> requests.Response:
    """Make HTTP request with retry mechanism"""
    url = f"{BASE_URL}{endpoint}"
    
    for attempt in range(MAX_RETRIES):
        try:
            if method.upper() == "GET":
                response = requests.get(url, headers=headers, timeout=TIMEOUT)
            elif method.upper() == "POST":
                response = requests.post(url, headers=headers, json=data, timeout=TIMEOUT)
            
            return response
            
        except requests.exceptions.Timeout:
            print(f"⚠️ Timeout on attempt {attempt + 1}/{MAX_RETRIES} for {method} {endpoint}")
            if attempt == MAX_RETRIES - 1:
                return None
            time.sleep(2)
        except requests.exceptions.RequestException as e:
            print(f"⚠️ Request error on attempt {attempt + 1}/{MAX_RETRIES}: {e}")
            if attempt == MAX_RETRIES - 1:
                return None
            time.sleep(2)
    
    return None

def login_user(email: str, password: str) -> str:
    """Login user and return JWT token"""
    response = make_request("POST", "/auth/login", data={"email": email, "password": password})
    
    if response and response.status_code == 200:
        data = response.json()
        return data.get("token")
    return None

def test_chat_system():
    """Test complete chat/messaging system as requested in review"""
    print("🎯 TEST MESSAGERIE COMPLÈTE - Validation 100%")
    print("=" * 60)
    
    results = []
    
    # 1. Login test accounts
    print("\n📋 1. AUTHENTICATION SETUP")
    sophie_token = login_user(TEST_ACCOUNTS["sophie"]["email"], TEST_ACCOUNTS["sophie"]["password"])
    marc_token = login_user(TEST_ACCOUNTS["marc"]["email"], TEST_ACCOUNTS["marc"]["password"])
    
    if not sophie_token:
        print("❌ Failed to login Sophie")
        return
    else:
        print(f"✅ Sophie logged in: {sophie_token[:20]}...")
    
    if not marc_token:
        print("❌ Failed to login Marc")
        return
    else:
        print(f"✅ Marc logged in: {marc_token[:20]}...")
    
    sophie_headers = {"Authorization": f"Bearer {sophie_token}"}
    marc_headers = {"Authorization": f"Bearer {marc_token}"}
    
    # 2. Test GET /chat/messages/{match_id} - PRIORITY TEST
    print("\n📋 2. TEST CHARGEMENT MESSAGES (PRIORITÉ)")
    response = make_request("GET", f"/chat/messages/{KNOWN_MATCH_ID}", headers=sophie_headers)
    
    if response and response.status_code == 200:
        messages = response.json()
        print(f"✅ GET /chat/messages/{KNOWN_MATCH_ID} → 200 OK")
        print(f"   Messages count: {len(messages)}")
        results.append(("GET Messages - Valid Match ID", True, f"Status: 200, Messages: {len(messages)}"))
    else:
        status = response.status_code if response else "TIMEOUT"
        print(f"❌ GET /chat/messages/{KNOWN_MATCH_ID} → {status}")
        results.append(("GET Messages - Valid Match ID", False, f"Status: {status}, Expected: 200 OK"))
    
    # 3. Test POST /chat/send - Send Message
    print("\n📋 3. TEST ENVOI MESSAGE")
    message_data = {
        "match_id": KNOWN_MATCH_ID,
        "text": f"Test message from Sophie at {datetime.now().strftime('%H:%M:%S')}"
    }
    
    response = make_request("POST", "/chat/send", headers=sophie_headers, data=message_data)
    
    if response and response.status_code == 200:
        message_response = response.json()
        print(f"✅ POST /chat/send → 200 OK")
        print(f"   Message ID: {message_response.get('id', 'N/A')}")
        results.append(("POST Send Message", True, f"Status: 200, Message ID: {message_response.get('id', 'N/A')}"))
    else:
        status = response.status_code if response else "TIMEOUT"
        print(f"❌ POST /chat/send → {status}")
        results.append(("POST Send Message", False, f"Status: {status}, Expected: 200 OK"))
    
    # 4. Test POST /chat/mark-read - NOUVEAU ENDPOINT
    print("\n📋 4. TEST MARQUER COMME LU (NOUVEAU)")
    mark_read_data = {"match_id": KNOWN_MATCH_ID}
    
    response = make_request("POST", "/chat/mark-read", headers=sophie_headers, data=mark_read_data)
    
    if response and response.status_code == 200:
        print(f"✅ POST /chat/mark-read → 200 OK")
        print(f"   Response: {response.json()}")
        results.append(("POST Mark Read", True, f"Status: 200, Response: {response.json()}"))
    else:
        status = response.status_code if response else "TIMEOUT"
        print(f"❌ POST /chat/mark-read → {status}")
        if response:
            try:
                error_detail = response.json()
                print(f"   Error: {error_detail}")
            except:
                print(f"   Error: {response.text}")
        results.append(("POST Mark Read", False, f"Status: {status}, Expected: 200 OK"))
    
    # 5. Test GET /chat/conversations
    print("\n📋 5. TEST CONVERSATIONS")
    response = make_request("GET", "/chat/conversations", headers=sophie_headers)
    
    if response and response.status_code == 200:
        conversations = response.json()
        print(f"✅ GET /chat/conversations → 200 OK")
        print(f"   Conversations count: {len(conversations)}")
        
        # Check unread_count field
        if conversations and len(conversations) > 0:
            first_conv = conversations[0]
            if "unread_count" in first_conv:
                print(f"   Unread count: {first_conv['unread_count']}")
                results.append(("GET Conversations", True, f"Status: 200, Conversations: {len(conversations)}, Unread count present"))
            else:
                print(f"   ⚠️ Missing unread_count field")
                results.append(("GET Conversations", False, "Missing unread_count field"))
        else:
            results.append(("GET Conversations", True, f"Status: 200, No conversations"))
    else:
        status = response.status_code if response else "TIMEOUT"
        print(f"❌ GET /chat/conversations → {status}")
        results.append(("GET Conversations", False, f"Status: {status}, Expected: 200 OK"))
    
    # 6. Test ObjectId Validation - Invalid match_id should return 400
    print("\n📋 6. TEST VALIDATION OBJECTID")
    
    # Test invalid ObjectId on GET messages
    response = make_request("GET", "/chat/messages/invalid_id_123", headers=sophie_headers)
    
    if response and response.status_code == 400:
        print(f"✅ GET /chat/messages/invalid_id_123 → 400 Bad Request")
        results.append(("ObjectId Validation - GET Messages", True, "Status: 400 (Bad Request as expected)"))
    else:
        status = response.status_code if response else "TIMEOUT"
        print(f"❌ GET /chat/messages/invalid_id_123 → {status}")
        results.append(("ObjectId Validation - GET Messages", False, f"Status: {status}, Expected: 400 Bad Request"))
    
    # Test invalid ObjectId on POST send
    invalid_message_data = {
        "match_id": "invalid_id_123",
        "text": "Test message with invalid match_id"
    }
    
    response = make_request("POST", "/chat/send", headers=sophie_headers, data=invalid_message_data)
    
    if response and response.status_code == 400:
        print(f"✅ POST /chat/send (invalid ObjectId) → 400 Bad Request")
        results.append(("ObjectId Validation - POST Send", True, "Status: 400 (Bad Request as expected)"))
    else:
        status = response.status_code if response else "TIMEOUT"
        print(f"❌ POST /chat/send (invalid ObjectId) → {status}")
        results.append(("ObjectId Validation - POST Send", False, f"Status: {status}, Expected: 400 Bad Request"))
    
    # 7. Test Reply Message (Marc -> Sophie)
    print("\n📋 7. TEST MESSAGE RÉPONSE")
    reply_data = {
        "match_id": KNOWN_MATCH_ID,
        "text": f"Reply from Marc at {datetime.now().strftime('%H:%M:%S')}"
    }
    
    response = make_request("POST", "/chat/send", headers=marc_headers, data=reply_data)
    
    if response and response.status_code == 200:
        print(f"✅ POST /chat/send (Marc reply) → 200 OK")
        results.append(("POST Reply Message", True, "Marc replied successfully"))
    else:
        status = response.status_code if response else "TIMEOUT"
        print(f"❌ POST /chat/send (Marc reply) → {status}")
        results.append(("POST Reply Message", False, f"Status: {status}, Expected: 200 OK"))
    
    # 8. Verify messages are retrieved correctly after sending
    print("\n📋 8. VÉRIFICATION MESSAGES APRÈS ENVOI")
    response = make_request("GET", f"/chat/messages/{KNOWN_MATCH_ID}", headers=sophie_headers)
    
    if response and response.status_code == 200:
        messages = response.json()
        if len(messages) >= 2:  # Should have at least our test messages
            print(f"✅ Messages retrieved after send: {len(messages)} messages")
            results.append(("Messages After Send", True, f"Status: 200, Messages retrieved: {len(messages)}"))
        else:
            print(f"⚠️ Expected at least 2 messages, got: {len(messages)}")
            results.append(("Messages After Send", False, f"Expected at least 2 messages, got: {len(messages)}"))
    else:
        status = response.status_code if response else "TIMEOUT"
        print(f"❌ GET messages after send → {status}")
        results.append(("Messages After Send", False, f"Status: {status}, Expected: 200 OK"))
    
    # Print summary
    print("\n" + "=" * 60)
    print("📊 RÉSULTATS FINAUX - MESSAGERIE COMPLÈTE")
    print("=" * 60)
    
    total_tests = len(results)
    passed_tests = sum(1 for _, success, _ in results if success)
    failed_tests = total_tests - passed_tests
    success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
    
    print(f"📈 Tests Total: {total_tests}")
    print(f"✅ Réussis: {passed_tests}")
    print(f"❌ Échoués: {failed_tests}")
    print(f"📊 Taux de Réussite: {success_rate:.1f}%")
    
    if failed_tests > 0:
        print(f"\n❌ Tests Échoués:")
        for test_name, success, details in results:
            if not success:
                print(f"   - {test_name}: {details}")
    
    # Detailed results
    print(f"\n📋 DÉTAILS DES TESTS:")
    for test_name, success, details in results:
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} {test_name}: {details}")
    
    # Success criteria check
    print(f"\n🎯 CRITÈRES DE SUCCÈS:")
    critical_tests = [
        "GET Messages - Valid Match ID",
        "POST Send Message", 
        "POST Mark Read",
        "GET Conversations",
        "ObjectId Validation - GET Messages",
        "ObjectId Validation - POST Send"
    ]
    
    critical_results = {name: success for name, success, _ in results}
    all_critical_passed = all(
        critical_results.get(test, False) 
        for test in critical_tests
    )
    
    if all_critical_passed:
        print("✅ TOUS LES CRITÈRES CRITIQUES RÉUSSIS!")
        print("✅ GET /chat/messages/{match_id} → 200 OK")
        print("✅ POST /chat/send → 200 OK") 
        print("✅ POST /chat/mark-read → 200 OK")
        print("✅ GET /chat/conversations → 200 OK")
        print("✅ Validation ObjectId → 400 Bad Request")
    else:
        print("❌ CERTAINS CRITÈRES CRITIQUES ONT ÉCHOUÉ")
        for test in critical_tests:
            if not critical_results.get(test, False):
                print(f"❌ {test}")
    
    return results

if __name__ == "__main__":
    test_chat_system()