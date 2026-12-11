# importing the libraries
import numpy as np
import pandas as pd
import seaborn as sns 
import matplotlib.pyplot as plt
from config.settings import RAW_FILE_PATH


# loading the dataset
df = pd.read_csv(RAW_FILE_PATH, encoding = "ISO-8859-1")

# checking no.of rows and columns
print(df.shape)
print()

# displaying total columns from Dataset
print(df.columns)
print()

# getting all columns one by one
for cols in df.columns:
    print(cols)

# renaming columns names
d = {
        'InvoiceNo': 'invoice_num',
        'StockCode' : 'stock_code',
        'Description' : 'description',
        'Quantity' : 'quantity',
        'InvoiceDate' : 'invoice_date',
        'UnitPrice' : 'unit_price',
        'CustomerID' : 'cust_id',
        'Country' : 'country'
}

df.rename(columns = d, inplace = True)
print()
# after changing column names checking new column names one by one
for cols in df.columns:
    print(cols)
print()

# access first five rows
print(df.head())
print()

# access last five rows
print(df.tail())
print()

# dataframe information
df.info()
print()

# checking columns datatypes
print(df.dtypes)
print()

# converting invoice_date data type into datatime data type
df["invoice_date"] = pd.to_datetime(df["invoice_date"], format='%m/%d/%Y %H:%M')

# re-checking the invoice_date data type
print(df.dtypes)
print()

# let us check description column
print(df["description"])
print()

# changing the description text from upper to lower

df["description"] = df["description"].str.lower()

print(df["description"])
print()

# checking missing values for each column
print(df.isnull().sum())
print()

# applying sorting to get all missing columns at top
print(df.isnull().sum().sort_values(ascending = False))
print()

# dropping missing values
df_new = df.dropna()
print(df_new)
print()


# re-checking the missing values after dropping them
print(df_new.isnull().sum())
print()

# converting cust_id float type into integer type
df_new["cust_id"] = df_new["cust_id"].astype('int64')
print(df_new["cust_id"])
print()

# dataframe description
print(df_new.describe().round(2))
print()

# removing negative values from quantity column
con = df_new.quantity > 0
df_new = df_new[con]
print(df_new.describe().round(2))
print()

# checking no.of rows and columns after dropping missing values

print(df_new.shape)
print()

# adding the column - amount_spent
	
df_new["amount_spent"] = df_new["quantity"] * df_new["unit_price"]

print(df_new.head(3))

print()

# re-arranging columns for more readability

col_order = ['invoice_num','invoice_date','stock_code','description','quantity','unit_price','amount_spent','cust_id','country']
df_new = df_new[col_order]
print(df_new)
print()

# checking the no.of rows and columns after adding a column

print(df_new.shape)
print()

# accessing invoice_date column

print(df_new["invoice_date"])
print()

# accessing year and month from the column

print(df_new["invoice_date"].dt.year)
print()
print(df_new["invoice_date"].dt.month)
print()

# country-wise orders of each customer

df2 = df_new.groupby(["cust_id","country"],as_index=False)["invoice_num"].count()

print(df2)
print()

# checking top 5 most no.of orders

orders = df_new.groupby(by=['cust_id','country'], as_index=False)['invoice_num'].count()

print(orders.sort_values(by="invoice_num",ascending=False).head())
print()

# visualizing - Number of Orders for different Customers

plt.plot(orders.cust_id,orders.invoice_num)

plt.xlabel("Customers ID")
plt.ylabel("Number of Orders")
plt.title("Number of Orders for different Customers")

plt.show()

# amount spend by each customers?

money_spent = df_new.groupby(["cust_id","country"],as_index=False)["amount_spent"].sum()

print(money_spent)
print()

# top 10 members who spent more money

print(money_spent.sort_values(by="amount_spent",ascending=False).head(10))
print()

#visualizing- Money spent by different customers

money_spent = df_new.groupby(by=['cust_id','country'], as_index=False)['amount_spent'].sum()

plt.plot(money_spent.cust_id, money_spent.amount_spent)

plt.xlabel('Customers ID')
plt.ylabel('Money spent (Dollar)')
plt.title('Money Spent by different Customers')

plt.show()
print()

# extracting year_month,day from invoice_date

y = df['invoice_date'].dt.year
m = df['invoice_date'].dt.month

y_m = y*100+m

df_new.insert(2,"year_month",y_m)

print(df_new)
print()

d = df_new['invoice_date'].dt.dayofweek+1

df_new.insert(3,"day",d)

print(df_new)
print()

# number of order for different months

