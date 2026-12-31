import time
import sys

def typing(text):
     for char in text:
          print(char, end="", flush=True)
          time.sleep(0.01)
     print()

typing("===== Welcome to ATM =====")

#Set password
typing("===== Please Create Your Password =====")
while True:
          
          typing("Set Password:")
          PIN = input()
          if len(PIN) == 4 and PIN.isdigit():
               typing("Your Password Has Been Created!")
               break
          else:
               typing("Invalid Password")
               typing("Please Enter 4-Digit Password")
#Login
Access = 3
while True:   
          typing("Please Enter Your Password:")
          P1 = input()
          if P1 == PIN:
               typing("Welcome To Your Account")
               break
          while Access > 0:
               Access -= 1
               if Access > 0: 
                    typing("Wrong Password")
                    typing(f"Attempts Remaining {Access}")
                    typing("Enter Password Again:")
                    P2 = input()
               else:
                    typing("Your Account Has Been Blocked")
                    sys.exit()
#Services        
Balance = 10000
while True:                                
          typing("================\n")
          typing("Services: ")
          typing("Withdraw: 1 ")
          typing("Deposit: 2 ")
          typing("Balance: 3")
          typing("Exit: 4")
          typing("\n================")
          C = int(input())
          if C == 1:
               typing("================")
               typing("Withdraw: ")
               X = int(input())
               typing("================")
               typing(f"Your Balance = ${Balance-X}")
               Balance = Balance - X
               typing("Withdraw Seccessful")
          elif C == 2:
               typing("================")
               typing("Deposit: ")
               Y = int(input())
               typing("================")
               typing(f"Your Balance = ${Balance+Y}")
               Balance = Balance + Y
               typing("Deposit Seccessful")
          elif C == 3:
               typing("================")
               typing(f"Your Balance = ${Balance}")
          elif C == 4:
               typing("================")
               typing("Goodby!")
               sys.exit()
          else:
               typing("================")
               typing("Invalid Choice!")
               typing("================")
               sys.exit()