from collections.abc import Generator

from sqlmodel import Session, SQLModel, create_engine

from app.core.config import settings

SQLModel.metadata.schema = settings.POSTGRES_SCHEMA

engine = create_engine(
    settings.database_url,
    echo=True,
    connect_args={"options": f"-csearch_path={settings.POSTGRES_SCHEMA},public"},
)
def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session