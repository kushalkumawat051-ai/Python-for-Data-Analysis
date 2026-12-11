#operators precedence 
#(10/2+5-6*3) ---> (5+5-18) --> 10-18 --> -8 

#2**3*2 --> 8*2  --> 16
#5*2**3//4 --> 5*8//4 -->5*2 --> 10 

#operator associativity 
#whan the operator are the same leval then we must have to follow  the diarection rule of execution that process 
#is known as operator associativity

#exponential --> 2**3**2 --> 2**9 --> 512
#RIGHT TO LEFT 

#conditional Statements 
#conditional statements are the statements which is used to make decisions on true conditions
#1. simple if 
#2. If - Else
#3. Elif
#4. Nested If

#1. simple If 
if_rich = True
if if_rich:
    print("i'll Buy a car")

    if_rich = False
if if_rich:
    print("i'll Buy a car")


#indentation is the space which defines the block of any statement

age = 19
if (age > 18):
    print("eligible for voting")
else:
    print('not eligible for voting')



#Program for checking the number is even or odd.

num = 10 
if(num % 2 == 0):
    print("even")


    num = 11
#this line will run if the condition is true
if(num % 2 == 0):
    print("even")
    #if the condition is false then the  else block wil run  

else:
    print("odd")

#Question. write a program to check weather the person is eligible for voting or not 
#if the person is eligible age > 18 - > print --> eligible for voting 
#if not --> not eligible 

age = 18 

if   age>18:
    print("eligible for voting")
else:
    print("not eligible for voting")

age = int(input("inter your age"))
if (age>18):
    print("elegible for voting")
else:
    print("not elegible for voting")


#input function is used to take the input from the user.. and it returns the string value by default
#if we have to perform any mathematical calculation on the input 
#then wr have to change the data type to int or float using int()t
#or float function this process is known as type casting
first = int(input("enter the first number:"))
second = int(input("enter the second number:"))
third = first+second
print(third)
