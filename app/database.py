from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Base, User, Movie

PATH = 'sqlite:///data.db'

engine = create_engine(PATH)
SessionLocal = sessionmaker(bind=engine)

Base.metadata.create_all(engine)

def get_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()

