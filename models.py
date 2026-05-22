from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Blog(Base):

    __tablename__ = "blogs"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, index=True)

    content = Column(String)

    author = Column(String)

    page_number = Column(Integer)

    category = Column(String)