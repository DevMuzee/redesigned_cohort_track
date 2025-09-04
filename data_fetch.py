import pandas as pd
from sqlalchemy import create_engine

#Extraction process

#Option 1: Reading data from dataframe

print('Extracting data from local server...........')
df= pd.read_excel(r"C:/Users/abdulmuiz.adewale/OneDrive - Tolaram Pte Ltd/Project Done/Data/Online Retail.xlsx")
print(f'Extracted {len(df)} rows and {len(df.columns)} columns')


#Option 2: Transformation stage
#1- getting all null summation
df.isna().sum()

#2- dropping null on customer column
cleaned_df= df.dropna(subset=['CustomerID'])
#new =cleaned_df.isna().sum()
print(cleaned_df.head(3))

#3- working on the Quantity and Unitprice column greater than 0
cleaned_df= cleaned_df[(cleaned_df['Quantity']>0) & (cleaned_df['UnitPrice']>0)]
#checking and dropping duplicated columns
dup= ['InvoiceNo','StockCode', 'Quantity']
duplicate= cleaned_df.duplicated(subset=dup, keep=False)
#cleaned_df[duplicate]

#4- Cleaned data rows and column
#print(cleaned_df.shape) (397884, 8)
cleaned_df.columns= cleaned_df.columns.str.lower()

#Option 3: Loading into the Database
#connecting to the database
db_user='neondb_owner'
db_pass='*********************'
db_host='ep-aged-sunset-a969tbv8-pooler.gwc.azure.neon.tech'
db_port='5432'
db_name='abdulmuiz9897'

#creating the connection string
connection_string= f'postgresql://{db_user}:{db_pass}@{db_host}:{db_port}/{db_name}'
engine= create_engine(connection_string)

#loading transformation
print('Loading into the database....................')
cleaned_df.to_sql('online_retail', engine, if_exists='replace', index=False)
print(f'Extracted {len(cleaned_df)} rows and {len(cleaned_df.columns)} columns')









