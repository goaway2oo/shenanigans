# # # name="ram"
# # # age=30
# # # location="kathmandu"

# # # det="My name is {0} am {1} years old, I live in {2}".format(name,age,location)
# # # det2=f"my name is {name}, i am {age} years old, I live in {location}"

# # # escape characters : \n , \t

# # # strl="hello \n world \t i am \t learning python"
# # # print(strl)

# # #wap to check prime number between specific case
# # a=int(input("Enter your lower range: "))
# # b=int(input("Enter your higher range: "))
# # counter=0
# # for j in range (a,b):
# #     num=j 
# #     is_prime=True
# #     for i in range(2,num):
# #         if num%i==0:
# #             is_prime=False
# #             break
# #     if is_prime:
# #         print(num)
#         counter=counter+1
# print(f"Number of prime numbers found {counter}")        

# wap to check armstrong number between specific case
a=int(input("Enter your lower range: "))
b=int(input("Enter your higher range: "))
counter=0
for j in range (a,b):
    num=j
    n=len(str(num))
    temp=num
    total=0
    while temp>0:
        last_digit=temp%10
        total=total+last_digit**n
        temp=temp//10
    if total==num:
        counter=counter+1
        print(num)
print(f"Number of armstrong numbers found {counter}")
