from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings

import psycopg2
from psycopg2.extras import RealDictCursor

SQLALCHEMY_DATABASE_URI = f'postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}'

engine = create_engine(SQLALCHEMY_DATABASE_URI)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        db.close()

### database connection ########
# try:
#     conn = psycopg2.connect(host="localhost", port=5432, database="postgres", user="postgres",
#                             password="pwjk25", cursor_factory=RealDictCursor)
#     cursor = conn.cursor()
#
#     print("Connected to PostgreSQL")
# except Exception as error:
#     print("Failed to connect to PostgreSQL")
#     print("Error : ", error)
