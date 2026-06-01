# Binance Futures Testnet Trading Bot

A simplified Python trading bot that places orders on Binance Futures Testnet using REST APIs.

## Features

* Place MARKET orders
* Place LIMIT orders
* BUY and SELL support
* CLI-based execution
* Input validation
* Logging system
* Exception handling
* Structured modular architecture

---

## Project Structure

```bash
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
├── cli.py
├── requirements.txt
├── README.md
└── .env
```

---

## Installation

Clone repository:

```bash
git clone <your_repo_url>
cd trading_bot
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create `.env` file:

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
BINANCE_BASE_URL=https://testnet.binancefuture.com
```

---

## Usage

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 200000
```

---

## Logging

Logs are stored in:

```bash
logs/trading_bot.log
```

---

## Technologies Used

* Python 3
* Requests
* Python-dotenv
* Binance Futures Testnet REST API
