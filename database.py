

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-3898bd11b3e046928b97ddfc37f96358-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ0MzM1OTAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQyNDdiLWM1MDEtNzI3OC05NGIxLTA5NmEyNjI1OGEyMiJdfSwicnciOnsibnMiOlsiMDE5ZDI0N2ItYzUwMS03Mjc4LTk0YjEtMDk2YTI2MjU4YTIyIl19fSwicmlkIjoiM2RkMWZkMGUtZGQ0NS00ODZjLWExYzAtNWU5NjFmZTU0ZWQyIn0.K9xnPiXk7NjfjQxV8pE6npdun9SD4OAWvfEpfCDdorF0lABbnWxQFpo5o1Mbf4nQC7bkzRNcr_a68ChbWAqwBw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

