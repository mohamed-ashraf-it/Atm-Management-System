balance = 1000
while True: 
 print("===== Atm =====")
 print("1- Chek balance")
 print("2- Depost")
 print("3- withdraw")
 print("4- Exit")
 choice = input ("Enter Your choice: ")
 if choice == "1":
     print(balance)
 elif choice == "2":
     amount =int (input("Enter deposit amount: "))
     balance = balance + amount
     print(balance)
 elif choice == "3":
     amount = int (input(" Enter withdraw amount:"))
     if amount > balance:
         print ("Insufficient Balance! ")
     else:
      balance -= amount 
      print (balance)   
 elif choice == "4":
    print("Goodbye! ")
 break     