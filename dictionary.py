dictionary = {"subjects": ["maths", "english", "python", "uhv", "sa"]}

for subject in dictionary["subjects"]:
    print(subject)

numbers = {"math": 85, "science": 90, "english": 80}

total = sum(numbers.values())
average = total / len(numbers)

print("Sum:", total)
print("Average:", average)

dictionary = {"name": "Alex", "age": 20, "city": "London"}

key = input("Enter key to search: ")

if key in dictionary:
    print("Key found:", key)
    print("Value:", dictionary[key])
else:
    print("Key not found")

    