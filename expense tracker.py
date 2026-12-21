expenses = [] 
monthly_budget = 10000 

while True: 
    print("\n****PERSONAL EXPENSE TRACKER****")     
    print("PLEASE SELECT A CHOICE") 
    print("1. Add expense") 
    print("2. View expense") 
    print("3. Total expense") 
    print("4. Exit") 
    
    choice = input("Please enter a choice (1-4): ") 
    
    if choice == "1": 
        expense_name = input("Add expense name: ") 
        amount = float(input("Add expense amount: ")) 
        expenses.append([expense_name, amount]) 
        print("EXPENSE ADDED SUCCESSFULLY!") 
        
    elif choice == "2": 
        if len(expenses) == 0: 
            print("No expense was added yet.") 
        else: 
            for expense in expenses:
                print(f"Name: {expense[0]}, Amount: RS. {expense[1]}")
                
    elif choice == "3": 
        total = 0 
        for expense in expenses: 
            total = total + expense[1] 
        print("Your total EXPENSE is RS. ", total) 
        print("Monthly remaining budget is RS. ", monthly_budget - total) 
        
    elif choice == "4": 
        print("THANK YOU for using gexton tracker!") 
        break 
        
    else: 
        print("Invalid choice, kindly try again.")
