#!/usr/bin/env python3
"""
Setup Example Script

This script demonstrates how to set up and test the trading bot.
It shows examples of placing orders and checking account status.
"""

import os
import sys

def main():
    """Main setup and test function"""
    print("🤖 Binance Futures Testnet Trading Bot - Setup Example")
    print("=" * 60)
    
    print("\n📋 SETUP STEPS:")
    print("1. Get Binance Futures Testnet API credentials")
    print("2. Set environment variables:")
    print("   export BINANCE_TESTNET_API_KEY=your_api_key")
    print("   export BINANCE_TESTNET_API_SECRET=your_api_secret")
    print("   (On Windows use 'set' instead of 'export')")
    
    print("\n📦 INSTALL DEPENDENCIES:")
    print("pip install -r requirements.txt")
    
    print("\n🧪 TEST EXAMPLES:")
    print("# Check balance")
    print("python cli.py balance")
    print()
    print("# Place a market buy order (small quantity for testing)")
    print("python cli.py market BTCUSDT BUY 0.001")
    print()
    print("# Place a limit sell order")
    print("python cli.py limit BTCUSDT SELL 0.001 65000")
    print()
    print("# Check order status (replace with actual order ID)")
    print("python cli.py status BTCUSDT 12345678")
    
    print("\n📊 LOG FILES:")
    print("Log files are automatically created in the 'logs/' directory")
    print("Each log file is timestamped for easy identification")
    
    print("\n⚠️  IMPORTANT:")
    print("- This is for TESTNET only - no real money involved")
    print("- Use small quantities for testing")
    print("- Check your testnet balance before placing orders")
    
    print("\n✅ READY TO START!")
    print("Follow the steps above and you'll have a working trading bot!")

if __name__ == '__main__':
    main()
