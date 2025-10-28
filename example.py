from trading_bot import BasicBot
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def example_usage():
    API_KEY = "your_api_key_here"
    API_SECRET = "your_api_secret_here"
    
    print("="*60)
    print("Binance Futures Trading Bot - Example Usage")
    print("="*60)
    
    try:
        print("\n1. Initializing bot...")
        bot = BasicBot(API_KEY, API_SECRET, testnet=True)
        print("Bot initialized successfully!")
        
        print("\n2. Checking account balance...")
        balance = bot.get_account_balance()
        print(f"Account Balance: {balance} USDT")
        
        print("\n3. Getting current BTC price...")
        symbol = "BTCUSDT"
        price = bot.get_current_price(symbol)
        print(f"Current {symbol} price: ${price:,.2f}")
        
        print("\n4. Validating trading symbol...")
        is_valid = bot.validate_symbol(symbol)
        print(f"{symbol} is {'valid' if is_valid else 'invalid'}")
        
        print("\n5. Market Order Example (commented out for safety):")
        print("   To place a market order, uncomment the following code:")
        print("   # order = bot.place_market_order('BTCUSDT', 'BUY', 0.001)")
        print("   # print(f'Order ID: {order[\"orderId\"]}')")
        
        # Example 5: Place a limit order (COMMENTED OUT FOR SAFETY)
        print("\n6. Limit Order Example (commented out for safety):")
        print("   To place a limit order, uncomment the following code:")
        print("   # order = bot.place_limit_order('BTCUSDT', 'BUY', 0.001, 40000)")
        print("   # print(f'Order ID: {order[\"orderId\"]}')")
        
        # Example 6: Place a stop-limit order (COMMENTED OUT FOR SAFETY)
        print("\n7. Stop-Limit Order Example (commented out for safety):")
        print("   To place a stop-limit order, uncomment the following code:")
        print("   # order = bot.place_stop_limit_order('BTCUSDT', 'SELL', 0.001, 43000, 42900)")
        print("   # print(f'Order ID: {order[\"orderId\"]}')")
        
        print("\n" + "="*60)
        print("All examples completed successfully!")
        print("="*60)
        
        print("\nNEXT STEPS:")
        print("1. Replace API_KEY and API_SECRET with your actual credentials")
        print("2. Uncomment the order examples to place actual orders")
        print("3. Check trading_bot.log for detailed logs")
        print("4. Visit https://testnet.binancefuture.com to manage your account")
        
    except Exception as e:
        logger.error(f"Error in example: {e}")
        print(f"\nError: {e}")
        print("\nTROUBLESHOOTING:")
        print("1. Make sure you've replaced API_KEY and API_SECRET")
        print("2. Verify your credentials at https://testnet.binancefuture.com")
        print("3. Check that python-binance is installed: pip install python-binance")
        print("4. Check trading_bot.log for detailed error messages")

def advanced_example():
    API_KEY = "your_api_key_here"
    API_SECRET = "your_api_secret_here"
    
    print("\n" + "="*60)
    print("ADVANCED EXAMPLE - ACTUAL ORDER PLACEMENT")
    print("="*60)
    print("⚠️  WARNING: This will place actual orders on testnet!")
    print("="*60)
    
    try:
        # Initialize bot
        bot = BasicBot(API_KEY, API_SECRET, testnet=True)
        
        # Get current price
        symbol = "BTCUSDT"
        current_price = bot.get_current_price(symbol)
        print(f"\nCurrent {symbol} price: ${current_price:,.2f}")
        
        # Example: Place a small market buy order
        print("\n1. Placing market BUY order...")
        # order = bot.place_market_order(symbol, "BUY", 0.001)
        # if order:
        #     print(f"✅ Order placed! ID: {order['orderId']}")
        #     
        #     # Check order status
        #     print("\n2. Checking order status...")
        #     status = bot.get_order_status(symbol, order['orderId'])
        #     print(f"✅ Order status: {status['status']}")
        
        print("(Uncomment the code above to actually place orders)")
        
    except Exception as e:
        logger.error(f"Error in advanced example: {e}")

if __name__ == "__main__":
    print("\n🤖 Binance Futures Trading Bot - Example Script\n")
    
    # Run basic example
    example_usage()
    
    # Uncomment to run advanced example with actual orders
    # print("\n" + "="*60)
    # advanced_example()
    
    print("\n👋 Example script completed!")
    print("📖 See README.md for full documentation")
    print("🚀 Use interactive_bot.py for an interactive experience\n")
