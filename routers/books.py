from fastapi import APIRouter, status, HTTPException
from schemas.books import SBook, SBookAdd
from database import SessionDep
from repository.books import BookRepository



router = APIRouter(
    prefix="/books",
    tags=['books']
)

@router.post("", response_model=SBook, status_code=status.HTTP_201_CREATED)
async def add_book(session: SessionDep,
                   book: SBookAdd):
    new_book = await BookRepository.add_one(book, session)
    return new_book

@router.get("", status_code=status.HTTP_200_OK)
async def get_books(session: SessionDep):
    res = await BookRepository.find_all(session)
    return res

@router.get("/{id}", response_model=SBook,status_code=status.HTTP_200_OK)
async def get_book(id: int,
                   session: SessionDep):
    book = await BookRepository.find_id(id, session)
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

    book = await BookRepository.update_book(id, book_data, session)

    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Книга не найдена"
        )

    return book

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(id: int, session: SessionDep):
    deleted_count = await BookRepository.delete_book(id, session)

    if deleted_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Книга не найдена"
        )

    return None



