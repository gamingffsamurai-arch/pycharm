#withdrawal using nested if

balance=10000
amount=int(input("Enter the withdraw amonut: "))
if amount<=balance:
    if amount>0:
        print("Withdraw Succesfull")
    else:
        print("Incorrect amount")
else:
    print("Insufficient balance")
