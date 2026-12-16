items = []
count = int(input("Enter number of items: "))

for i in range(count):
    value = input("Enter item: ")
    if value.isdigit():
        items.append(int(value))
    else:
        items.append(value)

frequency = {}

for item in items:
    if item in frequency:
        frequency[item] += 1
    else:
        frequency[item] = 1

print("List:", items)
print("Frequency:", frequency)