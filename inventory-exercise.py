inventory = {
    "rice": 50,
    "oil": 30,
    "tea": 20,
    "sugar": 15,
    "pasta": 40
}

print("Initial Inventory:", inventory)

remove_item = input("Enter product to remove: ").lower()
if remove_item in inventory:
    del inventory[remove_item]
    print("Removed successfully.")
else:
    print("Product not found.")

add_item = input("Enter product to add: ").lower()
add_count = int(input("Enter quantity to add: "))
if add_item in inventory:
    inventory[add_item] += add_count
else:
    inventory[add_item] = add_count
print("Added successfully.")

decrease_item = input("Enter product to decrease: ").lower()
if decrease_item in inventory:
    decrease_count = int(input("Enter quantity to decrease: "))
    if decrease_count <= inventory[decrease_item]:
        inventory[decrease_item] -= decrease_count
        if inventory[decrease_item] == 0:
            del inventory[decrease_item]
            print("Product quantity became 0 and was removed.")
        else:
            print("Decreased successfully.")
    else:
        print("Not enough quantity in stock.")
else:
    print("Product not found.")

print("Updated Inventory:", inventory)

search_item = input("Enter product to search: ").lower()
if search_item in inventory:
    print("Product exists. Quantity:", inventory[search_item])
else:
    print("Product does not exist.")
    
print("Updated Inventory:", inventory)
