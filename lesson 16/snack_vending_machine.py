# snack vending machine

#PART 1: A function that works out the change and sends it back with return
def calculate_change(paid,price):
    change = paid - price
    return change

#PART 2: Set the snack price and greet the customer
snack_price = 25
print("===== SNACK VENDING MACHINE =====")
print(f"This snack costs {snack_price} units. ")
print("Accepted coins : 1, 5, 10, 25\n")

total_inserted = 0
coins_inserted = 0

#PART 3: Keep accepting coins until enough money is inserted
while True:
    coin = int(input("Insert a coin f(1, 5, 10, 25):"))
    
    
    #PART 4: Reject any coin that isnt a valid value.
    if coin != 1 and coin!= 5 and coin != 10 and coin!= 25:
        print("Invalid coin. Try again.")
        continue
    
    total_inserted += coin
    coins_inserted += 1
    print(f"Inserted {coin}. Total so far: {total_inserted}\n")
    
    if total_inserted >= snack_price:
        print("Enogh money inserted\n")
        break
    
change_due = calculate_change(total_inserted, snack_price)

print("Dispensing your snack...")

if change_due == 0:
    pass
else:
    print(f"Here is your change: {change_due} units")
    
print("\n===== PURCHASE SUMMARY =====")
print("Snack price: ", snack_price)
