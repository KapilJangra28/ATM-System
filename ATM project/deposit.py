from utils import balance

def deposit_amt():
    global balance

    amt = int(input("Please insert the amount you wish to deposit: ₹"))
    balance = balance + amt

    print("Amount received successfully. Thank you for your deposit.")
    print("Available Balance: ₹", balance)