print(df_new.groupby('invoice_num')['year_month'].unique().value_counts().sort_index())

color = sns.color_palette()

# visualizing- number of order for different months
ax = df_new.groupby('invoice_num')['year_month'].unique().value_counts().sort_index().plot(kind = 'bar',color=color[0],figsize = (15,6))

ax.set_xlabel('Month and Year',fontsize=15)
ax.set_ylabel('Number of Orders',fontsize=15)
ax.set_title('Number of orders for different Months (1st Dec 2010 - 9th Dec 2011)', fontsize = 15)

t = ('Dec_10','Jan_11','Feb_11','Mar_11','Apr_11','May_11','Jun_11','July_11','Aug_11','Sep_11','Oct_11','Nov_11','Dec_11')

ax.set_xticklabels(t, rotation='horizontal', fontsize=13)

plt.show()
print()

# number of orders per day

print(df_new.groupby('invoice_num')['day'].unique().value_counts().sort_index())
print()

# visualizing - number of orders per day

ax = df_new.groupby('invoice_num')['day'].unique().value_counts().sort_index().plot(kind = 'bar',color=color[0],figsize=(15,6))

ax.set_xlabel('Day',fontsize=15)
ax.set_ylabel('Number of Orders',fontsize=15)
ax.set_title('Number of orders for different Days',fontsize=15)
d = ('Mon','Tue','Wed','Thur','Fri','Sun')
ax.set_xticklabels(d, rotation='horizontal', fontsize=15)

plt.show()
print()

# discover patterns for unit_price 
print(df_new.unit_price.describe())

# visualizing - by using boxplot
sns.boxplot(df_new.unit_price)

plt.show()
print()

# filtering free products

df_free = df_new[df_new.unit_price == 0]
print(len(df_free))
print()
print(df_free.year_month)
print()
print(df_free.year_month.value_counts().sort_index())
print()

# visualizing - free product frequency for different months

ax = df_free.year_month.value_counts().sort_index().plot(kind = 'bar',figsize=(12,6), color=color[0])
ax.set_xlabel('Month',fontsize=15)
ax.set_ylabel('Frequency',fontsize=15)
ax.set_title('Frequency for different Months (Dec 2010 - Dec 2011)',fontsize=15)

m = ('Dec_10','Jan_11','Feb_11','Mar_11','Apr_11','May_11','July_11','Aug_11','Sep_11','Oct_11','Nov_11')

ax.set_xticklabels(m, rotation='horizontal', fontsize=13)

plt.show()

print()

# checking country wise orders

print(df_new.groupby('country')['invoice_num'].count().sort_values())
print()

# visualizing - total no.of orders by each country

group_country_orders = df_new.groupby('country')['invoice_num'].count().sort_values()

plt.subplots(figsize=(15,8))
group_country_orders.plot(kind = 'barh', fontsize=12, color=color[0])
plt.xlabel('Number of Orders', fontsize=12)
plt.ylabel('Country', fontsize=12)
plt.title('Number of Orders for different Countries', fontsize=12)
plt.show()

# visualizing - total no.of orders by each country(without uk)

group_country_orders = df_new.groupby('country')['invoice_num'].count().sort_values()
del group_country_orders['United Kingdom']

plt.subplots(figsize=(15,8))
group_country_orders.plot(kind = 'barh', fontsize=12, color=color[0])
plt.xlabel('Number of Orders', fontsize=12)
plt.ylabel('Country', fontsize=12)
plt.title('Number of Orders for different Countries', fontsize=12)
plt.show()

print()

# total money spent by each country

print(df_new.groupby('country')['amount_spent'].sum().sort_values())
print()

# visualizing - total money spent by each country
group_country_amount_spent = df_new.groupby('country')['amount_spent'].sum().sort_values()

plt.subplots(figsize=(15,8))
group_country_amount_spent.plot(kind = 'barh', fontsize=12, color=color[0])

plt.xlabel('Money Spent (Dollar)', fontsize=12)
plt.ylabel('Country', fontsize=12)
plt.title('Money Spent by different Countries', fontsize=12)

plt.show()

# visualizing - total money spent by each country(without uk)

group_country_amount_spent = df_new.groupby('country')['amount_spent'].sum().sort_values()
del group_country_amount_spent['United Kingdom']

plt.subplots(figsize=(15,8))
group_country_amount_spent.plot(kind = 'barh', fontsize=12, color=color[0])

plt.xlabel('Money Spent (Dollar)', fontsize=12)
plt.ylabel('Country', fontsize=12)
plt.title('Money Spent by different Countries', fontsize=12)

plt.show()
