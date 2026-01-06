import time #delays the print

print("===============================================================================================================")
print("Welcome to Pen's Vending Machine!")
print("===============================================================================================================")

balance = 0 #variable to store user's balance


items = {"A1":{"name":'Water', "price": 1.00, 'stock': 10},
         "A2":{"name":'skyflakes', "price": 0.59, 'stock': 4},
         "A3":{"name":'Piatos', "price": 1.89, 'stock': 3},
         "A4":{"name":'Nova', "price": 2.29, 'stock': 4},
         "A5":{"name":'Chuckie', "price": 1.99, 'stock': 5},
         "B1":{"name":'Sprite', "price": 1.49, 'stock': 3},
         "B2":{"name":'takis', "price": 4.00, 'stock': 1},
         "B3":{"name":'doritos', "price": 3.39, 'stock': 2},
         "B4":{"name":'Coca-cola', "price": 1.49, 'stock': 3},
         "B5":{"name":'Vitamilk', "price": 2.00, 'stock': 3}
         }  #dictionary that stores all vending machine items information

def items_items(): #function that displays the menu

    print("The menu will be shown below this message")

    for product_code, info in items.items():

        item_name = info["name"]
        item_price = info["price"]
        item_stocks = info["stock"]

        print(f"Code: {product_code} | Item: {item_name:9} | Price: ${item_price:.2f} | Stocks: {item_stocks}") #prints item information

def money(): #function where you put money to your balance
   global balance
   print("----------------------------------------------------------------------------------------------------------")  
   money_entered = float(input("Insert money please (0.25-100 aed): "))

   if 0.25 <= money_entered <= 100: #checks if money is valid
        balance += money_entered #adds money to the balance
        print(f"Your Balance is {balance} AED")
   else:
        print("Invalid amount please enter amount between 0.25 and 100 AED.")

def choose_items(): #function that is where you purchase items
    global balance #use global balance variable

    while True:
        print("\nAvailable items:")
        for product_code, item in items.items():
            item_name = item['name']
            item_price = item['price']
            item_stocks = item['stock']
            print(f"Code: {product_code} | Item: {item_name:9} | Price: ${item_price:.2f} | Stocks: {item_stocks}")

        choice = input("Enter Item code or type X to EXIT: ").strip().upper() # strip() removes unwanted spaces and upper turns any input to uppercase

        if choice == 'X': #exit the vending machine and refunds the money
            print(f"\nYour money {balance:.2f} AED has been refunded")
            balance = 0
            print("Thank you for using Pen's Vending Machine!")
            break

        if choice not in items: #check if the product code is valid
            print("Invalid item code.")
            continue

        item = items[choice] 

        if item["stock"] <= 0: #checks if the item is out of stock
            print("Sorry, this item is out of stock.")
            continue

        if balance < item["price"]: #checks if the balance is enough to buy the item
            needed = item["price"] - balance
            print(f"\nInsufficient balance. You need {needed:.2f} AED more.")

            print("A - Insert more money") 
            print("B - Cancel and choose another item")
            print("X - Exit and refund")

            option = input("Choose an option (A/B/X): ").strip().upper()

            if option == 'A':
                money() #goes back to money function to insert money
            elif option == 'B': 
                continue #chooses another item
            elif option == 'X': #exits and refunds
                print(f"\nRefunding remaining balance: {balance:.2f} AED")
                balance = 0
                print("Thank you for using Pen's Vending Machine!")
                break
            else:
                print("Invalid option.")
            continue

        #deducts price and reduces the stock when you buy an item
        balance -= item["price"] 
        item["stock"] -= 1 
        print("Processing order...") 
        time.sleep(3) #delays the print
        print(f"\nYou purchased {item['name']}")
        print("Thank you for purchasing")
        print(f"Remaining balance: {balance:.2f} AED")
        
        while True:  #asks if the user wants to buy again
            yes_no = input("Do you want to buy another item? (Y/N): ").strip().lower() #strip() removes unwanted spaces lower() makes or converts the input all lowercase
            if yes_no == 'n':
                print("Thank you for using Pen's Vending Machine!")
                print("Have a nice day!")
                balance = 0
                time.sleep(2)
                print(f"\nRefunding remaining balance: {balance:.2f} AED")
                return  
            elif yes_no == 'y':
                break  
            else:
                print("Invalid input. Please enter 'Y' or 'N'.")


items_items() #shows menu
money() #asks the user to input money
choose_items() #buying an item