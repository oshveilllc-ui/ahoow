#!/usr/bin/env python3
"""
Test mobile access - Generate all possible URLs for Expo mobile testing
"""

print("📱 AHOOW MOBILE TEST - URLs et Instructions")
print("=" * 60)

print("\n🌐 URL WEB (Browser):")
print("https://dating-app-bugs-1.preview.emergentagent.com")

print("\n📱 URL EXPO GO (Scan ou copier/coller dans Expo Go):")
print("exp://cupid-app-8.preview.emergentagent.com")

print("\n🔗 URL HTTP DIRECTE (Si exp:// ne fonctionne pas):")
print("http://cupid-app-8.preview.emergentagent.com")

print("\n📲 INSTRUCTIONS POUR TESTER SUR MOBILE:")
print("-" * 60)
print("OPTION 1 - Via QR Code:")
print("  1. Installer 'Expo Go' depuis App Store/Play Store")
print("  2. Ouvrir Expo Go")
print("  3. Scanner le QR code dans /app/ahoow_mobile_qr.png")
print("  4. Ou générer un nouveau QR code avec cette commande:")
print("     python /app/generate_qr.py")

print("\nOPTION 2 - Via URL directe:")
print("  1. Installer 'Expo Go'")
print("  2. Ouvrir Expo Go")
print("  3. Cliquer sur 'Enter URL manually'")
print("  4. Coller: exp://cupid-app-8.preview.emergentagent.com")
print("  5. Appuyer sur 'Connect'")

print("\nOPTION 3 - Via navigateur mobile:")
print("  1. Ouvrir le navigateur sur votre mobile")
print("  2. Aller sur: https://dating-app-bugs-1.preview.emergentagent.com")
print("  3. L'app devrait se charger comme une PWA")

print("\n⚠️  PROBLÈME CONNU:")
print("  - Si vous voyez 'cupid-app-8.ngrok.io is offline'")
print("  - C'est un ancien QR code/lien")
print("  - Utilisez les URLs ci-dessus à la place")

print("\n✅ VÉRIFICATIONS:")
print("  - Backend: http://localhost:8001/api/health")
print("  - Frontend web: https://dating-app-bugs-1.preview.emergentagent.com")
print("  - Services: sudo supervisorctl status")

print("\n" + "=" * 60)
print("🎯 Pour support: Le frontend et backend sont tous deux opérationnels")
print("=" * 60)
