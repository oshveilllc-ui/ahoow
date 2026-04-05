#!/usr/bin/env python3
"""
Generate QR code for Expo App with correct preview URL
"""
import qrcode
import sys

# Correct Expo URL using the preview domain
EXPO_URL = "exp://cupid-app-8.preview.emergentagent.com"

def generate_qr():
    """Generate QR code for Expo mobile app"""
    print(f"🎯 Generating QR code for: {EXPO_URL}")
    
    # Create QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    
    qr.add_data(EXPO_URL)
    qr.make(fit=True)
    
    # Save QR code
    img = qr.make_image(fill_color="black", back_color="white")
    output_path = "/app/ahoow_mobile_qr.png"
    img.save(output_path)
    
    print(f"✅ QR code saved to: {output_path}")
    print(f"\n📱 To test on mobile:")
    print(f"   1. Install 'Expo Go' app from App Store/Play Store")
    print(f"   2. Scan this QR code")
    print(f"   3. App should load on your phone")
    
    # Print ASCII QR code for terminal
    print(f"\n📊 ASCII QR Code:")
    qr.print_ascii()
    
    return output_path

if __name__ == "__main__":
    try:
        generate_qr()
        print("\n✅ QR code generation complete!")
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
