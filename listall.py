elements = input("Enter numbers separated by spaces: ").split()

sample_tuple = tuple(float(value) for value in elements)

total = sum(sample_tuple)
average = total / len(sample_tuple) if sample_tuple else 0

print("Tuple:", sample_tuple)
print("Sum:", total)
print("Average:", average)
 