from utils import balance
def avl_balance():
    global balance
    if balance == 0:
        print(f"Balance = ₹{balance}, Your account says: Isiliye Ladki nahi mill rahi 😌.\n")
    else:
        print(f"Available balance: ₹{balance}")
        