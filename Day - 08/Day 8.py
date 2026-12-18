# String Methods 
# lower , upper , title , capitalise , swapcase

# st = " abc".strip()
# print(len(st))

# st = "abc12"
# for ch in st:
#     if ch.isalpha():
#      print("alphabet:",ch)
#     else:
#        print("Number:",ch)


# Write a program to find the indax of n.
# st = "elephant"

# for i in range(len(st)):
#    if st[i] == "n":
#       print("Indax of n in elephant:",i)


# # For Loop In Line
# # Using End=" "
# for i in range(4):
#    print("Hello", end= " ")

# print()
# for i in range(4):
#    print("Hello", end= " ")
# print()
# for i in range(4):
#    print("Hello", end= " ")
# print()
# print("This is last line")

# Easy Way all print
# outer Loop
for i in range(10):
# Inner Loop
    for i in range(3):
# Condition
        print("Kushal",end= " ")
# Line By Line code in next Line 
    print()
# is print 10 Times Line By Line 


# for row in range(4):
#     for i in range(4):
#         print("*", end= " ")
#     print()

# for row in range(4):
#     for i in range(4):
#         print("1",end= " ")
#     print()

# for row in range(1,5):
#     for i in range(4):
#         print(row,end= " ")
#     print()


# Print 
# 1 2 3 4
# 1 2 3 4
# 1 2 3 4
# 1 2 3 4
# for row in range(1,4+1,1):
#     for i in range(1,1+4,1):
#         print(i,end= " ")
#     print()  

for row in range(4):
    for col in range(4):
        print(chr(65 + row),end= " ")
    print()

for row in range(4):
    for col in range(4):
        print(chr(65+col),end= " ")
    print()


# Print
# 1 2 3 4 
# 5 6 7 8
# 9 10 11
num = 1
for  row in range(3):
    for col in range(3):
        print(num,end= " ")
        num = num + 1
    print()

# print
# a b c 
# d e f
# g h i 
num = 0
for row in range(3):
    for col in range(4):
        print(chr(65+num),end= " ")
        num = num + 1
    print()

    