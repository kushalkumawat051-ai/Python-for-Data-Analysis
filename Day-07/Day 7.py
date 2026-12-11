# Loops
# 100 Times Hello 
# for a in "abcdefghij":
    # print('Hello')

# for a in range(10):
#     print("Hello")

# INT --> single Entity
# List , String

# for a in range(5):
#     print("Kushal")

# Print All the Even numbers form 0 to 100
# for a in range(2,101,2):
#     print(a)


# for i in range(2,101): #i = 2 --> if i % 2 == 0
#     if i % 2 ==0:
#         print(i)


#  Print all the numbers form 2 to 100 which are diviible by both 3 or 5.

# for k in range(2,100):
#     if (k % 3 == 0) and (k%5 == 0):
#         print(k)

# print the odd numbers from 0 to 50
# for i in range(0,51):
#     if i % 2 != 0:
#         print(i)


#Print all the numbers between 30 or 50 with step of 5

# for i in range(30,51,5):
#     print(i)

# print all the number Betwen 100 with step -1

# for l in range(100,0,-1):
#     print(l)

# Print all the even numbers between 100 to 1
# for j in range(100, 0, -1):
#     if j % 2 == 0:
#         print(j)

# print all the even numbers which are divisible by both 3 and 5

# for k in range(2,100):
#     if (k % 2 == 0):
#         if (n % 3 == 0) or (n % 5 == 0):
#             print(i)

#  Write a Program to check a number is Prime or not??

# Number = int(input("Enter a Number"))
# if Number <= 1:
#     print("Not a prime")

# else:
#     for i in range(2,Number):
#         if Number % 1 == 0:
#             print("Prime")
#             break
#     else:
#         print("Is not Prime Number")

# Count all the even Numbers 
count = 0 
for i in range(0,11):
    if i % 2 == 0:
        count = count + 1
print("Totle Even Numbers:",count)

# count all the number which are divisible by 5 or 3
count = 0 
for i in range(0,101):
    if i % 5 == 0 and i % 3 == 0:
        count = count + 1 
print("Totle Numbers",count)



# write a program to check weather a number is prime or not  

Number = int(input("Enter a Number:"))
if Number <= 0:
    print("Not a Prime")

else:
    for i in range(2,Number):
        if Number % 1 == 0:

         print("Not Prime Number")
         break
    else:
        print("Is Not Prime")

    
