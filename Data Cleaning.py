import pandas as pd

# Data Cleaning = Process of fixing or removing incorrect, corrupted,
#                incorrectly formatted, duplicate, or incomplete data within a dataset
# Common tasks: handling missing data, removing duplicates, correcting errors,
#               standardizing formats, validating data

df = pd.read_csv('pokemon copy.csv') 
#print(df.to_string())

# ------------1. Drop irrelevant columns------------

# df = df.drop(columns=["Legendary"])
# print(df)

# df = df.drop(columns = ["No"])
# print(df)


# ------------2. Handle Missing Columns--------------

# df = df.dropna(subset=["Type2"])  #drop rows where type2 is missing (dropna = drop not available)
# df = df.fillna({"Type2": "None"})  #fill missing type2 values with "None"


# ------------3. Fix Inconsistent Values------------------
# df["Type1"] = df["Type1"].replace({"Grass": "GRASS",
#                                   "Fire": "FIRE",
#                                   "Water": "WATER"})  #standardize "Grass" to "GRASS"
# print(df.to_string())


# ------------4. Standardize Text------------------

# df["Name"] = df["Name"].str.lower()  #convert all names to lowercase
# print(df.to_string())

# ------------5. Fix Data Types------------------

# df["Legendary"] = df["Legendary"].astype(bool)  #convert Legendary column to boolean type
# print(df.dtypes)

# ------------6. Remove Duplicates Values------------------

df = df.drop_duplicates()  #remove duplicate rows
print(df.to_string())