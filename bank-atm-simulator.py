balance = 10000

while True:
    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Current Balance: Rs.", balance)

    elif choice == "2":
        amount = float(input("Enter deposit amount: Rs. "))
        balance += amount
        print("Amount deposited successfully.")
        print("Updated Balance: Rs.", balance)

    elif choice == "3":
        amount = float(input("Enter withdrawal amount: Rs. "))

        if amount <= balance:
            balance -= amount
            print("Amount withdrawn successfully.")
            print("Remaining Balance: Rs.", balance)
        else:
            print("Insufficient balance.")

    elif choice == "4":
        print("Thank you for using the ATM.")
        break

    else:
        print("Invalid choice. Please try again.")