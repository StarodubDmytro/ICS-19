import pandas as pd

f = open("input.txt", "r")
lines = f.readlines()
f.close()

table = []

for line in lines:
    numbers = line.split()

    row = []

    for number in numbers:
        row.append(int(number))

    table.append(row)

perimeter = []

n = len(table)

for i in range(n):
    for j in range(n):

        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            perimeter.append(table[i][j])

result = pd.Series(perimeter)
result.to_json("perimeter.json")
