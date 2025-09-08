import pandas as pd
from load import connect_to_mysql, load_to_sql, extract_from_mysql, insert_data
from transform import transform_data

def main():
    # Connect to MySQL and SQL Server
    mysql_engine = connect_to_mysql()
    sql_engine = load_to_sql()

    # Extract from MySQL
    orders_df = extract_from_mysql(mysql_engine)
    print("Original Data:")
    print(orders_df.head())

    # Transform
    df = transform_data(orders_df)
    print("Transformed Data:")
    print(df.head())

    # Load into SQL Server
    insert_data(sql_engine, df, "orders_data_cleaned")
    print("✅ Transformed data loaded into SQL Server table: orders_data_cleaned")

if __name__ == "__main__":
    main()
