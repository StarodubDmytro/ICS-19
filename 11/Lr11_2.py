import json
import math

f = open("tochk.json", "r", encoding="utf-8")
toch = json.load(f)
f.close()
min_dl = float("inf")
max_dl = 0
for i in range(len(toch)):
    for j in range(i + 1, len(toch)):
        x1 = toch[i]["x"]
        y1 = toch[i]["y"]
        x2 = toch[j]["x"]
        y2 = toch[j]["y"]
        vidst = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
        if vidst < min_dl:
            min_dl = vidst
            min_toch = (i + 1, j + 1)
        if vidst > max_dl:
            max_dl = vidst
            max_toch = (i + 1, j + 1)

print("Найкоротший відрізок:", min_toch)
print("Довжина:", round(min_dl, 2))
print("Найдовший відрізок:", max_toch)
print("Довжина:", round(max_dl, 2))
