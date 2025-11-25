import pandas as pd

df = pd.read_csv('pokemon copy.csv', index_col="Name")

# print(df.to_string())

#selecting a single column
#print(df["Name"])
#for entire column
#print(df["Name"].to_string())
#print(df["Height"].to_string())
#print(df["Weight"].to_string())

#selecting multiple columns
#print(df[["Name","Height","Weight"]].to_string())

#selection by rows
#print(df.loc["Pikachu",["Height","Weight"]])  
#print(df.loc["Charizard":"Blastoise",["Height","Weight"]])
#print(df.iloc[0:11:2, 0:3])  #index based selection

#pokemon = input("Enter the name of the pokemon: ")

# try:
#     print(df.loc[pokemon])
# except KeyError:
#     print(f"{pokemon} not found in the database.")

#Filtering In Pandas: Keeps rows that satisfy a condition

# tall_pokemon = df[df["Height"] >= 2]
# print(tall_pokemon)

# heavy_pokemon = df[df["Weight"] > 100]
# print(heavy_pokemon)

# legendary_pokemon = df[df["Legendary"] == True]
# print(legendary_pokemon.to_string())

# water_pokemon = df[(df["Type1"]=="Water") | 
#                    (df["Type2"] == "Water")]
# print(water_pokemon)

ff_pokemon = df[(df["Type1"]=="Fire") & 
                 (df["Type2"] == "Flying")]
print(ff_pokemon)