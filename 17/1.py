import pandas as pd
import math

df = pd.read_csv("polygon.csv")

names = []
lengths = []

for i in range(len(df)):
    if i == len(df) - 1:
        j = 0
    else:
        j = i + 1

    x1 = df["X"][i]
    y1 = df["Y"][i]

    x2 = df["X"][j]
    y2 = df["Y"][j]

    length = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

    name = df["Name"][i] + "-" + df["Name"][j]

    names.append(name)
    lengths.append(length)

result = pd.DataFrame({
    "Side": names,
    "Length": lengths})
result.to_csv("sides.csv", index=False)

