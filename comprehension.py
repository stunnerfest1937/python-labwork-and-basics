student = {"name": "Aarav", "age": 18}
print(student)

# Update an existing value
student["age"] = 20
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
dict3 = {"e": 5, "f": 6}

merged = {**dict1, **dict2, **dict3}
print(merged)
print(student)

# Find the student with the most marks
student_marks = {"Aarav": 85, "Sita": 92, "Ravi": 78}
student_with_most_marks = max(student_marks, key=student_marks.get)
print(student_with_most_marks, student_marks[student_with_most_marks])

# Remove duplicate values while preserving the original order
values = [10, 20, 10, 30, 20, 40]
unique_values = list(dict.fromkeys(values))
print("Unique values:", unique_values)

# Find keys that are present in all dictionaries
common_keys = dict1.keys() & dict2.keys() & dict3.keys()
print("Common keys:", common_keys)

