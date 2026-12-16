with open("Day6/demo.txt","w") as file:
    file.write("Hello Vitalis")
with open("Day6/demo.txt","r") as file:
    print(file.read())
    import json
try:
    data=json.loads('{"name":"Vitalis"}')
    print(data["name"])
except Exception as e:
    print("Error",e)