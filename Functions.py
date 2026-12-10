def greet_customer():
    print("Welcome to the Lemonade stand!")
    print("Come and  enjoy some fresh lemonade!")

greet_customer()

price_per_cups_sold= float(input("Enter the price of cups in dollars"))
cups_sold= int(input("Enter the number of cups sold:"))

def calculate_total(price,cups):
    total= price * cups
    return total

total_cost= calculate_total(price_per_cups_sold, cups_sold)

rounded_total= round(total_cost, 2)
print("Total Cost:", rounded_total)

amount_paid= float(input("Enter the amount paid by customer:"))

def calculate_change(paid, total):
    change= paid - total
    return change

change_due = calculate_change(amount_paid, rounded_total)
rounded_total = round(change_due, 2)

def thank_you_message(cups):
    if cups >= 5:
        return "Wow, big order! Thank you so much for your support!"
    else:
        return "Thank you for shopping at our lemonade stand!"

closing_message = thank_you_message(cups_sold)

print("")
print(" ==== LEMONADE STAND RECIEPT ====")
print("Price Per Cup:", price_per_cups_sold)
print("Cups Sold:", cups_sold)
print("Total Cost:", rounded_total)
print("Amount Paid:", amount_paid)
print("Chnage Due:", change_due)
print(closing_message)
print(" ============================== ")