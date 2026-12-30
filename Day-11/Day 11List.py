# TO initialise the list.
li = []
type(li)

li = [1,2,"naman","Aman",False,None,3+4]
print(li)

# Indaxing in list.
li[2]


li = [4,3,5,6]
li[0] = 100
print(li)

for i in range(4):
    print(i)

for i in range(4):
    # 0 1 2 3 
    print(li[i])

# Swap Numbers
# a =  10
# b = 20
# temp = a #we have stored a (10) value in temporary 
# a = b # here we have updated the value of a to b
# b = temp 
# print(a)
# print(b)

# Swaping Second method
# a = 30
# b = 20
# a , b = b ,a 
# print(a)
# print(b)
# 
# 
# List methods
# 
# Adding Elements
# 
# • append(x). Adds a single item x to the very end of the list.
# • extend(iterable). Adds all elements from another list (or any iterable) to the end of the current list.
# • insert(i, x). Inserts item x at a specific index i, shifting existing elements to the right.
# 
# Removing Elements
# 
# • remove(x). Searches for the first occurrence of value x and deletes it (raises a ValueError if not found).
# • pop([i]). Removes and returns the item at index i. If no index is given, it removes and returns the last item.
# • clear(). Deletes all elements from the list, leaving it empty ([]).
# 
# Searching & Counting
# 
# • index(x). Returns the zero-based index of the first occurrence of value x (raises a ValueError if not found).
# • count(x). Returns the total number of times value x appears in the list.
# 
# Reordering & Copying
# 
# • sort(key=None, reverse=False). Sorts the list in place in ascending order by default. You can pass reverse=True for descending order or a key function for custom sorting.
# • reverse(). Reverses the current order of the elements in place.
# • copy(). Returns a shallow copy of the list so changes to the new list do not affect the original.
# 
# Append Methods
# li = [1,2,3]
# li.append(5)
# print(li)

# Extend Method
# li = [1,2,3,4]
# new = [5,6]
# li.append(new)
# print(li)

# li = [1,2,3,4]
# # SUM Of The Elements
# s = 0 
# for el in li:
#     s= s + el
# print(s)

# print the Sum of all the odd Elements.
# li = [1,2,3,4,5,6,7,8]
# s = 0 
# for el in li:
    # if el % 3 == 0:
        # s = s + el
# print(s)

# Reverse the list
# li = [1,2,3,4]
# rev = []
# for i in range(3, -1, -1):
    # rev.append(li[i])
# print(rev)

# li = [1,2,3,4,5,6]
# left = 0
# right = 3
# while left < right:
#     li[left], li[right] = li[right] , li[left]
#     left +=  1
#     right -= 1
# print(li)

#3. insert 
# Insert method is use to insert the value at the spacific value. at the spacific index
# li = [1,2,3,4,5,6]
# li.insert(1,100)
# print(li)
# li.insert(insert, value)

# Remove 
# Remove method is use to remove the particuler element from the list
# Remove method dosent return anything.
# li = ["Kushal", "manish"]
# li.remove("manish")
# print(li)

# POP 
# pop method is use to remove the element using their indices. and it returns the particuler element which was press on that index.
# names = ["aman", "Naman", "Nikhil","Shivam"]
# names.pop(1)
# print(names)


# 2D LIST
# li = [
#     [1,2],
#     [3,4]
# ]
# for row in range(len(li)):
#     for el in li[row]:
#       print(el)

# for row in range(len(li)):
#     for col in range(len(li[row])):
#         print(li[row][col])


# li = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# total = 0 
# for row in range(len(li)):
#     for el in list(li[row]):
#         total = total + el
# print("Sum Of Elements : ",total)





# WAP to print the sum of all elements of the list
# wap to print the largest element of the list 
# WAP to print sum off all the even numbers of the list 


# Transpose list Row to list , list to row
# for row in range(len(li)):
#     for col in range(len(li[row])):
#         print(li[col][row])


# 
# li = [
#     [1,2],[3,4]
# ]
# new = []
# for row in range(len(li)):
#     new_row = []
#     for col in range(len(li[row])):
#         new_row.append(li[col][row])
#         new.append(new_row)
# print(new)

# List Comprehesion 
# List Comprehension is a shorter and simpler way to create a list in Python using a single line of code. It allows us to use for loops and if conditions inside a list.
# Syntax ---> [expression for item in iterable]
# k = ["Aman","Naman","Shyam","Vishal","Vikash"]
# 6 Chars name
# using Comphrension
# new_List = [Exprension for ]
# new_List = [name for name in k if len(name) == 6]

# Deep Copy ,& Shallow Copy.
# Shallow Copy 
# shallow copy copies the outer objects only if we change into 
# the inner objects than it will reflect into the orignal list 
import copy
li = [[1,2],[3,4]]
new = li.copy()
new[0][0] = 100
print(new)
print(li)

# Deep Copy
# Deep Copy Copies the inner and outer Objects both, so if we change this into the copied list than it wont
#  Effect on the orignal one
import copy
li = [[1,2,3],[4,5,6]]
new = copy.deepcopy(li)
new[0][0] = 100
print(new)
print(li)