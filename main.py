from sqlalchemy.orm import Session
from fastapi import Depends
import models
from database import SessionLocal, engine, get_db
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
models.Base.metadata.create_all(bind=engine)

class BookmarkCreate(BaseModel):
    title: str
    url: str
    category: str

class Bookmark(BaseModel):
    id: int
    title: str
    url: str
    category: str


#gets all bookmarks or filter with category
@app.get("/bookmarks")
def get_bookmarks(category: str = None, search: str = None, db: Session = Depends(get_db)):
    query = db.query(models.Bookmark)

    if category:
        query = query.filter(models.Bookmark.category == category)
    
    if search:
        query = query.filter(models.Bookmark.title.ilike(f"%{search}%"))
    
    return query.all()

#gets one bookmark
@app.get("/bookmarks/{id}")
def get_bookmarks(id: int, db: Session = Depends(get_db)):
    bookmark = db.query(models.Bookmark).filter(models.Bookmark.id == id).first()
    if bookmark is None:
        raise HTTPException(status_code=404, detail="Not found")        
    return bookmark


@app.post("/bookmarks")
def create_bookmarks(bookmark_data: BookmarkCreate, db: Session = Depends(get_db)):
    #Creates a new instance of the Database Model
    new_bookmark = models.Bookmark(
        title=bookmark_data.title,
        url=bookmark_data.url,
        category=bookmark_data.category
    )
    #adds it to the session
    db.add(new_bookmark)
    #Commits the changes which saves it to the file
    db.commit()
    #refreshes the the database to get the new ID
    db.refresh(new_bookmark)

    return new_bookmark

@app.delete("/bookmarks/{id}")
def delete_bookmark(id: int, db: Session = Depends(get_db)):
    bookmark = db.query(models.Bookmark).filter(models.Bookmark.id == id).first()
    if bookmark is None:
        raise HTTPException(status_code=404, detail=("Not found"))
    db.delete(bookmark)
    db.commit()
    
    return {"message": "Bookmark deleted"}
        
