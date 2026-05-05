"""
Order Placement Logic

This module contains the core logic for placing and managing orders
on Binance Futures Testnet. Provides high-level order operations.
"""

from typing import Dict, Any, Optional
from .client import BinanceFuturesClient
from .validators import OrderValidator
from .logging_config import get_logger, log_order_details, log_order_response

logger = get_logger(__name__)


class OrderManager:
    """
    High-level order management interface
    
    Handles order placement, validation, and response processing
    with proper error handling and logging.
    """
    
    def __init__(self, client: BinanceFuturesClient):
        """
        Initialize OrderManager
        
        Args:
            client: BinanceFuturesClient instance
        """
        self.client = client
        self.validator = OrderValidator()
        logger.info("OrderManager initialized")
    
    def place_market_order(self, symbol: str, side: str, quantity: float) -> Dict[str, Any]:
        """
        Place a market order
        
        Args:
            symbol: Trading symbol (e.g., BTCUSDT)
            side: Order side (BUY/SELL)
            quantity: Order quantity
            
        Returns:
            Order response from Binance
        """
        logger.info(f"Placing MARKET order: {side} {quantity} {symbol}")
        
        # Validate order parameters
        self.validator.validate_order(symbol, side, "MARKET", quantity)
        
        # Log order details
        log_order_details(logger, "MARKET", symbol, side, quantity)
        
        try:
            # Get symbol info for precision validation
            symbol_info = self.client.get_symbol_info(symbol)
            self.validator.validate_quantity_precision(quantity, symbol_info)
            
            # Place the order
            response = self.client.place_order(symbol, side, "MARKET", quantity)
            
            # Log response
            log_order_response(logger, response)
            
            logger.info(f"MARKET order placed successfully. Order ID: {response.get('orderId')}")
            return response
            
        except Exception as e:
            logger.error(f"Failed to place MARKET order: {e}")
            raise
    
    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float) -> Dict[str, Any]:
        """
        Place a limit order
        
        Args:
            symbol: Trading symbol (e.g., BTCUSDT)
            side: Order side (BUY/SELL)
            quantity: Order quantity
            price: Order price
            
        Returns:
            Order response from Binance
        """
        logger.info(f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}")
        
        # Validate order parameters
        self.validator.validate_order(symbol, side, "LIMIT", quantity, price)
        
        # Log order details
        log_order_details(logger, "LIMIT", symbol, side, quantity, price)
        
        try:
            # Get symbol info for precision validation
            symbol_info = self.client.get_symbol_info(symbol)
            self.validator.validate_quantity_precision(quantity, symbol_info)
            self.validator.validate_price_precision(price, symbol_info)
            
            # Place the order
            response = self.client.place_order(symbol, side, "LIMIT", quantity, price)
            
            # Log response
            log_order_response(logger, response)
            
            logger.info(f"LIMIT order placed successfully. Order ID: {response.get('orderId')}")
            return response
            
        except Exception as e:
            logger.error(f"Failed to place LIMIT order: {e}")
            raise
    
    def get_order_status(self, symbol: str, order_id: int) -> Dict[str, Any]:
        """
        Get order status
        
        Args:
            symbol: Trading symbol
            order_id: Order ID
            
        Returns:
            Order information
        """
        logger.info(f"Checking status for order {order_id}")
        
        try:
            response = self.client.get_order_status(symbol, order_id)
            logger.info(f"Order {order_id} status: {response.get('status')}")
            return response
            
        except Exception as e:
            logger.error(f"Failed to get order status: {e}")
            raise
    
    def cancel_order(self, symbol: str, order_id: int) -> Dict[str, Any]:
        """
        Cancel an order
        
        Args:
            symbol: Trading symbol
            order_id: Order ID
            
        Returns:
            Cancellation response
        """
        logger.info(f"Cancelling order {order_id}")
        
        try:
            response = self.client.cancel_order(symbol, order_id)
            logger.info(f"Order {order_id} cancelled successfully")
            return response
            
        except Exception as e:
            logger.error(f"Failed to cancel order: {e}")
            raise
    
    def get_account_balance(self) -> Dict[str, Any]:
        """
        Get account balance information
        
        Returns:
            Account balance details
        """
        logger.info("Fetching account balance")
        
        try:
            response = self.client.get_account_info()
            
            # Extract USDT balance for logging
            for asset in response.get('assets', []):
                if asset['asset'] == 'USDT':
                    logger.info(f"USDT Balance: {asset['walletBalance']} (Available: {asset['availableBalance']})")
                    break
            
            return response
            
        except Exception as e:
            logger.error(f"Failed to get account balance: {e}")
            raise
    
    def print_order_summary(self, order_response: Dict[str, Any]) -> None:
        """
        Print a formatted summary of the order response
        
        Args:
            order_response: Order response from Binance API
        """
        print("\n" + "="*50)
        print("ORDER PLACEMENT SUMMARY")
        print("="*50)
        print(f"Symbol:           {order_response.get('symbol', 'N/A')}")
        print(f"Order ID:         {order_response.get('orderId', 'N/A')}")
        print(f"Status:           {order_response.get('status', 'N/A')}")
        print(f"Side:             {order_response.get('side', 'N/A')}")
        print(f"Type:             {order_response.get('type', 'N/A')}")
        print(f"Quantity:         {order_response.get('origQty', 'N/A')}")
        print(f"Executed Qty:     {order_response.get('executedQty', 'N/A')}")
        print(f"Average Price:    {order_response.get('avgPrice', 'N/A')}")
        print(f"Price:            {order_response.get('price', 'N/A')}")
        print(f"Time in Force:    {order_response.get('timeInForce', 'N/A')}")
        print(f"Update Time:      {order_response.get('updateTime', 'N/A')}")
        print("="*50)
        
        if order_response.get('status') == 'FILLED':
            print("✅ ORDER EXECUTED SUCCESSFULLY")
        elif order_response.get('status') == 'PARTIALLY_FILLED':
            print("⚠️  ORDER PARTIALLY FILLED")
        elif order_response.get('status') == 'NEW':
            print("📝 ORDER PLACED (PENDING EXECUTION)")
        else:
            print(f"📊 ORDER STATUS: {order_response.get('status')}")
        
        print("="*50 + "\n")
