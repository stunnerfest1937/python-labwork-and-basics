list1: str = input("enter the list elements: ")
print(list1)

values = list1.split()
for i in range(len(values) - 1):
    if values[i] == values[i + 1]:
        list.remove[i+1]
        print(f"Duplicate adjacent elements: {values[i]}")


