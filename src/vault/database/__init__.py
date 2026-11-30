from . import models
from .connection import Base, engine
from .credential_repository import *
from .user_repository import *


def init_db():
    Base.metadata.create_all(bind=engine)
