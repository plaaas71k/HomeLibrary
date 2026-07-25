from fastapi import APIRouter, status, HTTPException
from schemas.books import SBook, SBookAdd
from database import SessionDep
from sqlalchemy import select, delete
from models.books import BooksModel


router = APIRouter(
    prefix="/books",
    tags=['books']
)

@router.post("", response_model=SBook, status_code=status.HTTP_201_CREATED)
async def add_book(session: SessionDep,
                   book: SBookAdd):
    new_book = BooksModel(**book.model_dump())
    session.add(new_book)
    await session.commit()
    await session.refresh(new_book)
    return new_book

@router.get("", status_code=status.HTTP_200_OK)
async def get_books(session: SessionDep):
    query = select(BooksModel)
    result = await session.execute(query)
    return result.scalars().all()




