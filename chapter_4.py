info ={
    "key" : "value",
    "name" : "sadgyan",
    "age" : 20,
    "is_student" : True,
    "courses" : ["python", "java", "c++"],
    "address" : {
        "street" : "123 Main St",
        "city" : "Anytown",
        "state" : "CA"
    },
    "grades" : {
        "math" : 90.6,
        "science" : 85,
        "english" : 88
    },
}

# print(info["name"])
# print(info["courses"][1])
# print(info["address"]["city"]) 

# info["name"] = "thakur sadgyan"
# info["surname"] = "singh"

# # print(info("courses[0]"))  # This line has a syntax error, should be info["courses"][0]
# print(info["courses"][0]) # Corrected line to access the first course
# print(info["grades"]["science"])  # Accessing the science grade

print(info.values())  # This will print all the keys in the dictionary

