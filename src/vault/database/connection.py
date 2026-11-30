from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

database_url = "sqlite:///vault.db"
engine = create_engine(database_url)


class Base(DeclarativeBase):
    pass


SessionLocal = sessionmaker(bind=engine)
