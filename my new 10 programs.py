#User name and age vangitu print pannu.
user_name=input("Enter the user_name:")
user_age=input("Enter the user_age:")
print("My name is:",user_name)
print("My name is:",user_age)

#2 numbers input vangitu:
a=int(input("Enter the number:"))
b=int(input("Enter the number:"))

def addition():
    number=a+b
    print(number)

def subtraction():
    number=a-b
    print(number)
    
def multiplication():
    number=a*b
    print(number)
    
def division():
    number=a/b
    print(number)

    
def modulus():
    number=a%b
    print(number)

addition()
subtraction()
multiplication()
division()
modulus()


#If Else
x=int(input("enter the age"))
if(x>=18):
    print("you are eligible for vote category")
else:
    print("you are not eligible for vote")


#Nested If
hack_user="hackindia"
hack_pass="mukesh@20"

user=input()
password=input()
if(hack_user==user and hack_pass==password):
    print("your password is correct")
else:
    print("access is not denied")

#For Loop
for x in range(1,11):
        print(x)
#while loop
i=0
while(i<=5):
    print(i,end='\t')
    i=i+1
#Function
def add(a,b):
    sum=a+b
    print(sum)

add(10,20)
#Parameter & Argument
def student(msg):
   print("welcome",msg)

student("mukesh"))

#Even or odd checker
number=input()
if(number%2==0):
    print("it is even number",number)
else:
    print("it is odd number",number)
