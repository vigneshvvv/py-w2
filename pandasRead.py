import pandas as pd


st = {
    "id": 14,
    "name": "Sam",
    "Department": "IT",
    "Marks": 440
}

# df = pd.read_csv("studentDetails.csv", usecols=["id", "name"])
df = pd.read_csv("studentDetails.csv")
print(df)

# df = pd.DataFrame([st])
# df.to_csv("studentDetails.csv", mode="a", index=False, header=False)
# result = df.query("Marks > 400 and Department == 'EEE'")
# print(result)
# print(df.head(3))
# print(df.tail())

# print(df.columns)
# print(df.dtypes)

# print(df.info())

# print(df.describe())

# print(df["name"])

# print(df[["name", "Marks"]])

# print(df.iloc[0])

# print(df.iloc[0:3])

# print(df.iloc[[1,7]])

# print(df.iloc[1,1])

# result = df[df["Marks"]> 400]
# resultN = df[df["Department"] == "ECE"]
# print(result)
# print(resultN)

# filtered = df[(df["Marks"]> 400) & (df["Department"] == "ECE")]

# print(filtered)


# taing value from multiple dep

# resultF = df[df["Department"].isin(["ECE", "EEE"])]
# print(resultF)

# not in dep ECE
# resultA = df[~df["Department"].isin(["ECE"])]
# print(resultA)


# resultS = df.sort_values("Marks", ascending=False)
# print(resultS)

# df["percentage"] = df["Marks"]*0.10
# print(df)


# axis = 1 means column
# df = df.drop("id", axis=1)

# print(df)

# df = df.drop(["id", "Department"], axis=1)

# for removing row

# df = df.drop(2)
# print(df)

# print(df.duplicated())

# to remove duplicates
# df = df.drop_duplicates()

# print(df["Department"].value_counts())

# print(df["Department"].unique())

# print(df["Department"].nunique())


# print(df["Marks"].sum())

# print(df["Marks"].mean())

# print(df["Marks"].max())

# print(df["Marks"].min())


# result = df.groupby("Department")["Marks"].mean()
# print(result)

# result = df.groupby("Department")["Marks"].agg(["min", "max", "mean", "sum", "count"])
# print(result)

# df["name"] = df["name"].str.upper()
# df["name"] = df["name"].str.lower()

# result = df[df["name"].str.contains("a")]
# print(result)


# result.to_csv("StudentDataNew.csv", index=False)
