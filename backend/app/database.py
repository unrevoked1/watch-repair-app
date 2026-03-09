from sqlmodel import Session, SQLModel, create_engine

from .config import settings

# Railway (and some other PaaS) provide DATABASE_URL with the legacy "postgres://"
# scheme.  SQLAlchemy requires "postgresql://" so we normalise it here.
_db_url = settings.database_url.replace("postgres://", "postgresql://", 1)

_connect_args = {}
if _db_url.startswith("sqlite"):
    _connect_args["check_same_thread"] = False

engine = create_engine(_db_url, echo=False, connect_args=_connect_args)


def create_db_and_tables() -> None:
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
