from utils import balance

def withdraw_amt():
    global balance
    print(f"Available Balance: ₹{balance}")

    if balance == 0:
        print("Not enough funds. Your account just said ‘kal aana’ 😄")
    else :
        amt=int(input("Enter the amount to withdraw: ₹"))
        if amt <= balance:
            balance = balance - amt
            print(f"{amt} is withdrawn.")
            print(f"Available Balance: ₹{balance}")
        else: 
            print("Insufficient balance...")
