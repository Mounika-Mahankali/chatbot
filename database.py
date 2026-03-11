from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
<<<<<<< HEAD
=======

>>>>>>> 5cd8dac2e861c73c3d952ac5be5db0986e8d0944
#connect to sqlite
DATABASE_URL = "sqlite:///./chatbot.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)
<<<<<<< HEAD
#creates session factory 
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
#providing base class for tables
Base = declarative_base()

=======

#creates session factory 

SessionLocal = sessionmaker(bind=engine)

#providing base class for tables
Base = declarative_base()
>>>>>>> 5cd8dac2e861c73c3d952ac5be5db0986e8d0944
