# Add Two Numbers 
first = 10 
second = 20 
third = (first + second)
print(third)

first_name = "Kushal"
second_name = "Kumawat"
Full_name = first_name + " " + second_name
print(Full_name)

#2. #Data types in python 
#what is data type?
#data type defines the nature of the data that data could into the number from or into the 
#textual or into the binary form. 
#the data types which are present into the python. 

#numerical data types

#1. int 
#2 float
#3. complex
#4 string 
#5 none 
#6 boolen 
#Sequance type data 
# 7 list 
# 8 tuple 
#9 dictionary 
#10 set 

# range type 

#1. numerical data types
# integar , float , complex

a = 20.05
print(type(a))

#string data type 
#string are the sequance of charactors which immutable in nature. 
name = "kushal"
name1 = "Kushal"
print(type(name))


var = None 
print(type(var))

#boolean data type 
is_vaild = True 
print(type(is_vaild))

#Sequance type data 

#1. list 
#list is a mutable data type which stores collection of elements. 
var = [1,2,3,4,5]
print(type(var))

#tuple 
#tuple is a immutable data type which stores collection of elements. 
# ex - list of the students , list of the items. 
t = (1,2,3,4,5)
print(type(t))

#dictionary 
#dictionary is a mutable data type which stores the key & value pairs 
#into which the keys are always  into the immutable data and the values can be into 
#the both mutable and immutable data type. 
details = {"Name" : 'kushal', "Age" : 20, "city" : "jaipur" }
print(type(details))

 #set Data Type 
 #set is a data type which stores undordered collection elecments 
 # and also into the unique values. it dosent store any duplicate value into that. 
a = {1,2,3,4,5}
print(a)

#range 
#range is a function which generates the numbers in range having starting point , ending point & step.
r = range(1,10)
print(type(r))