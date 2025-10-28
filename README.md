# Binance Futures Trading Bot

A comprehensive trading bot for Binance Futures Testnet (USDT-M) with support for market orders, limit orders, and stop-limit orders.

## Features

### Core Features
- ✅ **Market Orders**: Execute instant buy/sell orders at current market price
- ✅ **Limit Orders**: Place orders at specific price levels
- ✅ **Stop-Limit Orders**: Advanced order type with stop trigger (Bonus feature)
- ✅ **CLI Interface**: Easy-to-use command-line interface with argument validation
- ✅ **Comprehensive Logging**: All API requests, responses, and errors logged to file and console
- ✅ **Error Handling**: Robust error handling for API and order exceptions
- ✅ **Symbol Validation**: Validates trading pairs before order placement
- ✅ **Real-time Price Fetching**: Get current market prices
- ✅ **Order Status Tracking**: Check order execution status
- ✅ **Order Cancellation**: Cancel open orders

### Bonus Features
- 🎁 **Stop-Limit Orders**: Additional advanced order type
- 🎁 **Account Balance Checking**: View your testnet account balance
- 🎁 **Order Management**: Full order lifecycle management

## Setup Instructions

### 1. Register on Binance Testnet

1. Visit **https://testnet.binancefuture.com**
2. Log in with your GitHub account
3. Click **"Generate HMAC_SHA256 key"** to create API credentials
4. Save both the **API Key** and **Secret Key** securely

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install python-binance
```

### 3. Verify Installation

```bash
python trading_bot.py --help
```

## Usage Examples

### Market Order (Buy)
```bash
python trading_bot.py \
  --api-key "your_api_key_here" \
  --api-secret "your_api_secret_here" \
  --symbol BTCUSDT \
  --order-type market \
  --side BUY \
  --quantity 0.001 \
  --testnet
```

### Market Order (Sell)
```bash
python trading_bot.py \
  --api-key "your_api_key_here" \
  --api-secret "your_api_secret_here" \
  --symbol ETHUSDT \
  --order-type market \
  --side SELL \
  --quantity 0.01 \
  --testnet
```

### Limit Order (Buy)
```bash
python trading_bot.py \
  --api-key "your_api_key_here" \
  --api-secret "your_api_secret_here" \
  --symbol BTCUSDT \
  --order-type limit \
  --side BUY \
  --quantity 0.001 \
  --price 40000 \
  --testnet
```

### Limit Order (Sell)
```bash
python trading_bot.py \
  --api-key "your_api_key_here" \
  --api-secret "your_api_secret_here" \
  --symbol BTCUSDT \
  --order-type limit \
  --side SELL \
  --quantity 0.001 \
  --price 50000 \
  --testnet
```

### Stop-Limit Order (Bonus Feature)
```bash
python trading_bot.py \
  --api-key "your_api_key_here" \
  --api-secret "your_api_secret_here" \
  --symbol BTCUSDT \
  --order-type stop-limit \
  --side SELL \
  --quantity 0.001 \
  --stop-price 43000 \
  --price 42900 \
  --testnet
