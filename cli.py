#!/usr/bin/env python3
"""
Trading Bot CLI Interface

Command-line interface for the Binance Futures Testnet trading bot.
Provides a clean, user-friendly interface for placing orders and managing account.
"""

import argparse
import sys
import os
from typing import Optional

# Add the bot module to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from bot.client import BinanceFuturesClient
from bot.orders import OrderManager
from bot.logging_config import setup_logging, get_logger
from bot.validators import ValidationError

logger = get_logger(__name__)


def create_parser() -> argparse.ArgumentParser:
    """
    Create and configure the argument parser
    
    Returns:
        Configured ArgumentParser instance
    """
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Place a market buy order
  python cli.py market BTCUSDT BUY 0.001

  # Place a limit sell order
  python cli.py limit BTCUSDT SELL 0.001 65000

  # Check account balance
  python cli.py balance

  # Check order status
  python cli.py status BTCUSDT 12345678

  # Cancel an order
  python cli.py cancel BTCUSDT 12345678
        """
    )
    
    # Global arguments
    parser.add_argument(
        '--api-key',
        type=str,
        help='Binance Testnet API key (or set BINANCE_TESTNET_API_KEY env var)'
    )
    parser.add_argument(
        '--api-secret',
        type=str,
        help='Binance Testnet API secret (or set BINANCE_TESTNET_API_SECRET env var)'
    )
    parser.add_argument(
        '--log-level',
        choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
        default='INFO',
        help='Logging level (default: INFO)'
    )
    parser.add_argument(
        '--log-file',
        type=str,
        help='Log file path (default: auto-generated with timestamp)'
    )
    
    # Subcommands
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Market order command
    market_parser = subparsers.add_parser('market', help='Place a market order')
    market_parser.add_argument('symbol', help='Trading symbol (e.g., BTCUSDT)')
    market_parser.add_argument('side', choices=['BUY', 'SELL'], help='Order side')
    market_parser.add_argument('quantity', type=float, help='Order quantity')
    
    # Limit order command
    limit_parser = subparsers.add_parser('limit', help='Place a limit order')
    limit_parser.add_argument('symbol', help='Trading symbol (e.g., BTCUSDT)')
    limit_parser.add_argument('side', choices=['BUY', 'SELL'], help='Order side')
    limit_parser.add_argument('quantity', type=float, help='Order quantity')
    limit_parser.add_argument('price', type=float, help='Order price')
    
    # Balance command
    balance_parser = subparsers.add_parser('balance', help='Check account balance')
    
    # Order status command
    status_parser = subparsers.add_parser('status', help='Check order status')
    status_parser.add_argument('symbol', help='Trading symbol')
    status_parser.add_argument('order_id', type=int, help='Order ID')
    
    # Cancel order command
    cancel_parser = subparsers.add_parser('cancel', help='Cancel an order')
    cancel_parser.add_argument('symbol', help='Trading symbol')
    cancel_parser.add_argument('order_id', type=int, help='Order ID')
    
    return parser


def initialize_client(args) -> tuple[BinanceFuturesClient, OrderManager]:
    """
    Initialize Binance client and order manager
    
    Args:
        args: Parsed command line arguments
        
    Returns:
        Tuple of (client, order_manager)
    """
    try:
        client = BinanceFuturesClient(
            api_key=args.api_key,
            api_secret=args.api_secret
        )
        order_manager = OrderManager(client)
        return client, order_manager
    except Exception as e:
        print(f"❌ Failed to initialize client: {e}")
        print("\nPlease ensure:")
        print("1. You have set BINANCE_TESTNET_API_KEY environment variable")
        print("2. You have set BINANCE_TESTNET_API_SECRET environment variable")
        print("3. Or provide --api-key and --api-secret arguments")
        sys.exit(1)


def handle_market_order(order_manager: OrderManager, args) -> None:
    """
    Handle market order command
    
    Args:
        order_manager: OrderManager instance
        args: Parsed command line arguments
    """
    try:
        print(f"\n📝 Placing MARKET order...")
        print(f"   Symbol: {args.symbol}")
        print(f"   Side: {args.side}")
        print(f"   Quantity: {args.quantity}")
        print()
        
        response = order_manager.place_market_order(
            symbol=args.symbol,
            side=args.side,
            quantity=args.quantity
        )
        
        order_manager.print_order_summary(response)
        print("✅ MARKET order placed successfully!")
        
    except ValidationError as e:
        print(f"❌ Validation error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Failed to place market order: {e}")
        sys.exit(1)


def handle_limit_order(order_manager: OrderManager, args) -> None:
    """
    Handle limit order command
    
    Args:
        order_manager: OrderManager instance
        args: Parsed command line arguments
    """
    try:
        print(f"\n📝 Placing LIMIT order...")
        print(f"   Symbol: {args.symbol}")
        print(f"   Side: {args.side}")
        print(f"   Quantity: {args.quantity}")
        print(f"   Price: ${args.price}")
        print()
        
        response = order_manager.place_limit_order(
            symbol=args.symbol,
            side=args.side,
            quantity=args.quantity,
            price=args.price
        )
        
        order_manager.print_order_summary(response)
        print("✅ LIMIT order placed successfully!")
        
    except ValidationError as e:
        print(f"❌ Validation error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Failed to place limit order: {e}")
        sys.exit(1)


def handle_balance(order_manager: OrderManager) -> None:
    """
    Handle balance command
    
    Args:
        order_manager: OrderManager instance
    """
    try:
        print("\n💰 Account Balance:")
        print("=" * 50)
        
        balance_info = order_manager.get_account_balance()
        
        print(f"Total Wallet Balance: {balance_info.get('totalWalletBalance', 'N/A')} USDT")
        print(f"Total Unrealized PNL: {balance_info.get('totalUnrealizedProfit', 'N/A')} USDT")
        print(f"Total Margin Balance: {balance_info.get('totalMarginBalance', 'N/A')} USDT")
        print(f"Total Position Initial Margin: {balance_info.get('totalPositionInitialMargin', 'N/A')} USDT")
        print(f"Total Open Order Initial Margin: {balance_info.get('totalOpenOrderInitialMargin', 'N/A')} USDT")
        print(f"Total Cross Wallet Balance: {balance_info.get('totalCrossWalletBalance', 'N/A')} USDT")
        print(f"Total Cross UnPnl: {balance_info.get('totalCrossUnPnl', 'N/A')} USDT")
        print(f"Available Balance: {balance_info.get('availableBalance', 'N/A')} USDT")
        print(f"Max Withdraw Amount: {balance_info.get('maxWithdrawAmount', 'N/A')} USDT")
        
        print("\n📊 Asset Details:")
        for asset in balance_info.get('assets', []):
            if float(asset['walletBalance']) > 0:
                print(f"  {asset['asset']}:")
                print(f"    Wallet Balance: {asset['walletBalance']}")
                print(f"    Available: {asset['availableBalance']}")
                print(f"    Unrealized PNL: {asset['unrealizedProfit']}")
        
        print("=" * 50)
        print("✅ Balance information retrieved successfully!")
        
    except Exception as e:
        print(f"❌ Failed to get balance: {e}")
        sys.exit(1)


def handle_order_status(order_manager: OrderManager, args) -> None:
    """
    Handle order status command
    
    Args:
        order_manager: OrderManager instance
        args: Parsed command line arguments
    """
    try:
        print(f"\n🔍 Checking order status...")
        print(f"   Symbol: {args.symbol}")
        print(f"   Order ID: {args.order_id}")
        print()
        
        order_info = order_manager.get_order_status(args.symbol, args.order_id)
        
        print("📊 ORDER STATUS:")
        print("=" * 50)
        print(f"Order ID: {order_info.get('orderId')}")
        print(f"Symbol: {order_info.get('symbol')}")
        print(f"Status: {order_info.get('status')}")
        print(f"Side: {order_info.get('side')}")
        print(f"Type: {order_info.get('type')}")
        print(f"Quantity: {order_info.get('origQty')}")
        print(f"Executed Qty: {order_info.get('executedQty')}")
        print(f"Cumulative Qty: {order_info.get('cummulativeQuoteQty')}")
        print(f"Average Price: {order_info.get('avgPrice')}")
        print(f"Price: {order_info.get('price')}")
        print(f"Stop Price: {order_info.get('stopPrice')}")
        print(f"Time in Force: {order_info.get('timeInForce')}")
        print(f"Update Time: {order_info.get('updateTime')}")
        print(f"Works: {order_info.get('works')}")
        print("=" * 50)
        print("✅ Order status retrieved successfully!")
        
    except Exception as e:
        print(f"❌ Failed to get order status: {e}")
        sys.exit(1)


def handle_cancel_order(order_manager: OrderManager, args) -> None:
    """
    Handle cancel order command
    
    Args:
        order_manager: OrderManager instance
        args: Parsed command line arguments
    """
    try:
        print(f"\n❌ Cancelling order...")
        print(f"   Symbol: {args.symbol}")
        print(f"   Order ID: {args.order_id}")
        print()
        
        response = order_manager.cancel_order(args.symbol, args.order_id)
        
        print("📊 CANCELLATION RESPONSE:")
        print("=" * 50)
        print(f"Order ID: {response.get('orderId')}")
        print(f"Symbol: {response.get('symbol')}")
        print(f"Status: {response.get('status')}")
        print(f"Side: {response.get('side')}")
        print(f"Type: {response.get('type')}")
        print(f"Quantity: {response.get('origQty')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Price: {response.get('price')}")
        print("=" * 50)
        print("✅ Order cancelled successfully!")
        
    except Exception as e:
        print(f"❌ Failed to cancel order: {e}")
        sys.exit(1)


def main():
    """Main entry point for the CLI application"""
    parser = create_parser()
    args = parser.parse_args()
    
    # Setup logging
    setup_logging(args.log_level, args.log_file)
    
    # Print header
    print("🤖 Binance Futures Testnet Trading Bot")
    print("=" * 50)
    
    # Check if command is provided
    if not args.command:
        parser.print_help()
        print("\n❌ Please specify a command")
        sys.exit(1)
    
    # Initialize client and order manager
    client, order_manager = initialize_client(args)
    
    # Handle commands
    if args.command == 'market':
        handle_market_order(order_manager, args)
    elif args.command == 'limit':
        handle_limit_order(order_manager, args)
    elif args.command == 'balance':
        handle_balance(order_manager)
    elif args.command == 'status':
        handle_order_status(order_manager, args)
    elif args.command == 'cancel':
        handle_cancel_order(order_manager, args)
    else:
        print(f"❌ Unknown command: {args.command}")
        parser.print_help()
        sys.exit(1)


if __name__ == '__main__':
    main()
