from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import create_engine

Base = declarative_base()

SQLALCHEMY_DATABASE_URI = "sqlite:///quick.db"

engine = create_engine(SQLALCHEMY_DATABASE_URI, connect_args={"check_same_thread":False})

SessionLocal = sessionmaker(bind = engine, autoflush = False, autocommit = False)



def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



