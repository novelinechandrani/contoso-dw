from extract import extract_data
from transform import transform_data
from load import load_data

def run_pipeline():
    print("extracting data...")
    data = extract_data()
    
    print("transforming data...")
    dim_product, dim_store, dim_channel, dim_date, fact_sales = transform_data(data)
    
    print("loading data...")
    load_data(dim_product, dim_store, dim_channel, dim_date, fact_sales)
    
    print("Pipeline completed!")

if __name__ == "__main__":
    run_pipeline()