import threading
import time
import requests
import os

# Try to import config, otherwise use defaults
try:
    from config import BASE_URL, ENDPOINTS, ACCESS_TOKEN
except ImportError:
    # Default values for mock server
    BASE_URL = "http://localhost:5000"
    ACCESS_TOKEN = "mock_token_12345"
    ENDPOINTS = {
        "ltp": "/quotes/ltp",
        "place_order": "/orders",
        "cancel_order": "/orders/{order_id}"
    }


class KotakNeoAPI:
    def __init__(self, access_token, base_url=None):
        # Allow custom base URL or use default from config
        self.base_url = base_url if base_url else BASE_URL
        self.headers = {"Authorization": f"Bearer {access_token}"}
        
        # Print current configuration
        print(f"\n[CONFIG] Using Base URL: {self.base_url}")
        print("[CONFIG] If this URL is incorrect, update config.py or pass base_url parameter\n")
    
    def get_ltp(self, symbol):
        """Fetch latest traded price for symbol"""
        try:
            response = requests.get(
                f"{self.base_url}/quotes/ltp",
                headers=self.headers,
                params={"symbol": symbol}
            )
            response.raise_for_status()
            data = response.json()
            return data.get("ltp", 0)
        except Exception as e:
            print(f"\nError fetching LTP: {e}")
            return None
    
    def place_market_order(self, symbol, qty, side):
        """Place market order and return order ID"""
        try:
            payload = {
                "symbol": symbol,
                "quantity": qty,
                "side": side,
                "order_type": "MARKET"
            }
            response = requests.post(
                f"{self.base_url}/orders",
                headers=self.headers,
                json=payload
            )
            response.raise_for_status()
            data = response.json()
            order_id = data.get("order_id")
            print(f"\n✓ Market order placed: {order_id}")
            return order_id
        except Exception as e:
            print(f"\n✗ Error placing market order: {e}")
            return None
    
    def place_sl_order(self, symbol, qty, price, side):
        """Place stop-loss order and return order ID"""
        try:
            payload = {
                "symbol": symbol,
                "quantity": qty,
                "side": side,
                "order_type": "SL",
                "trigger_price": price
            }
            response = requests.post(
                f"{self.base_url}/orders",
                headers=self.headers,
                json=payload
            )
            response.raise_for_status()
            data = response.json()
            order_id = data.get("order_id")
            print(f"✓ SL order placed at {price}: {order_id}")
            return order_id
        except Exception as e:
            print(f"✗ Error placing SL order: {e}")
            return None
    
    def place_target_order(self, symbol, qty, price, side):
        """Place target order and return order ID"""
        try:
            payload = {
                "symbol": symbol,
                "quantity": qty,
                "side": side,
                "order_type": "LIMIT",
                "price": price
            }
            response = requests.post(
                f"{self.base_url}/orders",
                headers=self.headers,
                json=payload
            )
            response.raise_for_status()
            data = response.json()
            order_id = data.get("order_id")
            print(f"✓ Target order placed at {price}: {order_id}")
            return order_id
        except Exception as e:
            print(f"✗ Error placing target order: {e}")
            return None
    
    def cancel_order(self, order_id):
        """Cancel an order by order ID"""
        try:
            response = requests.delete(
                f"{self.base_url}/orders/{order_id}",
                headers=self.headers
            )
            response.raise_for_status()
            print(f"\n✓ Order cancelled: {order_id}")
            return True
        except Exception as e:
            print(f"\n✗ Error cancelling order: {e}")
            return False


def ltp_display(api, symbol, stop_event):
    """Display live LTP with in-place updating"""
    while not stop_event.is_set():
        ltp = api.get_ltp(symbol)
        if ltp is not None:
            print(f"\rCurrent LTP: {ltp:.2f}", end="", flush=True)
        time.sleep(1)


def monitor_trade(api, symbol, sl_price, target_price, sl_order_id, target_order_id, side, qty):
    """Monitor trade and implement OCO (One-Cancels-Other) logic"""
    print(f"\n{'='*50}")
    print(f"Monitoring trade for {symbol}")
    print(f"Side: {side} | Qty: {qty}")
    print(f"SL: {sl_price:.2f} | Target: {target_price:.2f}")
    print(f"{'='*50}\n")
    
    while True:
        ltp = api.get_ltp(symbol)
        if ltp is None:
            time.sleep(1)
            continue
        
        print(f"\rLive Price: {ltp:.2f} | SL: {sl_price:.2f} | Target: {target_price:.2f}", end="", flush=True)
        
        if side == "B":  # Buy side
            if ltp >= target_price:
                print(f"\n\n🎯 TARGET HIT at {ltp:.2f}!")
                api.cancel_order(sl_order_id)
                print("Trade completed successfully ✓")
                break
            elif ltp <= sl_price:
                print(f"\n\n🛑 STOP LOSS HIT at {ltp:.2f}!")
                api.cancel_order(target_order_id)
                print("Trade stopped out ✗")
                break
        else:  # Sell side
            if ltp <= target_price:
                print(f"\n\n🎯 TARGET HIT at {ltp:.2f}!")
                api.cancel_order(sl_order_id)
                print("Trade completed successfully ✓")
                break
            elif ltp >= sl_price:
                print(f"\n\n🛑 STOP LOSS HIT at {ltp:.2f}!")
                api.cancel_order(target_order_id)
                print("Trade stopped out ✗")
                break
        
        time.sleep(1)


