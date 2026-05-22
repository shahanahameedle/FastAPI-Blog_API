from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models

from database import SessionLocal, engine

from schemas import Blog

# Create database tables
models.Base.metadata.create_all(bind=engine)

# FastAPI app
app = FastAPI()


# Database connection
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# GET all blogs
@app.get("/blogs/")
def get_all_blogs(db: Session = Depends(get_db)):

    blogs = db.query(models.Blog).all()

    return blogs


# CREATE blog
@app.post("/blogs/")
def create_blog(blog: Blog, db: Session = Depends(get_db)):

    db_blog = models.Blog(**blog.model_dump())

    db.add(db_blog)

    db.commit()

    db.refresh(db_blog)

    return {
        "message": "Blog created successfully",
        "blog": db_blog
    }


# GET blog by ID
@app.get("/blogs/{blog_id}")
def get_blog(blog_id: int, db: Session = Depends(get_db)):

    blog = db.query(models.Blog).filter(
        models.Blog.id == blog_id
    ).first()

    if not blog:

        raise HTTPException(
            status_code=404,
            detail="Blog not found"
        )

    return blog


# UPDATE blog
@app.put("/blogs/{blog_id}")
def update_blog(
    blog_id: int,
    blog: Blog,
    db: Session = Depends(get_db)
):

    db_blog = db.query(models.Blog).filter(
        models.Blog.id == blog_id
    ).first()

    if not db_blog:

        raise HTTPException(
            status_code=404,
            detail="Blog not found"
        )

    db_blog.title = blog.title
    db_blog.content = blog.content
    db_blog.author = blog.author
    db_blog.page_number = blog.page_number
    db_blog.category = blog.category

    db.commit()

    db.refresh(db_blog)

    return {
        "message": "Blog updated successfully",
        "blog": db_blog
    }


# DELETE blog
@app.delete("/blogs/{blog_id}")
def delete_blog(blog_id: int, db: Session = Depends(get_db)):

    db_blog = db.query(models.Blog).filter(
        models.Blog.id == blog_id
    ).first()

    if not db_blog:

        raise HTTPException(
            status_code=404,
            detail="Blog not found"
        )

    db.delete(db_blog)

    db.commit()

    return {
        "message": "Blog deleted successfully"
    }