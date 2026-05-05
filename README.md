# Bookmarks API

## 1. Bookmarks API
This app allows you to take and organize your bookmarks and implements a search and 
filter them by catagorizing each of your bookmarks and using a case insensitive search engine.

## 2. Tech Stack
- Python 3.8
- Fast API
- uvicorn
- Pydantic
- SQLAlchemy

## 3. Features
- POST/bookmarks: adds bookmark to our list taking in a tite, url, and catagory as a parameter with an id that is generated with every post
- GET/bookmarks: gets eith all bookmarks or can filter out inputs by searching by catagory or using the case insensetive search using a keyword
- GET/bookmarks/{id}: allows you to search for a bookmark with its id
-DELETE/bookmarks/{id}: deletes bookmark by searching for it with its id

## 4. How to Run

```python
