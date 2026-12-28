# Movie Ticket Booking: Select movie, ticket quantity and seat category; calculate the total amount.
movie=input("select movie:")
ticket=int(input("Enter no. of tickets:"))
seat=input("Enter seat category:")
price=int(input("Enter ticket price:"))
print("Movie name:",movie)
print("ticket quantity:",ticket)
print("seat category:",seat)
print("Total Amount:",price*ticket)