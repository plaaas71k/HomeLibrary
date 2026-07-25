from pydantic import BaseModel, Field, ConfigDict

class SBookAdd(BaseModel):
    title: str = Field(...)
    author: str = Field(...)
    year: int = Field(...)
    pages: int = Field(..., gt=10)
    is_read: bool = Field(default=False)

class SBook(SBookAdd):
    id: int
    model_config = ConfigDict(from_attributes=True)