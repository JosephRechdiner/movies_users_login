from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

PATH = 'sqlite:///data.db'

engine = create_engine(PATH)
SessionLocal = sessionmaker(bind=engine)


def get_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()

