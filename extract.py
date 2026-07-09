import pyodbc
import pandas as pd

def extract_data():
    conn_str = (
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=GUMDIBI\\SQLEXPRESS;"
        "DATABASE=ContosoRetailDW;"
        "Trusted_Connection=yes;"
    )
    
    conn = pyodbc.connect(conn_str)
    
    query = """
    SELECT 
        fs.SalesKey,
        dd.FullDateLabel,
        dc.ChannelName,
        dst.StoreName,
        dp.ProductName,
        fs.SalesQuantity,
        fs.UnitPrice,
        fs.SalesAmount,
        fs.TotalCost
    FROM FactSales fs
    JOIN DimDate dd ON fs.DateKey = dd.Datekey
    JOIN DimChannel dc ON fs.ChannelKey = dc.ChannelKey
    JOIN DimStore dst ON fs.StoreKey = dst.StoreKey
    JOIN DimProduct dp ON fs.ProductKey = dp.ProductKey
    """
    
    df = pd.read_sql(query, conn)
    conn.close()
    
    return df