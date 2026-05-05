"""
Logging Configuration

Centralized logging configuration for the trading bot application.
Provides structured logging with file and console output.
"""

import logging
import os
from datetime import datetime
from typing import Optional


def setup_logging(log_level: str = "INFO", log_file: Optional[str] = None) -> None:
    """
    Setup logging configuration for the application
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Path to log file (optional, defaults to timestamped file)
    """
    # Create logs directory if it doesn't exist
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    
    # Generate log file name if not provided
    if log_file is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        log_file = os.path.join(log_dir, f"trading_bot_{timestamp}.log")
    
    # Configure logging format
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Setup root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, log_level.upper()))
    
    # Clear existing handlers
    root_logger.handlers.clear()
    
    # File handler
    file_handler = logging.FileHandler(log_file, mode='a', encoding='utf-8')
    file_handler.setFormatter(formatter)
    root_logger.addHandler(file_handler)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)
    
    print(f"Logging initialized. Log file: {log_file}")
    print(f"Log level: {log_level}")


def get_logger(name: str) -> logging.Logger:
    """
    Get a logger instance for a specific module
    
    Args:
        name: Module name (usually __name__)
        
    Returns:
        Logger instance
    """
    return logging.getLogger(name)


def log_api_request(logger: logging.Logger, method: str, endpoint: str, 
                   params: dict, response: dict) -> None:
    """
    Log API request and response details
    
    Args:
        logger: Logger instance
        method: HTTP method
        endpoint: API endpoint
        params: Request parameters
        response: API response
    """
    logger.info(f"API Request: {method} {endpoint}")
    logger.debug(f"Request Parameters: {params}")
    logger.info(f"API Response Status: Success")
    logger.debug(f"Response Data: {response}")


def log_order_details(logger: logging.Logger, order_type: str, symbol: str, 
                     side: str, quantity: float, price: Optional[float] = None) -> None:
    """
    Log order details before placement
    
    Args:
        logger: Logger instance
        order_type: Order type (MARKET/LIMIT)
        symbol: Trading symbol
        side: Order side (BUY/SELL)
        quantity: Order quantity
        price: Order price (for LIMIT orders)
    """
    logger.info("=== ORDER DETAILS ===")
    logger.info(f"Symbol: {symbol}")
    logger.info(f"Side: {side}")
    logger.info(f"Type: {order_type}")
    logger.info(f"Quantity: {quantity}")
    if price is not None:
        logger.info(f"Price: {price}")
    logger.info("====================")


def log_order_response(logger: logging.Logger, response: dict) -> None:
    """
    Log order response details
    
    Args:
        logger: Logger instance
        response: Order response from API
    """
    logger.info("=== ORDER RESPONSE ===")
    logger.info(f"Order ID: {response.get('orderId', 'N/A')}")
    logger.info(f"Status: {response.get('status', 'N/A')}")
    logger.info(f"Symbol: {response.get('symbol', 'N/A')}")
    logger.info(f"Side: {response.get('side', 'N/A')}")
    logger.info(f"Type: {response.get('type', 'N/A')}")
    logger.info(f"Quantity: {response.get('origQty', 'N/A')}")
    logger.info(f"Executed Quantity: {response.get('executedQty', 'N/A')}")
    logger.info(f"Average Price: {response.get('avgPrice', 'N/A')}")
    logger.info("======================")
