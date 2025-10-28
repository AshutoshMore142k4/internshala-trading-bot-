import logging
import sys
from datetime import datetime
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from binance.enums import *
import argparse
import time

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('trading_bot.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        try:
            self.client = Client(api_key, api_secret, testnet=testnet)
            
            if testnet:
                self.client.API_URL = 'https://testnet.binancefuture.com'
                logger.info("Bot initialized in TESTNET mode")
            else:
                logger.warning("Bot initialized in LIVE mode - USE WITH CAUTION")
                
            self.client.ping()
            logger.info("Successfully connected to Binance API")
            
            account = self.client.futures_account()
            balance = float(account['totalWalletBalance'])
            logger.info(f"Account balance: {balance} USDT")
            
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e}")
            raise
        except Exception as e:
            logger.error(f"Initialization error: {e}")
            raise
    
    def validate_symbol(self, symbol):
        try:
            exchange_info = self.client.futures_exchange_info()
            symbols = [s['symbol'] for s in exchange_info['symbols']]
            
            if symbol not in symbols:
                logger.error(f"Invalid symbol: {symbol}")
                return False
            return True
        except Exception as e:
            logger.error(f"Symbol validation error: {e}")
            return False
    
    def get_quantity_precision(self, symbol):
        try:
            exchange_info = self.client.futures_exchange_info()
            for s in exchange_info['symbols']:
                if s['symbol'] == symbol:
                    return int(s['quantityPrecision'])
            return 3
        except Exception as e:
            logger.error(f"Error getting precision: {e}")
            return 3
    
    def place_market_order(self, symbol, side, quantity):
        try:
            logger.info(f"Placing MARKET {side} order: {symbol} - Qty: {quantity}")
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_MARKET,
                quantity=quantity
            )
            
            logger.info(f"✓ Market order placed successfully")
            logger.info(f"Order ID: {order['orderId']}")
            logger.info(f"Status: {order['status']}")
            logger.info(f"Executed Qty: {order.get('executedQty', 'N/A')}")
            
            return order
            
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return None
        except BinanceOrderException as e:
            logger.error(f"Order Error: {e.status_code} - {e.message}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return None
    
    def place_limit_order(self, symbol, side, quantity, price):
        try:
            logger.info(f"Placing LIMIT {side} order: {symbol} - Qty: {quantity} @ Price: {price}")
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_LIMIT,
                timeInForce=TIME_IN_FORCE_GTC,
                quantity=quantity,
                price=price
            )
            
            logger.info(f"✓ Limit order placed successfully")
            logger.info(f"Order ID: {order['orderId']}")
            logger.info(f"Status: {order['status']}")
            logger.info(f"Price: {order['price']}")
            
            return order
            
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return None
        except BinanceOrderException as e:
            logger.error(f"Order Error: {e.status_code} - {e.message}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return None
    
    def place_stop_limit_order(self, symbol, side, quantity, stop_price, limit_price):
        try:
            logger.info(f"Placing STOP-LIMIT {side} order: {symbol}")
            logger.info(f"Qty: {quantity}, Stop: {stop_price}, Limit: {limit_price}")
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='STOP',
                timeInForce=TIME_IN_FORCE_GTC,
                quantity=quantity,
                price=limit_price,
                stopPrice=stop_price
            )
            
            logger.info(f"✓ Stop-limit order placed successfully")
            logger.info(f"Order ID: {order['orderId']}")
            
            return order
            
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return None
    
    def get_current_price(self, symbol):
        try:
            ticker = self.client.futures_symbol_ticker(symbol=symbol)
            return float(ticker['price'])
        except Exception as e:
            logger.error(f"Error fetching price: {e}")
            return None
    
    def get_order_status(self, symbol, order_id):
        try:
            order = self.client.futures_get_order(symbol=symbol, orderId=order_id)
            logger.info(f"Order {order_id} status: {order['status']}")
            return order
        except Exception as e:
            logger.error(f"Error fetching order status: {e}")
            return None
    
    def cancel_order(self, symbol, order_id):
        try:
            result = self.client.futures_cancel_order(symbol=symbol, orderId=order_id)
            logger.info(f"Order {order_id} cancelled successfully")
            return result
        except Exception as e:
            logger.error(f"Error cancelling order: {e}")
            return None
    
    def get_account_balance(self):
        try:
            account = self.client.futures_account()
            balance = float(account['totalWalletBalance'])
            logger.info(f"Total Wallet Balance: {balance} USDT")
            return balance
        except Exception as e:
            logger.error(f"Error fetching balance: {e}")
            return None

def main():
    parser = argparse.ArgumentParser(description='Binance Futures Trading Bot')
    parser.add_argument('--api-key', required=True, help='Binance API Key')
    parser.add_argument('--api-secret', required=True, help='Binance API Secret')
    parser.add_argument('--symbol', required=True, help='Trading pair (e.g., BTCUSDT)')
    parser.add_argument('--order-type', required=True, choices=['market', 'limit', 'stop-limit'], 
                        help='Order type')
    parser.add_argument('--side', required=True, choices=['BUY', 'SELL'], 
                        help='Order side')
    parser.add_argument('--quantity', required=True, type=float, help='Order quantity')
    parser.add_argument('--price', type=float, help='Limit price (required for limit orders)')
    parser.add_argument('--stop-price', type=float, help='Stop price (for stop-limit orders)')
    parser.add_argument('--testnet', action='store_true', default=True, 
                        help='Use testnet (default: True)')
    
    args = parser.parse_args()
    
    if args.order_type == 'limit' and not args.price:
        logger.error("--price is required for limit orders")
        return
    
    if args.order_type == 'stop-limit' and (not args.price or not args.stop_price):
        logger.error("--price and --stop-price are required for stop-limit orders")
        return
    
    try:
        bot = BasicBot(args.api_key, args.api_secret, testnet=args.testnet)
        
        if not bot.validate_symbol(args.symbol):
            logger.error(f"Invalid symbol: {args.symbol}")
            return
        
        current_price = bot.get_current_price(args.symbol)
        if current_price:
            logger.info(f"Current {args.symbol} price: {current_price}")
        
        order = None
        if args.order_type == 'market':
            order = bot.place_market_order(args.symbol, args.side, args.quantity)
        elif args.order_type == 'limit':
            order = bot.place_limit_order(args.symbol, args.side, args.quantity, args.price)
        elif args.order_type == 'stop-limit':
            order = bot.place_stop_limit_order(args.symbol, args.side, args.quantity, 
                                               args.stop_price, args.price)
        
        if order:
            logger.info("\n" + "="*50)
            logger.info("ORDER EXECUTION SUMMARY")
            logger.info("="*50)
            logger.info(f"Order ID: {order.get('orderId')}")
            logger.info(f"Symbol: {order.get('symbol')}")
            logger.info(f"Side: {order.get('side')}")
            logger.info(f"Type: {order.get('type')}")
            logger.info(f"Status: {order.get('status')}")
            logger.info(f"Quantity: {order.get('origQty')}")
            logger.info(f"Price: {order.get('price', 'Market')}")
            logger.info("="*50 + "\n")
        else:
            logger.error("Order execution failed")
            
    except Exception as e:
        logger.error(f"Bot execution failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
