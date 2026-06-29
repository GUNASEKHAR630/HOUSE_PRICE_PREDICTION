import pandas as pd
from sqlalchemy import create_engine

def ingest_data(csv_path='data/house_prices.csv', db_path='house_prices.db'):
    df = pd.read_csv(csv_path)
    engine = create_engine(f'sqlite:///{db_path}')
    df.to_sql('house_data', engine, if_exists='replace', index=False)
    print(f"Data ingested successfully. {len(df)} records loaded.")

if __name__ == "__main__":
    ingest_data()