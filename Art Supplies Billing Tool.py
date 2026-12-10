def greet_customer():
    print("Welcome to the Art Supplies store!")
    print("Get your colours, paint brushes and paper here!")

greet_customer()

price_per_item= float(input("Enter the price of art item in dollars:"))
items_bought= int(input("Enter the number of art supplies that you've bought:"))

def calculate_total(price, items):
    total = price * items_bought
    return total

total_cost = round(total_cost, 2)
print ("Total Cost:", rounded_total)

amount_paid= float(input("Enter the amount paid by the customer:"))

def calculate_change(paid,total):
    change= paid - total
    return change 

chnage_due = calculate_change(amount_paid, rounded_total)
rounded_change= round(chnage_due, 2)

def thank_you_message(items):
    if items >5:
        return "Great choice! You have picked a A LOT of supplies for your project, have fun creating!"
    else:
        return " Thanks for shopping at our Art Supplies Store! Have fun creating!"

closing_message= thank_you_message(items_bought)

print("")
print(" ==== ART SUPPLIES BILL ==== ")
print("Price Per Item:", price_per_item)
print("Items Bought:", items_bought)
print("Total Cost:", rounded_total)
print("Amount Paid:", amount_paid)
print("Chnage Due:", rounded_change)
print("closing_message")
print(" ============================== ")