import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv(r"C:\Users\user\Downloads\sales_data.csv")
# print(df)


# print(df.describe())
# print(df.isnull().sum())

# print(df.head())
# print(df.shape)
# print(df.info())
# print(df.describe())

# print(df.duplicated().sum())
df=df.drop_duplicates()
# print(df.duplicated().sum())

df["Discount"]=df["Discount"].bfill()
from statistics import mode
df['City']=df["City"].fillna(df["City"].mode()[0])
# print(df[["City","Discount","Payment_Mode"]].isnull().sum())
# print(df["City"].value_counts())
df['Payment_Mode']=df["Payment_Mode"].fillna(df["Payment_Mode"].mode()[0])
# print(df["Payment_Mode"].value_counts())
# print(df[["City","Discount","Payment_Mode"]].isnull().sum())
# print(df.isnull().sum())
# print(df)

# print(df.head())
# print(df.shape)
# print(df.info())
# print(df.describe())

#kpis
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_cost = df["Cost"].sum()
total_orders = df["Order_ID"].nunique()
total_customers = df["Customer_ID"].nunique()
total_quantity = df["Quantity"].sum()

average_order_value = total_sales / total_orders
profit_margin = (total_profit / total_sales) * 100

# print("Total Sales:", round(total_sales, 2))
# print("Total Profit:", round(total_profit, 2))
# print("Total Cost:", round(total_cost, 2))
# print("Total Orders:", total_orders)
# print("Total Customers:", total_customers)
# print("Total Quantity:", total_quantity)
# print("Average Order Value:", round(average_order_value, 2))
# print("Profit Margin (%):", round(profit_margin, 2))

df['Order_Date']=pd.to_datetime(df['Order_Date'])
# print(df['Order_Date'])
df['Year']=df['Order_Date'].dt.year
# print(df["Year"])

#year wise sales and profit
# yearly_sales = df.groupby("Year").agg(
#     Total_Sales=("Sales", "sum"),
#     Total_Profit=("Profit", "sum"),
#     Total_Cost=("Cost", "sum"),
#     Total_Orders=("Order_ID", "nunique"),
#     Total_Customers=("Customer_ID", "nunique"))
# yearly_sales["Profit_Margin_%"] = (
#     yearly_sales["Total_Profit"]
#     / yearly_sales["Total_Sales"] * 100)
# yearly_sales["Sales_Growth_%"] = (
#     yearly_sales["Total_Sales"].pct_change() * 100)
# print(yearly_sales.round(2))

#product wise sales and profit
product_analysis = df.groupby("Product").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Quantity_Sold=("Quantity", "sum"),
    Orders=("Order_ID", "nunique")
).sort_values("Total_Sales", ascending=False)
# print(product_analysis)
# print("Highest Sales Product:")
# print(product_analysis.head(1))
# print("Lowest Sales Product:")
# print(product_analysis.tail(1))

#product wise regional sales and profit 
product_region = df.groupby(
    ["Product", "Region"]
).agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
).reset_index()
best_region_per_product=product_region.loc[
    product_region.groupby('Product')['Total_Sales'].idxmax()]
best_region_per_product=best_region_per_product.sort_values(
    'Total_Sales',ascending=False)
# print(best_region_per_product)

region_analysis = df.groupby("Region").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Orders=("Order_ID", "nunique")
).sort_values("Total_Sales", ascending=False)
# print(region_analysis)
state_analysis = df.groupby("State").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
).sort_values("Total_Sales", ascending=False)
# print(state_analysis.head(10))
# print(df['State'].nunique())

#category wise  analysis
category_analysis = df.groupby(['Year',"Category"]).agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Quantity_Sold=("Quantity", "sum")
).sort_values("Total_Sales", ascending=False)
category_analysis["Profit_Margin_%"] = (
    category_analysis["Total_Profit"]
    / category_analysis["Total_Sales"] * 100)
# print(category_analysis.round(2))
# print(category_analysis.groupby(level='Year').head(5))

#customer analysis
customer_analysis = df.groupby(
    ["Customer_ID", "Customer_Name"]
).agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Orders=("Order_ID", "nunique")
).sort_values("Total_Sales", ascending=False)
# print("Top 10 Customers:")
# print(customer_analysis.head(10))
repeat_customers = customer_analysis[
    customer_analysis["Total_Orders"] > 1]
# print("Total Unique Customers:", len(customer_analysis))
# print("Repeat Customers:", len(repeat_customers))

#payment mode and sales channel
payment_analysis = df.groupby("Payment_Mode").agg(
    Total_Sales=("Sales", "sum"),
    Total_Orders=("Order_ID", "nunique"),
    Total_Profit=("Profit", "sum")
).sort_values("Total_Sales", ascending=False)
# print(payment_analysis)
channel_analysis = df.groupby("Sales_Channel").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Orders=("Order_ID", "nunique"),
    Total_Quantity=("Quantity", "sum"))
channel_analysis["Average_Order_Value"] = (
    channel_analysis["Total_Sales"]
    / channel_analysis["Total_Orders"])
# print(channel_analysis.round(2))

#discount analysis
# discount_analysis = df.groupby("Discount", dropna=False).agg(
#     Total_Sales=("Sales", "sum"),
#     Total_Profit=("Profit", "sum"),
#     Total_Orders=("Order_ID", "nunique")
# ).sort_values("Discount")
# print(discount_analysis)

#Profitability and loss analysis
df["Profit_Margin_%"] = (
    df["Profit"] / df["Sales"] * 100)
# print("Loss-making rows:")
# print(df[df["Profit"] < 0])
# print("Top 10  Profitable Products:")
# print(
#     df.groupby("Product")["Profit"]
#     .sum()
#     .sort_values(ascending=False)
#     .head(10))