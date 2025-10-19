from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
import os

# "postgresql://postgres:nCzdCGux1ciBbFQ4@db.nhzjioqidbqtoqeqpydr.supabase.co:5432/postgres"

# Example connection string — replace with your real Supabase credentials
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres.nhzjioqidbqtoqeqpydr:nCzdCGux1ciBbFQ4@aws-1-us-east-2.pooler.supabase.com:6543/postgres")


engine = create_engine(DATABASE_URL)
Base = declarative_base()
SessionLocal = sessionmaker(bind=engine)

class Conversation(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String(50), nullable=True)
    question = Column(Text, nullable=False)
    answer = Column(Text, nullable=False)
    video_url = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

def init_db():
    Base.metadata.create_all(bind=engine)
