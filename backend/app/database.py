from sqlalchemy import create_engine, event as sa_event
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from pathlib import Path

class Base(DeclarativeBase):
    pass

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "sqlite.db"

engine = create_engine(f"sqlite:///{DB_PATH}", connect_args={"check_same_thread": False})

# Configuração sqlite PRAGMA para ativar FK
@sa_event.listens_for(engine, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

SessionLocal = sessionmaker(bind=engine)
    
# alembic migration:
# alembic revision --autogenerate -m "update table description"
# alembic upgrade head