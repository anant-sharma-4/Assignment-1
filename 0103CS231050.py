'''
Name: Anant Sharma
Enrollment No:0103CS231050
Batch:6 (MTF)
Batch time:12:10 pm

Conditional Statements:
1. Write a program to check whether a number is positive, negative, or zero.
'''
n=int(input("Enter a number to check whether it is positive, negative or zero:")) 
if (n>0):
  print(f"{n}is a positive number")
elif (n<0):
  print(f"{n} is a negative number")
elif (n==0):
  print("The number is zero")
else:
  print("Invalid input")


#2. Write a program to check whether a number is even or odd.
n=int(input('Enter a number to check whether it is even or odd:'))
if (n%2)==0:
  print(f'{n} is an even number')
elif(n%2)!=0:
  print(f'{n} is an odd number')
else:
  print('Invalid input')


#3.Write a program to check if a given year is a leap year or not.
year=int(input('Enter a year to check whether it is leap year or not:'))
if (((year%4)==0) and ((year%100)!=0) or ((year%400)==0)):
  print(f'{year} is a leap year')
else:
  print(f'{year} is not a leap year')


#4.Write a program to find the greatest of two numbers.
n1=int(input('Enter 1st number for comparison:'))
n2=int(input('Enter 2nd number for comparison:'))
if (n1>n2):
  print(f'{n1} is greater than {n2}')
elif (n2>n1):
  print(f'{n2} is greater than {n1}')
else:
  print(f'Both are equal and the value is {n1}')


#5.Write a program to check whether a person is eligible to vote (age >= 18).
age=int(input('Enter your age:'))
if (age>=18):
  print('You are eligible to vote')
else:
  print('You are not eligible to vote')


#6.Write a program to check whether a given character is a vowel or consonant.
char=input('Enter a character to check whether it is a vowel or consonant:')
if char in ['a','e','i','o','u']:
  print(f'{char} is a vowel')
else:
  print(f'{char} is a consonant')


#7.Write a program to check if a number is divisible by 5.
n=int(input('Enter a number whether it is divisible by 5 or not:'))
if (n%5)==0:
  print(f'{n} is divisible by 5')
else:
  print(f'{n} is not divisible by 5')

  
