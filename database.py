from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine


db_url="postgresql://postgres:pasword@localhost:5432/sicario"
engine=create_engine(db_url)
SessionLocal=sessionmaker(autoflush=False,autocommit=False,bind=engine)