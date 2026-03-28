import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from bot.config import BINANCE_API_KEY, BINANCE_SECRET_KEY, BINANCE_TESTNET_URL
from bot.logging_config import logger

class BinanceTestnetClient:
    def __init__(self):
        self.base_url = BINANCE_TESTNET_URL
        self.api_key = BINANCE_API_KEY
        self.secret_key = BINANCE_SECRET_KEY
        
        if not self.api_key or not self.secret_key:
            logger.warning("Binance API keys are missing. Application will fail to authenticate.")

        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key
        })

    def _generate_signature(self, query_string: str) -> str:
        return hmac.new(
            self.secret_key.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def _request(self, method: str, endpoint: str, params: dict = None):
        if params is None:
            params = {}
            
        params['timestamp'] = int(time.time() * 1000)
        query_string = urlencode(params)
        signature = self._generate_signature(query_string)
        
        url = f"{self.base_url}{endpoint}?{query_string}&signature={signature}"
        
        logger.info(f"Sending {method} request to {endpoint} with params: {params}")
        
        try:
            response = self.session.request(method, url)
            response.raise_for_status()
            data = response.json()
            logger.info(f"Response from {endpoint}: {data}")
            return data
        except requests.exceptions.HTTPError as e:
            try:
                error_data = response.json()
                logger.error(f"HTTP Error: {e.response.status_code} - {error_data}")
                raise ValueError(f"Binance API Error: {error_data.get('msg', error_data)}")
            except ValueError as ve:
                if "Binance API Error" in str(ve):
                    raise ve
                logger.error(f"HTTP Error without JSON body: {e}")
                raise
        except requests.exceptions.RequestException as e:
            logger.error(f"Network Error: {e}")
            raise Exception(f"Network error occurred: {e}")
            
    def get_server_time(self):
        url = f"{self.base_url}/fapi/v1/time"
        response = requests.get(url)
        return response.json()
