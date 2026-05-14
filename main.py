import pandas as pd
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
#Connecting to Server

load_dotenv()

server = os.getenv('DB_SERVER')
database = os.getenv('DB_NAME')
connection_str = f'mssql+pyodbc://{server}/{database}?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes'

#Creating connection engine
engine = create_engine(connection_str)

#Loading csv

current_dir = os.path.dirname(__file__)
file_path=os.path.join(current_dir,'expenses.csv')

df=pd.read_csv(file_path)

#Pushing Info into Database

try:
    df.to_sql('EXPENSES', con=engine, if_exists='append', index=False)
except Exception as e:
    print(f"An error occurred: {e}")