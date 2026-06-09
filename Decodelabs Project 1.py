import pandas as pd

file_path = "Dataset for Data Analytics.xlsx"
df = pd.read_excel(file_path, engine='openpyxl')

#Check data types of each column
print("Data Types of Each Column:")
print(df.dtypes)

#Check missing values
print("Missing Values:")
print(df.isnull().sum())

# Replacing Missing Data with a Specific Value
df = df.fillna("No Referral") 

#Check missing values after replacement
print("Missing Values after cleaning:")
print(df.isnull().sum())

# Drop Duplicates for Order ID
print("Duplicates before cleaning:", df.duplicated(subset=["OrderID"]).sum())

# Remove duplicates (if any)
df = df.drop_duplicates(subset=["OrderID"], keep="first")
print("Duplicates after cleaning:", df.duplicated(subset=["OrderID"]).sum())

#Cleaned DataFrame
print("Cleaned DataFrame:")
print(df)

