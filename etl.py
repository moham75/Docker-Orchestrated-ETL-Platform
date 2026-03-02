import pandas as pd
import numpy as np
import openpyxl
from sqlalchemy import create_engine


customers_url = "customers.xlsx"
merchants_url = "merchants.xlsx"
refunds_url = "refunds.xlsx"
transactions_url = "transactions.xlsx" 

customers = pd.read_excel(customers_url)
merchants = pd.read_excel(merchants_url)
refunds = pd.read_excel(refunds_url)
transactions = pd.read_excel(transactions_url)

# Converting to date
transactions["transaction_date"] = pd.to_datetime(transactions["transaction_date"])

# Building fact & dims tables
fact_transactions = transactions[["transaction_id", "transaction_date", "merchant_id", "customer_id", "amount"]]
dim_merchants = merchants
dim_customers = customers
daily_merchant_metrics = transactions.groupby(["transaction_date", "merchant_id"]).agg(
    total_gmv=("amount", "sum"),
    total_transactions=("transaction_id", "count"),
    avg_ticket_size=("amount", "mean")
)

# Reading the conn_str
engine = create_engine("postgresql+psycopg2://postgres:postgres@database:5432/postgres")

# importing the tables
fact_transactions.to_sql("fact_transactions", engine, if_exists="replace", index=False)
dim_merchants.to_sql("dim_merchants", engine, if_exists="replace", index=False)
dim_customers.to_sql("dim_customers", engine, if_exists="replace", index=False)

