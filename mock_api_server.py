"""
Mock Kotak Neo API Server for Testing
Simulates real API responses without needing actual credentials
"""
from flask import Flask, request, jsonify
import random
import threading
import time

app = Flask(__name__)

# Mock data storage
orders = {}
order_counter = 1000
base_prices = {
    "NIFTY": 21500.0,
    "BANKNIFTY": 45800.0,
    "RELIANCE": 2450.0,
    "TCS": 3650.0,
    "INFY": 1520.0,
    "HDFCBANK": 1640.0,
    "ICICIBANK": 980.0,
    "SBIN": 615.0
}

# Simulate live price movements
def simulate_price_changes():
    """Continuously update prices to simulate live market"""
    while True:
        for symbol in base_prices:
            # Random price change between -0.5% to +0.5%
            change = base_prices[symbol] * random.uniform(-0.005, 0.005)
            base_prices[symbol] += change
        time.sleep(1)

# Start price simulation in background
threading.Thread(target=simulate_price_changes, daemon=True).start()


@app.route('/session/2.0/session/validate', methods=['GET'])
def validate_session():
    """Validate authentication"""
    auth = request.headers.get('Authorization')
    if not auth:
        return jsonify({"error": "Unauthorized"}), 401
    
    return jsonify({
        "status": "success",
        "data": {
            "clientCode": "MOCK001",
            "userName": "Test User"
        }
    })


@app.route('/quotes/ltp', methods=['GET'])
def get_ltp():
    """Get Last Traded Price for a symbol"""
    symbol = request.args.get('symbol', 'NIFTY')
    
    # Get price or create new one
    if symbol not in base_prices:
        base_prices[symbol] = random.uniform(100, 5000)
    
    price = base_prices[symbol]
    
    return jsonify({
        "status": "success",
        "data": {
            "symbol": symbol,
            "ltp": round(price, 2),
            "timestamp": int(time.time())
        },
        "ltp": round(price, 2)  # Some APIs return it directly
    })


@app.route('/orders', methods=['POST', 'GET'])
def handle_orders():
    """Place or get orders"""
    global order_counter
    
    if request.method == 'POST':
        # Place new order
        data = request.json
        order_id = f"ORD{order_counter}"
        order_counter += 1
        
        order = {
            "order_id": order_id,
            "symbol": data.get("symbol"),
            "quantity": data.get("quantity"),
            "side": data.get("side"),
            "order_type": data.get("order_type"),
            "price": data.get("price"),
            "trigger_price": data.get("trigger_price"),
            "status": "COMPLETE" if data.get("order_type") == "MARKET" else "OPEN",
            "timestamp": int(time.time())
        }
        
        orders[order_id] = order
        
        print(f"\n[MOCK API] Order placed: {order_id} - {data.get('side')} {data.get('quantity')} {data.get('symbol')} @ {data.get('order_type')}")
        
        return jsonify({
            "status": "success",
            "data": order,
            "order_id": order_id
        })
    
    else:
        # Get all orders
        return jsonify({
            "status": "success",
            "data": list(orders.values())
        })


@app.route('/orders/<order_id>', methods=['DELETE', 'GET'])
def handle_single_order(order_id):
    """Cancel or get specific order"""
    if request.method == 'DELETE':
        # Cancel order
        if order_id in orders:
            orders[order_id]["status"] = "CANCELLED"
            print(f"\n[MOCK API] Order cancelled: {order_id}")
            return jsonify({
                "status": "success",
                "message": f"Order {order_id} cancelled"
            })
        else:
            return jsonify({
                "status": "error",
                "message": "Order not found"
            }), 404
    
    else:
        # Get order status
        if order_id in orders:
            return jsonify({
                "status": "success",
                "data": orders[order_id]
            })
        else:
            return jsonify({
                "status": "error",
                "message": "Order not found"
            }), 404


@app.route('/positions', methods=['GET'])
def get_positions():
    """Get current positions"""
    return jsonify({
        "status": "success",
        "data": []
    })


if __name__ == '__main__':
    print("="*60)
    print(" 🚀 MOCK KOTAK NEO API SERVER STARTED")
    print("="*60)
    print("\n[INFO] Server running at: http://localhost:5000")
    print("[INFO] Use this URL as BASE_URL in your config.py")
    print("\n[INFO] Simulating live prices for:")
    for symbol, price in base_prices.items():
        print(f"   - {symbol}: {price:.2f}")
    print("\n[INFO] Press CTRL+C to stop server")
    print("="*60 + "\n")
    
    app.run(debug=False, port=5000, host='0.0.0.0')
