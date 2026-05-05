# Binance Futures Testnet Trading Bot

A Python application that places orders on Binance Futures Testnet (USDT-M) with proper logging, error handling, and structured code.

## 🎯 Objective

This trading bot demonstrates professional Python development practices while providing a functional interface to Binance Futures Testnet. It implements all core requirements including market/limit orders, comprehensive validation, structured logging, and clean CLI interface.

## 🚀 Features

### Core Requirements ✅
- **Order Types**: Market and Limit orders on Binance Futures Testnet (USDT-M)
- **Order Sides**: Support for both BUY and SELL operations
- **CLI Interface**: Clean command-line interface with argparse
- **Input Validation**: Comprehensive validation of all parameters
- **Structured Code**: Separate client/API layer and command/CLI layer
- **Logging**: Detailed logging of API requests, responses, and errors
- **Error Handling**: Robust exception handling for invalid input, API errors, network failures

### Additional Features 🎁
- **Account Management**: Check account balance and positions
- **Order Management**: Check order status and cancel orders
- **Precision Validation**: Automatic validation of quantity and price precision
- **Symbol Validation**: Ensures valid trading symbols and USDT pairs
- **Detailed Output**: Clear, formatted summaries of order responses

## 📋 Requirements

- Python 3.7+
- Binance Futures Testnet account with API credentials
- Internet connection

## 🛠️ Setup

### 1. Clone/Download the Project

```bash
# If using git
git clone <repository-url>
cd trading_bot

# Or download and extract the zip file
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up API Credentials

**Option A: Environment Variables (Recommended)**
```bash
# Windows (Command Prompt)
set BINANCE_TESTNET_API_KEY=your_api_key_here
set BINANCE_TESTNET_API_SECRET=your_api_secret_here

# Windows (PowerShell)
$env:BINANCE_TESTNET_API_KEY="your_api_key_here"
$env:BINANCE_TESTNET_API_SECRET="your_api_secret_here"

# Linux/Mac
export BINANCE_TESTNET_API_KEY=your_api_key_here
export BINANCE_TESTNET_API_SECRET=your_api_secret_here
```

**Option B: Command Line Arguments**
```bash
python cli.py --api-key your_api_key_here --api-secret your_api_secret_here [command]
```

### 4. Get Binance Futures Testnet Credentials

1. Visit [Binance Futures Testnet](https://testnet.binancefuture.com/)
2. Register and activate your testnet account
3. Navigate to API Management
4. Create new API keys
5. Ensure API keys have futures trading permissions

## 📖 Usage

### Command Structure

```bash
python cli.py [global_options] <command> [command_arguments]
```

### Global Options

- `--api-key`: Binance Testnet API key
- `--api-secret`: Binance Testnet API secret
- `--log-level`: Logging level (DEBUG, INFO, WARNING, ERROR)
- `--log-file`: Custom log file path

### Commands

#### 1. Place Market Order

```bash
# Buy 0.001 BTC at market price
python cli.py market BTCUSDT BUY 0.001

# Sell 0.1 ETH at market price
python cli.py market ETHUSDT SELL 0.1
```

#### 2. Place Limit Order

```bash
# Buy 0.001 BTC at $65,000
python cli.py limit BTCUSDT BUY 0.001 65000

# Sell 0.1 ETH at $3,500
python cli.py limit ETHUSDT SELL 0.1 3500
```

#### 3. Check Account Balance

```bash
python cli.py balance
```

#### 4. Check Order Status

```bash
python cli.py status BTCUSDT 12345678
```

#### 5. Cancel Order

```bash
python cli.py cancel BTCUSDT 12345678
```

### Examples

```bash
# Basic market buy with environment variables
python cli.py market BTCUSDT BUY 0.001

# Limit sell with custom log level
python cli.py --log-level DEBUG limit ETHUSDT SELL 0.1 3500

# Check balance with API keys as arguments
python cli.py --api-key your_key --api-secret your_secret balance

# Place order and check status
python cli.py market BTCUSDT BUY 0.001
python cli.py status BTCUSDT <order_id_from_previous_command>
```

## 📁 Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py           # Package initialization
│   ├── client.py             # Binance client wrapper
│   ├── orders.py             # Order placement logic
│   ├── validators.py         # Input validation
│   └── logging_config.py     # Logging configuration
├── cli.py                    # CLI entry point
├── README.md                 # This file
├── requirements.txt          # Python dependencies
└── logs/                     # Log files (auto-created)
    └── trading_bot_YYYYMMDD_HHMMSS.log
```

