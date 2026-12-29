# While_Loop
# While Loop Is used When We Don't Know The range But Condition is Know.
# i = 1
# while i <= 20:
#     print(i)
#     i = i + 1

# i = 100
# while i 
## > 0:
##     print(i)
##     i = i - 1
#
## Count the totle numbers of digit 9 
#n = 123456789
#count = 0
#while n != 0:
#    count = count +  1 
#    n = n // 10
#    print(count)
#
## Breake Statement---> breake the loop From the Current iteration 
#
## Continue Statementn ---> skip the current iteration of loop.
#for i in range(5):
#    if i % 2 == 0:
#     continue
#    print(i)
#
#i = 1
#while i < 6:
#   if i == 4:
#      break
#   print(i)
#   i = i + 1
#
#
## 
#i = 1
#while i < 6:
#   if i == 4:
#      break
#   print(i)
#   i = i + 1
#
## While_ Loop
#i = 0
#while i < 7:
#   if i == 7:
#      print(i)
#      i = i + 1

# Continue Statement
# Even Skip
# i = 1
# while i <= 5:
#    if i % 2 == 0:
#       i = i + 1
#       continue
#    print(i)
#    i = i + 1


# print all the Even numbers from this num
# n = 123456
# while n != 0:
#     Digit = n % 10 
#     if Digit % 2 == 0:
#         print(Digit)
#     n = n // 10

# # print all the odd numbers from this num
# n = 123456
# while n != 0:
#     Digit = n % 10 
#     if Digit % 2 != 0:
#         print(Digit)
#     n = n // 10

# n = 123456
# while n != 0:
#     Digit = n % 10 
#     if Digit % 2 != 0:
#         n = n // 10
#         continue
#         print(Digit)
#     n = n // 10

# Print the sum of all the even digits 
# print the sum of all the odd digits
# print the largest digit 
# print the smallest digit

# n = 123456
# even_sum = 0
# while n != 0:
#     digit = n % 10
#     if digit % 2 == 0:
#         even_sum = even_sum + digit 
#     n = n // 10 
#     print(even_sum)

#     n = 123456
# odd_sum = 0
# while n != 0:
#     digit = n % 10
#     if digit % 2 != 0:

# n = 3948023
# largest = 0 
# while n != 0:
#     digit = n % 10
#     if digit > largest:
#         largest = digit 
#         n = n // 10
    # print(largest)

# 

# Reverse the Number using While 
# 123 ---> 321
number = 123
reverse = 0 

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number = number // 10
print(reverse)

# Check Weather any number is Palindrome or not.
number = 121
reverse = 0 
temp = number
while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number = number // 10

print(reverse)
if temp == reverse:
    print("Palindrome")
else:
    print("Not palindrome")
