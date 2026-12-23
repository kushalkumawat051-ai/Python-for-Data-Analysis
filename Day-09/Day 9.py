#Revison
# Why Python in DS?
# 1. Easy To Understand.
# 2. Easy to write.
# 3. Easily All The Libraries are available.

# Variables
# Take input from User(num1)
# take input from user(Num2)

# code is stored in ROM;
# And We are run the code the code run is RAM.

# identifire :- Identifiers are the names used to identify variables, functions, classes, and other objects.

# 1. Whole Numbers ---> 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 ...

# 2. Natural Numbers ---> 1, 2, 3, 4, 5, 6, 7, 8, 9 ...

# 3. Integers ---> ... -3, -2, -1, 0, 1, 2, 3 ...

# 4. Rational Numbers ---> 1/2, 3/4, 5/2

# 5. Irrational Numbers ---> √2, √3, π

# 6. Complex Numbers ---> 2 + 3j, 4 + 5j, 6 + 7j

# 7. Real Numbers ---> -5, 0, 2, 3.5, √2, π

# 1. Mutable Data Types
# Mutable means changeable.
# 
# You can modify the existing object after creating it.
# 
# Python mutable data types:
# - List
# - Dictionary
# - Set
# - Bytearray

# 2. Immutable Data Types
# Immutable means unchangeable.
# 
# Once an object is created, its value cannot be modified.
# 
# Python immutable data types:
# - Integer (int)
# - Float (float)
# - String (str)
# - Tuple (tuple)
# - Boolean (bool)
# - Complex (complex)
# - Frozen Set (frozenset)
# - Bytes (bytes)

# number = float(input("Enter a number: "))
# if number % 2 == 0:
#     print("even")
# else:
#     print("Odd")



# Take a number from the user and check whether it is positive or negative.
# num = int(input("Enter a number: "))
# if num > 0:
#     print("positive")
# else:
#      print("Negitive")


# Strings
s = "SENTENCE"
print(s[3:6:1])

s = "SENTENCE"
print(s[1:8:2])

s = "ABCD"
print(s[-3:-1:1])

s = "Apple"
print(s[3:0:-1])

k = "PINEAPPLE"
print(k[-3:-8:-2])

print(k[6:1:-2])

# For_Loop
for i in range(1,21):
    if i % 2 != 0:
        print(i)

# 20 to 1 print even
for i in range(20,-1,-1):
    if i % 2 == 0:
        print(i)

# 20 to 1 ODD
for i in range(20,-1,-1):
    if i % 2 != 0:
        print(i)

for i in range(1,21):
    print(i)

# Print all factors of 20
for i in range(1, 21):
    if 20 % i == 0:
        print(i)

# Check Prime Number 
n = 20
factors = 0 
for i in range(1,21):
    if n % 1 == 0:
        factors = factors + 1
    if factors == 2:
        print("prime Numbers")
    else:
        print("Not a Prime Number")

# print 2 to 100 prime numbers

for n in range(2,101):
    fact = 0 
    for i in range(1,n+1):
        if n % i == 0:
            fact = fact + 1
    if fact == 2:
        print(n)

for row in range(5):
    print("*")

for i in range(1,6):
    print("Hello")

# for i in range(1,6):
#     print("Hello",end=" ")



for row in range(4):
    for col in range(4):
        print("*",end= " ")
    print()

for row in range(1,4+1):
    for col in range(1,4+1):
        if row == 1 or row == 4 or col == 1 or col == 4:
            print("*",end=" ")
        else:
            print(" ",end= " ")
        print()