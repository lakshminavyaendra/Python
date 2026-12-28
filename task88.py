#Shopping Billing System: Accept multiple product prices and quantities; calculate subtotal, discount 
# and final bill.
dict1={}
subtotal=0
for i in range(2):
    a=input("Enter item:")
    b=int(input("Enter price:"))
    c=int(input("Enter quantity:"))
    dict1[a]=b
    subtotal +=b*c
print("Items and Prices:",dict1)
print("Subtoal:",subtotal)
dis_percent=int(input("Enter discount:"))
discount=subtotal*dis_percent/100
gtotal=subtotal-discount
print("Discount:",dis_percent)
print("Final Bill:",gtotal)