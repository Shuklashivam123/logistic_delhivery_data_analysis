
# SHREE GANESHAY NAMAH | JAI SHREE RAM | HAR HAR MAHADEV | JAI BAJRANGBALI  ðŸ˜ŠðŸ™Œ

# Import Libraries
import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

# Load CSV File
df = pd.read_csv(r"C:\Users\shukl\Desktop\Logistic_India\Data _Preprocessing\raw_delivery.csv")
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

# @@@@@@@@@@@@@@@@@@@@ CONNECTION BETWEEN BOTH IS DONE UPTO HERE @@@@@@@@@@@@@@@@@@@@@

# to see all rows and cols
pd.set_option('display.max_columns', None)


df.head(2) # Now we can all the data.

# .............................................................................................


# @@@@@@@@@@@@@@@@@@@@@@@ DATA PREPROCESSING @@@@@@@@@@@@@@@@@@@@@

# Readed data from MySQL Database Using this. # Above and ths df are same
import pandas as pd

# Load clean untouched CSV
df = pd.read_csv(r"C:\Users\shukl\Desktop\Logistic_India\Data _Preprocessing\raw_delivery.csv")

# Confirm structure
print(df.shape)
print(df.columns)
df.head()


# Step 1 Typecasting 

# 1) Datetime Conversion:

# Assuming format: "YYYY-MM-DD HH:MM:SS.microseconds"
df["od_start_time"] = pd.to_datetime(df["od_start_time"], format="%Y-%m-%d %H:%M:%S.%f", errors="coerce")
df["od_end_time"] = pd.to_datetime(df["od_end_time"], errors='coerce')
df["trip_creation_time"] = pd.to_datetime(df["trip_creation_time"], errors='coerce')


# Cutoff may have inconsistent formats, so we use flexible parsing
df["cutoff_timestamp"] = pd.to_datetime(df["cutoff_timestamp"], dayfirst=False, errors='coerce')
# cutoff_timestamp columns me kabhi DD-MM-YYYY ya DD/MM/YYYY format ho sakta hai
# Isliye dayfirst=True use karna logical hai
# errors='coerce' bhi sahi

# Ye 2 columns ka format clearly pata nahi hai, isliye tu auto parse + coerce use kar raha hai
# Pandas khud samjhega format, aur invalid ko NaT karega

df.info()

# to remove NAT values from these cols
df.dropna(subset=["od_start_time", "od_end_time", "trip_creation_time","cutoff_timestamp"], inplace=True)


# New column creation:
# Time difference 
df["time_difference_h"] = (
    (df["od_end_time"] - df["od_start_time"]).dt.total_seconds() / 3600
).round(2)
 #Agar tu inline round function use karna chahe
    
    
df.info()      # सबकी dtypes देख ले
df.describe()  # numeric summary



############################ 3.Identify duplicate records in the data ###################

df.duplicated()

df.drop_duplicates(keep="first")


#....................................
# Correlation check up for cols

# 2. Select only numeric columns
num = df.select_dtypes(include="number")

# 3. Compute correlation matrix (Pearson by default)
corr = num.corr()

print(corr)                 # textual matrix
# No correlation is present greater than .85



#@@@@@@@@@@@@@@@@@@@@ Step 3) Missing Values ####################

df.isna().sum()
# data is missing at source name and destination_name

# So i will drop missing data as it is in less number
df.dropna(inplace=True)

df.isna().sum()


###################### 5.Outlier Treatment ###############

import seaborn as sns
import matplotlib.pyplot as plt

sns.boxplot(df, color='Green', orient='v')  # To see plots here in console i went plots pane + menu  then mute inline plotting.
plt.show()

sns.boxplot(df.index, color='Green', orient='v')
plt.show()

sns.boxplot(df.start_scan_to_end_scan, color='Green', orient='v')
plt.show()

sns.boxplot(df.cutoff_factor, color='Green', orient='v')
plt.show()

sns.boxplot(df.actual_distance_to_destination, color='Green', orient='v')
plt.show()

sns.boxplot(df.actual_time, color='Green', orient='v')
plt.show()

sns.boxplot(df.osrm_time, color='Green', orient='v')
plt.show()

