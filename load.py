import os
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

def get_engine():
    username = os.getenv('DB_USERNAME')
    password = os.getenv('DB_PASSWORD')
    host = os.getenv('DB_HOST')
    port = os.getenv('DB_PORT')
    database = os.getenv('DB_NAME')
    return create_engine(f'postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}')

def load_data(dim_product, dim_store, dim_channel, dim_date, fact_sales):
    engine = get_engine()
    dim_product.to_sql('dim_product', engine, if_exists='replace', index=False)
    dim_store.to_sql('dim_store', engine, if_exists='replace', index=False)
    dim_channel.to_sql('dim_channel', engine, if_exists='replace', index=False)
    dim_date.to_sql('dim_date', engine, if_exists='replace', index=False)
    fact_sales.to_sql('fact_sales', engine, if_exists='replace', index=False, chunksize=10000)
    print("all tables loaded successfully")