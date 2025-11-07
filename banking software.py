balance=0
while True:
 print("\n===Simple Bank App===")
 print("1. Deposit: ")
 print("2. Withdraw: ")
 print("3. Check Balance: ")
 print("4. Exit: ")
 choice=input("Choose An Option From (1-4): ")
 if choice=="1":
     amount=float(input("Enter Amount To Deposit: "))
     balance+=amount
     print(f"deposited amount ${amount:.2f}")
 elif choice=="2":
     amount=float(input("Enter Amount To Withdraw: "))
     if(amount>balance):
         print("!Not Enough Balance")
     else:
         balance-=amount
         print(f"Withdrawn Amount: ${amount:.2f}")
 elif choice=="3":
     print(f"My Balance Is: ${balance:.2f}")
 elif choice=="4":
     print(f"Thank You For Using Our App")
 else:
     print("Invalid Choice")
       
