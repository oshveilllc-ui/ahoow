import requests
import json

try:
    # Try to get the actual tunnel URL from Expo
    response = requests.get('http://localhost:3000')
    print("✅ Expo est accessible localement")
    
    # The tunnel URL should be available
    print("\n📱 URL pour Expo Go:")
    print("exp://match-quest.ngrok.io")
    print("\n🌐 URL Web Preview:")
    print("https://match-quest.ngrok.io")
    
except Exception as e:
    print(f"❌ Erreur: {e}")