def main():
    """Main CLI loop for trading terminal"""
    print("="*60)
    print(" 🚀 KOTAK NEO TRADING TERMINAL")
    print("="*60)
    
    # Get access token (with default for mock mode)
    print(f"\n[MODE] Using: {BASE_URL}")
    if "localhost" in BASE_URL:
        print("[MODE] 🧪 MOCK MODE - Using fake API for testing")
        print("[INFO] Make sure mock_api_server.py is running!\n")
        access_token = ACCESS_TOKEN
        use_mock = input("Use mock token? (y/n, default=y): ").strip().lower()
        if use_mock != 'n':
            print("✓ Using mock token for testing\n")
        else:
            access_token = input("Enter your Access Token: ").strip()
    else:
        print("[MODE] 🔴 LIVE MODE - Using real API")
        access_token = input("\nEnter your Access Token: ").strip()
        if not access_token:
            print("Access token is required!")
            return
    
    api = KotakNeoAPI(access_token)
    
    while True:
        print("\n" + "="*60)
        symbol = input("\nWhich symbol to enter? (or 'quit' to exit): ").strip()
        
        if symbol.lower() == 'quit':
            print("\nExiting... Goodbye! 👋")
            break
        
        symbol = symbol.upper()
        
        if not symbol:
            print("Symbol cannot be empty!")
            continue
        
        # Start LTP display thread
        print(f"\nFetching live price for {symbol}...")
        stop_event = threading.Event()
        ltp_thread = threading.Thread(
            target=ltp_display,
            args=(api, symbol, stop_event),
            daemon=True
        )
        ltp_thread.start()
        
        # Wait a moment for LTP to display
        time.sleep(2)
        
        # Take trade inputs
        print("\n")
        side = input("B/S? (Buy/Sell): ").strip().upper()
        if side not in ["B", "S"]:
            print("Invalid side! Use 'B' for Buy or 'S' for Sell.")
            stop_event.set()
            continue
        
        try:
            qty = int(input("Quantity?: "))
            sl_points = float(input("SL points?: "))
            target_points = float(input("Target points?: "))
        except ValueError:
            print("Invalid input! Please enter numeric values.")
            stop_event.set()
            continue
        
        # Stop LTP thread before placing order
        stop_event.set()
        time.sleep(0.5)
        print("\n")
        
        # Get current price
        entry_price = api.get_ltp(symbol)
        if entry_price is None:
            print("Failed to get entry price. Skipping trade.")
            continue
        
        # Calculate SL and Target prices
        if side == "B":
            sl_price = entry_price - sl_points
            target_price = entry_price + target_points
            exit_side = "SELL"
        else:
            sl_price = entry_price + sl_points
            target_price = entry_price - target_points
            exit_side = "BUY"
        
        print(f"\n📊 Trade Summary:")
        print(f"   Symbol: {symbol}")
        print(f"   Side: {'BUY' if side == 'B' else 'SELL'}")
        print(f"   Quantity: {qty}")
        print(f"   Entry Price: {entry_price:.2f}")
        print(f"   Stop Loss: {sl_price:.2f}")
        print(f"   Target: {target_price:.2f}")
        
        confirm = input("\nConfirm trade? (y/n): ").strip().lower()
        if confirm != 'y':
            print("Trade cancelled.")
            continue
        
        # Place orders
        print("\nPlacing orders...")
        order_id = api.place_market_order(symbol, qty, "BUY" if side == "B" else "SELL")
        if not order_id:
            print("Failed to place market order. Aborting.")
            continue
        
        sl_order_id = api.place_sl_order(symbol, qty, sl_price, exit_side)
        target_order_id = api.place_target_order(symbol, qty, target_price, exit_side)
        
        if not sl_order_id or not target_order_id:
            print("Failed to place SL/Target orders. Please manage manually!")
            continue
        
        # Start monitoring thread in background (daemon=True allows multiple concurrent trades)
        monitor_thread = threading.Thread(
            target=monitor_trade,
            args=(api, symbol, sl_price, target_price, sl_order_id, target_order_id, side, qty),
            daemon=True
        )
        monitor_thread.start()
        
        print("\n✓ Trade monitor started in background. You can enter another trade now!\n")


if __name__ == "__main__":
    main()
