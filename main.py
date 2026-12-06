#expense tracker
expenses=[] #list of expenses in form of dictionary

print("welcome to the expense tracker!")

while True:
    print("===MENU===")
    print("1. Add expense")
    print("2. View expenses")
    print("3.View total expenses")
    print("4. Exit")

    choice=int(input("enter your choice:"))
    #add expense
    if (choice==1):
        date=input("enter the date:")
        category=input("enter category(food,grocery,fashion,miscalleneous,travel etc):")
        description=input("give a bit more details:")
        amount=float(input("enter the amount:"))

        expense={
            "date":date,
            "category":category,
            "description":description,
            "amount":amount
        }

        expenses.append(expense)
        print("\n expense is added successfully!")


#2. view all expenses
    elif (choice==2):
        if (len(expenses)==0):
            print("no expenses added")
        else:
            print("===ALL EXPENSES===")
            for expense in expenses:
                print(f"date:{expense['date']}, category:{expense['category']}, description:{expense['description']}, amount:{expense['amount']}")


#3. view total expenses
    elif (choice==3):
        total=0
        for expense in expenses:
            total=total+expense["amount"]
        print(f"total expenses:{total}")

#4. exit 

    elif (choice==4):
        print("thanyou for using the expense tracker!")
        break

    else:
        print("invalid choice! please try again.")



    
