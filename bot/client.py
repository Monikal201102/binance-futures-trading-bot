import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from bot.logging_config import setup_logger

logger = setup_logger("client")

class BinanceClient:
    def __init__(self, api_key: str, api_secret: str, base_url: str):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": self.api_key})

    def _sign(self, params: dict) -> dict:
        params["timestamp"] = int(time.time() * 1000)
        query = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode(), query.encode(), hashlib.sha256
        ).hexdigest()
        params["signature"] = signature
        return params

    def post(self, endpoint: str, params: dict) -> dict:
        params = self._sign(params)
        url = f"{self.base_url}{endpoint}"
        logger.debug(f"POST {url} | params: {params}")
        try:
            resp = self.session.post(url, params=params, timeout=10)
            data = resp.json()
            logger.debug(f"Response: {data}")
            resp.raise_for_status()
            return data
        except requests.exceptions.HTTPError as e:
            logger.error(f"HTTP error: {e} | Response: {resp.text}")
            raise
        except requests.exceptions.ConnectionError:
            logger.error("Network connection failed")
            raise