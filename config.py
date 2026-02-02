"""
Configuration file for Kotak Neo API
Update these values after getting credentials from Kotak
"""

# ============================================
# MOCK/TEST MODE - USE FAKE API SERVER
# ============================================

# For testing without real API:
# 1. Run: python mock_api_server.py (in separate terminal)
# 2. Use this BASE_URL
BASE_URL = "http://localhost:5000"

# For testing, use any dummy token
ACCESS_TOKEN = "mock_token_12345"

# ============================================
# REAL API MODE (when you get credentials)
# ============================================

# Uncomment and update these when you get real credentials from Kotak:
# BASE_URL = "https://gw-napi.kotaksecurities.com"  # Get from Kotak
# ACCESS_TOKEN = "YOUR_REAL_ACCESS_TOKEN"

# Your API credentials (for real API)
API_KEY = "YOUR_API_KEY"  # Also called Consumer Key
API_SECRET = "YOUR_API_SECRET"  # Also called Consumer Secret
CLIENT_CODE = "YOUR_CLIENT_CODE"  # Your trading account ID

# ============================================
# API ENDPOINTS (update based on documentation)
# ============================================

ENDPOINTS = {
    "login": "/login/v2/validate",
    "ltp": "/quotes/ltp",
    "market_data": "/quotes/marketdata",
    "place_order": "/orders",
    "cancel_order": "/orders/{order_id}",
    "order_status": "/orders/{order_id}",
    "positions": "/positions",
    "holdings": "/holdings"
}

# ============================================
# NOTES
# ============================================
"""
1. Contact Kotak support to get correct BASE_URL and endpoints
2. Some brokers use different authentication methods (Bearer token, API key headers, etc.)
3. Update the KotakNeoAPI class if authentication format is different
4. Check API documentation for rate limits
"""
