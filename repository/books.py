
from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from models.books import BooksModel
from schemas.books import SBookAdd

class BookRepository:
    @classmethod
    async def add_one(cls, data: SBookAdd, session: AsyncSession) -> BooksModel:
        book_dict = data.model_dump()

        new_book = BooksModel(**book_dict)
        session.add(new_book)
        await session.commit()
        await session.refresh(new_book)

        return new_book


    @classmethod
    async def find_all(cls, session: AsyncSession):
        query = select(BooksModel)

        result = await session.execute(query)
        book_models = result.scalars().all()

        return book_models


    @classmethod
    async def find_id(cls, id: int, session: AsyncSession):
        query = select(BooksModel).where(BooksModel.id == id)
        res = await session.execute(query)
        book = res.scalars().first()

        return book


    @classmethod
    async def update_book(cls, id: int, data: SBookAdd, session: AsyncSession):
        query = select(BooksModel).where(BooksModel.id == id)
        res = await session.execute(query)
        book = res.scalars().first()

        if not book:
            return None

        for key, value in data.model_dump().items():
            setattr(book, key, value)


        await session.commit()
        await session.refresh(book)

        return book


    @classmethod
    async def delete_book(cls, id: int, session: AsyncSession):
        query = delete(BooksModel).where(BooksModel.id == id)
        res = await session.execute(query)

        await session.commit()

        return res.rowcount