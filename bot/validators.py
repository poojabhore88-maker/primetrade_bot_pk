"""
Input Validation Module

This module provides validation functions for order parameters,
symbol information, and user inputs. Ensures data integrity
before API calls.
"""

import re
from typing import Dict, Any
from .logging_config import get_logger

logger = get_logger(__name__)


class ValidationError(Exception):
    """Custom exception for validation errors"""
    pass


class OrderValidator:
    """
    Validates order parameters and symbol information
    """
    
    def __init__(self):
        """Initialize the validator"""
        self.valid_sides = ['BUY', 'SELL']
        self.valid_order_types = ['MARKET', 'LIMIT']
        self.symbol_pattern = re.compile(r'^[A-Z0-9]{6,12}$')
        logger.info("OrderValidator initialized")
    
    def validate_symbol(self, symbol: str) -> None:
        """
        Validate trading symbol format
        
        Args:
            symbol: Trading symbol (e.g., BTCUSDT)
            
        Raises:
            ValidationError: If symbol is invalid
        """
        if not symbol:
            raise ValidationError("Symbol cannot be empty")
        
        if not isinstance(symbol, str):
            raise ValidationError("Symbol must be a string")
        
        symbol = symbol.upper().strip()
        
        if not self.symbol_pattern.match(symbol):
            raise ValidationError(
                f"Invalid symbol format: {symbol}. "
                "Symbol should be 6-12 characters, uppercase letters and numbers only."
            )
        
        if not symbol.endswith('USDT'):
            raise ValidationError(
                f"Symbol must end with USDT for USDT-M futures: {symbol}"
            )
        
        logger.debug(f"Symbol validation passed: {symbol}")
    
    def validate_side(self, side: str) -> None:
        """
        Validate order side
        
        Args:
            side: Order side (BUY/SELL)
            
        Raises:
            ValidationError: If side is invalid
        """
        if not side:
            raise ValidationError("Side cannot be empty")
        
        if not isinstance(side, str):
            raise ValidationError("Side must be a string")
        
        side = side.upper().strip()
        
        if side not in self.valid_sides:
            raise ValidationError(
                f"Invalid side: {side}. Valid sides are: {', '.join(self.valid_sides)}"
            )
        
        logger.debug(f"Side validation passed: {side}")
    
    def validate_order_type(self, order_type: str) -> None:
        """
        Validate order type
        
        Args:
            order_type: Order type (MARKET/LIMIT)
            
        Raises:
            ValidationError: If order type is invalid
        """
        if not order_type:
            raise ValidationError("Order type cannot be empty")
        
        if not isinstance(order_type, str):
            raise ValidationError("Order type must be a string")
        
        order_type = order_type.upper().strip()
        
        if order_type not in self.valid_order_types:
            raise ValidationError(
                f"Invalid order type: {order_type}. "
                f"Valid types are: {', '.join(self.valid_order_types)}"
            )
        
        logger.debug(f"Order type validation passed: {order_type}")
    
    def validate_quantity(self, quantity: float) -> None:
        """
        Validate order quantity
        
        Args:
            quantity: Order quantity
            
        Raises:
            ValidationError: If quantity is invalid
        """
        if quantity is None:
            raise ValidationError("Quantity cannot be None")
        
        try:
            quantity = float(quantity)
        except (ValueError, TypeError):
            raise ValidationError("Quantity must be a valid number")
        
        if quantity <= 0:
            raise ValidationError("Quantity must be greater than 0")
        
        if quantity > 1000000:  # Reasonable upper limit
            raise ValidationError("Quantity too large (max: 1,000,000)")
        
        logger.debug(f"Quantity validation passed: {quantity}")
    
    def validate_price(self, price: float) -> None:
        """
        Validate order price
        
        Args:
            price: Order price
            
        Raises:
            ValidationError: If price is invalid
        """
        if price is None:
            raise ValidationError("Price cannot be None")
        
        try:
            price = float(price)
        except (ValueError, TypeError):
            raise ValidationError("Price must be a valid number")
        
        if price <= 0:
            raise ValidationError("Price must be greater than 0")
        
        if price > 1000000:  # Reasonable upper limit
            raise ValidationError("Price too large (max: 1,000,000)")
        
        logger.debug(f"Price validation passed: {price}")
    
    def validate_order(self, symbol: str, side: str, order_type: str, 
                      quantity: float, price: float = None) -> None:
        """
        Validate complete order parameters
        
        Args:
            symbol: Trading symbol
            side: Order side
            order_type: Order type
            quantity: Order quantity
            price: Order price (required for LIMIT orders)
            
        Raises:
            ValidationError: If any parameter is invalid
        """
        logger.info("Validating order parameters")
        
        # Validate individual components
        self.validate_symbol(symbol)
        self.validate_side(side)
        self.validate_order_type(order_type)
        self.validate_quantity(quantity)
        
        # Price is required for LIMIT orders
        if order_type.upper() == 'LIMIT':
            if price is None:
                raise ValidationError("Price is required for LIMIT orders")
            self.validate_price(price)
        elif order_type.upper() == 'MARKET' and price is not None:
            logger.warning("Price provided for MARKET order will be ignored")
        
        logger.info("Order validation completed successfully")
    
    def validate_quantity_precision(self, quantity: float, symbol_info: Dict[str, Any]) -> None:
        """
        Validate quantity precision against symbol requirements
        
        Args:
            quantity: Order quantity
            symbol_info: Symbol information from exchange
            
        Raises:
            ValidationError: If quantity precision is invalid
        """
        lot_size_filter = None
        for filter_info in symbol_info.get('filters', []):
            if filter_info['filterType'] == 'LOT_SIZE':
                lot_size_filter = filter_info
                break
        
        if not lot_size_filter:
            logger.warning("LOT_SIZE filter not found in symbol info")
            return
        
        min_qty = float(lot_size_filter['minQty'])
        max_qty = float(lot_size_filter['maxQty'])
        step_size = float(lot_size_filter['stepSize'])
        
        if quantity < min_qty:
            raise ValidationError(
                f"Quantity {quantity} is below minimum {min_qty}"
            )
        
        if quantity > max_qty:
            raise ValidationError(
                f"Quantity {quantity} is above maximum {max_qty}"
            )
        
        # Check step size precision
        precision = len(str(step_size).split('.')[-1].rstrip('0'))
        rounded_qty = round(quantity, precision)
        
        if abs(quantity - rounded_qty) > 1e-10:
            raise ValidationError(
                f"Quantity {quantity} has invalid precision. "
                f"Step size: {step_size}, Expected precision: {precision} decimal places"
            )
        
        logger.debug(f"Quantity precision validation passed: {quantity}")
    
    def validate_price_precision(self, price: float, symbol_info: Dict[str, Any]) -> None:
        """
        Validate price precision against symbol requirements
        
        Args:
            price: Order price
            symbol_info: Symbol information from exchange
            
        Raises:
            ValidationError: If price precision is invalid
        """
        price_filter = None
        for filter_info in symbol_info.get('filters', []):
            if filter_info['filterType'] == 'PRICE_FILTER':
                price_filter = filter_info
                break
        
        if not price_filter:
            logger.warning("PRICE_FILTER not found in symbol info")
            return
        
        min_price = float(price_filter['minPrice'])
        max_price = float(price_filter['maxPrice'])
        tick_size = float(price_filter['tickSize'])
        
        if price < min_price:
            raise ValidationError(
                f"Price {price} is below minimum {min_price}"
            )
        
        if price > max_price:
            raise ValidationError(
                f"Price {price} is above maximum {max_price}"
            )
        
        # Check tick size precision
        precision = len(str(tick_size).split('.')[-1].rstrip('0'))
        rounded_price = round(price, precision)
        
        if abs(price - rounded_price) > 1e-10:
            raise ValidationError(
                f"Price {price} has invalid precision. "
                f"Tick size: {tick_size}, Expected precision: {precision} decimal places"
            )
        
        logger.debug(f"Price precision validation passed: {price}")
    
    def validate_api_credentials(self, api_key: str, api_secret: str) -> None:
        """
        Validate API credentials format
        
        Args:
            api_key: Binance API key
            api_secret: Binance API secret
            
        Raises:
            ValidationError: If credentials are invalid
        """
        if not api_key or not isinstance(api_key, str):
            raise ValidationError("API key must be a non-empty string")
        
        if not api_secret or not isinstance(api_secret, str):
            raise ValidationError("API secret must be a non-empty string")
        
        if len(api_key) < 10:
            raise ValidationError("API key appears to be too short")
        
        if len(api_secret) < 10:
            raise ValidationError("API secret appears to be too short")
        
        logger.debug("API credentials format validation passed")
