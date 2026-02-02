# 🚀 QUICK START GUIDE - TEST WITH MOCK API

## ✅ NO REAL API NEEDED - FULLY FUNCTIONAL DEMO!

You can now test the **entire trading terminal** with a fake API server!

---

## 📦 STEP 1: Install Requirements

Open PowerShell/CMD in the `neo-trader-cli` folder and run:

```bash
pip install requests flask
```

Or if `pip` doesn't work:

```bash
python -m pip install requests flask
```

Or using Python 3:

```bash
python3 -m pip install requests flask
```

---

## 🎬 STEP 2: Start the Mock API Server

**Open Terminal #1** and run:

```bash
python mock_api_server.py
```

You should see:

```
🚀 MOCK KOTAK NEO API SERVER STARTED
Server running at: http://localhost:5000
Simulating live prices for:
   - NIFTY: 21500.00
   - BANKNIFTY: 45800.00
   - RELIANCE: 2450.00
   ...
```

**Keep this terminal running!** ✅

---

## 🎯 STEP 3: Start the Trading Terminal

**Open Terminal #2** (new window) and run:

```bash
python main.py
```

You'll see:

```
🚀 KOTAK NEO TRADING TERMINAL
[MODE] Using: http://localhost:5000
[MODE] 🧪 MOCK MODE - Using fake API for testing

Use mock token? (y/n, default=y):
```

Press **Enter** (or type `y`) to use mock mode.

---

## 💰 STEP 4: Try a Demo Trade

1. **Enter symbol**: Type `NIFTY` and press Enter
2. **Watch live price** update for 2 seconds
3. **Buy or Sell**: Type `B` (for Buy)
4. **Quantity**: Type `50`
5. **SL points**: Type `10`
6. **Target points**: Type `20`
7. **Confirm**: Type `y`

**The terminal will:**
- ✅ Place market order
- ✅ Place SL order
- ✅ Place Target order
- ✅ Monitor in real-time with live price updates
- ✅ Auto-cancel opposite order when SL/Target hits

---

## 🎮 STEP 5: Test Multiple Concurrent Trades

After the first trade starts monitoring:

1. **Enter another symbol**: Type `BANKNIFTY`
2. **Take another trade** (same process)

**Both trades will monitor simultaneously!** 🎯

---

## 🛑 STEP 6: Stop Everything

- Press `Ctrl+C` in Terminal #2 (main.py) to exit trading terminal
- Press `Ctrl+C` in Terminal #1 (mock server) to stop server

---

## 🚀 EASY MODE: Use Batch File (Windows Only)

Just double-click:

```
start_demo.bat
```

This will:
1. Start mock server automatically
2. Start trading terminal
3. Both in separate windows

---

## 🧪 WHAT THE MOCK SERVER SIMULATES

✅ **Live price updates** - Prices change randomly like real market  
✅ **Order placement** - Returns order IDs  
✅ **Order cancellation** - Cancels SL/Target  
✅ **Multiple symbols** - NIFTY, BANKNIFTY, RELIANCE, TCS, INFY, etc.  
✅ **All order types** - Market, Limit, Stop Loss  

---

## 📊 TESTING SCENARIOS

### Scenario 1: Target Hit
- Enter Buy trade on NIFTY
- Set small target (5 points)
- Watch price go up
- **Target hits → SL auto-cancels** ✅

### Scenario 2: Stop Loss Hit
- Enter Buy trade on RELIANCE
- Set small SL (5 points)
- Watch price go down
- **SL hits → Target auto-cancels** ✅

### Scenario 3: Multiple Trades
- Enter trade on NIFTY
- Immediately enter another on BANKNIFTY
- **Both monitor concurrently** ✅

---

## 🔄 SWITCHING TO REAL API (LATER)

When you get real Kotak credentials:

1. **Edit** `config.py`:
   ```python
   BASE_URL = "https://actual-kotak-url.com"  # From Kotak
   ACCESS_TOKEN = "your_real_token"
   ```

2. **Stop** mock server

3. **Run** `python main.py` - will use real API automatically

---

## 🐛 TROUBLESHOOTING

**"Connection refused" error:**
- Make sure mock_api_server.py is running
- Check Terminal #1 - server should be active

**"Module not found" error:**
- Run: `pip install requests flask`

**Port already in use:**
- Edit mock_api_server.py, change `port=5000` to `port=5001`
- Update config.py: `BASE_URL = "http://localhost:5001"`

---

## ✨ YOU NOW HAVE A FULLY WORKING DEMO!

No API credentials needed. Test everything! 🎉
