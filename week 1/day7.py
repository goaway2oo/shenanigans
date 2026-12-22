# # print("###### Welcome to Our ATM Machine ######")
# # Balance = 10000
# # pin="1234"

# # print(f'''
# #       1) Pin change
# #       2)Balance Check
# #       3)Amount Withdraw
# #       4)Amount Deposit
# #       5)Exit''')

# # user_c=input("Enter your choice: ")

# # if user_c=="1":
# #     print("pin change")

# # elif user_c=="2":
# #     print("Balance Check")

# # elif user_c=="3":
# #     print("Amount Withdraw")

# # elif user_c=="4":
# #     print("Amount Deposit")

# # elif user_c=="5":
# #     print("###### Thank you for using our ATM Machine ######")

# # else:
# #     print("Invalid choice")


# ##new one

# PIN="1234"
# counter=3

# while counter:
#     c_pin=input("Enter your current  pin: ")
#     if c_pin==PIN:
#         n_pin=input("Enter your new pin: ")
#         PIN=n_pin
#         print("Your pin has been changed successfully")
#         break
#     else:
#         print(f'invalid pin. You have{counter-1} attempts left') 
#         counter=counter-1


# print("###### Welcome to Our ATM Machine ######")

# balance = 10000
# pin = "1234"

# while True:
#     print("""
#       1) Pin change
#       2) Balance Check
#       3) Amount Withdraw
#       4) Amount Deposit
#       5) Exit""")

#     user_choice = input("Enter your choice: ")

#     if user_choice == "1":
#         counter = 3

#         while counter:
#             current_pin = input("Enter your current pin: ")

#             if current_pin == pin:
#                 new_pin = input("Enter your new pin: ")
#                 pin = new_pin
#                 print("Your pin has been changed successfully")
#                 break

#             counter -= 1
#             print(f"Invalid pin. You have {counter} attempts left")

#     elif user_choice == "2":
#         print(f"Your current balance is: {balance}")

#     elif user_choice == "3":
#         amount = int(input("Enter amount to withdraw: "))

#         if amount <= 0:
#             print("Please enter a positive amount")
#         elif amount > balance:
#             print("Insufficient balance")
#         else:
#             balance -= amount
#             print(f"Please collect your cash: {amount}")
#             print(f"Your remaining balance is: {balance}")

#     elif user_choice == "4":
#         amount = int(input("Enter amount to deposit: "))

#         if amount <= 0:
#             print("Please enter a positive amount")
#         else:
#             balance += amount
#             print(f"{amount} deposited successfully")
#             print(f"Your current balance is: {balance}")

#     elif user_choice == "5":
#         print("###### Thank you for using our ATM Machine ######")
#         break

#     else:
#         print("Invalid choice")


#Amount Withdrawn Logic

# balance=100000
# w_balance=int(input("Enter the amount to withdraw: "))

# if w_balance>0:
#     if w_balance<balance:
#      print(f'{w_balance} withdrawn from your account')
#      balance=balance-w_balance

#     else:
#         print("Insufficient balance")

# else:
#    print(f'invalid amount. Please enter a positive amount')
#    print(f'Your new balance is: {balance}')