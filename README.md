# Binance Futures Testnet Trading Bot

## Overview

This project is a Python-based command-line trading bot developed for Binance Futures Testnet (USDT-M). The application allows users to place MARKET and LIMIT orders using Binance Testnet APIs while maintaining a clean code structure, input validation, logging, and error handling.

## Features

✔ Place MARKET orders

✔ Place LIMIT orders

✔ Support for BUY and SELL orders

✔ Command-line interface using argparse

✔ Input validation

✔ Structured project architecture

✔ Logging of API requests, responses, and errors

✔ Exception handling for invalid inputs and API failures

✔ Binance Futures Testnet integration

---

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── logging_config.py
│   ├── validators.py
│   └── orders.py
│
├── logs/
│   └── trading_bot.log
│
├── cli.py
├── test_connection.py
├── requirements.txt
├── README.md
└── .env
```

---

## Prerequisites

* Python 3.x
* Binance Futures Testnet Account
* Binance Testnet API Key and Secret Key

---

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd trading_bot
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Credentials

Create a `.env` file in the project root directory:

```env
BINANCE_API_KEY=your_api_key
BINANCE_SECRET_KEY=your_secret_key
```

---

## Dependencies

The following packages are required:

```text
python-binance
python-dotenv
```

Install them using:

```bash
pip install -r requirements.txt
```

---

## Verifying API Connection

Run:

```bash
python test_connection.py
```

Expected Output:

```text
✅ Connected Successfully!
```

---

## Usage

### MARKET BUY Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Sample Output:

```text
===== ORDER REQUEST =====
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.001

===== ORDER RESPONSE =====
Order ID: 14807006671
Status: FILLED
Executed Qty: 0.0010
Average Price: 62673.900000

✅ Order placed successfully
```

---

### MARKET SELL Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

---

### LIMIT BUY Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

---

### LIMIT SELL Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```

Sample Output:

```text
===== ORDER REQUEST =====
Symbol: BTCUSDT
Side: SELL
Type: LIMIT
Quantity: 0.001
Price: 100000

===== ORDER RESPONSE =====
Order ID: 14804964868
Status: NEW
Executed Qty: 0.0000

✅ Order placed successfully
```

---

## Logging

All API requests, responses, and errors are logged to:

```text
logs/trading_bot.log
```

Example:

```text
2026-06-11 20:42:13,821 - INFO - REQUEST: BTCUSDT BUY MARKET qty=0.001 price=None

2026-06-11 20:42:14,232 - INFO - RESPONSE:
{'orderId': 14807006671, 'status': 'FILLED'}
```

---

## Error Handling

The application handles:

* Invalid order side values
* Invalid order types
* Invalid quantities
* Missing price for LIMIT orders
* Binance API exceptions
* Network failures
* Invalid API credentials

---

## Assumptions

* The user has an active Binance Futures Testnet account.
* Valid API credentials are configured in the `.env` file.
* Sufficient Testnet balance is available.
* The Binance Testnet service is reachable.

---

## Author

Developed as part of the Python Developer Assessment Task for Binance Futures Testnet Trading Bot.
