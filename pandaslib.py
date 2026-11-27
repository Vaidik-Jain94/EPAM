import pandas as pd 


# Series 

# data = [100,101,102]
# series = pd.Series(data, index=["a","b","c"])
# print(series)
# print(series.loc["b"])
# print(series.iloc[0])
# print(series[series <= 101])


# calories = {"day 1": 1750, "day 2": 2000, "day 3": 1500}
# series = pd.Series(calories)
# series.loc["day 3"] += 400
# print(series)


# Dataframe

# data = {
#     "Name": ["vaidik","vaibhav","kunnu"],
#     "Age": ["21","22","20"]
# }
# df = pd.DataFrame(data,index=["emp1","emp2","emp3"])

# # add new column
# df["job"] = ["cook","n/a","cashier"]

# # add new row
# new_row = pd.DataFrame([{"Name": "sanu","Age": 23,"job": "engineer"}],index=["emp4"])
# df = pd.concat([df,new_row])

# print(df)


# open csv file

# df = pd.read_csv(r"C:\Users\Vaidik Jain\OneDrive\ドキュメント\pokemonn.csv")
# print(df.to_string())

# print(df["Name"].to_string())
# print(df[["Name","Weight","Height"]].to_string())

# print(df.loc[0])
# print(df.iloc[0:11])


# search by name

# df = pd.read_csv(r"C:\Users\Vaidik Jain\OneDrive\ドキュメント\pokemonn.csv", index_col="Name")
# pokemon = input("enter the name : ")
# try:
#     print(df.loc[pokemon])
# except KeyError:
#     print(pokemon, " not found")


# df = pd.read_csv(r"C:\Users\Vaidik Jain\OneDrive\ドキュメント\pokemonn.csv")
# tall_pokemon = df[df["Height"] >= 2]
# heavy_pokemon = df[df["Weight"] > 100]
# legen_pokemon = df[df["Legendary"] == 1]
# water_pokemon = df[(df["Type1"] == "Water") | (df["Type2"] == "Water")]    
# print(water_pokemon)


# aggregate functions

# df = pd.read_csv(r"C:\Users\Vaidik Jain\OneDrive\ドキュメント\pokemonn.csv")
# print(df.mean(numeric_only=True))
# print(df.sum(numeric_only=True))
# print(df.min(numeric_only=True))
# print(df.max(numeric_only=True))
# print(df.count())

# print(df["Height"].mean())
# print(df["Height"].sum())
# print(df["Height"].min())

# group = df.groupby("Type1")
# print(group["Height"].mean())
# print(group["Height"].sum())


# Data cleaning

# df = pd.read_csv(r"C:\Users\Vaidik Jain\OneDrive\ドキュメント\pokemonn.csv")
# df = df.drop(columns=["Legendary"])
# df = df.dropna(subset=["Type2"])
# df = df.fillna({"Type2": "None"})
# df["Type1"] = df["Type1"].replace({"Grass": "GRASS"})
# df["Name"] = df["Name"].str.lower()
# df["Legendary"] = df["Legendary"].astype(bool)
# df = df.drop_duplicates()
# print(df.to_string())