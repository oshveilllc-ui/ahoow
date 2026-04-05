#!/usr/bin/env python3
"""
Debug file size validation issue
"""

import requests
import io
from PIL import Image

BACKEND_URL = "https://dating-app-bugs-1.preview.emergentagent.com/api"

def login_sophie():
    """Login Sophie and get token"""
    response = requests.post(f"{BACKEND_URL}/auth/login", json={
        "email": "sophie@test.com",
        "password": "password123"
    }, timeout=30)
    
    if response.status_code == 200:
        return response.json().get("token")
    return None

def create_large_file():
    """Create a definitely large file > 5MB"""
    # Create a very large image
    width, height = 4000, 4000  # This should definitely be > 5MB
    img = Image.new('RGB', (width, height))
    pixels = img.load()
    
    for i in range(width):
        for j in range(height):
            pixels[i, j] = (i % 256, j % 256, (i + j) % 256)
    
    img_buffer = io.BytesIO()
    img.save(img_buffer, format="JPEG", quality=100)
    img_buffer.seek(0)
    
    file_size = len(img_buffer.getvalue())
    print(f"Created image file size: {file_size / (1024*1024):.2f} MB")
    
    return img_buffer.getvalue()

def test_large_file():
    """Test uploading a large file"""
    token = login_sophie()
    if not token:
        print("❌ Could not login")
        return
    
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create large file
    large_data = create_large_file()
    files = {'file': ('huge_photo.jpg', large_data, 'image/jpeg')}
    
    print(f"Uploading file of size: {len(large_data) / (1024*1024):.2f} MB")
    
    response = requests.post(
        f"{BACKEND_URL}/users/upload-photo",
        headers=headers,
        files=files,
        timeout=60  # Longer timeout for large file
    )
    
    print(f"Response status: {response.status_code}")
    print(f"Response: {response.text}")

if __name__ == "__main__":
    test_large_file()