# Shri Harivansh Radhe Radhe :- 
Student1 = {"Name":"Shashank Singh",
            "Cgpa":9.2,
            "Subjects" : ["Maths","Science"],
            3.14 : "PI"}


Dict_Keys = Student1.keys()
print(f"This Is The Keys Of The Dictionary :- {Dict_Keys}")

# How Too Convert The Dictionary Into The List :- 
print(list(Dict_Keys))

# Print The Values Of The Dictionary :- 
print(Student1.values())

# Print The Pair Of The Dictionary Key And Values :- 
print(Student1.items())

# How Too Get The Dictionary Values :- 
print(Student1.keys())

print(Student1["Name"])
print(Student1.get("Cgpa2"))


Student1.update({
    "City": "Delhi"
})

print(Student1)