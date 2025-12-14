import json

with open("data.json", "r", encoding="utf-8") as file:
    people = json.load(file)

print("Дані з файлу JSON:\n")

for surname, data in people.items():
    name, patronymic, year = data
    print(f"{surname} {name} {patronymic}, {year} р.н.")