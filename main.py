from fastapi import FastAPI
from routers.books import router as books_router
from database import engine, Model
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.create_all)
        print("База данных готов к работе")
        yield
        print("Выключение сервера")

app = FastAPI(lifespan=lifespan)

app.include_router(books_router)