sns.boxplot(df.osrm_distance, color='Green', orient='v')
plt.show()

sns.boxplot(df.factor, color='Green', orient='v')
plt.show()

sns.boxplot(df.segment_actual_time, color='Green', orient='v')
plt.show()

sns.boxplot(df.segment_factor, color='Green', orient='v')
plt.show()

sns.boxplot(df.time_difference_h, color='Green', orient='v')
plt.show()

sns.boxplot(df.segment_osrm_distance, color='Green', orient='v')
plt.show()


# ............ Treatment on Outliers .................
    
# Detection of outliers using Interquartile Range (IQR)
# IQR is difference between 75th percentile (Q3) and 25th percentile (Q1)


# Important:
# Outliers treatment by Winsorization method

from feature_engine.outliers import Winsorizer
# https://feature-engine.trainindata.com/en/1.8.x/api_doc/outliers/Winsorizer.html

# Define Winsorizer model with IQR method and 1.5*IQR capping (standard rule)
winsor_iqr = Winsorizer(capping_method='iqr',  # Use IQR method to determine caps  # choose  IQR rule boundaries or gaussian and percentiles methods for mean and std also MAD method is there
                        tail='both',          # Cap both lower and upper tails
                        fold=1.5,             # Multiply IQR by 1.5 for limits (standard rule)
                        variables=['segment_osrm_distance','time_difference_h','segment_factor','segment_actual_time','factor','osrm_distance','osrm_time','actual_time',
                                   'actual_distance_to_destination','cutoff_factor','start_scan_to_end_scan'])


# Inspect calculated caps
# winsor_iqr.right_tail_caps_  # Upper boundary values used for capping
# winsor_iqr.left_tail_caps_   # Lower boundary values used for capping

df = winsor_iqr.fit_transform(df)

# Done capped the outlier values.


# Ensure all the cols are numeric
cols = ['segment_osrm_distance','time_difference_h','segment_factor',
        'segment_actual_time','factor','osrm_distance','osrm_time','actual_time',
        'actual_distance_to_destination','cutoff_factor','start_scan_to_end_scan']

# Force numeric
for col in cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')


df.info()


# Step 6 ) Removing unwanted cols

df.drop(columns=['route_schedule_uuid','trip_uuid','source_center','destination_center'],inplace=True)

df.columns

# Step 6 Feature engineering

df["trip_month"] = df["trip_creation_time"].dt.month
df["trip_weekday"] = df["trip_creation_time"].dt.day_name()
df["trip_hour"] = df["trip_creation_time"].dt.hour

print(df["source_name"].dtype)
print(df["destination_name"].dtype)

# To get state name column

# As fes values here are not string then conerting them to string
import re

# 1. Extract state from inside parentheses
df["source_state"] = df["source_name"].apply(
    lambda x: re.findall(r"\((.*?)\)", str(x))[0] if re.findall(r"\((.*?)\)", str(x)) else "Unknown"
)

df["destination_state"] = df["destination_name"].apply(
    lambda x: re.findall(r"\((.*?)\)", str(x))[0] if re.findall(r"\((.*?)\)", str(x)) else "Unknown"
)

# 2. Extract city from before the first underscore
df["source_city"] = df["source_name"].apply(
    lambda x: str(x).split('_')[0] if '_' in str(x) else "Unknown"
)

df["destination_city"] = df["destination_name"].apply(
    lambda x: str(x).split('_')[0] if '_' in str(x) else "Unknown"
)


# Dropping both the columns now
df.drop(columns=['source_name','destination_name'],inplace=True)

df.info()


# ........................ Data Preprocessing Done .....................


# Load cleaned dataset to new csv file.
df.to_csv(r"C:\Users\shukl\Desktop\Logistic_India\Data _Preprocessing\cleaned_delivery_pbi.csv", index=False)# Save at particular location

import os # True if file exists
print(os.path.exists("cleaned_delivery_pbi.csv"))


#: Upload to MySQL
df.to_sql('cleaned_delivery_pbi', con=engine, if_exists='replace', index=False)

#Checking that the data is inserted into MySQL or not.
query = "SELECT * FROM cleaned_delivery_pbi"
result = pd.read_sql_query(query, con=engine)
print(result)