student_data = {"id1": "Abdul", "id2":" Wassay", "id3":"Abdul","id4":"Ali" }
result = {}
for key,value in student_data.items():
    if value not in result.values():
        result[key] = value
print(result)
student_data["id2"] = "Hello"
print(student_data)
student_data["id5"] = "How"
print(student_data)