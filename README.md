# CoinPinger

A cryptocurrency price alert application that notifies you when your favorite coins hit target prices.

![CoinPinger](assets/icon.jpg)

## Features

- 📊 **Real-time price monitoring** for 10+ major cryptocurrencies
- 🔔 **Desktop notifications** when price targets are reached
- 🎨 **Clean, modern UI** built with CustomTkinter
- 🌐 **Cross-platform support** (Windows, macOS, Linux)
- ⚡ **No API key required** (uses free tier)
- 🔐 **Secure** - API keys never embedded in executable

## Installation

### Method 1: Download Executable (Windows)
1. Download the latest `CoinPinger.exe` from *Releases*
2. Double-click to run (no installation required)

### Method 2: Run from Source
```bash
# Clone the repository
git clone https://github.com/YoussefElebiary/CoinPinger.git
cd CoinPinger

# Using Pipenv (recommended)
pipenv install
pipenv run python main.py

# Using pip
pip install -r requirements.txt
python main.py
```

# Usage
1. Launch the application
2. Enter a coin symbol (e.g., BTC, ETH, SOL)
3. Set your target price in USD
4. Click "Set Price Alert"
5. Get notified when the price hits your target!

# Supported Cryptocurrencies
* Bitcoin (BTC)
* Ethereum (ETH)
* Solana (SOL)
* Cardano (ADA)
* Polkadot (DOT)
* Dogecoin (DOGE)
* Litecoin (LTC)
* Ripple (XRP)
* Avalanche (AVAX)
* Binance Coin (BNB)
* Matic Network (MATIC)
* Shiba Inu (SHIB)
* Chainlink (LINK)

# API Key Configuration (Optional)
For higher rate limits, you can add a [CoinGecko](https://coingecko.com) API key:
1. Get a free API key from CoinGecko
2. In the app, enter your API key in the settings section (accessed by clicking `CoinPinger` 5 times).
3. The key is stored locally in a .env file

# Building from Source
```bash
# Install PyInstaller
pipenv install --dev

# Build executable
pipenv run pyinstaller --onefile --windowed --icon assets/icon.ico --name CoinPinger main.py

# Executable will be in dist/ folder
```

# Privacy & Data
* 🔒 No data collected - all processing happens locally
* 🔑 API keys optional - works without registration
* 🌐 Only price data - no personal information transmitted

# Disclaimer
This application is for educational and personal use only. Cryptocurrency investments carry significant risk. Always do your own research and consult with financial advisors before making investment decisions.
**Price data may be delayed and should not be used for trading purposes.**

# Acknowledgments

## CoinGecko API
This product uses the [CoinGecko](https://coingecko.com) API but is not endorsed, certified, or otherwise approved by CoinGecko.
* Data Source: Cryptocurrency price data provided by CoinGecko
* API Terms: This application complies with CoinGecko's API Terms of Service
* Rate Limits: Respects CoinGecko's API rate limits (50 calls/minute for free tier)
* Attribution: Data sourced from CoinGecko as required by their terms