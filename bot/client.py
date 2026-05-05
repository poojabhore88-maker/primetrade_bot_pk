"""
Binance Futures Testnet Client Wrapper

This module provides a clean interface for interacting with Binance Futures Testnet API.
Handles authentication, requests, and basic error handling.
"""

import os
import requests
import json
import time
import hashlib
import hmac
from typing import Dict, Any, Optional
from .logging_config import get_logger

logger = get_logger(__name__)


class BinanceFuturesClient:
    """
    Client for Binance Futures Testnet API (USDT-M)
    
    Provides methods for placing orders and account information.
    Uses testnet URL: https://testnet.binancefuture.com
    """
    
    def __init__(self, api_key: Optional[str] = None, api_secret: Optional[str] = None):
        """
        Initialize the Binance Futures client
        
        Args:
            api_key: Binance API key (optional, can be set via env var)
            api_secret: Binance API secret (optional, can be set via env var)
        """
        self.base_url = "https://testnet.binancefuture.com"
        self.api_key = api_key or os.getenv('BINANCE_TESTNET_API_KEY')
        self.api_secret = api_secret or os.getenv('BINANCE_TESTNET_API_SECRET')
        
        if not self.api_key or not self.api_secret:
            raise ValueError(
                "API credentials not provided. Set BINANCE_TESTNET_API_KEY and "
                "BINANCE_TESTNET_API_SECRET environment variables or pass them directly."
            )
        
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'X-MBX-APIKEY': self.api_key
        })
        
        logger.info("Binance Futures Testnet client initialized")
    
    def _generate_signature(self, params: str) -> str:
        """Generate HMAC SHA256 signature for API requests"""
        return hmac.new(
            self.api_secret.encode('utf-8'),
            params.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
    
    def _make_request(self, method: str, endpoint: str, params: Optional[Dict] = None, 
                     signed: bool = False) -> Dict[str, Any]:
        """
        Make HTTP request to Binance API
        
        Args:
            method: HTTP method (GET, POST, DELETE)
            endpoint: API endpoint
            params: Request parameters
            signed: Whether request needs signature
            
        Returns:
            API response as dictionary
            
        Raises:
            Exception: If API request fails
        """
        url = f"{self.base_url}{endpoint}"
        
        if params is None:
            params = {}
        
        # Add timestamp for signed requests
        if signed:
            params['timestamp'] = int(time.time() * 1000)
            
            # Create query string for signature
            query_string = '&'.join([f"{k}={v}" for k, v in sorted(params.items())])
            params['signature'] = self._generate_signature(query_string)
        
        logger.debug(f"Making {method} request to {url}")
        logger.debug(f"Parameters: {params}")
        
        try:
            if method == 'GET':
                response = self.session.get(url, params=params)
            elif method == 'POST':
                response = self.session.post(url, params=params)
            elif method == 'DELETE':
                response = self.session.delete(url, params=params)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
            
            response.raise_for_status()
            
            data = response.json()
            logger.debug(f"API Response: {data}")
            
            return data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"API request failed: {e}")
            if hasattr(e, 'response') and e.response is not None:
                try:
                    error_data = e.response.json()
                    logger.error(f"API Error Response: {error_data}")
                    raise Exception(f"Binance API Error: {error_data.get('msg', 'Unknown error')}")
                except:
                    raise Exception(f"HTTP Error: {e}")
            raise Exception(f"Request failed: {e}")
    
    def get_account_info(self) -> Dict[str, Any]:
        """
        Get futures account information
        
        Returns:
            Account information including balances
        """
        logger.info("Fetching account information")
        return self._make_request('GET', '/fapi/v2/account', signed=True)
    
    def get_symbol_info(self, symbol: str) -> Dict[str, Any]:
        """
        Get exchange information for a specific symbol
        
        Args:
            symbol: Trading symbol (e.g., BTCUSDT)
            
        Returns:
            Symbol information including filters and precision
        """
        logger.info(f"Fetching symbol information for {symbol}")
        exchange_info = self._make_request('GET', '/fapi/v1/exchangeInfo')
        
        for symbol_info in exchange_info['symbols']:
            if symbol_info['symbol'] == symbol:
                return symbol_info
        
        raise ValueError(f"Symbol {symbol} not found")
    
    def place_order(self, symbol: str, side: str, order_type: str, 
                   quantity: float, price: Optional[float] = None) -> Dict[str, Any]:
        """
        Place a futures order
        
        Args:
            symbol: Trading symbol (e.g., BTCUSDT)
            side: Order side (BUY/SELL)
            order_type: Order type (MARKET/LIMIT)
            quantity: Order quantity
            price: Order price (required for LIMIT orders)
            
        Returns:
            Order response from Binance
        """
        logger.info(f"Placing {order_type} order: {side} {quantity} {symbol}")
        
        params = {
            'symbol': symbol,
            'side': side.upper(),
            'type': order_type.upper(),
            'quantity': str(quantity)
        }
        
        if order_type.upper() == 'LIMIT':
            if price is None:
                raise ValueError("Price is required for LIMIT orders")
            params['price'] = str(price)
            params['timeInForce'] = 'GTC'  # Good Till Cancelled
        
        return self._make_request('POST', '/fapi/v1/order', params=params, signed=True)
    
    def get_order_status(self, symbol: str, order_id: int) -> Dict[str, Any]:
        """
        Get order status
        
        Args:
            symbol: Trading symbol
            order_id: Order ID
            
        Returns:
            Order information
        """
        logger.info(f"Fetching order status for order {order_id}")
        params = {
            'symbol': symbol,
            'orderId': order_id
        }
        return self._make_request('GET', '/fapi/v1/order', params=params, signed=True)
    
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
        params = {
            'symbol': symbol,
            'orderId': order_id
        }
        return self._make_request('DELETE', '/fapi/v1/order', params=params, signed=True)
