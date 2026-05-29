import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from routers.cryptocurrencies import cryptocurrencies_router
from routers.login import auth_router
from routers.portfolio import portfolio_router
from routers.search_history import search_router
from routers.users import users_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(cryptocurrencies_router)
app.include_router(portfolio_router)
app.include_router(search_router)
app.include_router(users_router)
app.include_router(auth_router)

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def root():
    return FileResponse("static/index.html")


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
