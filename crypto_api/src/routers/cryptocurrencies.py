import os

import aiohttp
from dotenv import load_dotenv
from fastapi import APIRouter, status, HTTPException

load_dotenv()

cryptocurrencies_router = APIRouter(prefix="/cryptocurrencies", tags=["Crypto"])

BASE_URL = "https://pro-api.coinmarketcap.com"
API_KEY = os.getenv("CMC_API_KEY")

HEADERS = {
    "X-CMC_PRO_API_KEY": API_KEY,
}
@cryptocurrencies_router.get(
    path="",
    status_code=status.HTTP_200_OK,
    summary="Получить список криптовалют",
)
async def get_cryptocurrencies():
    async with aiohttp.ClientSession() as session:
        async with session.get(
            f"{BASE_URL}/v1/cryptocurrency/listings/latest",
            headers=HEADERS,
            params={"limit": 20},
            ssl=False,
        ) as response:
            data = await response.json()

    coins = data["data"]

    return [
        {
            "id": c["id"],
            "symbol": c["symbol"],
            "name": c["name"],
            "price": c["quote"]["USD"]["price"],
            "market_cap": c["quote"]["USD"]["market_cap"],
        }
        for c in coins
    ]

@cryptocurrencies_router.get(
    path="/{symbol}",
    status_code=status.HTTP_200_OK,
    summary="Получить информацию о криптовалюте",
)
async def get_crypto(symbol: str):
    async with aiohttp.ClientSession() as session:
        async with session.get(
            f"{BASE_URL}/v2/cryptocurrency/quotes/latest",
            headers=HEADERS,
            params={"symbol": symbol.upper()},
            ssl=False,
        ) as response:
            data = await response.json()

    try:
        coin = data["data"][symbol.upper()][0]
    except KeyError:
        raise HTTPException(status_code=404, detail="Crypto not found")
    return {
        "symbol": coin["symbol"],
        "name": coin["name"],
        "price": coin["quote"]["USD"]["price"],
        "market_cap": coin["quote"]["USD"]["market_cap"],
        "volume_24h": coin["quote"]["USD"]["volume_24h"],
        "percent_change_24h": coin["quote"]["USD"]["percent_change_24h"],
    }
