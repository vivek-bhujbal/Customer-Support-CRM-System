# Import create_engine for database connection
from sqlalchemy import create_engine

# Import session maker to talk to DB
from sqlalchemy.orm import sessionmaker

# Import base class for models
from sqlalchemy.orm import declarative_base


# SQLite database file
DATABASE_URL = "sqlite:///./support_crm.db"

# Create database engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)
# check_same_thread=False allows FastAPI to access SQLite safely


# Create DB session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Base model class
Base = declarative_base()


# Dependency function used in routes
def get_db():
    # Open session
    db = SessionLocal()
    
    try:
        # Give session to API
        yield db
        
    finally:
        # Always close connection
        db.close()