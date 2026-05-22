from pydantic import BaseModel


class Blog(BaseModel):

    title: str
    content: str
    author: str
    page_number: int
    category: str

    class Config:
        from_attributes = True