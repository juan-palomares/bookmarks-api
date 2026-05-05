# Bookmarks API

## 1. Overview
This app allows you to take and organize your bookmarks and implements a search and filter them by categorizing each of your bookmarks and using a case insensitive search engine.

## 2. Tech Stack
- Python 3.11
- Fast API: Modern Python web framework for building APIs
- uvicorn: ASGI server that runs the FastAPI application
- Pydantic: Data validation and request/response modeling
- Docker: Containerization for consistent environments
- SQLite: Lightweight database for data persistence
- SQLAlchemy: ORM for database management

## 3. Features
- POST/bookmarks: adds bookmark to our list taking in a title, url, and category as a parameter with an id that is generated with every post
- GET/bookmarks: gets either all bookmarks or can filter out inputs by searching by category or using the case insensitive search using a keyword
- GET/bookmarks/{id}: allows you to search for a bookmark with its id
- DELETE/bookmarks/{id}: deletes bookmark by searching for it with its id

## 4. How to Run

1. Clone Repository
2. Then run the Docker
```
git clone https://github.com/YOUR_USERNAME/bookmarks-api.git
cd bookmarks-api
docker compose -f 'docker-compose.yaml' up -d --build
```

## 5. API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /bookmarks | Get all bookmarks |
| GET | /bookmarks?category=travel | Filter by category |
| GET | /bookmarks?search=pin | Search by title |
| GET | /bookmarks/{id} | Get one bookmark |
| POST | /bookmarks | Create a bookmark |
| DELETE | /bookmarks/{id} | Delete a bookmark |

## 6. What I Learned
I initially used AI to help me build a project but realized I couldn't explain what I built. So I started over from scratch and built this API line by line, learning:

- How HTTP requests and responses work
- How to design RESTful API endpoints
- How SQLAlchemy maps Python classes to database tables
- How Docker containers isolate environments
- Why data persistence matters
- How to implement search and filtering
