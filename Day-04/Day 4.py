#Nested If 
#check friends
#check day 

is_sunny = True 
is_available = False

#outer if
#If outer if is true then only the nested if will run )
#if outer if is false then outer else will run.

if is_available:
    #Nested if
    if is_sunny:
        print("you can play cricket.")
    else:
        print("You Cannot Play Cricket.")
else:
    print("you Cannot Play Cricket.")

#Q. write a program to check weather a number is positive. if the number is positive then check that the number is even and odd. 

#2.  write a program to check weather a person is eligible for voting if persn's age is greater then 18 and nationality ia indian otherwise not wligible 

#3. write a program for an ATM. first check weather a entered PIN is correct or not? check the amount is less or equal to the given balance.


#4. create a tickit booking program. first check if the seats are availabe, and then check whether the user have the sufficiant balance 
#then he can be able to book a seat into the platform otherwise he wont be able to book that tickit.

#5. take electricity units and calculate the applicable rates
#0-100 --> rupees per unit 
#101 - 200 --> 5 rupess per unit 
#201 - 300 --> 7 rupees per unit 
#301 - above --> 10 per unit

num = int(input("enter a number:"))


if num > 0:
    if num % 2 == 0:
        print("even")

    else:
        print("odd")
else:
    print("Odd")

age = int(input("enter your age:"))
nationality = input("enter your nationality:")
if age > 18:
    if nationality == "Indian":
        print("eligible for voting")
    else:
        print("Not eligibe for voting")
else:
    print("Not eligible for voting")


#3. write a program for an ATM. first check weather a entered PIN is correct or not? check the amount is less or equal to the given balance.

correct_pin = 1234
balance = 10000

pin = int(input("Enter your ATM PIN: "))

if pin == correct_pin:
    print("Correct PIN")

    amount = int(input("Enter withdrawal amount: "))

    if amount <= balance:
        print("Transaction Successful")
        balance = balance - amount
        print("Remaining Balance:", balance)

    else:
        print("Insufficient Balance")

else:
    print("Incorrect PIN")

    #4. create a tickit booking program. first check if the seats are availabe, and then check whether the user have the sufficiant balance 
#then he can be able to book a seat into the platform otherwise he wont be able to book that tickit.

is_Available = True
is_sufficiant = True

if is_Available:
    if is_sufficiant:
        print("able to book tickit from platfprm")
    else:
        print("not able to book tickit from platform")
else:
    print("Not able to book tickit from platform")
    
    #5. take electricity units and calculate the applicable rates
#0-100 --> 3 rupees per unit 
#101 - 200 --> 5 rupess per unit 
#201 - 300 --> 7 rupees per unit 
#301 - above --> 10 per unit

unit = float(input("enter your elecctricity unit"))
if unit <= 100:
    bill = unit * 3
elif unit <=200:
    bill = unit*5
elif unit <= 300:
    bill = unit*7
else:
    bill = unit*10
print("electricity bill",bill)


