import requests
import threading
from time import sleep
from typing import Dict, Optional, Callable

from config import Config

class Listener(threading.Thread):
    def __init__(
            self,
            config: Config,
            coin: str,
            price: float,
            callback: Optional[Callable] = None
        ) -> None:
        super().__init__(daemon=True)
        self.config: Config = config
        self.coin: str = coin
        self.price: float = price
        self.callback: Optional[Callable] = callback

        self.rate_limit: int = config.API_SLEEP_INTERVAL
        self.headers: Dict[str, str] = {
            'x-cg-demo-api-key': str(self.config.API_KEY)
        }
        self.params: Dict[str, str] = {
            "ids": self.coin,
            "vs_currencies": "usd",
        }

        self._stop_event = threading.Event()

    def run(self) -> None:
        while not self._stop_event.is_set():
            try:
                current_price: Optional[float] = self.get_current_price()

                if current_price is not None:                   
                    # Check if target price is reached
                    if self._is_target_reached(current_price):
                        self._trigger_alert(current_price)
                        break

                sleep(self.rate_limit)
            except Exception as e:
                sleep(self.rate_limit)

    def get_current_price(self) -> Optional[float]:
        try:
            with requests.Session() as session:
                response = session.get(
                    self.config.API_URL,
                    headers=self.headers,
                    params=self.params,
                    timeout=10
                )
                if response.status_code == 429:
                    sleep(60)
                    return None
                
                response.raise_for_status()

                data = response.json()
                return float(data[self.coin]["usd"])
        except requests.exceptions.RequestException as e:
            print(f"API request failed for {self.coin}: {e}")
            return None
        except KeyError as e:
            print(f"Invalid response format for {self.coin}: {e}")
            return None
        except ValueError as e:
            print(f"Price parsing error for {self.coin}: {e}")
            return None
        
    def _is_target_reached(self, current_price: float) -> bool:
        """Check if target price condition is met"""
        return current_price >= self.price
    
    def _trigger_alert(self, current_price: float) -> None:
        # Execute callback if provided
        if self.callback:
            self.callback(self.coin, current_price, self.price)

    def stop(self) -> None:
        self._stop_event.set()

    @property
    def is_running(self) -> bool:
        """Check if listener is still running"""
        return not self._stop_event.is_set()