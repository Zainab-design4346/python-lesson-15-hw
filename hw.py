
def cal(amt):
    return amt - price


amount=int(input("Enter the amount you have given to the shopkeeper: "))
price = int(input("Enter the price: "))
c = cal(amount)
print("Due amount:", c)