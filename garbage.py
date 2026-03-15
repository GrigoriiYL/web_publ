import json
import requests

with open('jsons/moments.json') as f:
    slovar = json.load(f)

data = requests.get(f"http://{slovar['host']}:{slovar['port']}").json()
# print(data)
sp = []
for el in data:
    if slovar['substring'] in el:
        sp.append(data[el])

for i in range(len(sp) - 1):
    for j in range(len(sp) - i - 1):
        if len(sp[j]) < len(sp[j + 1]):
            sp[j], sp[j + 1] = sp[j + 1], sp[j]
        elif len(sp[j]) == len(sp[j + 1]):
            if sp[j] > sp[j + 1]:
                sp[j], sp[j + 1] = sp[j + 1], sp[j]
for el in sp:
    print(el)
