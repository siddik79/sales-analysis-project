import pandas as pd
import matplotlib.pyplot as plt
try:
    df = pd.read_csv("sales_data.csv")
    print("Dataset loaded successfully")
except FileNotFoundError:
    print("Error: sales_data.csv not found")
    exit()
print(df.head())
print(df.info())
df = df.drop_duplicates()
df = df.dropna()
total_sales = df['Total_Sales'].sum()
print("Total Sales:", total_sales)
sales_by_product = df.groupby('Product')['Total_Sales'].sum()
print(sales_by_product)
sales_by_product.sort_values(ascending=False).head(5).plot(
    kind='bar',
    title='Top 5 Products by Sales'
)
plt.xlabel('Product')
plt.ylabel('Total Sales')
plt.tight_layout()
plt.savefig("top_products.png")
plt.show()
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df = df.dropna(subset=['Date'])

df['Month'] = df['Date'].dt.month
monthly_sales = df.groupby('Month')['Total_Sales'].sum()

monthly_sales.plot(kind='line', title='Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()



