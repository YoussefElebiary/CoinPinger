from typing import Dict
import os
from dotenv import load_dotenv

if os.path.exists('.env'):
    load_dotenv()

class Config:
    APP_NAME: str = "CoinPinger"
    WINDOW_WIDTH: int = 400
    WINDOW_HEIGHT: int = 350
    API_URL: str = "https://api.coingecko.com/api/v3/simple/price"
    API_SLEEP_INTERVAL: int = 60  # seconds
    COINS: Dict[str, str] = {
        "BTC": "bitcoin",
        "ETH": "ethereum", 
        "SOL": "solana",
        "LTC": "litecoin",
        "XRP": "ripple",
        "ADA": "cardano",
        "DOT": "polkadot",
        "DOGE": "dogecoin",
        "SHIB": "shiba-inu",
        "AVAX": "avalanche-2",
        "BNB": "binancecoin",
        "MATIC": "matic-network",
        "LINK": "chainlink",
    }

    @property
    def API_KEY(self):
        """Get API key from environment variable"""
        key = os.getenv('COINGECKO_API_KEY')
        if not key:
            # Fallback for free tier (no key required)
            return None
        return key
    
    @API_KEY.setter
    def API_KEY(self, key: str):
        """Set API key from environment variable"""
        if not key or not isinstance(key, str):
            raise ValueError("API key must be a non-empty string")
        
        os.environ['COINGECKO_API_KEY'] = key.strip()