import json

# json_data = '{"name": "Иван", "age": 30, "is_students": false}'
# parsed_data = json.loads(json_data)
# print(parsed_data)
#
my_dict = {
    "name": "Увася",
    "age": 45,
    "married?": False,
    "courses": ["Python", "QA Automation", "Ебланство"],
    "address": {
        "city": "Москва",
        "zip": "128071"}
}
# json_to_str = json.dumps(my_dict, indent=4)
# print(json_to_str)
with open("json-example.json", "r", encoding="utf-8") as file:
    read_data = json.load(file)
    print(read_data)
with open ("json_user.json", "w", encoding="utf-8") as file:
    json.dump(my_dict,file, indent=4, ensure_ascii=False) # запись в файл