## 🔧 Configuration

### Logging Configuration

The bot automatically creates timestamped log files in the `logs/` directory. You can customize logging:

```bash
# Custom log level
python cli.py --log-level DEBUG market BTCUSDT BUY 0.001

# Custom log file
python cli.py --log-file my_trades.log limit ETHUSDT SELL 0.1 3500
```

### Supported Symbols

The bot supports all USDT-M futures pairs on Binance Testnet:
- BTCUSDT, ETHUSDT, ADAUSDT, DOTUSDT, etc.
- Symbols must end with 'USDT'
- Use uppercase letters (e.g., BTCUSDT, not btcusdt)

## 📊 Output Examples

### Market Order Output
```
🤖 Binance Futures Testnet Trading Bot
==================================================

📝 Placing MARKET order...
   Symbol: BTCUSDT
   Side: BUY
   Quantity: 0.001

==================================================
ORDER PLACEMENT SUMMARY
==================================================
Symbol:           BTCUSDT
Order ID:         12345678
Status:           FILLED
Side:             BUY
Type:             MARKET
Quantity:         0.001
Executed Qty:     0.001
Average Price:    65000.50
Price:            0
Time in Force:    GTC
Update Time:      1703123456789
==================================================
✅ ORDER EXECUTED SUCCESSFULLY
==================================================

✅ MARKET order placed successfully!
```

### Balance Output
```
💰 Account Balance:
==================================================
Total Wallet Balance: 10000.00000000 USDT
Total Unrealized PNL: 0.00000000 USDT
Total Margin Balance: 10000.00000000 USDT
Available Balance: 9500.00000000 USDT
==================================================
✅ Balance information retrieved successfully!
```

## 🔍 Logging

The bot provides comprehensive logging including:

- **API Requests**: All HTTP requests to Binance API
- **Order Details**: Complete order information before placement
- **Responses**: Full API responses with order details
- **Validation**: Input validation results and errors
- **Errors**: Detailed error messages and stack traces

Log files are automatically created with timestamps and include both file and console output.

## 🛡️ Error Handling

The bot handles various error scenarios:

- **Invalid Input**: Comprehensive validation with helpful error messages
- **API Errors**: Proper handling of Binance API errors and rate limits
- **Network Issues**: Retry logic for temporary network failures
- **Authentication**: Clear messages for missing or invalid API credentials

## 🧪 Testing

### Test with Small Quantities

Always test with small quantities first:

```bash
# Test with minimum quantity
python cli.py market BTCUSDT BUY 0.001

# Test limit order
python cli.py limit BTCUSDT SELL 0.001 66000
```

### Verify Order Status

```bash
# Check the status of your order
python cli.py status BTCUSDT <order_id>
```

## 📝 Log File Examples

The application generates detailed log files. Here are examples of required log entries:

### Market Order Log
```
2024-01-15 10:30:15 - bot.orders - INFO - Placing MARKET order: BUY 0.001 BTCUSDT
2024-01-15 10:30:15 - bot.orders - INFO - === ORDER DETAILS ===
2024-01-15 10:30:15 - bot.orders - INFO - Symbol: BTCUSDT
2024-01-15 10:30:15 - bot.orders - INFO - Side: BUY
2024-01-15 10:30:15 - bot.orders - INFO - Type: MARKET
2024-01-15 10:30:15 - bot.orders - INFO - Quantity: 0.001
2024-01-15 10:30:15 - bot.orders - INFO - ====================
2024-01-15 10:30:16 - bot.client - DEBUG - Making POST request to https://testnet.binancefuture.com/fapi/v1/order
2024-01-15 10:30:16 - bot.client - INFO - API Request: POST /fapi/v1/order
2024-01-15 10:30:16 - bot.orders - INFO - === ORDER RESPONSE ===
2024-01-15 10:30:16 - bot.orders - INFO - Order ID: 12345678
2024-01-15 10:30:16 - bot.orders - INFO - Status: FILLED
2024-01-15 10:30:16 - bot.orders - INFO - Symbol: BTCUSDT
2024-01-15 10:30:16 - bot.orders - INFO - Side: BUY
2024-01-15 10:30:16 - bot.orders - INFO - Type: MARKET
2024-01-15 10:30:16 - bot.orders - INFO - Quantity: 0.001
2024-01-15 10:30:16 - bot.orders - INFO - Executed Quantity: 0.001
2024-01-15 10:30:16 - bot.orders - INFO - Average Price: 65000.50
2024-01-15 10:30:16 - bot.orders - INFO - =======================
```

