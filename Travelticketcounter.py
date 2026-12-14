traveler_name = "Arthur"
destination = "Portlouis"
ticket_price = 200
number_of_tickets = 2
is_available = True


 
# PART 1 
 

print("Traveler_Name:", traveler_name)
print("Destination:", destination)
print("Ticket Price: Rs", ticket_price)
print("Number of Tickets:", number_of_tickets)
print("Tickets Available?", is_available)
 
print(type(traveler_name))
print(type(destination))
print(type(ticket_price))
print(type(number_of_tickets))
print(type(is_available))
 
# PART 2 
 
total_cost = ticket_price * number_of_tickets
discount = 50
final_cost = total_cost - discount
 
print("\nTotal Cost: Rs", total_cost)
print("Discount: Rs", discount)
print("Final Cost: Rs", final_cost)
 
print("Double Ticket Price: Rs", ticket_price * 2)
print("Ticket Price After Rs50 Increase: Rs", ticket_price + 50)
print("Half Ticket Price: Rs", ticket_price / 2)
 
# PART 3
 
print("\nIs ticket price under Rs1000?", ticket_price < 1000)
print("Are more than 2 tickets booked?", number_of_tickets > 2)
print("Is destination portlouis?", destination == "portlouis")
print("Is final cost more than Rs2000?", final_cost > 2000)
 
# PART   4
 
travel_message = traveler_name + " is travelling to " + destination + "."
print("\nTravel Message:", travel_message)
 
print("Destination in uppercase:", destination.upper())
print("Passenger name in lowercase:", traveler_name.lower())
print("First letter of destination:", destination[0])
print("Length of passenger name:", len(traveler_name))
 
 
# FINAL SUMMARY
 
print("\n================================")
print("TRAVEL TICKET SUMMARY")
print("================================")
print("Passenger:", traveler_name)
print("Destination:", destination)
print("Tickets Booked:", number_of_tickets)
print("Final Amount to Pay: Rs", final_cost)
print("Booking Confirmed?", is_available)



#SAPING VALUES
price_M = 200
price_E = 300


print("before:",price_M, "and", price_E)

temp = price_M
price_M = price_E
price_E = temp

print("after:", price_M,"and", price_E)



