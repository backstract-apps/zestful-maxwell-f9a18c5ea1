

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-62e44ec9054b4c6c8b8fb853d9315f8a-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUwNDIyOTYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0OGMzLWQ5MDEtNzczYy1iYWVkLWFhMmE4YjgxYTE5OCJdfSwicnciOnsibnMiOlsiMDE5ZDQ4YzMtZDkwMS03NzNjLWJhZWQtYWEyYThiODFhMTk4Il19fSwicmlkIjoiNzA4ZWM4ZWYtNGE4YS00YzEyLWIyZjQtNTkyYjQwMTU4MTUwIn0.oAwnd38z1PIIZVhGyI_BzDaXDu_FKFyk8_18FYC5da61l0CeR3NzYGYDta7Pw_1Aqi6oNKaZSY4plhhEOcsNBw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

