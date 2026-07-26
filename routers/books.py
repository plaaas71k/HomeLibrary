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

@router.get("/{id}", response_model=SBook,status_code=status.HTTP_200_OK)
async def get_book(id: int,
                   session: SessionDep):
    query = select(BooksModel).where(BooksModel.id == id)
    res = await session.execute(query)
    book = res.scalars().first()

    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail = "Книга не найдена"
        )
    return book

@router.put("/{id}")
async def update_book(id: int,
                      book_data: SBookAdd,
                      session: SessionDep):
    query = select(BooksModel).where(BooksModel.id == id)
    res = await session.execute(query)
    book = res.scalars().first()

    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Книга не найдена"
        )
    for key, value in book_data.model_dump().items():
        setattr(book, key, value)

    await session.commit()
    await session.refresh(book)
    return book

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(id: int, session: SessionDep):
    query = delete(BooksModel).where(BooksModel.id == id)
    res = await session.execute(query)
    if res.rowcount == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Книга не найдена"
        )
    await session.commit()



