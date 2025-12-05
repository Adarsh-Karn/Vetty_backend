from typing import List, Optional
from pydantic import BaseModel

class CoinMarketRow(BaseModel):
    id: str
    symbol: Optional[str]
    name: Optional[str]
    current_price: Optional[float]
class CoinListResponse(BaseModel):
    page: int
    per_page: int
    total: Optional[int] = None
    coins: List[CoinMarketRow]
class Category(BaseModel):
    id: str
    name: str
class VersionInfo(BaseModel):
    name: str
    version: str