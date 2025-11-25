# Aggregate functions = Reduces s set of values into a single summary value
# Examples: count, sum, mean, median, min, max, std (standard deviation), var (variance)    
# Used with numerical data
# Can be used with groupby method to get aggregate values for each group
# 
import pandas as pd
df = pd.read_csv('pokemon copy.csv', index_col="Name")  

# -- Whole Dataframe ----
#print(df.to_string())
# print(df.mean(numeric_only=True))
#print(df.sum(numeric_only=True))
#print(df.min(numeric_only=True))
#print(df.count())
#print(df.mean(numeric_only=True))

# -- Single Column --
# print(df["Height"].mean())
# print(df["Height"].sum())
# print(df["Height"].min())
# print(df["Height"].max())
# print(df["Height"].count())
# print(df["Height"].std())


# -- GroupBy Method --
# group by Type1 column

group = df.groupby("Type1")
#print(group["Height"].mean())
#print(group["Height"].sum())
#print(group["Height"].min())
#print(group["Height"].max())
print(group["Height"].count())