product = input("enter producr name : " )
price = float(input("enter price : " ))
discount_amount = 0.2 * price

gross_price = price - discount_amount
tax_amount = 0.13 * gross_price
Net_price = gross_price + tax_amount

print("***********************************")
print("product name:", product)
print("discount amount:", discount_amount)
print("Gross price:", gross_price)
print("tax amount:", tax_amount)
print("net price:", Net_price)
