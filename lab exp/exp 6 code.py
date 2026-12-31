
prices = [100, 200, 150, 50]
quantities = [2, 1, 3, 2]

discount_rate = 10
tax_rate = 5

total = sum(p * q for p, q in zip(prices, quantities))

discount = total * discount_rate / 100

discounted_price = total - discount

tax = discounted_price * tax_rate / 100

final_cost = discounted_price + tax

print("Total Price:", total)
print("Discount:", discount)
print("Tax:", tax)
print("Final Cost:", final_cost)
