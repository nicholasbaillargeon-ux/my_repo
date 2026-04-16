from bank_account import BankAccount #import class bank account from the file

#This creates an object account 1, with a pin number, and starting balance of 10000
account1 = BankAccount("123454", 10000)
print(account1) #calls the string from the other file, "Has the balance..."

account1.deposit(5000) #adds money to the account
print(account1)
balance = account1.get_balance() #method is returning the value
print(balance)

account2 = BankAccount("676767", 2000)
print(account2)

account2.withdraw(1000)
print(account2)

