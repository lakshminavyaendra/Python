Quantity=int(input('Enter no. of Quantity:'))
price=int(input("Enter price of the product:"))
dis=int(input("Enter discount value:"))
#gst=int(input("Enter gst of the product:"))
q1=Quantity*price
discount_percent=q1*dis/100
total_price=q1-discount_percent
print(total_price)
