from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

#Creates a file called bookmarks.db in the current folder
DATABASE_URL = "sqlite:///./bookmarks.db"

#Creates the engine (the connection to the database)
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

#Creates a factory that produes database session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Parent case for all database models
Base = declarative_base()

# This function gives each request its own database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()