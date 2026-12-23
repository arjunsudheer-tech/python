class BankAccount:
  def __init__(self,account_holder,account_number,balance):
    self.account_holder = account_holder
    self._account_number = account_number
    self.__balance = balance

    if balance >= 0:
        self.__balance = balance
    else:
        self.__balance = 0
        print("Invalid initial balance. Starting at zero.")

  def get_balance(self):
    return self.__balance

  def get_account_number(self):
    return self._account_number

  def set_balance(self,new_balance):
    if new_balance >= 0:
      self.__balance = new_balance
    else:
      print('Invalid balance! Balance cannot be negative.')


  def deposit(self,amount):
    if amount > 0:
      self.__balance += amount
      print(f'Rs {amount} deposited successfully')
    else:
      print("Deposit amount must be greater than zero.")

  def withdraw(self,amount):
    if amount > 0:
      if amount <= self.__balance:
        self.__balance -= amount
        print(f'Rs {amount} withdrawn successfully')
      else:
        print('Insufficient balance!')
    else:
      print('Withdrawal amount must be greater than zero.')


account = BankAccount('Arjun',12345,10000)

print("Account holder:", account.account_holder)
print("Account number:", account.get_account_number())
print("Initial balance:", account.get_balance())

account.deposit(5000)
print("Balance:", account.get_balance())

account.withdraw(3000)
print("Balance:", account.get_balance())

account.withdraw(20000)

account.set_balance(-5000)

print("Final balance:", account.get_balance())