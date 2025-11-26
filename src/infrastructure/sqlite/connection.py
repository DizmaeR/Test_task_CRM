from sqlalchemy import inspect, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from src.core.config import env_settings


class BaseWithAsDict:
    def as_dict(self):
        """
        Преобразует модель SQLAlchemy в словарь.
        """
        return {c.key: getattr(self, c.key) for c in inspect(self.__class__).columns}


Base = declarative_base(cls=BaseWithAsDict)

SQLALCHEMY_CONNECT_ARGS = {
    "prepared_statement_cache_size": 500,
}

DATABASE_URL = env_settings.DATABASE_URL

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db_session() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()