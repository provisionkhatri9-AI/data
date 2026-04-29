import  pandas as pd

from io import StringIO

bad_hat = {"type" : [1,2,3],
           "Hype" : ["hello","hello1"]
           }

for key in bad_hat:
    print(key)

for value in bad_hat.values():
    print(value)

for key, value in bad_hat.items():
    print(key,value)

bad_lines = []
clean_lines = []

# always handle if data with more colns then required or error;

with open("../data/input.csv","r") as f:

    for  i, line in enumerate(f, start=2):
        if(line.count(",") == 6):
            clean_lines.append(line)

        else:
            bad_lines.append({
                "index" : i,
                "line" : line
            })




print(clean_lines)
print(bad_lines)

clean_lines = "".join(clean_lines)
df = pd.read_csv(StringIO(clean_lines)

                 )
df = df.dropna(how="all")

df.loc[df["Litre Per Item"].isna(), "Litre Per Item"] = df["volume"] / df["Stock"]
df.loc[df["Stock"].isna(), "Stock"] = df["volume"] / df["Litre Per Item"]


if(df["Litre Per Item"] ==(df["volume"] / df["Stock"])).all():
    print("checked-litre")




print(df[df.isna().any(axis=1)])

df.columns = df.columns.str.lower().str.strip().str.replace(" ","_")

df["colorname"] = df["colorname"].str.lower().str.strip().str.replace(" ","")

for col in df.columns:
    print(col)

# for i,row in df.iterrows():
#     print(row)

print(df["colorname"].unique())

print(df.groupby("colorname").apply(lambda x : x.index[0]))
# print(df.groupby("colorname").head(1).index)
# i = 1

# def bad_lines_array(line):
#     global i
#     bad_lines.append({
#         "Badline" : line,
#         "index" : i
#     })
#     i+=1
#     return None


# df = pd.read_csv("../data/input.csv", on_bad_lines= bad_lines_array, engine="python")

#

# df = df.dropna(thresh=3)
# print(df[df["colorName"] == "Easy Clean"])

# print(len(df[df["Price"]> 2000]))

# print(df["Stock"].isna())


#
# df.loc[0,"Stock"] = 5
#
# df["Hello world"] = 1

# print(df["Litre Per Item"])

#
# df.loc[df["Stock"].isna(), "Stock" ] = df["volume"] / df["Litre Per Item"]


# print(df)

# print(df[df.isnull().any(axis=1)])

# df.info()
#
# print(bad_lines)








