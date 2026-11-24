from collections.abc import Iterator

from sqlmodel import Session, SQLModel, create_engine

from .settings import setting

engine = create_engine(setting.database_url, connect_args={"check_same_thread": False})


def create_db_and_tables() -> None:
    SQLModel.metadata.create_all(engine)


def get_session() -> Iterator[Session]:
    with Session(engine) as session:
        yield session
