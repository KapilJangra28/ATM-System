from utils import *
from deposit import deposit_amt
from withdraw import withdraw_amt

def acc_statement():
    global balance
    print("\n--- Account Statement ---")
    if len(transactions) == 0 : 
        print("No transactions available.")
        print("(Run deposit/withdraw to generate transactions)")
    else:
        balance += amt
        transactions.append(f"Deposited ₹{amt} | Balance: ₹{balance}")
        if amt <= balance:
            balance -= amt
            transactions.append(f"Withdrawn ₹{amt} | Balance: ₹{balance}")
        else:
            print("Insufficient balance.")
    print(f"\nAvailable Balance: ₹{balance}")