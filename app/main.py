from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import JSONResponse
from .api_client import CoinGeckoClient, ExternalAPIError
from .deps import pagination_params, require_auth
from .schemas import CoinListResponse, VersionInfo
from .settings import settings
from .auth import authenticate_user, create_access_token

app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION)
client = CoinGeckoClient()


@app.post("/auth/token")
def token(username: str, password: str):
    """
    Very small token endpoint for the assignment:
    Provide username and password, get back a JWT.
    In real life, integrate a proper auth provider.
    """
    user = authenticate_user(username, password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token(user)
    return {"access_token": token, "token_type": "bearer"}


@app.get("/coins", dependencies=[Depends(require_auth)])
def list_coins(page_num: int = 1, per_page: int = settings.DEFAULT_PER_PAGE):
    try:
        inr = client.list_coins(vs_currency="inr", page=page_num, per_page=per_page)
        cad = client.list_coins(vs_currency="cad", page=page_num, per_page=per_page)
    except ExternalAPIError as e:
        raise HTTPException(status_code=502, detail=str(e))
    coins = []
    for i, item in enumerate(inr):
        row = {
            "id": item.get("id"),
            "name": item.get("name"),
            "symbol": item.get("symbol"),
            "price_inr": item.get("current_price"),
            "price_cad": (cad[i].get("current_price") if i < len(cad) else None)
        }
        coins.append(row)

    return {"page": page_num, "per_page": per_page, "coins": coins}


@app.get("/coins/{coin_id}", dependencies=[Depends(require_auth)])
def coin_detail(coin_id: str):
    try:
        data = client.coin_detail(coin_id)
    except ExternalAPIError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return data


@app.get("/categories", dependencies=[Depends(require_auth)])
def categories(page_num: int = 1, per_page: int = settings.DEFAULT_PER_PAGE):
    try:
        cats = client.list_categories()
    except ExternalAPIError as e:
        raise HTTPException(status_code=502, detail=str(e))
    start = (page_num - 1) * per_page
    end = start + per_page
    page_items = cats[start:end]
    return {"page": page_num, "per_page": per_page, "categories": page_items}


@app.get("/categories/{category_id}/coins", dependencies=[Depends(require_auth)])
def coins_by_category(category_id: str, page_num: int = 1, per_page: int = settings.DEFAULT_PER_PAGE):
    try:
        coins = client.coins_by_category(category_id=category_id, vs_currency="inr", page=page_num, per_page=per_page)
    except ExternalAPIError as e:
        raise HTTPException(status_code=502, detail=str(e))
    return {"page": page_num, "per_page": per_page, "coins": coins}

@app.get("/health")
def health():
   
    status = {"app": "ok", "version": settings.APP_VERSION}
    try:
        client._client.get("/ping", timeout=2.0)  
    except Exception:
        status["external_api"] = "unreachable"
    return JSONResponse(status_code=200 if status["external_api"] == "ok" else 503, content=status)


@app.get("/version", response_model=VersionInfo)
def version():
    return {"name": settings.APP_NAME, "version": settings.APP_VERSION}
