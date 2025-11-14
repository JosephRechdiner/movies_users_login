from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

PATH = 'sqlite:///data.db'

engine = create_engine(PATH)
Session = sessionmaker(bind=engine)
session = Session()

