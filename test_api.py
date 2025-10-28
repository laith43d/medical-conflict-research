"""Simple test script to demonstrate the Medicine Conflict Checker API."""
import requests
import json

BASE_URL = "http://localhost:5001"


def test_health():
    """Test the health check endpoint."""
    print("\n=== Testing Health Check ===")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 200


def test_check_conflicts(medicines):
    """Test the conflict checking endpoint."""
    print(f"\n=== Testing Conflict Check for: {medicines} ===")
    
    payload = {"medicines": medicines}
    
    response = requests.post(
        f"{BASE_URL}/api/check-conflicts",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    return response.status_code == 200


def main():
    """Run all tests."""
    print("=" * 60)
    print("Medicine Conflict Checker API - Test Suite")
    print("=" * 60)
    
    # Test health check
    if not test_health():
        print("\n❌ Health check failed. Is the server running?")
        return
    
    print("\n✅ Health check passed!")
    
    # Test case 1: Common medicine combination
    test_check_conflicts(["Aspirin", "Ibuprofen"])
    
    # Test case 2: Multiple medicines
    test_check_conflicts(["Warfarin", "Aspirin", "Vitamin K"])
    
    # Test case 3: More medicines
    test_check_conflicts([
        "Metformin",
        "Lisinopril",
        "Atorvastatin",
        "Aspirin"
    ])
    
    # Test case 4: Invalid request (single medicine)
    print("\n=== Testing Invalid Request (Single Medicine) ===")
    response = requests.post(
        f"{BASE_URL}/api/check-conflicts",
        json={"medicines": ["Aspirin"]},
        headers={"Content-Type": "application/json"}
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    print("\n" + "=" * 60)
    print("Tests completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
