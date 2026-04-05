import qrcode
from io import BytesIO
import base64

# L'URL correcte du tunnel
expo_url = "exp://match-quest.ngrok.io"

# Générer le QR code
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)
qr.add_data(expo_url)
qr.make(fit=True)

# Afficher en ASCII
qr.print_ascii()

print("\n" + "="*50)
print("📱 SCANNEZ CE QR CODE AVEC EXPO GO")
print("="*50)
print(f"\n🔗 URL: {expo_url}")
print(f"\n🌐 Web Preview: https://match-quest.ngrok.io")
print("\n" + "="*50)
print("\n✅ Instructions:")
print("1. Ouvrez l'app 'Expo Go' sur votre téléphone")
print("2. Scannez le QR code ci-dessus")
print("3. L'app Ahoow devrait se charger!")
print("\n💡 Si le QR ne fonctionne pas, utilisez cette URL dans Expo Go:")
print(f"   exp://match-quest.ngrok.io")
