#Step 1: Define and call greet_customer() to welcome every customer to the stand.
def greet_customer():
    print("Welcome to lemonade stand!")
    print("Fresh lemonade, made just for you!")

greet_customer()

#Step 2: Ask for the price per cup and the number of cups sold.

price_per_cup = float(input("Enter the price per cup in Dollars: "))
cups_sold = int(input("Enter the number of cups sold"))

#Step 3: Define and call calculate_total() to return the total cost using arguments.

def calculate_total(price, cups):
    total = price * cups
    return total

total_cost = calculate_total(price_per_cup, cups_sold)

#Step 4: Round the total using the built-in round() function and print it.

rounded_total = round(total_cost, 2)
print("Total Cost:", rounded_total)

amount_paid = float(input("Enter the amount paid by the custome: "))

#Step 5: Define and call calculate_change() to return the change due.

def calculate_change(paid, total):
    change = paid - total
    return change

change_due = calculate_change(amount_paid, rounded_total)
rounded_change = round(change_due, 2)

#Step 6: Define and call thank_you_message() to return a personalized closing line.

def thank_you_message(cups):
    if cups >= 5:
        return "wow, big order! thank you o much for your support!"
    else:
        return "Thanks for stopping by the stand!"

#Step 7: Print the final lemonade stand receipt with every calculated value.

closing_message = thank_you_message(cups_sold)

print("")
print("====== LEMONADE STAND RECIEPT ========")
print("Price Per Cup:", price_per_cup)
print("Cups Sold:", cups_sold)
print("Total Cost:", rounded_total)