from sqlalchemy import create_engine, Column, Integer, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

Base = declarative_base()

class Prediction(Base):
    _tablename_ = 'predictions'
    id = Column(Integer, primary_key=True)
    sqft_living = Column(Float)
    bedrooms = Column(Float)
    bathrooms = Column(Float)
    predicted_price = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)

engine = create_engine('sqlite:///house_prices.db', echo=False)
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)

def get_session():
    return Session()