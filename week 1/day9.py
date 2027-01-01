# s="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# print(s)
# # print(s[0:5])  # Prints first 5 characters
# # print(s[5:10])  # Prints characters 6 to 10
# # print(s[22:26])  # Prints characters 11 to 15
# # print(s[0:26:5])  # Prints every 5th character from the string
# # print(s[::2])  # Prints every 2nd character from the string
# # print(s[:])
# print(s[5:0:-1])# Prints the string in reverse order

location=input("Enter your location: ")
pos=location.index(" ,")

place=location[:pos]
district=location[pos+1:]
print(f'Place: {place}, District: {district}')
