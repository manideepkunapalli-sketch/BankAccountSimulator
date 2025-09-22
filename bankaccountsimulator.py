    # Bank Account Simulator Project
# My goal: create a simple program that allows creating accounts,
# depositing, withdrawing, and checking balance.
# I am using Object-Oriented Programming (OOP) in Python.
class BankAccount :
#building a constructor for bank account simulator
    def __init__(self,account_number,name,balance=0):# __init__ it runs autometically when you call it
        self.account_number=account_number # unique number for each account
        self.name=name# account holder name
        self.balance=balance # initial deposit (default is 0)
        #storing all the transaction history
        self.transactions=[]
    #for account to be active we should deposit some amount
    # Step 2: Define deposit method
    def deposit_amount(self,amount):
        if amount>0 : # only allow positive deposits
            self.balance+=amount 
            self.transactions.append(f"deposit{amount}")# save to history
        else:
            print("invalid input,enter the correct amount")
       # Step 3: Define withdraw method
    def with_draw(self,amount):
        # Withdraw only if amount is positive and less than or equal to balance
        if 0<amount <= self.balance :
            self.balance-=amount
        else:
            print("insufficient bank balance")
            # Step 4: Display account details
    def display(self):
        print(f"account number :{self.account_number},name :{self.name},balance :{self.balance}")
# Step 5: Use a dictionary to store multiple accounts
# Key = account number, Value = BankAccount object
accounts={}
# Function to create a new account
def create_account():
    
    acc_num=int(input("enter new account number:"))
    
    if acc_num in accounts:# check if already exists
        print("account already exists!")
        return
    name=input("enter the accound holder name :")
    balance=float(input("enter initial deposit:"))
    # Create BankAccount object and store it in dictionary
    accounts[acc_num]=BankAccount(acc_num,name,balance)
    print("account created sccessfully!")
    # Function to access an existing account
def access_account():
    acc_num=int(input("enter your account number"))
    if acc_num not in accounts:# check if account exists
        print("account not found")
        return
    account=accounts[acc_num] # get the BankAccount object
    # Menu inside account
    while True:
        print("\n1.deposit\n2.withdraw\n3.checkbalance\n4.exit")
        choice=int(input("choose option"))
        if choice==1 :
            amt=float(input("enter amount to deposit"))
            account.deposit_amount(amt)
        elif choice ==2:
            amt=float(input("enter the amount to withdraw"))
            account.with_draw(amt)
        elif choice == 3:
            account.display()
        elif choice == 4 :
            break
        else:
            print("invalid choice")
# Step 6: Main program loop
# Keeps running until user chooses to exit
while True :
    print("\n==Bank Simulator==")
    print("1.create account")
    print("2.access account")
    print("3.exit")
    choice = int(input("enter choice;"))
    if choice == 1:
        create_account()
    elif choice ==2:
        access_account()
    elif choice ==3:
        print("thank you for using bank simulator!")
        break
    else:
        print("invalid choice,try again")


         
