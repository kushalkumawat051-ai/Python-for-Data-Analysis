#opraters
#conditional statements 

#1. aeithmatic oprators
#arithmetic oprators is used to perform the mathematical calculate on the oprands. 
#symbols _,+,*,/<,//,**,%

first = 10 
second = 20 
print(first + second )
print(first - second )
print(first * second )
print(first / second )
print(first // second ) #double dono value ko kar deta hai multiply 

a=2
b=3
print(a**b) # ** matlab square root

# modulo oprator 
#modular oprator is used to find the remainder between two oprands.
print(a%b)
print(b%a)

# 2. comprarison oprators 
#<,>,<=,>=,==,!= 

a=10
b=20
print(a>b)
print(a<b)
#>= this symbol is konwn as greater than equals symnbol.
#the first value can be greater or equals to,to the second value. 
print(a>=b)

print(a<=b)
print(a != b)
print(a==b)

#logical oprators
#and, or, not
#1. AND

a= 15
inrange = (10<a) and (a<20)
print(inrange)

#2. OR
divisible = (a % 3 == 0) or (a % 5 == 0)
print(not divisible)

#not oprator
is_valid = True
is_not_valid = not is_valid
print(is_not_valid) #repeats

#membership oprators
#in, not in

#1. in
#in checks the presence of the any element into sequence.
#ex- "i" in "amit"

print("i" in "amit")
print("a" in "amit")
#2. not in 
#this check absebce of any element into the sequence.
print("a" not in "amit")
print("i" not in "amit")

#Assignment oprators
#=,+=,*=,/=,%=

a=10
b=20
b+=a
print(b)

a=10
b=40
b*=a
print(b)

#bitwise Operators
#bitwise opratoes generally works directly on the bits. 
#| (bitwise) , & , << , >> , 
a=5
b=4
print(a|b)
print(a&b)


#identity Oprator 
#this operatore checks weather any other variable or located on the same location or not.
li= [1,2,3]
lil=[1,2,3]
print(li or lil)
print(id(li))
print(id(lil))

a=12
b=1
print(a or b)
print(id(a)) 
print(id(b))

#Bitwise_Operater
# | , & , << , >> ,^ (xor) 
a=5 #101
b=6 #100 
print(a<<2)
print(a>>3)
