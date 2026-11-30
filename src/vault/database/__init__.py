from . import models
from .connection import Base, engine
from .credential_repository import create_credential
from .user_repository import create_user


def init_db():
    Base.metadata.create_all(bind=engine)
