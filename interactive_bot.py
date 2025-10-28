import sys
from trading_bot import BasicBot, logger
from binance.exceptions import BinanceAPIException

class InteractiveBot:
    def __init__(self):
        self.bot = None
        self.api_key = None
        self.api_secret = None
        
    def clear_screen(self):
        import os
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        print("\n" + "="*60)
        print("       BINANCE FUTURES TRADING BOT - TESTNET")
        print("="*60)
        print()
    
    def setup_credentials(self):
        self.print_header()
        print("Step 1: Enter your Binance Testnet API credentials")
        print("Get them from: https://testnet.binancefuture.com\n")
        
        self.api_key = input("Enter API Key: ").strip()
        self.api_secret = input("Enter API Secret: ").strip()
        
        if not self.api_key or not self.api_secret:
            print("Error: API credentials cannot be empty!")
            return False
        
        try:
            print("\nConnecting to Binance Testnet...")
            self.bot = BasicBot(self.api_key, self.api_secret, testnet=True)
            print("Successfully connected!\n")
            return True
        except Exception as e:
            print(f"Connection failed: {e}")
            return False
    
    def show_main_menu(self):
        print("\n" + "-"*60)
        print("MAIN MENU")
        print("-"*60)
        print("1. Place Market Order")
        print("2. Place Limit Order")
        print("3. Place Stop-Limit Order (Advanced)")
        print("4. Check Account Balance")
        print("5. Get Current Price")
        print("6. View Order Status")
        print("7. Cancel Order")
        print("8. Help & Documentation")
        print("9. Exit")
        print("-"*60)
        
        choice = input("\nSelect an option (1-9): ").strip()
        return choice
    
    def get_symbol(self):
        print("\nCommon Trading Pairs:")
        print("   BTCUSDT  - Bitcoin")
        print("   ETHUSDT  - Ethereum")
        print("   BNBUSDT  - Binance Coin")
        print("   SOLUSDT  - Solana")
        symbol = input("\nEnter trading symbol (e.g., BTCUSDT): ").strip().upper()
        
        if not self.bot.validate_symbol(symbol):
            print(f"Invalid symbol: {symbol}")
            return None
        return symbol
    
    def get_side(self):
        print("\nOrder Side:")
        print("   1. BUY")
        print("   2. SELL")
        choice = input("Select (1-2): ").strip()
        
        if choice == "1":
            return "BUY"
        elif choice == "2":
            return "SELL"
        else:
            print("Invalid choice")
            return None
    
    def get_quantity(self):
        try:
            quantity = float(input("\nEnter quantity: ").strip())
            if quantity <= 0:
                print("Quantity must be positive")
                return None
            return quantity
        except ValueError:
            print("Invalid quantity")
            return None
    
    def get_price(self, order_type="limit"):
        try:
            price = float(input(f"\nEnter {order_type} price: ").strip())
            if price <= 0:
                print("Price must be positive")
                return None
            return price
        except ValueError:
            print("Invalid price")
            return None
    
    def place_market_order_interactive(self):
        self.print_header()
        print("PLACE MARKET ORDER")
        
        symbol = self.get_symbol()
        if not symbol:
            return
        
        current_price = self.bot.get_current_price(symbol)
        if current_price:
            print(f"\n💰 Current {symbol} price: ${current_price:,.2f}")
        
        side = self.get_side()
        if not side:
            return
        
        quantity = self.get_quantity()
        if not quantity:
            return
        
        print("\n" + "="*60)
        print("ORDER SUMMARY")
        print("="*60)
        print(f"Type:     MARKET")
        print(f"Symbol:   {symbol}")
        print(f"Side:     {side}")
        print(f"Quantity: {quantity}")
        if current_price:
            estimated_cost = quantity * current_price
            print(f"Est. Cost: ${estimated_cost:,.2f} USDT")
        print("="*60)
        
        confirm = input("\nConfirm order? (yes/no): ").strip().lower()
        if confirm != "yes":
            print("Order cancelled")
            return
        
        print("\nPlacing order...")
        order = self.bot.place_market_order(symbol, side, quantity)
        
        if order:
            print("\nORDER PLACED SUCCESSFULLY!")
            self.display_order_info(order)
        else:
            print("\nOrder failed. Check logs for details.")
    
    def place_limit_order_interactive(self):
        self.print_header()
        print("PLACE LIMIT ORDER")
        
        symbol = self.get_symbol()
        if not symbol:
            return
        
        current_price = self.bot.get_current_price(symbol)
        if current_price:
            print(f"\n💰 Current {symbol} price: ${current_price:,.2f}")
        
        side = self.get_side()
        if not side:
            return
        
        quantity = self.get_quantity()
        if not quantity:
            return
        
        price = self.get_price("limit")
        if not price:
            return
        
        # Confirm order
        print("\n" + "="*60)
        print("ORDER SUMMARY")
        print("="*60)
        print(f"Type:     LIMIT")
        print(f"Symbol:   {symbol}")
        print(f"Side:     {side}")
        print(f"Quantity: {quantity}")
        print(f"Price:    ${price:,.2f}")
        estimated_cost = quantity * price
        print(f"Total:    ${estimated_cost:,.2f} USDT")
        print("="*60)
        
        confirm = input("\nConfirm order? (yes/no): ").strip().lower()
        if confirm != "yes":
            print("Order cancelled")
            return
        
        print("\nPlacing order...")
        order = self.bot.place_limit_order(symbol, side, quantity, price)
        
        if order:
            print("\nORDER PLACED SUCCESSFULLY!")
            self.display_order_info(order)
        else:
            print("\nOrder failed. Check logs for details.")
    
    def place_stop_limit_order_interactive(self):
        self.print_header()
        print("PLACE STOP-LIMIT ORDER (Advanced)")
        
        symbol = self.get_symbol()
        if not symbol:
            return
        
        current_price = self.bot.get_current_price(symbol)
        if current_price:
            print(f"\n💰 Current {symbol} price: ${current_price:,.2f}")
        
        side = self.get_side()
        if not side:
            return
        
        quantity = self.get_quantity()
        if not quantity:
            return
        
        stop_price = self.get_price("stop")
        if not stop_price:
            return
        
        limit_price = self.get_price("limit")
        if not limit_price:
            return
        
        # Confirm order
        print("\n" + "="*60)
        print("ORDER SUMMARY")
        print("="*60)
        print(f"Type:       STOP-LIMIT")
        print(f"Symbol:     {symbol}")
        print(f"Side:       {side}")
        print(f"Quantity:   {quantity}")
        print(f"Stop Price: ${stop_price:,.2f}")
        print(f"Limit Price: ${limit_price:,.2f}")
        print("="*60)
        print("\nNote: Order will trigger when price reaches stop price")
        
        confirm = input("\nConfirm order? (yes/no): ").strip().lower()
        if confirm != "yes":
            print("Order cancelled")
            return
        
        print("\nPlacing order...")
        order = self.bot.place_stop_limit_order(symbol, side, quantity, stop_price, limit_price)
        
        if order:
            print("\nORDER PLACED SUCCESSFULLY!")
            self.display_order_info(order)
        else:
            print("\nOrder failed. Check logs for details.")
    
    def display_order_info(self, order):
        print("\n" + "="*60)
        print("ORDER DETAILS")
        print("="*60)
        print(f"Order ID:     {order.get('orderId')}")
        print(f"Symbol:       {order.get('symbol')}")
        print(f"Side:         {order.get('side')}")
        print(f"Type:         {order.get('type')}")
        print(f"Status:       {order.get('status')}")
        print(f"Quantity:     {order.get('origQty')}")
        print(f"Price:        {order.get('price', 'Market')}")
        if order.get('executedQty'):
            print(f"Executed Qty: {order.get('executedQty')}")
        print("="*60)
    
    def check_balance(self):
        self.print_header()
        print("ACCOUNT BALANCE")
        balance = self.bot.get_account_balance()
        if balance:
            print(f"\nTotal Wallet Balance: ${balance:,.2f} USDT")
    
    def check_price(self):
        self.print_header()
        print("CHECK CURRENT PRICE")
        
        symbol = self.get_symbol()
        if not symbol:
            return
        
        price = self.bot.get_current_price(symbol)
        if price:
            print(f"\nCurrent {symbol} price: ${price:,.2f}")
    
    def show_help(self):
        self.print_header()
        print("HELP & DOCUMENTATION")
        print("\nOrder Types:")
        print("   - Market Order: Executes immediately at current price")
        print("   - Limit Order: Executes only at your specified price")
        print("   - Stop-Limit: Triggers limit order when stop price is reached")
        print("\nTrading Pairs:")
        print("   - Always use USDT pairs (e.g., BTCUSDT, ETHUSDT)")
        print("   - Case-insensitive input accepted")
        print("\nSafety:")
        print("   - This is a TESTNET bot - no real money at risk")
        print("   - All orders are logged to trading_bot.log")
        print("   - Always confirm orders before execution")
        print("\nResources:")
        print("   - Testnet: https://testnet.binancefuture.com")
        print("   - Docs: https://developers.binance.com")
        
        input("\nPress Enter to continue...")
    
    def run(self):
        self.clear_screen()
        
        if not self.setup_credentials():
            print("\nFailed to initialize bot. Exiting...")
            return
        
        while True:
            try:
                choice = self.show_main_menu()
                
                if choice == "1":
                    self.place_market_order_interactive()
                elif choice == "2":
                    self.place_limit_order_interactive()
                elif choice == "3":
                    self.place_stop_limit_order_interactive()
                elif choice == "4":
                    self.check_balance()
                elif choice == "5":
                    self.check_price()
                elif choice == "6":
                    symbol = self.get_symbol()
                    if symbol:
                        order_id = input("Enter Order ID: ").strip()
                        self.bot.get_order_status(symbol, order_id)
                elif choice == "7":
                    symbol = self.get_symbol()
                    if symbol:
                        order_id = input("Enter Order ID: ").strip()
                        self.bot.cancel_order(symbol, order_id)
                elif choice == "8":
                    self.show_help()
                elif choice == "9":
                    print("\nThank you for using Binance Trading Bot!")
                    print("Remember: Always test strategies on testnet first!\n")
                    break
                else:
                    print("\nInvalid choice. Please select 1-9.")
                
                if choice != "9":
                    input("\nPress Enter to continue...")
                    
            except KeyboardInterrupt:
                print("\n\nExiting... Goodbye!")
                break
            except Exception as e:
                logger.error(f"Unexpected error: {e}")
                print(f"\nError: {e}")
                input("\nPress Enter to continue...")

if __name__ == "__main__":
    app = InteractiveBot()
    app.run()
