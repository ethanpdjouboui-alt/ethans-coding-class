snack_name = "chips"
price      = 1.50
quantity   =10
is_available =  True

print("Snack", snack_name)
print("Price: $", price)
print("In Stock:",quantity )
print("Available?", is_available)

print(type(snack_name))
print(type(price))
print(type(quantity))
print(type(is_available))


#PART 2 - ARITHMETHIC OPERATORS

total = price*quantity
print("Total Value; $", total)
print("Sale prie: $", price - 0.25)
print("Double stock:", quantity * 2)


#PART 3
print("Is price under $27", price < 2)
print("More than 5 in stock?", quantity > 5)
print("Is price exactly $1.50?", price == 1.50)



#PART 4
shop_name = "Quick" + " " + "Bites"
print('shop name;', shop_name)
print("letter in snack name:", len(snack_name))
print('first letter:', snack_name[0])



#PART5 
price_a = 1.50
price_b = 3.00
print("before:", price_a, "and", price_b)

temp = price_a
price_a = price_b
price_b = temp

print("after:", price_a, "and", price_b)