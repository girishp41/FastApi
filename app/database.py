from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from .config import settings

# URL फॉर्मैट: postgresql://username:password@host:port/database_name
# (SQLAlchemy डिफ़ॉल्ट रूप से postgresql लिखने पर psycopg2 का ही इस्तेमाल करता है)
SQLALCHEMY_DATABASE_URL = f"postgresql://{settings.DB_USER}:{settings.DB_PASSWORD}@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"

# 1. इंजन बनाना (psycopg2 के साथ)
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# 2. सेशन मेकर बनाना
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 3. बेस क्लास बनाना
Base = declarative_base()

# 4. FastAPI डिपेंडेंसी
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()