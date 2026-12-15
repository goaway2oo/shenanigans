# text="hello123aeiou 22334"
# counter=0

# for item in text:
#     if item in "1234567890":
#         counter=counter + 1
# print(counter)

# string="ABCD"
# print(string[-1])
# print(string[-2])
# print(string[-3])
# print(string[-4])

# string="ABCD"
# for i in range(4):
#     print(string[i])

# string = "MADAM"
# p = False

# for i in range(len(string) // 2 + 1):
#     if string[i] == string[-(i + 1)]:
#         p = True

# if p:
#     print("palindrome")
# else:
#     print("Not Palindrome ")

# num= int(input("Enter a number: "))
# fact=1
# for i in range(1, num + 1):
#     fact = fact * i

string=input("Enter the Text: ")
is_palindrome=True

for i in range(len(string) // 2+1):
    if string[i] != string[len(string)-i - 1]:
        is_palindrome=False
        break

if is_palindrome:
    print("The text is a palindrome.")
else:
    print("The text is not a palindrome.")