#8.Write a program to determine whether a given number is a single-digit, two-digit, or more than two-digit number.
n=int(input('Enter a number to check whether it is single, two, or more than two digits:'))
if (n//100)>9:
  print(f'{n} has more than two digits')
elif 0<(n//100)<=9 :
  print(f'{n} has three digits')
elif 0<(n//10)<=9:
  print(f'{n} has two digits')
elif 0<=(n/10)<=1:
  print(f'{n} has single digit')
else:
  print('invalid input')


#9.Write a program to check whether a student has passed or failed (passing marks = 40).
marks=int(input("Enter student's marks:"))
if marks>=40:
  print("Student passed")
else:
  print("Student failed")


#10.Write a program to find whether the entered number is a multiple of both 3 and 7.
n=int(input('Enter a number to check whether it is a multiple of both 3 and 7:'))
if ((n%3)==0 and (n%7)==0):
  print(f"{n} is a multiple of 3 and 7 both")
else:
  print(f"{n} is not a multiple of 3 and 7 both")



#1. Write a program to find the greatest among three numbers.
n1=int(input('Enter 1st number for comparison:'))
n2=int(input('Enter 2nd number for comparison:'))
n3=int(input('Enter 3rd number for comparison:'))
if (n1>n2) and (n1>n3):
  print(f'{n1} is greatest')
elif (n2>n1) and (n2>n3):
  print(f'{n2} is greatest')
elif (n3>n1) and (n3>n2):
  print(f'{n3} is greatest')
else:
  print(f'All of them are equal')

#2.Write a program to classify a person based on age: Child (<13), Teenager (13-19), Adult (20-59), Senior (60+).
age= int(input('Enter your age:'))
if (age<13):
  print("You come under child age group")
elif (13<=age<=19):
  print("You come under teenager age group")
elif (20<=age<=59):
  print("You come under adult age group")
elif (age>59):
  print("You come under child age group")
else:
  print("Invalid input")


'''
3. Write a program to assign grades based on marks:

90-100: A,
75-89: B,
50-74: C,
35-49: D,
<35: Fail.
'''
marks= int(input('Enter your marks:'))
if (90<=marks<=100):
  print("You got an A grade")
elif (75<=marks<=89):
  print("You got B grade")
elif (50<=marks<=74):
  print("You got C grade")
elif (35<=marks<=49):
  print("You got D grade")
elif (marks<35):
  print("Failed")
else:
  print("Invalid input")


#4.Write a program to check the type of triangle (equilateral, isosceles, or scalene) based on sides.

side1=int(input('Enter length of 1st side:'))
side2=int(input('Enter length of 2nd side:'))
side3=int(input('Enter length of 3rd side:'))
if (side1==side2) and (side2==side3):
  print("The triangle is equilateral.")
elif (side1==side2) or (side2==side3) or (side3==side1):
  print("The triangle is isosceles")
else:
  print("The triangle is scalene")


#5.Write a program to check if a character is uppercase, lowercase, digit, or special symbol.
char=input('Enter a character to check whether it is uppercase, lowercase, digit, or special symbol:')
if char.isupper():
  print("The character is in uppercase")
elif char.islower():
  print("The character is in lowercase")
elif char.isdigit():
  print("The character is digit")
elif not(char.isalnum()):
  print("The character is special character.")


'''
6.Write a program to calculate electricity bill based on units:
Up to 100 units: ₹5 per unit,
101–200 units: ₹7 per unit,
Above 200 units: ₹10 per unit.  
'''
units=int(input("Enter number of units consumed:"))
if (units<=100):
  bill=100*5
  print(f'The electricity bill is {bill}')
elif (100<units<=200):
  bill= (100*5)+(units-100)*7
  print(f'The electricity bill is {bill}')
elif (units>200):
  bill=(100*5)+(100)*7+(units-200)*10
  print(f'The electricity bill is {bill}')
else:
  print('Give an appropriate value')



#7.Write a program to determine the largest of four numbers using nested if.
n1=int(input('Enter 1st number for comparison:'))
n2=int(input('Enter 2nd number for comparison:'))
n3=int(input('Enter 3rd number for comparison:'))
n4=int(input('Enter 4th number for comparison:'))
if (n1>n2) and (n1>n3) and (n1>n4):
  print(f'{n1} is greatest.')
elif (n2>n1) and (n2>n3) and (n2>n4):
  print(f'{n2} is greatest.')
elif (n3>n1) and (n3>n2) and (n3>n4):
  print(f'{n3} is greatest.')
else:
  print(f'{n4} is greatest.')


#8.Write a program to check if a given year is a century year and also a leap year.
year=int(input('Enter a year to check whether it is leap year or not:'))
if ((year%4)==0) and ((year%100)!=0) or ((year%400)==0):
  if (year%100)==0:
    print(f'{year} is a century year and also a leap year')
  else:
    print(f'{year} is a leap year but not a century year')
else:
    print(f'{year} is not a leap year')


#9.Write a program to classify BMI value: Underweight (<18.5), Normal (18.5-24.9), Overweight (25-29.9), Obese (30+).
weight=float(input('Enter your weight (in kgs):'))
height=float(input('Enter height (in meters):'))
bmi=weight/(height**2)
print(f"Your bmi is:{bmi}")
if (bmi<18.5):
  print("Underweight")
elif (18.5<bmi<=24.9):
  print("Normal")
elif(25<bmi<=29.9):
  print("Overweight")
elif(bmi>30):
  print("Obese")
else:
  print("Please input appropriate height and weight.")


#10. Write a program to display the smallest number among three using nested if.
n1=int(input('Enter 1st number for comparison:'))
n2=int(input('Enter 2nd number for comparison:'))
n3=int(input('Enter 3rd number for comparison:'))
if (n1>n2) and (n1>n3):
  if (n2>n3):
    print(f'{n3} is smallest.')
  else:
    print(f'{n2} is smallest.')
elif (n2>n1) and (n2>n3):
  if (n1>n3):
    print(f'{n1} is smallest.')
  else:
    print(f'{n3} is smallest.')
elif (n3>n1) and (n3>n2):
  if (n1>n2):
    print(f'{n2} is smallest.')
  else:
    print(f'{n1} is smallest.')
else:
  print(f"All the elements are same.So the smallest one is {n1}")



'''
For Loop Problems:

1. Write a program using a for loop to print all Armstrong numbers between 100 and 999.

'''
for i in range(100,1000):
  temp=i
  sum=0
  for j in range(3):
    digit=temp%10
    sum+= digit**3
    temp=temp//10
  if sum==i:
    print(i)

#2.Write a program to generate and display the first n prime numbers using a for loop.
n=int(input('Enter n for displaying first n prime numbers:'))
count=0
for i in range(2,54321):
  if count==n:
    break
  prime=1
  for j in range(2,n):
    if (i%j==0):
      prime=0
      break
  if prime:
    print(i)
    count+=1

#3.Write a program to display all numbers from 1 to 500 that are divisible by 3, but the sum of their digits should not exceed 10.
for i in range(1,501):    
  if i%3==0:
    temp=i
    sum=0
    for j in range(3):
      digit=temp%10
      sum+= digit
      temp=temp//10
    if sum<10:
      print(i)


#4.Write a program using a for loop to print a pyramid of stars (*) of height n.
n=int(input('Enter n for height of pyramid:'))
for i in range(1,n+1):
  print((n-i)*' ',(2*i-1)*'*')

#5. Write a program to accept a string and check whether it is a pangram (contains all 26 alphabets at least once) using a for loop.
str1=input("Enter a string:")
for i in "abcdefghijklmnopqrstuvwxyz":
  if i not in str1.lower():
    print(f"{str1} is not a pangram")
    break
  else:
    print(f'{str1} is a pangram')


#6.Write a program using a for loop to print all twin primes between 1 and 100.(prob)(Twin primes: pairs of prime numbers with a difference of 2, e.g., (3,5), (11,13)).
for i in range(2,100):
  prime1=1
  for j in range(2,i):
    if (i%j==0):
      prime1=0
      break
  prime2=1
  for j in range(2,(i+2)):
    if ((i+2)%j==0):
      prime2=0
      break  
  if prime1 and prime2:
    print(f'{prime1} and {prime2} are twin prime numbers.')


#7.Write a program that accepts a number from the user and prints whether it is a Harshad number (number divisible by
#the sum of its digits) using a for loop.
n=int(input('Enter a number to check whether it is Harshad number or not:'))
temp=n
sum=0
for j in range(3):
  digit=temp%10
  sum+= digit
  temp=temp//10

if (n%sum==0):
  print(f"{n} is a Harshad number.")
else:
  print(f"{n} is not a Harshad number.")


#8.Write a program to generate Pascal’s Triangle up to n rows using a for loop.
n=int(input("Enter no of rows to be generated of the Pascal's triangle:"))
for i in range(n):
  n1=1
  for j in range(n-i-1):
    print(" ",end=" ")
  for j in range(i+1):
    print(n1,end=" ")
    n1=n1*(i-j)//(j+1)
  print()

#9.Write a program using a for loop to display the sum of the series.
n = int(input("Enter number of terms you want to do sum from the series:"))
sum=0
for i in range(1,n+1):
  sum+= i**2
print(f'The sum of series is {sum}.')


#10.Write a program that accepts a number from the user and prints whether it is a Strong number (sum of
#factorials of digits = number itself) using a for loop.
import math
n = int(input("Enter a number to check whether it is strong or not:"))
temp=n
sum=0
for j in range(3):
  digit=temp%10
  sum+= math.factorial(digit)
  temp=temp//10
if sum==n:
  print(f"{n} is a strong number.")
else:
  print(f"{n} is not a strong number.")

'''
While Loop Problems:

1.Write a program using a while loop to find the reverse of a number and check if the reversed number is
prime.
'''
n=int(input('Enter a number of which to find the reverse and check if the reversed number is prime:'))
temp=n
r=0
while temp>0:
  r=(r*10)+ temp%10
  temp//=10
print(f'The reversed number is {r}.')
prime=1
i=2
while (i<r):
  if r%i==0:
    prime=0
    break
  i+=1
if prime:
  print(f"{r} is a prime number")
else:
  print(f"{r} is not a prime number")


#2.Write a program that continues to accept numbers from the user until the sum of digits of all numbers
#entered becomes greater than 100.

total=0
while total<=100:
  n=int(input('Enter a number for this process:'))
  temp=n
  sum=0
  while temp>0:
    sum+= (temp%10)
    temp=temp//10
  total+=sum
print(f"The process stopped at {total}.")


#3.Write a program using a while loop to check whether a number is a Duck number (a number containing zero
#but not starting with zero, e.g., 202, 1203).

n=int(input("Enter a number to check whether it is duck number or not:"))
if n==0:
  print(f'{n} is not a Duck number')
else:
  temp=n
  zero=0
  while temp>0:
    digit= temp%10
    if digit==0:
      zero = 1
      break
    temp//=10
  digit1=n
  while digit1>=10:
    digit1//=10   
  if (zero and digit1)!= 0:
    print(f'{n} is a Duck number')
  else:
    print(f'{n} is not a Duck number')


#4.Write a program using a while loop to accept a number and check if it is a Happy number. (A number is
#happy if repeatedly replacing it with the sum of squares of its digits eventually reaches 1). Example: 19 is a happy number.
n=int(input("Enter a number to check whether it is happy number or not:"))
while n!=1 and n!=4:
  temp=n
  sum= 0
  while temp>0:
    digit=temp%10
    sum+=(digit**2)
    temp//= 10
  n=sum
if n==1:
  print("Happy number")
else:
  print("Not a Happy number")


#5.Write a program using a while loop to find the largest prime factor of a given number.
n=int(input('Enter a number whose largest prime factor you need:'))
n1=n
i=2
l=0
while i<=n1:
  if n1%i==0:
    l=i
    n1//=i
  else:
    i+=1
print(f'Largest prime factor of {n} is {l}')


#6.Write a program to repeatedly accept a string from the user until the string entered is a palindrome.
while True:
  str1=input("Enter a string to check whether it is palindrome or not:")
  if str1==str1[::-1]:
    print("Palindrome")
    break
  else:
    print("Not a palindrome")


#7.Write a program using a while loop to compute the sum of digits of a number until the result becomes a
#single-digit number (Digital root). Example: 9875 => 9+8+7+5=29 => 2+9=11 => 1+1=2.
n=int(input('Enter a number to compute sum of digits till the result becomes single digit:'))
while n>=10:
  temp=n
  sum=0
  while temp>0:
    sum+= temp%10
    temp//=10
  n=sum
print(f'Digital root is {n}')


#8.Write a program using a while loop to generate the Collatz sequence for a given number.
n=int(input("Enter a number to get Collatz sequence:"))
while n!=1:
  print(n)
  if n%2==0:
     n=n//2
  else:
     n=3*n+1

#9.Write a program using a while loop to accept a number and check whether it is a Kaprekar number.
#(Kaprekar number: if square of the number can be split into two parts whose sum equals the number.
n=int(input("Enter a number to check whether it is a Kaprekar number or not:"))
square=n*n
count=0
temp=n
while temp>0:
    count+=1
    temp//=10
right=square%(10**count)
left=square//(10**count)
if left+ right==n:
    print(f'{n} is a Kaprekar number')
else:
    print(f'{n} is not a Kaprekar number')
'''
10.Write a program to simulate an ATM machine using a while loop where a user can:
• Check balance
• Deposit money
• Withdraw money (only if balance is sufficient)
• Exit
Continue until the user chooses to exit.
'''
balance=0
while True:
  print('ATM Machine')
  print("1. Check Balance")
  print("2. Deposit Money")
  print("3. Withdraw Money")
  print("4. Exit")

  ch=int(input("Enter your choice:"))
  if ch==1:
    print(f'Your bank balance is {balance}')
  elif ch==2:
    deposit=int(input('Enter the deposit amount:'))
    balance+=deposit
  elif ch==3:
    if balance!=0:
      withdraw=int(input('Enter the amount to be withdrawn:'))
      if withdraw>balance:
        print('Insufficient balance')
      else:
        balance-=withdraw
    else:
      print('Insufficient balance')
  elif ch==4:
    print('Thank you')
    break
  else:
    print('Thank you')



