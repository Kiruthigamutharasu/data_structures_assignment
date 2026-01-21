
#Task 1 : Product Collections (Lists & Tuples)


# 1. List of products
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer", "Webcam"]

# 2. Tuple for one product
sample_product = ("Laptop", 55000, "Electronics")

# 3. Print 2nd and last product
print("Second product:", products[1])
print("Last product:", products[-1])

# 4. Append two new products
products.append("Headphones")
products.append("USB Cable")

print("Updated products list:", products)

# Extra (optional)
# Convert tuple to list, update price, convert back
temp_list = list(sample_product)
temp_list[1] = 60000
sample_product = tuple(temp_list)

print("Updated sample product:", sample_product)
