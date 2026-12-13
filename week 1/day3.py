# # # # # # # # # print("start of the program")

# # # # # # # # # if True:
# # # # # # # # #     print("this is inside if block")

# # # # # # # # # print("Termination of the program")

# # # # # # # # # print("start of program")

# # # # # # # # # if False:
# # # # # # # # #     print("this is inside if block")

# # # # # # # # # print("Termination of the program")

# # # # # # # # # print("start of the program")

# # # # # # # # # if 10:
# # # # # # # # #     print("this is inside of if block")

# # # # # # # # # print("Termination of the program")

# # # # # # # # # if False:
# # # # # # # # #     print("hello world")

# # # # # # # # # if False:
# # # # # # # # #     print("This is if block")

# # # # # # # # # else:
# # # # # # # # #     print("this is else block")


# # # # # # # # num=int(input("Enter The Number :"))
# # # # # # # # if num%2==0:
# # # # # # # #     print(f'(num) is Even Number')
# # # # # # # # else:
# # # # # # # #     print(f'(num) is Odd Number')


# # # # # # # num=int(input("Enter The Number :"))

# # # # # # # if num>0:
# # # # # # #     print(f'(num) is postive')

# # # # # # # elif num==0:
# # # # # # #     print(f"(num) ==0")

# # # # # # # else:
# # # # # # #     print(f'(num) is negative')

# # # # # # num1=int(input("Enter The NUmber 1 :"))
# # # # # # num2=int(input("Enter the number 2 :"))
# # # # # # op=input("Enter The operation : +, -, /, ' : ")

# # # # # # if op=="+":
# # # # # #     print(f' {num1} + {num2} = {num1+num2}')

# # # # # # elif op=="-":
# # # # # #     print(f' {num1} - {num2} = {num1-num2}')

# # # # # # elif op=="*":
# # # # # #     print(f'{num1} x {num2} = {num1 * num2}')

# # # # # # elif op=="/":
# # # # # #     print(f'{num1} / {num2} = {num1/num2}')

# # # # # # else:
# # # # # #     print("Invaid Operator")

# # # # # print('''
# # # # #     1) Area of a Circle
# # # # #     2) Area of Rectangle
# # # # #     3) Area of square
# # # # # ''')

# # # # # choice = input("Enter The Choice : ")

# # # # # if choice == '1':
# # # # #     r = float(input("Enter The Radius : "))
# # # # #     area = 3.14 * r * r
# # # # #     print(f'radius {r} cm = {area} m^2')


# # # # # elif choice == "2":
# # # # #     l = float(input("Enter The Lengh in meter : "))
# # # # #     b = float(input("Enter The Breadth in meter : "))
# # # # #     area = l * b
# # # # #     print(f'length {l} meter , breadth : {b} meter = {area} m^2')


# # # # # elif choice == "3":
# # # # #     l = float(input("Enter The side in meter : "))
# # # # #     area = l * l
# # # # #     print(f'length {l} meter = {area} m^2')


# # # # # else:
# # # # #     print("invalid input")

# # # # num1 = int(input("Enter first integer: "))
# # # # num2 = int(input("Enter second integer: "))

# # # # if num1 == num2:
# # # #     print("Equal")

# # # # else:
# # # #     print("Not equal")


# # a1 = int(input("Enter The Angle 1 : "))
# # a2 = int(input("Enter The Angle 2 : "))
# # a3 = int(input("Enter The Angle 3 : "))

# # if a1 + a2 + a3 == 180 and a1 > 0 and a2 > 0 and a3 > 0:
# #     print(f'{a1} , {a2} , {a3} forms a Trangle')

# # else:
# #     print(f'{a1} , {a2} , {a3} Not Forms a Trangle')

# year=int(input("Enter The Year :"))

# con1=year %400 ==0
# con2=year %100 ==0 and year %400 !=0
# con3=year %4==0 and year  % 100 !=0

# if con1 or con2 or con3:
#     print(f'{year} is leap year')

# else:
#     print (f'{year} is not a leap year')

