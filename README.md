# Binance Futures Testnet Trading Bot

A simple Python CLI application to place orders (Market and Limit) on the Binance Futures Testnet (USDT-M).

## Features
- **Place Orders**: Supports `MARKET` and `LIMIT` orders for both `BUY` and `SELL` sides.
- **Validation**: Strict input validation for symbols, sides, order types, prices, and quantities.
- **Secure Configuration**: Uses `.env` for API credentials.
- **Structured Logging**: Logs API requests, responses, and errors to a daily rotating file in the `logs/` directory.
- **Enhanced UX**: Built with `Typer` and `Rich` for interactive prompts and colored terminal output.

## Prerequisites
- Python 3.8+
- Binance Futures Testnet Account

## Setup Instructions

1. **Clone/Download the repository**
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure API Credentials**:
   Create a `.env` file in the root `trading_bot` directory and add your Testnet API Keys:
   ```env
   BINANCE_API_KEY=your_testnet_api_key_here
   BINANCE_SECRET_KEY=your_testnet_secret_key_here
   ```

## How to Run Examples

Run the CLI using Python:

```bash
python cli.py order --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.01
```

Or run interactively (it will prompt for missing values):
```bash
python cli.py order
```

**Example 1: Placing a LIMIT Order**
```bash
python cli.py order --symbol ETHUSDT --side SELL --order-type LIMIT --quantity 0.5 --price 3500
```

**Example 2: Placing a MARKET Order**
```bash
python cli.py order --symbol BNBUSDT --side BUY --order-type MARKET --quantity 1.5
```

## Logs
Logs for API requests and validation errors are automatically stored in the `logs/` directory. This includes standard outputs from order processing.

## Assumptions
- The bot exclusively targets the generic `/fapi/v1/order` endpoint for USDT-M Futures.
- `timeInForce` for `LIMIT` orders is hardcoded to `GTC` (Good Till Cancel).
- The user is responsible for ensuring sufficient testnet balance before placing orders.
