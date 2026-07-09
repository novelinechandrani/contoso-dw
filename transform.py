import pandas as pd

def transform_data(df):
    dim_product = df[['ProductName']].drop_duplicates().reset_index(drop=True)
    dim_product['ProductKey'] = dim_product.index + 1
    
    dim_store = df[['StoreName']].drop_duplicates().reset_index(drop=True)
    dim_store['StoreKey'] = dim_store.index + 1
    
    dim_channel = df[['ChannelName']].drop_duplicates().reset_index(drop=True)
    dim_channel['ChannelKey'] = dim_channel.index + 1
    
    dim_date = df[['FullDateLabel']].drop_duplicates().reset_index(drop=True)
    dim_date['DateKey'] = dim_date.index + 1
    
    fact_sales = df.merge(dim_product, on='ProductName') \
                    .merge(dim_store, on='StoreName') \
                    .merge(dim_channel, on='ChannelName') \
                    .merge(dim_date, on='FullDateLabel')
    
    fact_sales = fact_sales[['SalesKey', 'DateKey', 'ChannelKey', 'StoreKey', 'ProductKey', 
                               'SalesQuantity', 'UnitPrice', 'SalesAmount', 'TotalCost']]
    
    return dim_product, dim_store, dim_channel, dim_date, fact_sales