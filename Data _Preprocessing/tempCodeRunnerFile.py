
# SHREE GANESHAY NAMAH | JAI SHREE RAM | HAR HAR MAHADEV | JAI BAJRANGBALI  😊🙌

# Import Libraries
import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

# Load CSV File
df = pd.read_csv(r"C:\Users\shukl\Desktop\Logistic_India\Data _Preprocessing\delhivery_preprocessing.csv")
# r=raw string

# MySQL Connection Credentials
user = 'root'                  # MySQL username
pw = 'sss132@123'              # MySQL password
pw = quote_plus(pw)            # Encoding special characters in password
db = 'Logistic_India'              # Your MySQL database name

# Create SQLAlchemy Engine
engine = create_engine(f"mysql+pymysql://{user}:{pw}@localhost/{db}")
# mysql = You're connecting to a MySQL database.
# pymysql = The driver used to communicate with MySQL.


# Upload DataFrame to MySQL (as table 'auto_sales_data')
df.to_sql('logistic_ind', con=engine, if_exists='replace', chunksize=1000, index=False)


# Read Data Back from MySQL Table
sql = 'SELECT * FROM logistic_ind'
df = pd.read_sql_query(sql, con=engine)

# Check Shape (Rows, Columns)
print(df.shape)

df.head(20)