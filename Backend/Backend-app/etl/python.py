import  pandas as pd

df = pd.read_csv("../data/input.csv", on_bad_lines= "warn")

df=df.dropna(how="all")
df = df.dropna(thresh=3)
# print(df[df["colorName"] == "Easy Clean"])

# print(len(df[df["Price"]> 2000]))

# print(df["Stock"].isna())



df.loc[0,"Stock"] = 5

df["Hello world"] = 1

# print(df["Litre Per Item"])


df.loc[df["Stock"].isna(), "Stock" ] = df["volume"] / df["Litre Per Item"]


# print(df)

# print(df[df.isnull().any(axis=1)])

print(df.info())







