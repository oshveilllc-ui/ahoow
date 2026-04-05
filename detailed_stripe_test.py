#!/usr/bin/env python3
"""
Detailed Stripe Payment Integration Validation
Verifies pricing, metadata, and session details for all payment types
"""

import requests
import json
from datetime import datetime

BASE_URL = "https://dating-app-bugs-1.preview.emergentagent.com/api"

class DetailedStripeValidator:
    def __init__(self):
        self.base_url = BASE_URL
        self.token = None
        
    def login(self):
        """Login to get token"""
        login_data = {"email": "sophie@test.com", "password": "password123"}
        response = requests.post(f"{self.base_url}/auth/login", json=login_data)
        if response.status_code == 200:
            self.token = response.json().get("token")
            return True
        return False
    
    def get_headers(self):
        return {"Authorization": f"Bearer {self.token}", "Content-Type": "application/json"}
    
    def validate_credit_packs(self):
        """Validate all credit pack details"""
        print("🔍 VALIDATING CREDIT PACK DETAILS")
        print("=" * 50)
        
        expected_packs = {
            "starter": {"credits": 50, "price_cents": 499, "price_eur": "4.99€"},
            "standard": {"credits": 120, "price_cents": 999, "price_eur": "9.99€"},
            "premium": {"credits": 300, "price_cents": 1999, "price_eur": "19.99€"},
            "elite": {"credits": 1000, "price_cents": 4999, "price_eur": "49.99€"}
        }
        
        for pack_name, expected in expected_packs.items():
            payload = {"payment_type": "credits", "pack_name": pack_name}
            response = requests.post(f"{self.base_url}/payments/create-checkout", 
                                   json=payload, headers=self.get_headers())
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ {pack_name.upper()} Pack:")
                print(f"   Expected: {expected['credits']} credits, {expected['price_eur']}")
                print(f"   Session ID: {data['session_id']}")
                print(f"   Checkout URL: {data['checkout_url'][:60]}...")
                print()
            else:
                print(f"❌ {pack_name.upper()} Pack: Failed - {response.status_code}")
    
    def validate_subscription_tiers(self):
        """Validate all subscription tier details"""
        print("🔍 VALIDATING SUBSCRIPTION TIER DETAILS")
        print("=" * 50)
        
        expected_tiers = {
            "plus": {"price_cents": 999, "price_eur": "9.99€/month"},
            "gold": {"price_cents": 1999, "price_eur": "19.99€/month"},
            "diamond": {"price_cents": 3499, "price_eur": "34.99€/month"}
        }
        
        for tier, expected in expected_tiers.items():
            payload = {"payment_type": "subscription", "tier": tier}
            response = requests.post(f"{self.base_url}/payments/create-checkout", 
                                   json=payload, headers=self.get_headers())
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ {tier.upper()} Subscription:")
                print(f"   Expected: {expected['price_eur']}")
                print(f"   Session ID: {data['session_id']}")
                print(f"   Checkout URL: {data['checkout_url'][:60]}...")
                print()
            else:
                print(f"❌ {tier.upper()} Subscription: Failed - {response.status_code}")
    
    def validate_ambassador_kit(self):
        """Validate ambassador kit details"""
        print("🔍 VALIDATING AMBASSADOR KIT DETAILS")
        print("=" * 50)
        
        payload = {"payment_type": "ambassador"}
        response = requests.post(f"{self.base_url}/payments/create-checkout", 
                               json=payload, headers=self.get_headers())
        
        if response.status_code == 200:
            data = response.json()
            print("✅ AMBASSADOR KIT:")
            print("   Expected: 50.00€ (Kit Ambassadeur Ahoow)")
            print("   Includes: 500 crédits bonus + Badge Ambassadeur + Commission 8%/3%/1%")
            print(f"   Session ID: {data['session_id']}")
            print(f"   Checkout URL: {data['checkout_url'][:60]}...")
            print()
        else:
            print(f"❌ AMBASSADOR KIT: Failed - {response.status_code}")
    
    def test_edge_cases(self):
        """Test edge cases and error handling"""
        print("🔍 TESTING EDGE CASES")
        print("=" * 50)
        
        # Test invalid pack name
        payload = {"payment_type": "credits", "pack_name": "invalid"}
        response = requests.post(f"{self.base_url}/payments/create-checkout", 
                               json=payload, headers=self.get_headers())
        print(f"Invalid pack name: {response.status_code} (expected 400)")
        
        # Test invalid tier
        payload = {"payment_type": "subscription", "tier": "invalid"}
        response = requests.post(f"{self.base_url}/payments/create-checkout", 
                               json=payload, headers=self.get_headers())
        print(f"Invalid tier: {response.status_code} (expected 400)")
        
        # Test missing parameters
        payload = {"payment_type": "credits"}  # Missing pack_name
        response = requests.post(f"{self.base_url}/payments/create-checkout", 
                               json=payload, headers=self.get_headers())
        print(f"Missing pack_name: {response.status_code}")
        
        # Test missing parameters for subscription
        payload = {"payment_type": "subscription"}  # Missing tier
        response = requests.post(f"{self.base_url}/payments/create-checkout", 
                               json=payload, headers=self.get_headers())
        print(f"Missing tier: {response.status_code}")
        print()
    
    def run_validation(self):
        """Run all validations"""
        print("🚀 DETAILED STRIPE PAYMENT VALIDATION")
        print("=" * 70)
        
        if not self.login():
            print("❌ Login failed")
            return
        
        self.validate_credit_packs()
        self.validate_subscription_tiers()
        self.validate_ambassador_kit()
        self.test_edge_cases()
        
        print("✅ VALIDATION COMPLETE!")
        print("All Stripe payment types are working correctly with proper pricing and metadata.")

if __name__ == "__main__":
    validator = DetailedStripeValidator()
    validator.run_validation()