Application Task: Built a Simplified Trading Bot (Binance Futures Testnet)
Objective:Create a small Python application that can place orders on Binance Futures Testnet (USDT-M) and provide a clean, reusable structure with proper logging and error handling.
Setup:
Register and activate a Binance Futures Testnet account.
Generate API credentials.
Use this testnet base URL for all API interactions:
https://testnet.binancefuture.com
You may use either:
python-binance library, or
direct REST calls (requests/httpx)

Core Requirements 
Language: Python

Our app does:
Place Market and Limit orders on Binance Futures Testnet (USDT-M)
Support both sides: BUY and SELL
Accept and validate user input via CLI (e.g., argparse / Typer / Click):
symbol (e.g., BTCUSDT)
side (BUY/SELL)
order type (MARKET/LIMIT)
quantity
price (required for LIMIT)

Print clear output:
order request summary
order response details (orderId, status, executedQty, avgPrice if available)
success/failure message

Implement:ed
structured code (separate client/API layer and command/CLI layer)
logging of API requests, responses, and errors to a log file
exception handling (invalid input, API errors, network failures)

Setup:
git clone repo
cd trading_bot
pip install -r requirements.txt
Add API keys:
Create .env
BINANCE_API_KEY=your_key
BINANCE_SECRET_KEY=your_secret

Sample commands:
Market Order:
python cli.py --symbol BTCUSDT --side BUY --order_type MARKET --quantity 0.002
 python cli.py --symbol BTCUSDT --side BUY --order_type MARKET --quantity 0.002

Order Request
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.002
Price: None

Full Order Response:
{'orderId': 12803511270, 'symbol': 'BTCUSDT', 'status': 'NEW', 'clientOrderId': 'x-Cb7ytekJ68ad0f3ca37248e63431a9', 'price': '0.00', 'avgPrice': '0.00', 'origQty': '0.002', 'executedQty': '0.000', 'cumQty': '0.000', 'cumQuote': '0.00000', 'timeInForce': 'GTC', 'type': 'MARKET', 'reduceOnly': False, 'closePosition': False, 'side': 'BUY', 'positionSide': 'BOTH', 'stopPrice': '0.00', 'workingType': 'CONTRACT_PRICE', 'priceProtect': False, 'origType': 'MARKET', 'priceMatch': 'NONE', 'selfTradePreventionMode': 'EXPIRE_MAKER', 'goodTillDate': 0, 'updateTime': 1773469128210}

Order Response
Order ID: 12803511270
Status: NEW
Executed Qty: 0.000

Limit order:
python cli.py --symbol BTCUSDT --side SELL --order_type LIMIT --quantity 0.002 --price 70000

Order Request
Symbol: BTCUSDT
Side: SELL
Type: LIMIT
Quantity: 0.002
Price: 70000.0

Full Order Response:
{'orderId': 12803482223, 'symbol': 'BTCUSDT', 'status': 'NEW', 'clientOrderId': 'x-Cb7ytekJ8b9749dde6c5d0ceb80f38', 'price': '70000.00', 'avgPrice': '0.00', 'origQty': '0.002', 'executedQty': '0.000', 'cumQty': '0.000', 'cumQuote': '0.00000', 'timeInForce': 'GTC', 'type': 'LIMIT', 'reduceOnly': False, 'closePosition': False, 'side': 'SELL', 'positionSide': 'BOTH', 'stopPrice': '0.00', 'workingType': 'CONTRACT_PRICE', 'priceProtect': False, 'origType': 'LIMIT', 'priceMatch': 'NONE', 'selfTradePreventionMode': 'EXPIRE_MAKER', 'goodTillDate': 0, 'updateTime': 1773468997220}

Order Response
Order ID: 12803482223
Status: NEW
Executed Qty: 0.000

stop order:
python cli.py --symbol BTCUSDT --side SELL --order_type STOP --quantity 0.002 --price 64000

Order Request
Symbol: BTCUSDT
Side: SELL
Type: STOP
Quantity: 0.002
Price: 64000.0

Full Order Response:
{'algoId': 1000000024958898, 'clientAlgoId': 'x-Cb7ytekJ9e6b9018c6cfc8fc9b0947', 'algoType': 'CONDITIONAL', 'orderType': 'STOP_MARKET', 'symbol': 'BTCUSDT', 'side': 'SELL', 'positionSide': 'BOTH', 'timeInForce': 'GTC', 'quantity': '0.002', 'algoStatus': 'NEW', 'triggerPrice': '64000.00', 'price': '0.00', 'icebergQuantity': None, 'selfTradePreventionMode': 'EXPIRE_MAKER', 'workingType': 'CONTRACT_PRICE', 'priceMatch': 'NONE', 'closePosition': False, 'priceProtect': False, 'reduceOnly': False, 'createTime': 1773469052440, 'updateTime': 1773469052440, 'triggerTime': 0, 'goodTillDate': 0}

Order Response
Order ID: None
Status: None
Executed Qty: None

