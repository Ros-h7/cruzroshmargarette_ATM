CruzBalance = 1000
CruzIsActive = True
print("------------------------------")
print("             ATM ")
print("------------------------------")
while CruzIsActive == True:
    print("\n--- MAIN MENU ---")
    print("1. View Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    CruzChoice = input("Please select (1-4): ")

    if CruzChoice == '1':
        print(f"Current Balance: ₱{CruzBalance}")

    elif CruzChoice == '2':
        CruzDeposit = int(input("Enter amount to deposit: "))
        if CruzDeposit <= 0:
            print("Error: Invalid Amount.")
        else:
            CruzBalance = CruzBalance + CruzDeposit
            print(f"Success! ₱{CruzDeposit} added.")

    elif CruzChoice == '3':
        CruzWithdraw = int(input("Enter amount to withdraw: "))
        if CruzWithdraw <= 0:
            print("Error: Invalid Amount.")
        elif CruzWithdraw < 20:
            print("Error: Minimum withdrawal amount is ₱20.")
        elif CruzWithdraw > CruzBalance:
            print("Error: Insufficient funds!")
        else:
            CruzBalance = CruzBalance - CruzWithdraw
            print(f"Success! ₱{CruzWithdraw} withdrawn.")

    elif CruzChoice == '4':
        print("Thank you!")
        quit()

    else:
        print("Invalid choice. Please try again.")


