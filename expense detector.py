# Expense Tracker Project 
expenses = [] 
print("Welcome to Expense Tracker !")

while True :
    print("===MENU===")
    print("1.Add Expense")
    print("2.View All Expenses")
    print("3. View Total Kharcha")
    print("4.Exit")

    choice = input("Please Enter your Choice : ")

    # ADD EXPENSES 

    if(choice == "1"):
        date = input("'Enter Your Date (DD/MM/YY):")
        category = input("Enter the category(FOOD / SHOPING / TRIP / MAKEUP / OTHER):")
        description = input("Enter Short Description :")
        amount = float(input("Enter The Amount :"))
        expense = {
            "date": date,
            "category": category,
            "description" : description ,
            "amount": amount,
           }
        expenses.append(expense)
        print(" \n DONE bro. Expenses is added successfully")

    # VIEW ALL EXPENSES 
    elif (choice== "2" ):
        if (len(expenses) == 0) :
            print("NO EXPENSES ADDED . FIRST  GO AND EXPENSED SOME MONEY. ")
        else : 
            print("==== YE  IT IS YOUR TOTAL EXPENSES ====")
            count = 1 
            for eachExpenses in expenses :
                print(f"expense Number{count} ->{eachExpenses['date']}, {eachExpenses['category']},{eachExpenses['description']},{eachExpenses['amount']}")
                count += 1

    # VIEW TOTAL SPENDING 
    elif(choice == "3"):
                total = 0 
                for eachExpenses in expenses :
                    total += eachExpenses["amount"]
                print(" \n TOTAL EXPENSES =", total)
    
    # 4. EXIT 
    elif(choice == "4") :
         print("thankyou for using our system ")
         break
    else :
         print("INVALID CHOICE .TRY AGAIN")