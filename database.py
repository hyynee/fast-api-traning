from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import json

with open("app-config/config.json", "r") as file:
    config = json.load(file)

DATABASE_URL = (
    f"mysql+pymysql://{config['MYSQL_USER']}:{config['MYSQL_PASSWORD']}"
    f"@{config['MYSQL_HOST']}:{config['MYSQL_PORT']}/{config['MYSQL_DB']}"
)

# Tạo engine và session
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()