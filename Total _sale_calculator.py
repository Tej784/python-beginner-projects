product = input("Enter the product name: ")
quantity = int(input("Enter the quantity sold: "))
price_per_unit = float(input("Enter the price per unit: "))

total_sales = quantity * price_per_unit

print("product:", product)
print("total sales:", total_sales)

received_amount = int(input("Enter the amount received from the customer: "))
print(".................................")
change = received_amount - total_sales
print("change to be returned:", change)
