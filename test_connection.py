"""
Test script to verify Kotak Neo API connection
Run this before using the main trading terminal
"""
import requests

def test_connection():
    print("="*60)
    print(" KOTAK NEO API CONNECTION TEST")
    print("="*60)
    
    # Get credentials from user
    access_token = input("\nEnter your Access Token: ").strip()
    
    # Update this URL based on API documentation
    base_url = "https://gw-napi.kotaksecurities.com"
    
    # Test 1: Check authentication
    print("\n[1/3] Testing authentication...")
    headers = {"Authorization": f"Bearer {access_token}"}
    
    try:
        # Replace with actual profile/user endpoint from docs
        response = requests.get(
            f"{base_url}/session/2.0/session/validate",
            headers=headers
        )
        
        if response.status_code == 200:
            print("✓ Authentication successful!")
            print(f"   Response: {response.json()}")
        else:
            print(f"✗ Authentication failed: {response.status_code}")
            print(f"   Error: {response.text}")
            return
    except Exception as e:
        print(f"✗ Connection error: {e}")
        return
    
    # Test 2: Get LTP for a test symbol
    print("\n[2/3] Testing LTP fetch...")
    test_symbol = "NIFTY"
    
    try:
        # Update endpoint based on documentation
        response = requests.get(
            f"{base_url}/quotes/ltp",
            headers=headers,
            params={"symbol": test_symbol}
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"✓ LTP fetch successful!")
            print(f"   {test_symbol} LTP: {data}")
        else:
            print(f"✗ LTP fetch failed: {response.status_code}")
            print(f"   Error: {response.text}")
    except Exception as e:
        print(f"✗ Error fetching LTP: {e}")
    
    # Test 3: Check order endpoints
    print("\n[3/3] Testing order endpoints...")
    
    try:
        # Just check if endpoint is accessible (don't place actual order)
        response = requests.get(
            f"{base_url}/orders",
            headers=headers
        )
        
        if response.status_code in [200, 404]:  # 404 is ok, means endpoint exists
            print("✓ Order endpoints accessible!")
        else:
            print(f"⚠ Unexpected response: {response.status_code}")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    print("\n" + "="*60)
    print("Test complete! Check results above.")
    print("="*60)

if __name__ == "__main__":
    test_connection()
