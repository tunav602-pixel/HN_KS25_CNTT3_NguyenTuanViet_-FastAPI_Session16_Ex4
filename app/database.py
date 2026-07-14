from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

Base = declarative_base()
URL = "mysql+pymysql://root:060207@127.0.0.1:3306/studentNN"

engine = create_engine(URL)
LocalSession = sessionmaker(autoflush= False, bind = engine, expire_on_commit= False, autocommit = False)

def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()