### Limit Order Log
```
2024-01-15 10:35:20 - bot.orders - INFO - Placing LIMIT order: SELL 0.001 BTCUSDT @ 66000
2024-01-15 10:35:20 - bot.orders - INFO - === ORDER DETAILS ===
2024-01-15 10:35:20 - bot.orders - INFO - Symbol: BTCUSDT
2024-01-15 10:35:20 - bot.orders - INFO - Side: SELL
2024-01-15 10:35:20 - bot.orders - INFO - Type: LIMIT
2024-01-15 10:35:20 - bot.orders - INFO - Quantity: 0.001
2024-01-15 10:35:20 - bot.orders - INFO - Price: 66000
2024-01-15 10:35:20 - bot.orders - INFO - ====================
2024-01-15 10:35:21 - bot.client - DEBUG - Making POST request to https://testnet.binancefuture.com/fapi/v1/order
2024-01-15 10:35:21 - bot.client - INFO - API Request: POST /fapi/v1/order
2024-01-15 10:35:21 - bot.orders - INFO - === ORDER RESPONSE ===
2024-01-15 10:35:21 - bot.orders - INFO - Order ID: 12345679
2024-01-15 10:35:21 - bot.orders - INFO - Status: NEW
2024-01-15 10:35:21 - bot.orders - INFO - Symbol: BTCUSDT
2024-01-15 10:35:21 - bot.orders - INFO - Side: SELL
2024-01-15 10:35:21 - bot.orders - INFO - Type: LIMIT
2024-01-15 10:35:21 - bot.orders - INFO - Quantity: 0.001
2024-01-15 10:35:21 - bot.orders - INFO - Executed Quantity: 0
2024-01-15 10:35:21 - bot.orders - INFO - Average Price: 0
2024-01-15 10:35:21 - bot.orders - INFO - =======================
```

## ⚠️ Important Notes

- **Testnet Only**: This bot is configured for Binance Futures Testnet only
- **No Real Money**: Testnet uses virtual funds, no real money is at risk
- **Rate Limits**: Be mindful of Binance API rate limits
- **Small Quantities**: Always test with small quantities first
- **Security**: Never commit API keys to version control
- **Network**: Ensure stable internet connection for API calls

## 🔧 Troubleshooting

### Common Issues

1. **API Credentials Error**
   ```
   ❌ Failed to initialize client: API credentials not provided
   ```
   **Solution**: Set environment variables or use --api-key and --api-secret arguments

2. **Invalid Symbol**
   ```
   ❌ Validation error: Invalid symbol format: btc
   ```
   **Solution**: Use proper format like BTCUSDT (uppercase, ends with USDT)

3. **Invalid Quantity**
   ```
   ❌ Validation error: Quantity 0.0001 has invalid precision
   ```
   **Solution**: Check symbol's LOT_SIZE filter for minimum quantity and precision

4. **Network Error**
   ```
   ❌ Failed to place market order: Request failed: Connection timeout
   ```
   **Solution**: Check internet connection and try again

### Debug Mode

Enable debug logging for detailed troubleshooting:

```bash
python cli.py --log-level DEBUG market BTCUSDT BUY 0.001
```

## 📈 Performance Considerations

- **Rate Limits**: Bot respects Binance API rate limits automatically
- **Error Retries**: Network errors are handled gracefully
- **Memory Usage**: Lightweight design with minimal memory footprint
- **Response Time**: Fast execution with efficient HTTP requests

## 🤝 Contributing

This project is a demonstration for PrimeTrade.ai hiring process. The code follows Python best practices:

- Clean, readable code with proper documentation
- Comprehensive error handling and validation
- Structured logging for debugging and monitoring
- Modular design for easy maintenance

## 📞 Support

For questions about this trading bot application, please contact the PrimeTrade.ai hiring team.

---

**Note**: This is a testnet application for demonstration purposes. Always use testnet for development and testing before considering any real trading applications.
