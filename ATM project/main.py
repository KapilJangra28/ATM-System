from avl_bal import avl_balance
from withdraw import withdraw_amt
from deposit import deposit_amt
from statement import acc_statement

def atm():
    while True:
        print("Select your preferred banking service to proceed.")
        print("\n1 Show available balance:")
        print("\n2 Withdraw:")
        print("\n3 Deposit:")
        print("\n4 Account statement:")
        print("\n5 Exit.\n")
        
        choice = input("Enter choice:")        

        if choice.isdigit():
            choice = int(choice)
            if choice == 1:
                avl_balance()
            elif choice == 2:
                withdraw_amt()            
            elif choice == 3:
                deposit_amt()
            elif choice == 4:
                acc_statement()
            elif choice == 5:
                print("Thank You😘")
                break
            else:
                print("Oops! That doesn’t seem like a valid choice. Please try again.")
        else: print("Invalid entry detected. Please re-enter your choice.")

atm()       