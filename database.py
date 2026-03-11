from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
#connect to sqlite
DATABASE_URL = "sqlite:///./chatbot.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)
#creates session factory 
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
#providing base class for tables
Base = declarative_base()

