from sqlalchemy import Column, String, Integer, JSON, Text, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://dev:dev@db:5432/harness")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Job(Base):
    __tablename__ = "jobs"

    id = Column(String, primary_key=True, index=True)
    status = Column(String, default="processing") # processing, complete, failed
    progress_percent = Column(Integer, default=0)
    netlist_json = Column(JSON, nullable=True)
    annotated_image_base64 = Column(Text, nullable=True)

# Create tables on startup
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()