"""
Test script for MathOracle backend API
"""
import requests
import os

BASE_URL = "http://localhost:8000"

def test_root():
    """Test root endpoint"""
    print("Testing root endpoint...")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")

def test_stores():
    """Test stores endpoint"""
    print("Testing stores endpoint...")
    response = requests.get(f"{BASE_URL}/stores")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")

def test_analyze(image_path):
    """Test analyze endpoint with a sample image"""
    print(f"Testing analyze endpoint with {image_path}...")
    
    if not os.path.exists(image_path):
        print(f"Error: Image file {image_path} not found!")
        return
    
    with open(image_path, "rb") as f:
        files = {"file": (os.path.basename(image_path), f, "image/jpeg")}
        response = requests.post(f"{BASE_URL}/analyze", files=files)
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"Model: {result['model']}")
        print(f"\nResponse:\n{result['response']}\n")
    else:
        print(f"Error: {response.text}\n")

if __name__ == "__main__":
    print("=" * 60)
    print("MathOracle Backend API Test")
    print("=" * 60 + "\n")
    
    # Test basic endpoints
    test_root()
    test_stores()
    
    # Uncomment to test with an actual image
    # test_analyze("path/to/your/math_problem.jpg")
    
    print("=" * 60)
    print("Tests completed!")
    print("=" * 60)
