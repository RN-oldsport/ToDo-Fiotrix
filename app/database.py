from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


engine = create_engine("postgresql://RN:1111@LocalHost:5432/tasks")

SessionLocal = sessionmaker(autoflush=False, autocommit= False, bind=engine)