```

## Command-Line Arguments

| Argument | Required | Description | Example |
|----------|----------|-------------|---------|
| `--api-key` | Yes | Your Binance API key | `abc123...` |
| `--api-secret` | Yes | Your Binance API secret | `xyz789...` |
| `--symbol` | Yes | Trading pair | `BTCUSDT`, `ETHUSDT` |
| `--order-type` | Yes | Order type | `market`, `limit`, `stop-limit` |
| `--side` | Yes | Order side | `BUY`, `SELL` |
| `--quantity` | Yes | Order quantity | `0.001` |
| `--price` | Conditional | Limit price (required for limit/stop-limit orders) | `45000` |
| `--stop-price` | Conditional | Stop trigger price (required for stop-limit orders) | `43000` |
| `--testnet` | Optional | Use testnet mode (default: True) | flag |

## Order Types Explained

### 1. Market Order
- **Description**: Executes immediately at the current market price
- **Use Case**: When you want instant execution
- **Risk**: May experience slippage in volatile markets
- **Example**: Buy 0.001 BTC at whatever the current price is

### 2. Limit Order
- **Description**: Only executes at your specified price or better
- **Use Case**: When you want to control the execution price
- **Risk**: May not fill if price doesn't reach your limit
- **Example**: Buy 0.001 BTC only if price drops to $40,000

### 3. Stop-Limit Order (Bonus)
- **Description**: Becomes a limit order when stop price is triggered
- **Use Case**: Setting stop-loss or take-profit levels
- **Risk**: May not fill if market gaps through your limit price
- **Example**: If BTC drops to $43,000 (stop), sell at $42,900 (limit)

## Logging

All operations are logged to:
- **Console**: Real-time output
- **File**: `trading_bot.log` (persistent log file)

Log entries include:
- Timestamp
- Log level (INFO, WARNING, ERROR)
- Operation details
- API responses
- Error messages

## Error Handling

The bot handles various error scenarios:

- ✅ **Invalid API credentials**: Clear error message
- ✅ **Invalid trading pair**: Symbol validation before order placement
- ✅ **Insufficient balance**: Binance API error captured and logged
- ✅ **Network errors**: Connection issues handled gracefully
- ✅ **Invalid order parameters**: Input validation before API calls
- ✅ **Order execution failures**: Detailed error information provided

## Security Best Practices

1. **Never commit API keys** to version control
2. **Use environment variables** for sensitive data:
   ```bash
   export BINANCE_API_KEY="your_key"
   export BINANCE_API_SECRET="your_secret"
   ```
3. **Always test on testnet** before using real funds
4. **Restrict API permissions** to only necessary operations
5. **Enable IP whitelist** on Binance API settings

## Project Structure

```
internshala/
├── trading_bot.py          # Main bot implementation
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── config.example.py      # Configuration example
└── trading_bot.log        # Log file (created on first run)
```

## Class Structure

### `BasicBot`
Main bot class with the following methods:

- `__init__(api_key, api_secret, testnet)` - Initialize bot with credentials
- `validate_symbol(symbol)` - Validate trading pair exists
- `get_quantity_precision(symbol)` - Get precision for order quantities
- `place_market_order(symbol, side, quantity)` - Place market orders
- `place_limit_order(symbol, side, quantity, price)` - Place limit orders
- `place_stop_limit_order(symbol, side, quantity, stop_price, limit_price)` - Place stop-limit orders
- `get_current_price(symbol)` - Fetch current market price
- `get_order_status(symbol, order_id)` - Check order status
- `cancel_order(symbol, order_id)` - Cancel an order
- `get_account_balance()` - Get account balance

## Testnet Information

- **Starting Balance**: 15,000 USDT
- **Base URL**: https://testnet.binancefuture.com
- **API Type**: USDT-M Futures
- **Reset**: Testnet data may reset periodically
- **Purpose**: Safe environment for testing strategies

## Troubleshooting

### Issue: "Invalid API credentials"
**Solution**: Verify your API key and secret are correct

### Issue: "Symbol not found"
**Solution**: Check that the trading pair exists on Binance Futures (use USDT pairs like BTCUSDT)

### Issue: "Insufficient balance"
**Solution**: Ensure you have enough USDT in your testnet account

### Issue: "Import errors"
**Solution**: Run `pip install -r requirements.txt` to install dependencies

### Issue: "Connection timeout"
**Solution**: Check your internet connection and testnet availability

## Development and Testing

To extend the bot functionality:

1. **Add new order types**: Implement additional methods in `BasicBot` class
2. **Add WebSocket support**: For real-time market data
3. **Implement strategies**: Add trading strategy logic
4. **Create GUI**: Build a web or desktop interface
5. **Add backtesting**: Test strategies on historical data

## API Rate Limits

Be aware of Binance API rate limits:
- **Order Rate**: 300 requests per minute
- **Request Weight**: Each endpoint has a weight
- **Violation Penalty**: Temporary IP ban

The bot includes automatic rate limit handling through the python-binance library.

## Disclaimer

**⚠️ IMPORTANT DISCLAIMER ⚠️**

This bot is for **educational purposes** and **testnet use only**. 

- Trading cryptocurrencies involves significant risk
- Always test thoroughly on testnet before using real funds
- Never invest more than you can afford to lose
- Past performance does not guarantee future results
- The developers are not responsible for any financial losses

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review the Binance API documentation
3. Check `trading_bot.log` for detailed error messages
4. Ensure you're using the latest version of dependencies

## License

This project is for educational purposes. Use at your own risk.

## Acknowledgments

- Binance API Documentation
- python-binance library
- Binance Testnet platform

---

**Happy Trading! 🚀📈**

Remember: Always test on testnet first!
