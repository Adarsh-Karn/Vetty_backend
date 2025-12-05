import httpx
from .settings import Settings


class ExternalAPIError(RuntimeError):
    pass

class CoinGeckoClient:
    def__init__(self,base_url: str=settings.COINGECKO_BASE_URL,timeout:
                self.base_url=base_url
                self.timeout
                self.client = httpx.Client(base_url=self.base_url,timeout=self.timeout)

    def list_coins(self,vs_currency:str="inr",page: int=1,per_page:int=10):
   params = {"vs_currency": vs_currency, "page": page, "per_page": per_page}
        r = self._client.get("/coins/markets", params=params)
        if r.status_code != 200:
            raise ExternalAPIError("failed to fetch coins")
        return r.json()

        def coin_detail(self, coin_id: str, vs_currency: str = "inr"):
        r = self._client.get(f"/coins/{coin_id}", params={"localization": "false", "tickers": "false", "market_data": "true"})
        if r.status_code != 200:
            raise ExternalAPIError(f"coin {coin_id} not found")
        data = r.json()
        # pull only market data we need (price in vs_currency)
        return {
            "id": data.get("id"),
            "symbol": data.get("symbol"),
            "name": data.get("name"),
            "market_data": data.get("market_data", {})
        }
 def list_categories(self):
        r = self._client.get("/coins/categories/list")
        if r.status_code != 200:
            raise ExternalAPIError("failed to fetch categories")
        return r.json()
         def coins_by_category(self, category_id: str, vs_currency: str = "inr", page: int = 1, per_page: int = 10):
         params = {"vs_currency": vs_currency, "category": category_id, "page": page, "per_page": per_page}
        r = self._client.get("/coins/markets", params=params)
        if r.status_code != 200:
            raise ExternalAPIError("failed to fetch coins for category")
        return r.json()